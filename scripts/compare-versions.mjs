#!/usr/bin/env node
// Compara el comportamiento de la 0.0.1 (recorte estático) y la 0.0.2
// (enrutado adaptativo) sobre el listado real de skills.
// Uso: node scripts/compare-versions.mjs out/listing.xml
import { readFileSync } from "node:fs";
import { adaptiveListing, parseEntries, shortenListing } from "../lib/listing.js";
import { BM25, tokenize } from "../lib/bm25.js";

const xml = readFileSync(process.argv[2] || "out/listing.xml", "utf8");
const entries = parseEntries(xml);

// Consultas independientes: frase de disparador sin términos de la primera frase ni del nombre.
const queries = [];
const labels = [];
entries.forEach((e, i) => {
  const parts = e.desc.split(/(?<=[.!?])\s+/).filter(Boolean);
  const trig = parts.find((s) => /use (it |this )?when|triggers? on|invoke when|when the user/i.test(s));
  if (!trig) return;
  const first = new Set(tokenize(parts[0] || ""));
  const name = new Set(tokenize(e.id.replace(/-/g, " ")));
  const rest = tokenize(trig).filter((t) => !first.has(t) && !name.has(t));
  if (rest.length >= 3) {
    queries.push(rest.join(" "));
    labels.push(i);
  }
});

const tok = (n) => `~${Math.round(n / 4)} tok`;
const v1 = shortenListing(xml);
console.log(`skills=${entries.length} listado original=${xml.length} chars (${tok(xml.length)})`);
console.log(`0.0.1  todas recortadas        : ${v1.length} chars (${tok(v1.length)}) · ahorro ${(100 * (1 - v1.length / xml.length)).toFixed(1)}%`);

const bm = new BM25(entries.map((e) => tokenize(e.desc)));
let chars = 0;
let kSum = 0;
let hit = 0;
let min = Infinity;
let max = 0;
for (let qi = 0; qi < queries.length; qi++) {
  const out = adaptiveListing(xml, queries[qi]);
  chars += out.length;
  min = Math.min(min, out.length);
  max = Math.max(max, out.length);
  const scores = bm.scoreAll(queries[qi]);
  const order = Array.from(scores.keys()).sort((a, b) => scores[b] - scores[a]);
  const mx = scores[order[0]] || 0;
  const k = Math.max(3, Math.min(40, order.filter((i) => scores[i] >= 0.6 * mx).length));
  kSum += k;
  if (order.slice(0, k).includes(labels[qi])) hit++;
}
const avg = chars / queries.length;
console.log(`0.0.2  adaptativo (media ${queries.length} consultas): ${Math.round(avg)} chars (${tok(avg)}) · min ${min} · max ${max} · ahorro ${(100 * (1 - avg / xml.length)).toFixed(1)}%`);
console.log(`       K medio=${(kSum / queries.length).toFixed(2)} · skill correcta con descripción completa=${(100 * hit / queries.length).toFixed(1)}%`);
console.log(`0.0.2  sin consulta (fallback) : igual que 0.0.1 (${v1.length} chars)`);
