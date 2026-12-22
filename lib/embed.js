import { readFileSync } from "node:fs";

function bytes(path) {
  const buf = readFileSync(path);
  return { buf, view: new Uint8Array(buf.buffer, buf.byteOffset, buf.length) };
}

/** Embedder estático sin dependencias: lookup int8 + pooling medio + normalización L2. */
export class StaticEmbedder {
  constructor({ embeddingsPath, scalesPath, vocab, dim }) {
    const q = bytes(embeddingsPath);
    const s = bytes(scalesPath);
    this.q = new Int8Array(q.buf.buffer, q.buf.byteOffset, q.buf.length);
    this.scales = new Float32Array(s.buf.buffer, s.buf.byteOffset, s.buf.length / 4);
    this.vocab = vocab;
    this.dim = dim;
  }

  /** @param {string[]} texts @returns {Float32Array[]} */
  embed(texts) {
    return texts.map((text) => {
      const ids = encodeText(text, this.vocab);
      const vec = new Float32Array(this.dim);
      for (const id of ids) {
        if (id >= this.scales.length) continue;
        const base = id * this.dim;
        const scale = this.scales[id];
        for (let d = 0; d < this.dim; d++) vec[d] += this.q[base + d] * scale;
      }
      const n = ids.length || 1;
      let norm = 0;
      for (let d = 0; d < this.dim; d++) {
        vec[d] /= n;
        norm += vec[d] * vec[d];
      }
      norm = Math.sqrt(norm) || 1;
      for (let d = 0; d < this.dim; d++) vec[d] /= norm;
      return vec;
    });
  }
}

import { basicTokenize, wordpiece } from "./tokenizer.js";

function encodeText(text, vocab) {
  const ids = [];
  for (const tok of basicTokenize(text)) {
    for (const piece of wordpiece(tok, vocab)) {
      const id = vocab.get(piece);
      if (id !== undefined) ids.push(id);
    }
  }
  return ids;
}

export function cosine(a, b) {
  let s = 0;
  for (let i = 0; i < a.length; i++) s += a[i] * b[i];
  return s;
}
