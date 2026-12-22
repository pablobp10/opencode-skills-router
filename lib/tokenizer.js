import { readFileSync } from "node:fs";

export function loadVocab(path) {
  const vocab = new Map();
  readFileSync(path, "utf8").split("\n").forEach((line, i) => {
    const tok = line.replace(/\r$/, "");
    if (tok) vocab.set(tok, i);
  });
  return vocab;
}

export function basicTokenize(text) {
  const normalized = text.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  return normalized.match(/[a-z0-9]+|[^\sa-z0-9]/g) || [];
}

export function wordpiece(tok, vocab) {
  if (vocab.has(tok)) return [tok];
  const out = [];
  let start = 0;
  while (start < tok.length) {
    let end = tok.length;
    let found = null;
    while (start < end) {
      const sub = start > 0 ? "##" + tok.slice(start, end) : tok.slice(start, end);
      if (vocab.has(sub)) {
        found = sub;
        break;
      }
      end -= 1;
    }
    if (!found) return ["[UNK]"];
    out.push(found);
    start = end;
  }
  return out;
}

export function encode(text, vocab, maxLen = 512) {
  const ids = [vocab.get("[CLS]") ?? 101];
  outer: for (const tok of basicTokenize(text)) {
    for (const piece of wordpiece(tok, vocab)) {
      ids.push(vocab.get(piece) ?? 100);
      if (ids.length >= maxLen - 1) break outer;
    }
  }
  ids.push(vocab.get("[SEP]") ?? 102);
  return ids;
}
