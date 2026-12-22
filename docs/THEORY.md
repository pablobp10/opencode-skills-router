# Teoría y resultados del enrutado de skills

Fecha: 2026-12-22. Datos crudos: `docs/lab-results.jsonl` (65 experimentos).

## 1. Qué se mide

- **recall@K**: probabilidad de que la skill correcta esté entre las K mostradas al modelo. Si está, el modelo puede elegirla; si no, es invisible.
- **payload**: caracteres del bloque de skills por petición (÷4 ≈ tokens).
- No se mide la elección final del modelo: recall@K es una cota superior honesta y no depende del modelo gratuito del momento.

## 2. La fuga metodológica

Las evaluaciones iniciales usaban como consulta la primera frase de la propia descripción de la skill. Eso es una fuga: el documento contiene literalmente la consulta.

| Conjunto de consultas | BM25 con descripciones completas |
|---|---:|
| `leaky` (primera frase + disparador) | 99,5 % R@1 |
| `indep` (disparador sin términos de la primera frase ni del nombre) | 95,3 % R@1 |

Lección: cualquier número de enrutado debe medirse con consultas independientes.

## 3. Teoría

- **El enrutado es, sobre todo, coincidencia léxica de términos raros.** BM25 con IDF captura eso: «ViewState» o «smuggling» identifican una skill; «comprehensive methodology» no.
- **Los embeddings estáticos no sustituyen al léxico en este corpus.** Con consultas honestas: potion-2M 81,8 % y potion-8M 90,6 % en top-20, frente a 99,8 % de BM25. Ayudan con paráfrasis (en el conjunto con fuga eran los mejores en disparadores), pero pierden los términos técnicos exactos.
- **Comprimir ≠ seleccionar.** Comprimir reduce la información de *todas* las skills; seleccionar concentra el presupuesto en las pocas relevantes. Con el mismo presupuesto de contexto, seleccionar gana por mucho.
- **Expansión de consulta (RM3) no ayuda aquí**: los términos de pseudo-relevancia meten ruido porque las descripciones comparten vocabulario genérico (86,5 % R@1).
- **Rerank semántico del top-20 tampoco**: reordena candidatos ya buenos con una señal más débil (64,2 %).

## 4. Resultados por arquitectura (consultas `indep`, BM25)

| Arquitectura | K | recall@K | payload |
|---|---:|---:|---:|
| Listado completo | 685 | 100 % | ~98k tokens |
| Todas recortadas (greedy 160) | 685 | 100 % | 25.630 tok |
| **Solo top-K completas** | 5 | 98,1 % | **589 tok** |
| **Solo top-K completas** | 10 | 99,3 % | **1.178 tok** |
| **Solo top-K completas** | 20 | **99,8 %** | **2.356 tok** |
| Nombres de todas + top-20 completas | 20 | 99,8 % | 6.080 tok |
| Nombres de todas + top-20 cortas | 20 | 99,8 % | 4.472 tok |

Los nombres de las 685 skills cuestan 14.893 chars (~3.723 tokens): mantenerlos preserva la posibilidad de invocar cualquier skill por nombre, aunque su descripción no se muestre.

## 5. Otras variantes probadas (consultas `indep`, documento completo)

| Método | R@1 |
|---|---:|
| BM25 | 95,3 % |
| BM25+ | 95,5 % |
| BM25L | 95,5 % |
| TF-IDF coseno | 92,9 % |
| BM25 con stemming | 94,8 % |
| BM25 con peso ×3 del nombre | 95,1 % |
| n-gramas de caracteres (3) | 79,2 % |

Las diferencias entre BM25/BM25+/BM25L están dentro del intervalo de confianza bootstrap del 95 %, así que no son significativas.

## 5b. Acortadores y K adaptativo (segunda ronda)

Acortadores medidos con consultas `indep` (BM25):

| Acortador | cap 120 | cap 160 | cap 200 |
|---|---:|---:|---:|
| template | 9,2 % | 16,1 % | 25,5 % |
| greedy IDF | 5,6 % | 50,9 % | 67,4 % |
| **MMR (IDF + novedad)** | 5,6 % | **61,2 %** | **68,4 %** |
| tags (frase + palabras clave) | 26,6 % | 33,3 % | 42,1 % |

MMR gana a greedy porque penaliza la redundancia entre frases elegidas. Aun así, ningún acortador se acerca a la selección (99,8 %).

K adaptativo (descripciones completas, BM25):

| Estrategia | recall | K medio | payload |
|---|---:|---:|---:|
| fijo K=10 | 99,3 % | 10 | 4.713 chars |
| fijo K=20 | 99,8 % | 20 | 9.426 chars |
| **ratio ≥ 0,5·máx** | **100 %** | **6,1** | **2.886 chars (~720 tok)** |
| ratio ≥ 0,3·máx | 100 % | 9,2 | 4.352 chars |
| masa 90 % | 100 % | 40 | 18.853 chars |

Barrido del umbral (nombres de todas incluidas):

| ratio | recall | K medio | payload total |
|---|---:|---:|---:|
| 0,4 | 100 % | 5,68 | 17.572 chars (~4.393 tok) |
| 0,5 | 100 % | 4,35 | 16.944 chars (~4.236 tok) |
| **0,6** | **100 %** | **3,74** | **16.657 chars (~4.164 tok)** |
| 0,7 | 99,8 % | 3,47 | 16.530 chars (~4.132 tok) |
| 0,8 | 99,2 % | 3,29 | 16.443 chars (~4.111 tok) |

Umbral recomendado: **0,6**. Por debajo se paga contexto de más sin ganar recall; por encima empieza a perderlo. La estrategia ganadora muestra solo las descripciones cuyo score supera el 60 % del mejor: en promedio 3,7, con el 100 % de este conjunto de consultas.

## 6. Arquitectura recomendada

1. Mantener **todos los ids** en el listado (invocabilidad total, ~3,7k tokens).
2. Añadir las **descripciones completas de las top-K** según BM25 sobre el mensaje del usuario, con **K adaptativo** (score ≥ 0,6·máximo): recall 100 % con K medio 3,7. Con todos los nombres incluidos, el contexto base total es ~4,2k tokens. K fijo 10–20 como alternativa conservadora (99,3–99,8 %).
3. Dejar el **índice completo** accesible con `grep`/`search` como respaldo: el 0,2–0,7 % restante se recupera bajo demanda.
4. **No** usar embeddings estáticos para la primera etapa ni RM3 ni rerank semántico con estos modelos: empeoran.

Aplicado al listado real de 679 skills (414.072 chars, ~103,5k tokens):

| Versión | chars | tokens | ahorro |
|---|---:|---:|---:|
| 0.0.1 todas recortadas | 187.195 | ~46,8k | 54,8 % |
| **0.0.2 adaptativa compacta** | **33.153** | **~8,3k** | **92,0 %** |
| 0.0.2 sin consulta (fallback) | 187.195 | ~46,8k | 54,8 % |

Con K medio 3,89 y la skill correcta con descripción completa en el 100 % de las consultas de prueba. El formato compacto (una línea por skill, sin `<name>` si repite el id y sin `<description>` fuera del top-K) es lo que marca la diferencia frente al XML indentado.

## 6b. Cuantización int8 (potion-base-8M)

| Precisión | R@1 | R@5 | R@20 | Tamaño |
|---|---:|---:|---:|---:|
| fp32 | 73,2 % | 85,4 % | 91,0 % | 30,24 MB |
| **int8** | **73,2 %** | **85,4 %** | **91,4 %** | **7,68 MB** |

La cuantización por fila no pierde calidad (error medio absoluto 0,047) y deja el modelo dentro del rango 2–10 MB. Sigue siendo peor que BM25 para la primera etapa, pero es un buen desempate barato.

## 7. Próximos experimentos

- Cuantizar potion-8M a int8 (~7,5 MB) y repetir; sigue siendo peor que BM25 en top-20, pero puede servir como desempate.
- Cross-encoder minúsculo para rerank (no disponible aún en rango de tamaño).
- Consultas generadas por un LLM (más realistas que las derivadas de descripciones).
- K adaptativo según la longitud del mensaje o la entropía del ranking.
