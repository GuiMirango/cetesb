# Raio-X — Edital CETESB nº 02/2026 (Técnico Administrativo — código S)

Fonte: Edital nº 02/2026 (São Paulo, 10/11/2026), banca Fundação Carlos Chagas (FCC).

## Datas (Anexo VII)
| Evento | Data |
|---|---|
| Inscrições | 12/11/2026 a 14/12/2026 |
| Último dia para pagamento | 15/12/2026 |
| Convocação para as provas | 26/01/2027 |
| **Prova objetiva** | **21/02/2027 (manhã), 3 horas** |
| Gabarito e questões | 22/02/2027 |
| Resultado preliminar | 12/03/2027 |
| Resultado definitivo das provas | 25/03/2027 |

## Estrutura da prova (Cap. 7 e 9)
| Bloco | Disciplina | Questões | Peso |
|---|---|---|---|
| Conhecimentos Básicos | Língua Portuguesa | 10 | 1 |
| | Matemática e Raciocínio Lógico | 10 | 1 |
| | Informática | 5 | 1 |
| | Noções de Administração Pública | 5 | 1 |
| Conhecimentos Específicos | Técnico Administrativo | 30 | 2 |

- 60 questões de múltipla escolha, 5 alternativas.
- Cada prova vale 0 a 10. **Nota final = (CB × 1 + CE × 2) / 3**.
- **Aprovação: nota final ≥ 5,00**. Habilitados até a **140ª** posição (lista geral).
- Desempate: idade ≥ 60; mais acertos em Português; mais acertos em CE; mais acertos em Raciocínio Lógico; maior idade; jurado.
- 19 vagas de Técnico Administrativo (23 no edital), R$ 5.614,38, CLT, 40 h.

## Distribuição estimada dos 30 itens de Conhecimentos Específicos
O edital não detalha a divisão interna; a plataforma usa esta estimativa (proporcional à extensão do conteúdo):
Direito Administrativo 7 · Administração Geral 4 · Gestão Estratégica 3 · Gestão de Pessoas 4 ·
Comportamento Organizacional 3 · Materiais e Logística 5 · Lei 13.303/2016 (arts. 28–90) 3 · Ética 1.

## Histórico
- Concurso anterior da CETESB (Edital 01/2023, provas em 2024) também foi organizado pela FCC. O caderno de Técnico Administrativo (Tipo 2) e o gabarito oficial foram enviados pelo usuário em 18/12/2026 e **entraram no banco**: 60 questões, 53 dentro do edital 2026 (as 7 restantes cobram análise combinatória, ângulos, LAI, Lei Anticorrupção, improbidade e arquivologia, que o edital 2026 não traz). Transcrição em `seed/provas-reais/scripts/cetesb2024_data.py`.
- Provas de 2009 e 2013 foram aplicadas pela VUNESP. Elas entraram no banco por serem da própria CETESB, mas são sempre identificadas como VUNESP.

## Base de provas reais (seed/provas-reais/)
17 cadernos de provas oficiais foram lidos e extraídos com o gabarito oficial de cada banca. Os PDFs originais (prova e gabarito) estão arquivados em `seed/provas-reais/arquivos/<exam_id>/`, com índice em `arquivos/README.md`.

| Prova | Banca | Cargo |
|---|---|---|
| **CETESB 2024** | **FCC** | **Técnico Administrativo (cargo S)** |
| TRT-4 2022, 2015, 2011 | FCC | Técnico Judiciário – Área Administrativa |
| Manausprev 2021 | FCC | Técnico Previdenciário – Administrativa |
| CREMESP 2016 | FCC | Oficial Administrativo – Área Administrativa |
| INSS 2012 | FCC | Técnico do Seguro Social |
| Banco do Brasil 2013 | FCC | Escriturário |
| SABESP 2018 | FCC | Técnico em Gestão 01 |
| Metrô-SP 2014 | FCC | Assistente Administrativo Júnior (geral e Secretaria), Oficial Logística Almoxarifado I |
| CETESB 2009 e 2013 | VUNESP | Técnico Administrativo (+ RH, Secretária, Escriturário em 2013) |

- **474 questões reais** (421 + 53 da CETESB 2024) cobrem o conteúdo do edital de 2026. Cada uma tem prova, ano e número original, gabarito oficial e comentário de resolução.
- Ficaram de fora as questões fora do edital, as anuladas, as duplicadas entre cadernos e as que dependem de figura impossível de reproduzir.
- Os dados de cada prova estão em `bank.json` (`exams[*]`): questões usadas, fora do edital, excluídas, anuladas e duplicadas.
- A **recorrência** de cada tópico é uma contagem real: "caiu N× em P das 17 provas", com a lista de onde caiu. Os níveis (alta, média, baixa) vêm dessa contagem e estão em `recur.json` e `levels.json`.
- **Questões inéditas.** Elas só existem nos tópicos com menos de 3 questões reais e são rotuladas "Questão inédita (estilo FCC) — NÃO caiu em prova".
- Algumas questões vêm de leis correlatas (8.112, 8.666, 10.520). Elas aparecem marcadas como "correlata" porque o edital de 2026 cobra a Lei 13.303 e a Lei 10.520 foi revogada.
- Metrô 2014 Almoxarifado, Q49: o gabarito oficial é 136, mas o enunciado admite 108. O ponto está anotado no comentário.


### Aba Estudos (conteúdo por tópico)
- O conteúdo programático do edital 2026 foi conferido com os tópicos do app. Faltava um item de Noções de Administração Pública ("Gestão de pessoas do quadro próprio e terceirizadas"), que foi criado.
- Cada tópico tem agora:
  - **"Como a banca cobrou"**, com o resumo das questões reais e a lista "Onde caiu";
  - **"O que focar"**, em que cada ponto termina com "— caiu em: <prova> Q<n>" ou "— está no edital 2026; não caiu nas provas analisadas".
- Os tópicos de cada matéria estão ordenados pelo que mais caiu.
- Os tópicos do edital sem nenhuma questão real receberam questões inéditas, sempre rotuladas. Foram 10 novas, em `scripts/ineditas_extra.py`.
- **Correlatas.** Direito Administrativo (Agentes) e Contratos caíram em provas sobre a Lei 8.112 e as Leis 8.666, 10.520 e 14.133. O texto do tópico avisa que a CETESB é celetista e que o edital cobra a Lei 13.303.
- Script: `scripts/estudos.py` gera `load/90.sql` (roda depois do `gensql.py`). Tópicos que caíram na CETESB 2024 abrem com "CAIU NA PROVA DA PRÓPRIA CETESB (FCC 2024)" e ganham um ponto de foco por questão.

Para regenerar os dados:

```
cd seed/provas-reais   # finalize.py (extração original) precisa do parsed.json, que não está no repositório; final.json já é o resultado dele
python3 scripts/buildcls.py && python3 scripts/cetesb2024.py && python3 scripts/recur.py && python3 scripts/levels.py && python3 scripts/bank.py && python3 scripts/gensql.py && python3 scripts/estudos.py   # gera load/00..15.sql e load/90.sql
```

## Observações de honestidade dos dados
- As questões reais podem ser conferidas na prova original: o link ou a busca está em `exams.source_url` e `exams.search_url`.
- Os comentários de resolução foram escritos para esta plataforma; o gabarito é sempre o oficial.
- Vídeos foram selecionados de resultados reais do YouTube (verificados em 16/12/2026); artigos com HTTP 404 foram descartados.
