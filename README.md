# Rumo CETESB

Plataforma de estudos para o concurso CETESB 2026/2027 — Técnico Administrativo (FCC).

- App (Lovable): https://lovable.dev/projects/1f2c7ad1-edea-44cf-b3c9-330914feed4d
- `docs/` — raio-X do edital.
- `seed/` — conteúdo do banco: `topics.py` (disciplinas e tópicos), `questions_*.py` (questões comentadas),
  `fetch_resources.py` (verifica links e seleciona videoaulas) e `build_seed.py` (gera `seed.sql`).

```
python3 -I seed/fetch_resources.py seed   # atualiza seed/resources.json
python3 -I seed/build_seed.py seed        # gera seed/seed.sql
```
