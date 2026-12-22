import { tokenize } from "./bm25.js";

const TRIGGER = /\b(use (?:it |this )?when|use for|use this when|triggers? on|invoke when|when the user|don'?t use when|do not use when)\b/i;

export function sentences(text) {
  return text.split(/(?<=[.!?])\s+/).map((s) => s.trim()).filter(Boolean);
}

export function idfOfCorpus(descriptions) {
  const df = new Map();
  for (const d of descriptions) for (const t of new Set(tokenize(d))) df.set(t, (df.get(t) || 0) + 1);
  const n = Math.max(descriptions.length, 1);
  const idf = new Map();
  for (const [t, c] of df) idf.set(t, Math.log(n / (1 + c)));
  return idf;
}

/** Primera frase acotada + frases que más IDF nuevo aportan hasta el cap. */
export function greedyShorten(desc, cap, idf, lead = 100) {
  const parts = sentences(desc);
  if (!parts.length) return "";
  const chosen = [parts[0].slice(0, lead).replace(/[ ,;:-]+$/, "")];
  const covered = new Set(tokenize(chosen.join(" ")));
  const pending = parts.slice(1);
  while (pending.length) {
    let best = null;
    let bestGain = 0;
    for (const s of pending) {
      let gain = 0;
      for (const t of new Set(tokenize(s))) if (!covered.has(t)) gain += idf.get(t) ?? 1;
      if (gain > bestGain) {
        best = s;
        bestGain = gain;
      }
    }
    if (!best) break;
    if (chosen.join(" ").length + best.length + 1 > cap) {
      const room = cap - chosen.join(" ").length - 2;
      if (room > 40) chosen.push(best.slice(0, room).split(" ").slice(0, -1).join(" ").replace(/[ ,;:-]+$/, "") + "…");
      break;
    }
    chosen.push(best);
    for (const t of tokenize(best)) covered.add(t);
    pending.splice(pending.indexOf(best), 1);
  }
  return chosen.join(" ");
}

export function templateShorten(desc, cap) {
  if (desc.length <= cap) return desc;
  const parts = sentences(desc);
  const kept = parts.length ? [parts[0]] : [];
  if (parts.length && !kept.some((k) => TRIGGER.test(k))) {
    const trig = parts.slice(1).find((s) => TRIGGER.test(s));
    if (trig) kept.push(trig);
  }
  let out = kept.join(" ");
  if (out.length > cap) out = out.slice(0, cap).split(" ").slice(0, -1).join(" ").replace(/[ ,;:-]+$/, "") + "…";
  return out;
}
