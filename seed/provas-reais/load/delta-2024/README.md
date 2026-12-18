# Carga incremental: prova FCC 2024 da CETESB (18/12/2026)

Aplica no banco só o que mudou entre a base de 16 provas e a de 17 provas, sem regravar tudo.
O resultado é idêntico ao de rodar `load/00..15.sql` + `load/90.sql` inteiros (conferido por hash no banco).
Ordem: 1, 2, 3a, 3b, 4, 5, 6, 7. Os arquivos foram executados pelo próprio banco via `pg_net`,
com o MD5 de cada arquivo conferido antes da execução.
