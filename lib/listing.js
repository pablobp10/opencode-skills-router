import { greedyShorten, idfOfCorpus } from "./shorten.js";

// Recorta las descripciones del bloque <available_skills> conservando los
// términos más discriminativos (IDF). Sin dependencias del harness.

export const CAP = Number(process.env.SKILLS_ROUTER_CAP || 160);
export const LEAD = Number(process.env.SKILLS_ROUTER_LEAD || 100);

let cache = { key: "", idf: null };

export function shortenListing(listing, cap = CAP, lead = LEAD) {
  const entries = [...listing.matchAll(/<skill>[\s\S]*?<\/skill>/g)].map((m) => m[0]);
  if (!entries.length) return listing;

  const descs = entries.map((e) => (e.match(/<description>([\s\S]*?)<\/description>/) || [])[1] || "");
  const key = `${entries.length}:${descs[0]?.length || 0}:${descs[descs.length - 1]?.length || 0}`;
  if (cache.key !== key) cache = { key, idf: idfOfCorpus(descs) };

  const out = entries.map((entry, i) => {
    const desc = descs[i];
    if (!desc) return entry;
    // Nunca dejar una entidad XML a medias (&amp -> &am).
    const short = greedyShorten(desc, cap, cache.idf, lead).replace(/&[a-z0-9#]*$/i, "");
    if (!short || short === desc) return entry;
    return entry.replace(/<description>[\s\S]*?<\/description>/, () => `<description>${short}</description>`);
  });

  return listing.replace(
    /<available_skills>[\s\S]*?<\/available_skills>/,
    () => `<available_skills>\n${out.join("\n")}\n</available_skills>`,
  );
}
