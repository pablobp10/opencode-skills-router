const TOKEN = /[a-z0-9][a-z0-9_+-]{1,}/g;

export function tokenize(text) {
  return text.toLowerCase().match(TOKEN) || [];
}

/** Índice BM25 sobre documentos ya tokenizados. */
export class BM25 {
  constructor(docs, k1 = 1.5, b = 0.75) {
    this.docs = docs;
    this.k1 = k1;
    this.b = b;
    this.n = docs.length;
    this.avgdl = docs.reduce((a, d) => a + d.length, 0) / Math.max(this.n, 1);
    this.df = new Map();
    for (const d of docs) for (const t of new Set(d)) this.df.set(t, (this.df.get(t) || 0) + 1);
    this.tf = docs.map((d) => {
      const m = new Map();
      for (const t of d) m.set(t, (m.get(t) || 0) + 1);
      return m;
    });
  }

  idf(t) {
    const c = this.df.get(t) || 0;
    return Math.log(1 + (this.n - c + 0.5) / (c + 0.5));
  }

  /** Score BM25 de cada documento para la consulta. */
  scoreAll(query) {
    const q = tokenize(query);
    const scores = new Float64Array(this.n);
    for (let i = 0; i < this.n; i++) {
      const tf = this.tf[i];
      const dl = this.docs[i].length;
      let s = 0;
      for (const t of q) {
        const f = tf.get(t) || 0;
        if (f) s += this.idf(t) * (f * (this.k1 + 1)) / (f + this.k1 * (1 - this.b + this.b * dl / Math.max(this.avgdl, 1)));
      }
      scores[i] = s;
    }
    return scores;
  }

  /** Devuelve los índices de documento ordenados por score. */
  rank(query) {
    const scores = this.scoreAll(query);
    return Array.from({ length: this.n }, (_, i) => i).sort((a, b) => scores[b] - scores[a]);
  }
}
