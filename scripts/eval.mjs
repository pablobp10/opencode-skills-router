#!/usr/bin/env node
// Evalúa la paridad del router JS puro con los resultados de Python.
// Uso: node scripts/eval.mjs [--skills-dir DIR] [--cap 160] [--lead 100]
import { readFileSync, readdirSync, statSync } from "node:fs";
import { join } from "node:path";
import { homedir } from "node:os";
import { loadVocab } from "../lib/tokenizer.js";
import { StaticEmbedder, cosine } from "../lib/embed.js";
import { BM25, tokenize } from "../lib/bm25.js";
import { greedyShorten, idfOfCorpus, sentences } from "../lib/shorten.js";

const args = process.argv.slice(2);
const opt = (name, def) => {
  const i = args.indexOf(name);
  return i === -1 ? def : args[i + 1];
};
const SKILLS_DIR = opt("--skills-dir", join(homedir(), ".config", "opencode", "skills"));
const CAP = Number(opt("--cap", 160));
const LEAD = Number(opt("--lead", 100));

function findSkillFiles(dir) {
  const out = [];
  for (const name of readdirSync(dir)) {
    const p = join(dir, name);
    if (statSync(p).isDirectory()) out.push(...findSkillFiles(p));
    else if (name === "SKILL.md") out.push(p);
  }
  return out;
}

function readDescription(path) {
  const text = readFileSync(path, "utf8");
  if (!text.startsWith("---")) return null;
  const end = text.indexOf("\n---", 3);
  if (end === -1) return null;
  const fm = text.slice(3, end);
  const m = fm.match(/^description:\s*([\s\S]+?)(?=^\S|\s*$(?![\s\S]))/m);
  if (!m) return null;
  return m[1].replace(/^[>|]-?\s*/, "").replace(/\s+/g, " ").trim().replace(/^["']|["']$/g, "");
}

const corpus = [];
for (const f of findSkillFiles(SKILLS_DIR).sort()) {
  const desc = readDescription(f);
  if (desc) corpus.push({ id: f.split("/").at(-2), desc });
}
const full = corpus.map((c) => c.desc);
const idf = idfOfCorpus(full);
const short = full.map((d) => greedyShorten(d, CAP, idf, LEAD));

const queries = [];
const labels = [];
const kinds = [];
corpus.forEach((c, i) => {
  const parts = sentences(c.desc);
  if (parts.length) {
    queries.push(parts[0]); labels.push(i); kinds.push("what");
  }
  const trig = parts.find((s) => /use (it |this )?when|triggers? on|invoke when|when the user/i.test(s));
  if (trig) {
    queries.push(trig); labels.push(i); kinds.push("trigger");
  }
});

function recall(rankings, k, kind) {
  let hit = 0, n = 0;
  rankings.forEach((r, i) => {
    if (kind && kinds[i] !== kind) return;
    n++;
    if (r.slice(0, k).includes(labels[i])) hit++;
  });
  return hit / Math.max(n, 1);
}

const fmt = (r) =>
  `R@1=${(recall(r, 1) * 100).toFixed(1)}% R@5=${(recall(r, 5) * 100).toFixed(1)}% R@20=${(recall(r, 20) * 100).toFixed(1)}% ` +
  `(what ${(recall(r, 1, "what") * 100).toFixed(1)}% / trigger ${(recall(r, 1, "trigger") * 100).toFixed(1)}%)`;

const vocab = loadVocab(join(import.meta.dirname, "..", "data", "vocab.txt"));
const embedder = new StaticEmbedder({
  embeddingsPath: join(import.meta.dirname, "..", "data", "embeddings.i8"),
  scalesPath: join(import.meta.dirname, "..", "data", "scales.f32"),
  vocab,
  dim: 64,
});

const fullBm = new BM25(full.map(tokenize));
const shortBm = new BM25(short.map(tokenize));
const fullVecs = embedder.embed(full);

const bmFull = queries.map((q) => fullBm.rank(q));
const bmShort = queries.map((q) => shortBm.rank(q));
const qVecs = embedder.embed(queries);
const sem = qVecs.map((qv) => fullVecs.map((v, i) => [cosine(qv, v), i]).sort((a, b) => b[0] - a[0]).map((x) => x[1]));
const rrf = (w) =>
  queries.map((_, qi) => {
    const score = new Float64Array(corpus.length);
    bmShort[qi].forEach((d, r) => (score[d] += (w * 1) / (60 + r)));
    sem[qi].forEach((d, r) => (score[d] += ((1 - w) * 1) / (60 + r)));
    return Array.from(score.keys()).sort((a, b) => score[b] - score[a]);
  });
const rrfHalf = rrf(0.5);
const cascade = rrfHalf.map((r, qi) => [...r.slice(0, 20)].sort((a, b) => cosine(qVecs[qi], fullVecs[b]) - cosine(qVecs[qi], fullVecs[a])).concat(r.slice(20)));

console.log(`skills=${corpus.length} consultas=${queries.length} cap=${CAP} lead=${LEAD}`);
console.log(`V0 completo · BM25            ${fmt(bmFull)}`);
console.log(`A1 embedder JS · coseno       ${fmt(sem)}`);
console.log(`B greedy · BM25               ${fmt(bmShort)}  chars=${(short.reduce((a, s) => a + s.length, 0) / short.length).toFixed(0)}`);
console.log(`A3 RRF w=0.5                  ${fmt(rrfHalf)}`);
console.log(`A4 RRF + rerank top-20        ${fmt(cascade)}`);
