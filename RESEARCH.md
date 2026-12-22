# Investigación: reducir el contexto de las skills

Fecha: 2026-12-22. Entorno: OpenCode v2.6.6, Termux/Android aarch64.

## 1. Cuánto ocupan hoy

Medido en la base de datos activa de OpenCode (`instruction_state`/`instruction_blob`):

| Elemento | Tamaño |
|---|---:|
| `<available_skills>` con 679 skills | 390.333 chars XML (~97,6k tokens) |
| solo descripciones (679) | 323.278 chars |
| mediana de descripción | 408 chars |
| p95 / máx | 973 / 2.436 chars |
| contexto base total por petición | ~120k tokens (`cache.read` medido: 119.040–123.392) |

Tras silenciar 348 skills: 331 listadas, 146.523 chars XML (~36,6k tokens), base ~59k.

Simulación de recorte de descripciones (manteniendo las 679):

| Cap | XML resultante | Tokens |
|---|---:|---:|
| 80 | 111.972 | ~28,0k |
| 100 | 124.885 | ~31,2k |
| 150 | 152.951 | ~38,2k |
| 200 | 176.552 | ~44,1k |

Conclusión: recortar descripciones es la palanca más grande; el cap por longitud ya captura ~50–70 % del ahorro.

## 2. Mecanismos nativos encontrados

**Claude Code** (fuente: https://code.claude.com/docs/en/skills y `settings-reference`):

- `skillListingBudgetFraction` (por defecto 1 % del contexto) limita el total del listado.
- `maxSkillDescriptionChars` / `skillListingMaxDescChars` (por defecto 1.536) limita cada descripción.
- `SLASH_COMMAND_TOOL_CHAR_BUDGET` fija un presupuesto en caracteres.
- `skillOverrides: {"x": "name-only"}` lista una skill sin descripción.
- Al desbordar, descarta primero las descripciones de las skills menos invocadas; el nombre permanece.

**OpenCode**: solo `disable-model-invocation: true` / `metadata.opencode/autoinvoke: false` (todo o nada). No hay presupuesto ni truncado.

## 3. Herramientas del ecosistema

| Herramienta | Qué hace | ¿Resume skills? |
|---|---|---|
| `mksglu/context-mode` (instalada) | Saca salidas de herramientas del contexto (SQLite FTS5) | No |
| `@tarquinen/opencode-dcp` (instalada) | Poda/compresión del historial dirigida por el modelo | No |
| `rtk-ai/rtk` | Proxy CLI que comprime salida de comandos | No |
| `JuliusBrussee/caveman`, `JayPokale/Chisle` | Prosa y salida de herramientas más cortas | No |
| `INK-Q/agy-fast` (Antigravity) | Snapshot de sesión, batch de acciones, outlines | No (pero técnica portada) |
| `mizchi/skills` → `optimizing-descriptions` | Guía de autoría para mejores descripciones | Manual |
| `@allanyiin/skill-optimizer` | Skill que optimiza otros SKILL.md | Manual |
| `skill-context-doctor` | Audita overhead, duplicados y skills rotas | Solo diagnostica |
| `@aeondave/pi-skill-optimizer` | Enrutado local de skills en Pi | Otro harness |

Búsquedas realizadas (web, GitHub API y npm) el 2026-12-22: no existe una herramienta dedicada que resuma descripciones automáticamente conservando la invocabilidad.

## 4. Modelos pequeños viables (2–10 MB)

Runtime comprobado en Termux: `onnxruntime` 1.32 (Python 3.14), providers `CPUExecutionProvider`, `XnnpackExecutionProvider` y `NnapiExecutionProvider` (usa el acelerador del dispositivo). `numpy` 2.5.5 disponible.

| Modelo | Tamaño | Tipo | Notas |
|---|---:|---|---|
| `minishlab/potion-base-2M` (model2vec) | ~8 MB fp32 / ~2 MB int8 | Embedding estático | Dentro del rango; tokenización sencilla |
| `bge-micro-v2` ONNX | ~17 MB | Embedding transformer | Fuera del rango salvo cuantizado a int8 |
| `onnx/models`, `PINTO0309/PINTO_model_zoo` (favoritos) | varios | Colecciones | Catálogo para elegir modelos pequeños |

A 2–10 MB lo realista es **selección o resumen extractivo** (elegir frases por similitud), no resumen abstractivo generativo. Un modelo generativo mínimamente fiable para reescribir descripciones ronda los 60–200 MB.

## 5. Vías a comparar

- **A · modelo en medio**: embedder ONNX → coseno mensaje↔descripción → inyectar top-K (K=20 ≈ 6k tokens). Opcional reranker sobre top-50.
- **B · plantillas + índice**: línea estándar ≤160 chars (`qué hace. Use when …`) + `out/skills-index.md` con descripciones completas consultable con `grep`/`search`.
- **C · router de scripts**: reglas de palabras clave → candidatos; sin modelo.
- **V0 baseline**: todas las descripciones completas.

## 6. Evaluación

- Tareas: 40–60 prompts con su skill correcta, generadas de las descripciones y validadas; split dev/test.
- Métricas: tokens del bloque, recall@K, acierto de elección con `hy4-flash-free`, latencia del embedder (CPU vs XNNPACK vs NNAPI).
- Criterio de éxito: ≥90 % del recall de V0 con ≤20 % de sus tokens.

## 7. Resultados medidos (2026-12-22)

Evaluación sin IA con BM25 sobre 1.277 consultas (primera frase + frase de disparador de cada una de las 685 skills). Matriz completa de 33 variantes en `out/results.jsonl`.

Mejor variante por cap (R@1 global / chars medios):

| Cap | Plantilla | Greedy (mejor lead) | Mejora |
|---:|---:|---:|---:|
| 100 | 73,9 % / 91 | **75,4 % / 123** (lead 140) | +1,5 |
| 120 | 77,1 % / 108 | **87,9 % / 111** (lead 60) | +10,8 |
| 160 | 80,2 % / 138 | **90,6 % / 150** (lead 100) | +10,4 |
| 200 | 82,0 % / 163 | **91,7 % / 187** (lead 140) | +9,7 |
| 250 | 86,9 % / 196 | **93,1 % / 228** (lead 140) | +6,2 |
| 300 | 90,4 % / 224 | **94,6 % / 261** (lead 140) | +4,2 |
| completo | 99,5 % / 471 | — | — |

Detalle del mejor punto (cap 160, lead 100): R@1 90,6 %, R@5 95,1 %, R@20 96,7 %; por tipo de consulta, «qué hace» 98,2 % y «disparador» 81,8 %. La plantilla cae a 58,1 % en disparador. El router booleano (cap 160) queda en 71,3 % global y 39,2 % en disparador.

Conclusiones:
- La plantilla ingenua pierde ~19 puntos de R@1; el extractivo por IDF recupera ~10.
- El parámetro decisivo es `lead`: reservar espacio para lo discriminativo. `lead = cap − 60` funciona en los caps bajos; con `lead` demasiado alto (cap 120, lead 100) no cabe nada más y el R@1 se hunde al 74,7 %.
- Las consultas tipo disparador («Use when…») son las frágiles: el R@1 de «qué hace» se mantiene ~98 % porque la primera frase siempre se conserva.
- Los parámetros de BM25 (`k1` 1,5 vs 1,2; `b` 0,75 vs 0,5) apenas cambian el resultado: la conclusión es robusta.
- El 3,3 % que el greedy no encuentra en top-20 sí está en el índice completo: el sistema combinado (lista corta + `grep` del índice bajo demanda) puede acercarse al 99,5 % de V0 pagando una segunda consulta solo cuando hace falta.
### Vía A medida (potion-base-2M, ONNX 7,6 MB fp32, 64 dims)

| Variante | R@1 | R@5 | R@20 | qué hace | disparador |
|---|---:|---:|---:|---:|---:|
| A1 · coseno puro | 91,3 % | 96,2 % | 98,4 % | 90,5 % | **92,2 %** |
| A2 · rerank top-20 BM25(greedy) | 90,7 % | 95,5 % | 96,7 % | 92,1 % | 89,0 % |
| **A3 · RRF (BM25 greedy + coseno)** | **91,8 %** | **96,5 %** | **98,4 %** | 95,6 % | 87,3 % |
| B greedy BM25 (referencia) | 90,6 % | 95,1 % | 96,7 % | **98,2 %** | 81,8 % |
| V0 completo | 99,5 % | 100 % | 100 % | 99,0 % | 100 % |

Latencia en Termux: 158–204 ms para embeber las 685 descripciones y ~0,1 ms por consulta.

Conclusiones de la vía A:
- Un modelo de 7,6 MB ya iguala al mejor script y es mucho más robusto con paráfrasis (disparador 92,2 % vs 81,8 %), pero peor cuando la consulta repite la primera frase (90,5 % vs 98,2 %).
- Son complementarios: la fusión RRF da el mejor global (91,8 %) y equilibra ambos tipos.
- La cuantización int8 llevaría el modelo a ~2 MB sin cambiar el pipeline.
- Con el índice completo como segunda consulta, las tres vías pueden acercarse al 99,5 % de V0.

### Fusiones y segundo modelo (2026-12-22)

Matriz de fusiones RRF con pesos, rerank posterior y `potion-base-8M` (30 MB fp32; int8 ~7,5 MB):

| Variante | R@1 | R@5 | R@20 | qué hace | disparador |
|---|---:|---:|---:|---:|---:|
| **8M · RRF(w=0,25) + rerank top-20 coseno** | **95,3 %** | **99,1 %** | **99,7 %** | 94,6 % | **96,1 %** |
| 8M · RRF(w=0,25) | 93,2 % | 98,0 % | 99,7 % | 95,8 % | 90,2 % |
| 8M · rerank top-20 BM25 | 92,8 % | 96,2 % | 96,7 % | 95,0 % | 90,2 % |
| 2M · RRF(w=0,5) | 91,8 % | 96,5 % | 98,4 % | 95,6 % | 87,3 % |
| 2M · RRF(w=0,25) | 91,2 % | 96,9 % | 98,8 % | 93,4 % | 88,7 % |
| 2M · RRF(w=0,5) + rerank | 91,0 % | 95,8 % | 98,4 % | 91,0 % | 91,0 % |

Techo efectivo con índice completo (top-20 + fallback V0): 100 %.

Conclusiones:
- Más capacidad del embedder ayuda: el 8M sube el R@1 del 91,8 % al 95,3 % y el disparador al 96,1 %.
- La combinación ganadora es en cascada: BM25 corto → fusión RRF con peso bajo de BM25 → rerank semántico del top-20.
- A igualdad de presupuesto de contexto (la lista corta), el enrutador es lo que mejora; las descripciones siguen siendo la parte barata.
- int8 del 8M lo metería en el rango 2–10 MB, pendiente de cuantización (requiere el paquete `onnx`).

## 8. Riesgos

- El wheel de `tokenizers` puede no existir para Android: usar tokenización propia o `onnxruntime-extensions`.
- Un resumen agresivo pierde los disparadores y la skill deja de invocarse: validar solapamiento de palabras clave.
- Los pesos descargados deben verificarse por hash.
