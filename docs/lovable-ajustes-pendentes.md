# Ajustes de interface pendentes (enviar ao Lovable quando houver créditos)

O banco já tem tudo que estes ajustes precisam:
- A migração `0001_real_questions_exams` está aplicada.
- O banco tem 16 provas, 421 questões reais e 48 inéditas rotuladas.

Falta só a interface. Copie a mensagem abaixo no chat do projeto no Lovable.

---

Ajuste a interface para usar as questões reais que já estão no banco. Não mude o schema nem os dados.

1. **Remover a autoavaliação de familiaridade.**
   - Tire do onboarding e do perfil a etapa em que o usuário diz se é iniciante, intermediário ou avançado em cada matéria.
   - O planner e as recomendações passam a usar só a recorrência real (`topics.recurrence`, `topics.real_question_count`) e o desempenho do usuário nas questões.
   - Todo mundo começa do zero, guiado pelas provas.
   - Não leia mais a tabela `subject_familiarity`.

2. **Citar a prova em cada conteúdo recomendado.**
   - Em cada tópico (central de estudos, cronograma e dashboard), mostre "Caiu N× em P das 16 provas analisadas".
   - Adicione o botão "Onde caiu" para abrir um modal com `topics.real_refs`, a lista de prova, ano e questão.
   - Cada item do modal leva à questão real correspondente.

3. **Exibir a origem da questão.**
   - No card da questão, mostre um selo "Questão real" (`is_real = true`) ou "Questão inédita (estilo FCC)".
   - Mostre também `source_label` e o link "Ver prova original" (`exams.source_url`, ou `exams.search_url` quando não houver).
   - Depois da resposta, mostre `explanation` (comentário + gabarito oficial).

4. **Renderizar a formatação.**
   - No enunciado e no texto de apoio, renderize `<u>` e tabelas markdown (linhas com `|`) como tabela.
   - O texto de apoio deve preservar as quebras de linha.

5. **Simulados com questões reais.**
   - Simulado oficial e "só mais cobradas" usam apenas `is_real = true`.
   - O simulado personalizado ganha o filtro "Somente reais / incluir inéditas".
   - O relatório mostra, em cada questão, de qual prova ela veio.

6. **Nova página /provas.**
   - Liste a tabela `exams` com banca, órgão, ano, cargo, questões usadas, fora do edital, anuladas, duplicadas e observações, mais o link da prova original.
   - Adicione o botão "Treinar esta prova", que abre um simulado só com as questões daquela prova.
