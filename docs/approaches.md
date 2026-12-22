# resumidor

Sistema para reducir el contexto que ocupan las skills de OpenCode en **cada petición**, sin perder la capacidad de invocarlas.

Tres vías, de menos a más IA:

| Vía | Qué hace | Estado |
|---|---|---|
| **B · plantillas + índice** (sin IA) | Acorta la descripción a una línea estándar (qué hace + disparador) y mantiene un índice completo consultable con `grep`. | prototipo en `scripts/shorten.py` |
| **C · router de scripts** | Reglas/glob de palabras clave → skills candidatas; el modelo puede buscar en el índice completo. | por hacer |
| **A · modelo pequeño en medio** | Embedder ONNX de 2–10 MB que selecciona el top-K de skills por similitud con el mensaje. | por hacer (ver RESEARCH.md) |

Al invocar una skill, el cuerpo completo de `SKILL.md` ya se carga con el `skill` tool: el recorte solo afecta al listado, no a lo que el modelo ve al usarla.

## Uso

```bash
python3 scripts/shorten.py --dry-run          # estadísticas sobre workspaces reales
python3 scripts/shorten.py --cap 160          # escribe out/short-descriptions.jsonl
python3 scripts/build_index.py               # escribe out/skills-index.md
```

Nada de esto modifica tus skills reales: la salida va a `out/`.

## Estructura

```
resumidor/
├── RESEARCH.md
├── README.md
├── scripts/
│   ├── shorten.py
│   └── build_index.py
└── out/            # generado
```

## Licencia

MIT.
