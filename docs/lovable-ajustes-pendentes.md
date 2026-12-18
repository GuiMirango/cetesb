# Ajuste do cronograma no Lovable — APLICADO

**Status:** aplicado no Lovable (commit dcd5063) e publicado em 18/12/2026. Os 22 testes passaram e o build passou. O registro abaixo fica como histórico.

A atualização de interface com as questões reais foi feita e publicada em 17/12/2026 (commit Lovable 9d077c8). Ficou pendente uma correção no cronograma.

**Problema.** O motor de cronograma escolhe a próxima matéria pela maior diferença absoluta (em minutos) entre o orçamento e o que já foi alocado. Os Conhecimentos Específicos têm peso 2 e por isso ocupam quase todas as primeiras semanas. Português, Matemática e as demais matérias só aparecem semanas depois. O problema já existia antes da atualização e faz falhar o teste "reinsere tópicos de tarefas passadas não concluídas".

**Correção, testada localmente** (os 8 testes do cronograma passam, e as 12 matérias aparecem nas duas primeiras semanas). Cole a mensagem abaixo no chat do projeto:

---

Em src/lib/planner.ts, dentro de generateStudyPlan, troque o critério de escolha da matéria. Hoje está assim:

```ts
const deficitA = (budgets.get(a.subject.id) ?? 0) - (assigned.get(a.subject.id) ?? 0);
const deficitB = (budgets.get(b.subject.id) ?? 0) - (assigned.get(b.subject.id) ?? 0);
return deficitB - deficitA || b.value - a.value;
```

Substitua por:

```ts
// Proportional interleaving: the subject that has used the smallest fraction of its budget goes next.
const usedA = (assigned.get(a.subject.id) ?? 0) / Math.max(1, budgets.get(a.subject.id) ?? 0);
const usedB = (assigned.get(b.subject.id) ?? 0) / Math.max(1, budgets.get(b.subject.id) ?? 0);
return usedA - usedB || b.value - a.value;
```

Depois rode `bun run test`, confirme que tudo passa e regenere o cronograma de quem já tem plano. Não mude mais nada.
