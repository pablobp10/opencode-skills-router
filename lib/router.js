import { BM25, tokenize } from "./bm25.js";
import { cosine } from "./embed.js";
import { greedyShorten, idfOfCorpus } from "./shorten.js";

/**
 * Enrutador en cascada: BM25 sobre la lista corta -> fusión RRF con el embedder
 * estático -> rerank del top-20 por coseno.
 */
export class SkillsRouter {
  constructor(skills, embedder, { cap = 160, lead = 100, bm25Weight = 0.5 } = {}) {
    this.skills = skills;
    this.embedder = embedder;
    this.cap = cap;
    this.lead = lead;
    this.bm25Weight = bm25Weight;
    this.idf = idfOfCorpus(skills.map((s) => s.description));
    this.short = skills.map((s) => greedyShorten(s.description, cap, this.idf, lead));
    this.fullTokens = skills.map((s) => tokenize(s.description));
    this.shortBm25 = new BM25(this.short.map(tokenize));
    this.fullBm25 = new BM25(this.fullTokens);
    this.fullVecs = embedder.embed(skills.map((s) => s.description));
  }

  /** Ranking final (índices de skill). */
  route(query) {
    const [qv] = this.embedder.embed([query]);
    const bm = this.shortBm25.rank(query);
    const sims = this.fullVecs.map((v) => cosine(qv, v));
    const sem = Array.from({ length: sims.length }, (_, i) => i).sort((a, b) => sims[b] - sims[a]);
    const score = new Float64Array(this.skills.length);
    for (let rank = 0; rank < bm.length; rank++) score[bm[rank]] += this.bm25Weight / (60 + rank);
    for (let rank = 0; rank < sem.length; rank++) score[sem[rank]] += (1 - this.bm25Weight) / (60 + rank);
    const fused = Array.from({ length: score.length }, (_, i) => i).sort((a, b) => score[b] - score[a]);
    const head = fused.slice(0, 20).sort((a, b) => sims[b] - sims[a]);
    return [...head, ...fused.slice(20)];
  }

  /** Recorta un bloque <available_skills> a las topK skills del ranking. */
  trimListing(listing, query, topK = 40) {
    const entries = [...listing.matchAll(/<skill>[\s\S]*?<\/skill>/g)].map((m) => m[0]);
    if (entries.length <= topK) return listing;
    const byId = new Map(this.skills.map((s, i) => [s.id, i]));
    const ranked = this.route(query)
      .map((i) => this.skills[i].id)
      .filter((id) => byId.has(id));
    const keep = new Set(ranked.slice(0, topK));
    const kept = entries.filter((e) => keep.has((e.match(/<id>([^<]+)<\/id>/) || [])[1]));
    return kept.length ? `<available_skills>\n${kept.join("\n")}\n</available_skills>` : listing;
  }
}
