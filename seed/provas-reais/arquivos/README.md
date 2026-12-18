# Arquivo das provas reais usadas na plataforma

Cópia dos cadernos de prova e gabaritos oficiais de onde saíram as questões reais do banco (tabela `questions`, `is_real = true`).
Cada pasta tem `prova.pdf` (caderno) e `gabarito.pdf` (gabarito oficial da banca). O id da pasta é o `exam_id` das questões.

| Pasta (exam_id) | Banca | Órgão | Ano | Cargo | Questões | No banco | Fora do edital 2026 |
|---|---|---|---|---|---|---|---|
| [fcc-cetesb-2024](fcc-cetesb-2024/) | FCC | CETESB | 2024 | Técnico Administrativo (cargo S) – caderno Tipo 2 | 60 | 53 | 7 |
| [fcc-trt4-2022](fcc-trt4-2022/) | FCC | TRT-4 (RS) | 2022 | Técnico Judiciário – Área Administrativa | 60 | 33 | 27 |
| [fcc-manausprev-2021](fcc-manausprev-2021/) | FCC | Manaus Previdência (Manausprev) | 2021 | Técnico Previdenciário – Especialidade Administrativa | 60 | 44 | 16 |
| [fcc-cremesp-2016](fcc-cremesp-2016/) | FCC | CREMESP | 2016 | Oficial Administrativo – Área Administrativa | 50 | 42 | 0 |
| [fcc-trt4-2015](fcc-trt4-2015/) | FCC | TRT-4 (RS) | 2015 | Técnico Judiciário – Área Administrativa | 60 | 35 | 24 |
| [fcc-inss-2012](fcc-inss-2012/) | FCC | INSS | 2012 | Técnico do Seguro Social | 60 | 15 | 44 |
| [fcc-bb-2013](fcc-bb-2013/) | FCC | Banco do Brasil | 2013 | Escriturário | 60 | 33 | 26 |
| [fcc-trt4-2011](fcc-trt4-2011/) | FCC | TRT-4 (RS) | 2011 | Técnico Judiciário – Área Administrativa | 50 | 34 | 16 |
| [fcc-sabesp-2018](fcc-sabesp-2018/) | FCC | SABESP | 2018 | Técnico em Gestão 01 | 50 | 44 | 5 |
| [fcc-metro-2014-aa](fcc-metro-2014-aa/) | FCC | Metrô-SP | 2014 | Assistente Administrativo Júnior | 50 | 40 | 10 |
| [fcc-metro-2014-sec](fcc-metro-2014-sec/) | FCC | Metrô-SP | 2014 | Assistente Administrativo Júnior (Secretaria) | 60 | 4 | 26 |
| [vunesp-cetesb-2013](vunesp-cetesb-2013/) | VUNESP | CETESB | 2013 | Técnico Administrativo | 50 | 32 | 8 |
| [fcc-metro-2014-almx](fcc-metro-2014-almx/) | FCC | Metrô-SP | 2014 | Oficial Logística Almoxarifado I | 60 | 13 | 15 |
| [vunesp-cetesb-2013-rh](vunesp-cetesb-2013-rh/) | VUNESP | CETESB | 2013 | Técnico Administrativo (Recursos Humanos/Administração) | 50 | 0 | 6 |
| [vunesp-cetesb-2013-sec](vunesp-cetesb-2013-sec/) | VUNESP | CETESB | 2013 | Técnico Administrativo (Secretária/o) | 50 | 1 | 5 |
| [vunesp-cetesb-2013-esc](vunesp-cetesb-2013-esc/) | VUNESP | CETESB | 2013 | Escriturário | 50 | 14 | 0 |
| [vunesp-cetesb-2009](vunesp-cetesb-2009/) | VUNESP | CETESB | 2009 | Técnico Administrativo | 50 | 37 | 4 |

Observações:

- **CETESB 2024 (FCC)** é a prova do concurso anterior da própria CETESB, com a mesma banca do edital 2026. Caderno Tipo 2; gabarito oficial Tipo 2 publicado em 18/03/2024, sem alterações. A transcrição está em `../scripts/cetesb2024_data.py` (OCR + conferência visual página a página); o script `../scripts/cetesb2024.py` confere as 60 respostas contra este `gabarito.pdf` antes de gerar o banco.
- Metrô 2014: o arquivo de gabarito é o mesmo para os três cargos (relação de gabaritos de todos os cargos).
- CETESB 2009 e 2013 foram aplicadas pela VUNESP; os gabaritos são as relações oficiais de todos os cargos do concurso.
- Alguns PDFs trazem a marca d'água do site de onde foram baixados (PCI Concursos, Estude Grátis, TecConcursos). O conteúdo é o caderno oficial da banca.
- Total: 17 provas, 930 questões nos cadernos, 474 no banco.
