# Fonte dos slides (blocos finais)

Gera os PDFs de slides das pastas `semana-13` a `semana-20`.

```bash
pip install playwright && playwright install chromium   # uma vez
python3 render.py d13 d14 d15 d16 d17 d18 d19 d20
```

Os PDFs saem em `out/`. Cada `dNN.py` tem o conteúdo de um deck; `gen.py` tem o visual (cores, fontes, tipos de slide).
Fontes usadas: Carlito, Caladea e Liberation Mono (pacotes `fonts-crosextra-carlito`, `fonts-crosextra-caladea`, `fonts-liberation`).
