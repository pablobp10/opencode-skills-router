import { BM25, tokenize } from "./bm25.js";
import { greedyShorten, idfOfCorpus } from "./shorten.js";

// Transformaciones del bloque <available_skills> antes de enviarlo al modelo.
// Sin dependencias del harness.

export const CAP = Number(process.env.SKILLS_ROUTER_CAP || 160);
export const LEAD = Number(process.env.SKILLS_ROUTER_LEAD || 100);
export const RATIO = Number(process.env.SKILLS_ROUTER_RATIO || 0.6);
export const MAX_K = Number(process.env.SKILLS_ROUTER_MAX_K || 40);
export const MIN_K = Number(process.env.SKILLS_ROUTER_MIN_K || 3);
export const REST_CAP = Number(process.env.SKILLS_ROUTER_REST_CAP || 0);
export const COMPACT = process.env.SKILLS_ROUTER_COMPACT !== "0";

let cache = { key: "", idf: null };

export function parseEntries(listing) {
  return [...listing.matchAll(/<skill>[\s\S]*?<\/skill>/g)].map((m) => {
    const raw = m[0];
    return {
      raw,
      id: (raw.match(/<id>([^<]*)<\/id>/) || [])[1] || "",
      name: (raw.match(/<name>([^<]*)<\/name>/) || [])[1] || "",
      desc: (raw.match(/<description>([\s\S]*?)<\/description>/) || [])[1] || "",
    };
  });
}

export function rebuild(entries, compact = false) {
  if (!compact) return `<available_skills>\n${entries.map((e) => e.raw).join("\n")}\n</available_skills>`;
  // Una línea por skill; se omite <name> cuando repite el id y <description> si está vacía.
  const lines = entries.map((e) => {
    const name = e.name && e.name !== e.id ? `<name>${e.name}</name>` : "";
    const desc = e.desc ? `<description>${e.desc}</description>` : "";
    return `<skill><id>${e.id}</id>${name}${desc}</skill>`;
  });
  return `<available_skills>\n${lines.join("\n")}\n</available_skills>`;
}

function withDescription(entry, desc) {
  if (!/<description>[\s\S]*?<\/description>/.test(entry.raw)) return entry.raw;
  return entry.raw.replace(/<description>[\s\S]*?<\/description>/, () => `<description>${desc}</description>`);
}

function cut(text, cap) {
  if (text.length <= cap) return text;
  const cutText = text.slice(0, cap);
  const sp = cutText.lastIndexOf(" ");
  return (sp > cap * 0.4 ? cutText.slice(0, sp) : cutText).replace(/[ ,;:-]+$/, "") + "…";
}

function replaceListing(listing, entries) {
  return listing.replace(/<available_skills>[\s\S]*?<\/available_skills>/, () => rebuild(entries));
}

/** Acorta todas las descripciones con greedy IDF (mejor esfuerzo estático). */
export function shortenListing(listing, cap = CAP, lead = LEAD) {
  const entries = parseEntries(listing);
  if (!entries.length) return listing;
  const descs = entries.map((e) => e.desc);
  const key = `${entries.length}:${descs[0]?.length || 0}:${descs[descs.length - 1]?.length || 0}`;
  if (cache.key !== key) cache = { key, idf: idfOfCorpus(descs) };
  return replaceListing(listing, entries.map((e) => ({
    ...e,
    raw: e.desc ? withDescription(e, greedyShorten(e.desc, cap, cache.idf, lead).replace(/&[a-z0-9#]*$/i, "")) : e.raw,
  })));
}

/**
 * Enrutado adaptativo: conserva todas las entradas (nombres) y deja la
 * descripción completa solo a las K mejores; el resto se acorta.
 * K = nº de skills con score >= ratio · máximo, acotado a [minK, maxK].
 */
export function adaptiveListing(listing, query, { ratio = RATIO, minK = MIN_K, maxK = MAX_K, restCap = REST_CAP, compact = COMPACT } = {}) {
  const entries = parseEntries(listing);
  if (!entries.length) return listing;
  if (!query || !query.trim()) return shortenListing(listing);

  const bm = new BM25(entries.map((e) => tokenize(e.desc)));
  const scores = bm.scoreAll(query);
  const order = Array.from(scores.keys()).sort((a, b) => scores[b] - scores[a]);
  const max = scores[order[0]] || 0;
  let k = max > 0 ? order.filter((i) => scores[i] >= ratio * max).length : minK;
  k = Math.max(minK, Math.min(maxK, k));
  const top = new Set(order.slice(0, k));

  const out = entries.map((e, i) => ({
    ...e,
    desc: !e.desc || top.has(i) ? e.desc : restCap > 0 ? cut(e.desc, restCap) : "",
  }));
  return compact ? rebuild(out, true) : replaceListing(listing, out.map((e) => ({ ...e, raw: withDescription(e, e.desc) })));
}

/** Extrae el último mensaje de usuario del evento del hook, si existe. */
export function queryOf(event) {
  const direct = [event?.prompt, event?.message?.text, event?.lastUserMessage, event?.userMessage];
  const found = direct.find((c) => typeof c === "string" && c.trim());
  if (found) return found;
  const messages = event?.messages;
  if (Array.isArray(messages)) {
    for (const m of [...messages].reverse()) {
      if (m?.role && m.role !== "user") continue;
      if (typeof m?.text === "string" && m.text.trim()) return m.text;
      if (typeof m?.content === "string" && m.content.trim()) return m.content;
      if (Array.isArray(m?.content)) {
        const text = m.content.find((p) => p?.type === "text" && typeof p.text === "string");
        if (text) return text.text;
      }
    }
  }
  return "";
}
