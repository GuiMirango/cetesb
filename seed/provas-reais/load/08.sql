INSERT INTO questions (id,subject_id,topic_id,statement,support_text,options,correct,explanation,wrong_explanations,badge,source_label,difficulty,is_real,exam_id,question_number,also_in,adapted_note,correlated_note,comment) VALUES
('fcc-bb-2013#52','inf','inf-windows','Sobre as tarefas apresentadas, é correto afirmar que','Claudia recebeu a seguinte lista de tarefas para serem
realizadas no computador:
1. Bloquear janelas de pop-up no Internet Explorer 9 para
ajudar a proteger o computador contra ação de
scripts maliciosos.
2. Fazer backup de uma pasta chamada Importantes
da partição F do disco rígido para um pen drive.
3. Desinstalar o jogo Angry Birds Seasons do computador.
4. Desativar a execução de um aplicativo carregado na
inicialização do Windows 7, que está tornando o processo
de inicialização lento.
5. Verificar algumas informações da configuração do
computador, como a velocidade do processador e a
quantidade de memória disponível.','{"A": "a única forma de realizar a tarefa 4 é clicando no botão <u>Iniciar</u> do Windows 7 e no campo de pesquisa de programas e arquivos, executando o aplicativo <u>services.msc</u>.", "B": "para executar a tarefa 5, é necessário instalar um complemento do Windows 7 chamado Microsoft Checker.", "C": "para executar a tarefa 3 ou para desinstalar qualquer software do computador, bem como os registros no sistema, basta localizar a pasta no disco rígido e excluí-la.", "D": "a forma mais fácil e rápida de executar a tarefa 4 é por meio da execução do aplicativo <u>regedit</u>, no campo de pesquisa de programas e arquivos do Windows 7, acessado por meio do botão <u>Iniciar</u>.", "E": "as tarefas 3 e 5 podem ser realizadas por opções acessadas a partir do Painel de Controle do Windows 7."}'::jsonb,'E','Pelo Painel de Controle desinstala-se programas (Programas e Recursos, tarefa 3) e se executa a tarefa 5, um recurso também disponível nele. Excluir a pasta não desinstala o programa corretamente, e o regedit é arriscado e não é o meio mais fácil.

Gabarito oficial da banca: E.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-bb-2013/prova.pdf','{}'::jsonb,'Tema caiu 12× em 7 das 17 provas analisadas','FCC · Banco do Brasil 2013 · Escriturário · Questão 52',2,true,'fcc-bb-2013',52,'[]'::jsonb,NULL,NULL,'Pelo Painel de Controle desinstala-se programas (Programas e Recursos, tarefa 3) e se executa a tarefa 5, um recurso também disponível nele. Excluir a pasta não desinstala o programa corretamente, e o regedit é arriscado e não é o meio mais fácil.'),
('fcc-bb-2013#53','inf','inf-hardware-software','Paulo possui R$ 3.500,00 para comprar um computador para uso pessoal. Ele deseja um computador atual, novo e com configurações padrão de mercado. Ao fazer uma pesquisa pela Internet observou, nas configurações dos componentes de hardware, os seguintes parâmetros: 3.3 GHz, 4 MB, 2 TB, 100 Mbps e 64 bits. De acordo com as informações acima,',NULL,'{"A": "2 TB é a quantidade de memória RAM.", "B": "3.3 GHz é a velocidade do processador.", "C": "100 Mbps é a velocidade do chipset.", "D": "4 MB é a capacidade do HD.", "E": "64 bits é a capacidade da memória ROM."}'::jsonb,'B','3.3 GHz é a frequência (velocidade) do processador. 4 MB costuma ser o cache, 2 TB o disco, 100 Mbps a rede e 64 bits a arquitetura do processador ou do sistema.

Gabarito oficial da banca: B.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-bb-2013/prova.pdf','{}'::jsonb,'Tema caiu 7× em 4 das 17 provas analisadas','FCC · Banco do Brasil 2013 · Escriturário · Questão 53',2,true,'fcc-bb-2013',53,'[]'::jsonb,NULL,NULL,'3.3 GHz é a frequência (velocidade) do processador. 4 MB costuma ser o cache, 2 TB o disco, 100 Mbps a rede e 64 bits a arquitetura do processador ou do sistema.'),
('fcc-trt4-2011#1','lp','lp-interpretacao','Compreende-se corretamente do texto:','crito.
Atenção: Para responder às questões de números 1 a 4,
considere o texto abaixo.
O cenário é o luxuoso resort Four Seasons. Sua
decoração sofisticada, com colunas de mármore, lustres
monumentais de cristal e detalhes das escadarias em ouro,
atiça os olhos do turista. Câmera em punho, o ímpeto de
registrar o ambiente logo é interrompido por um dos
funcionários. “É proibido fotografar os homens vestindo roupas
brancas e as mulheres em trajes pretos”, exclamou. Restrições
desse tipo dentro de um hotel internacional são, no mínimo,
estranhas aos olhos ocidentais. No entanto, quando o resort em
questão está localizado em Doha, capital do Catar, ter cuidado
com as fotos é apenas uma das milhares de regras e
imposições a serem respeitadas na cidade.
Nas ruas, nos museus ou nos shoppings de Doha,
sempre existe alguém para impedir os retratos. E se você
conseguir tirar uma foto escondido vai perceber as pessoas
cuidadosamente tampando o rosto. Isso porque o Catar, país
que acaba de ser eleito sede da Copa do Mundo de 2022, vive
sob os preceitos da religião muçulmana. Lá, as mulheres não
podem exibir seus rostos fora de suas residências e adotam as
burcas como traje. As menos tradicionais se escondem apenas
com lenços e véus.
(Natália Mestre, “A cidade dos contrastes”. ISTOÉ PLATINUM,
n. 22, Dezembro/Janeiro 2011, p. 72)','{"A": "turistas do mundo ocidental estranham, mas os limites à atuação dos turistas nos hotéis internacionais de Doha são ínfimos, considerados os padrões dos países orientais.", "B": "Doha é a única cidade do Catar onde há milhares de regras e imposições a serem respeitadas, entre elas as que definem o ato de fotografar.", "C": "à exceção do que ocorre no interior de luxuosos hotéis, em Doha o turista pode tirar fotos, desde que furtivamente e dando aos fotografados tempo de tamparem o rosto.", "D": "a exposição que o Catar recebeu na mídia depois de ter sido eleito sede da Copa do Mundo de 2022 fez que as normas da religião muçulmana se tornassem mais rigorosas.", "E": "tanto as mulheres catarianas mais aferradas à herança cultural, quanto as menos, costumam observar o decoro preconizado pela religião que impera em seu estado."}'::jsonb,'E','Segundo o texto, todas as mulheres do Catar, mais ou menos ligadas à tradição, seguem o decoro da religião muçulmana. As outras alternativas distorcem: ''ínfimos'', ''única cidade'', ''mais rigorosas''.

Gabarito oficial da banca: E.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 53× em 13 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 1',2,true,'fcc-trt4-2011',1,'[]'::jsonb,NULL,NULL,'Segundo o texto, todas as mulheres do Catar, mais ou menos ligadas à tradição, seguem o decoro da religião muçulmana. As outras alternativas distorcem: ''ínfimos'', ''única cidade'', ''mais rigorosas''.'),
('fcc-trt4-2011#2','lp','lp-interpretacao','No primeiro parágrafo,','crito.
Atenção: Para responder às questões de números 1 a 4,
considere o texto abaixo.
O cenário é o luxuoso resort Four Seasons. Sua
decoração sofisticada, com colunas de mármore, lustres
monumentais de cristal e detalhes das escadarias em ouro,
atiça os olhos do turista. Câmera em punho, o ímpeto de
registrar o ambiente logo é interrompido por um dos
funcionários. “É proibido fotografar os homens vestindo roupas
brancas e as mulheres em trajes pretos”, exclamou. Restrições
desse tipo dentro de um hotel internacional são, no mínimo,
estranhas aos olhos ocidentais. No entanto, quando o resort em
questão está localizado em Doha, capital do Catar, ter cuidado
com as fotos é apenas uma das milhares de regras e
imposições a serem respeitadas na cidade.
Nas ruas, nos museus ou nos shoppings de Doha,
sempre existe alguém para impedir os retratos. E se você
conseguir tirar uma foto escondido vai perceber as pessoas
cuidadosamente tampando o rosto. Isso porque o Catar, país
que acaba de ser eleito sede da Copa do Mundo de 2022, vive
sob os preceitos da religião muçulmana. Lá, as mulheres não
podem exibir seus rostos fora de suas residências e adotam as
burcas como traje. As menos tradicionais se escondem apenas
com lenços e véus.
(Natália Mestre, “A cidade dos contrastes”. ISTOÉ PLATINUM,
n. 22, Dezembro/Janeiro 2011, p. 72)','{"A": "a particularização das colunas, dos lustres e das escadarias retifica a caracterização do resort feita anteriormente.", "B": "emprega-se a expressão os olhos do turista tanto pelo estímulo provocado pela decoração, como pelo vínculo desta expressão com o tipo de registro mencionado.", "C": "transpondo a frase o ímpeto de registrar o ambiente logo é interrompido por um dos funcionários para a voz ativa, obtém-se a forma verbal “interrompeu”.", "D": "o termo destacado em o ímpeto de registrar o ambiente <u>logo</u> é interrompido por um dos funcionários tem o mesmo sentido do sublinhado em “Logo em quem ele confiou!”.", "E": "a substituição da forma destacada em É proibido fotografar os homens <u>vestindo</u> roupas brancas por “que estão vestindo” não tornaria a frase mais clara."}'::jsonb,'B','''Os olhos do turista'' combina com a decoração que chama a atenção e com o ato de fotografar (registro visual) citado em seguida. Por isso (B) está correta. Em (C), a voz ativa seria ''um dos funcionários logo interrompe o ímpeto'', no presente.

Gabarito oficial da banca: B.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 53× em 13 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 2',2,true,'fcc-trt4-2011',2,'[]'::jsonb,NULL,NULL,'''Os olhos do turista'' combina com a decoração que chama a atenção e com o ato de fotografar (registro visual) citado em seguida. Por isso (B) está correta. Em (C), a voz ativa seria ''um dos funcionários logo interrompe o ímpeto'', no presente.'),
('fcc-trt4-2011#3','lp','lp-reescrita','Nas ruas, nos museus ou nos shoppings de Doha, sempre existe alguém para impedir os retratos. E se você conseguir tirar uma foto escondido vai perceber as pessoas cuidadosamente tampando o rosto. Isso porque o Catar, país que acaba de ser eleito sede da Copa do Mundo de 2022, vive sob os preceitos da religião muçulmana. Considerado o trecho acima, é correto afirmar:','crito.
Atenção: Para responder às questões de números 1 a 4,
considere o texto abaixo.
O cenário é o luxuoso resort Four Seasons. Sua
decoração sofisticada, com colunas de mármore, lustres
monumentais de cristal e detalhes das escadarias em ouro,
atiça os olhos do turista. Câmera em punho, o ímpeto de
registrar o ambiente logo é interrompido por um dos
funcionários. “É proibido fotografar os homens vestindo roupas
brancas e as mulheres em trajes pretos”, exclamou. Restrições
desse tipo dentro de um hotel internacional são, no mínimo,
estranhas aos olhos ocidentais. No entanto, quando o resort em
questão está localizado em Doha, capital do Catar, ter cuidado
com as fotos é apenas uma das milhares de regras e
imposições a serem respeitadas na cidade.
Nas ruas, nos museus ou nos shoppings de Doha,
sempre existe alguém para impedir os retratos. E se você
conseguir tirar uma foto escondido vai perceber as pessoas
cuidadosamente tampando o rosto. Isso porque o Catar, país
que acaba de ser eleito sede da Copa do Mundo de 2022, vive
sob os preceitos da religião muçulmana. Lá, as mulheres não
podem exibir seus rostos fora de suas residências e adotam as
burcas como traje. As menos tradicionais se escondem apenas
com lenços e véus.
(Natália Mestre, “A cidade dos contrastes”. ISTOÉ PLATINUM,
n. 22, Dezembro/Janeiro 2011, p. 72)','{"A": "A substituição de alguém por “pessoas” mantém a correção da frase.", "B": "O segmento para impedir os retratos expressa uma <u>causa</u>.", "C": "Substituindo para impedir os retratos por “afim de que os retratos sejam impedidos”, preservam-se o sentido e a correção originais.", "D": "Em <u>Isso</u> porque, o elemento destacado, não remetendo a nenhuma palavra, expressão ou segmento do texto, foi empregado apenas como forma de realce.", "E": "Substituindo Isso porque o Catar [...] vive sob os preceitos da religião muçulmana por “Isso acontece em função de o Catar [...] viver sob os preceitos da religião muçulmana”, a correção da frase é mantida."}'::jsonb,'E','''Em função de o Catar viver'' está correto: não se contrai a preposição com o artigo do sujeito de infinitivo (''de o'', não ''do''). Erros nas outras: ''para impedir'' indica finalidade, não causa; ''afim de'' deveria ser ''a fim de''; ''Isso'' retoma o fato anterior.

Gabarito oficial da banca: E.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 16× em 7 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 3',2,true,'fcc-trt4-2011',3,'[]'::jsonb,NULL,NULL,'''Em função de o Catar viver'' está correto: não se contrai a preposição com o artigo do sujeito de infinitivo (''de o'', não ''do''). Erros nas outras: ''para impedir'' indica finalidade, não causa; ''afim de'' deveria ser ''a fim de''; ''Isso'' retoma o fato anterior.'),
('fcc-trt4-2011#4','lp','lp-reescrita','Lá, as mulheres não podem exibir seus rostos fora de suas residências e adotam as burcas como traje. Outra redação para o segmento acima, clara e correta, é:','crito.
Atenção: Para responder às questões de números 1 a 4,
considere o texto abaixo.
O cenário é o luxuoso resort Four Seasons. Sua
decoração sofisticada, com colunas de mármore, lustres
monumentais de cristal e detalhes das escadarias em ouro,
atiça os olhos do turista. Câmera em punho, o ímpeto de
registrar o ambiente logo é interrompido por um dos
funcionários. “É proibido fotografar os homens vestindo roupas
brancas e as mulheres em trajes pretos”, exclamou. Restrições
desse tipo dentro de um hotel internacional são, no mínimo,
estranhas aos olhos ocidentais. No entanto, quando o resort em
questão está localizado em Doha, capital do Catar, ter cuidado
com as fotos é apenas uma das milhares de regras e
imposições a serem respeitadas na cidade.
Nas ruas, nos museus ou nos shoppings de Doha,
sempre existe alguém para impedir os retratos. E se você
conseguir tirar uma foto escondido vai perceber as pessoas
cuidadosamente tampando o rosto. Isso porque o Catar, país
que acaba de ser eleito sede da Copa do Mundo de 2022, vive
sob os preceitos da religião muçulmana. Lá, as mulheres não
podem exibir seus rostos fora de suas residências e adotam as
burcas como traje. As menos tradicionais se escondem apenas
com lenços e véus.
(Natália Mestre, “A cidade dos contrastes”. ISTOÉ PLATINUM,
n. 22, Dezembro/Janeiro 2011, p. 72)','{"A": "Adotarem as burcas como traje é porque no Catar é vetado às mulheres a exibição de seus rostos na parte exterior de suas residências.", "B": "Atendendo à imposição de não exibir os rostos para além dos limites de suas residências, no Catar as mulheres adotam as burcas como traje.", "C": "Burca é traje do Catar, adotado por mulheres tendo em vista que vetam-nas de mostrar os seus rostos, à exceção do interior de suas residências.", "D": "As mulheres do Catar se vestem com burca à medida que são proibidas de terem os rostos expostos externamente às residências.", "E": "O Catar é onde se interdita as mulheres a exibição de seus rostos fora de suas residências e assim adotam as burcas como traje."}'::jsonb,'B','(B) é clara e correta: ''Atendendo à imposição…'', com crase porque atender a + a imposição. Erros nas outras: ''vetam-nas'' (o ''que'' exige próclise), ''é vetado às mulheres a exibição'' (o certo é ''vetada''), ''se interdita as mulheres'' e ''à medida que'' usado como causa.

Gabarito oficial da banca: B.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 16× em 7 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 4',2,true,'fcc-trt4-2011',4,'[]'::jsonb,NULL,NULL,'(B) é clara e correta: ''Atendendo à imposição…'', com crase porque atender a + a imposição. Erros nas outras: ''vetam-nas'' (o ''que'' exige próclise), ''é vetado às mulheres a exibição'' (o certo é ''vetada''), ''se interdita as mulheres'' e ''à medida que'' usado como causa.'),
('fcc-trt4-2011#5','lp','lp-interpretacao','No excerto acima, o autor','Nas décadas de 1930 e 40, enquanto eu crescia, o
desenhista de quadrinhos ocupava um lugar na hierarquia
cultural não muito inferior àquele ocupado pelo ator de cinema e
pelo inventor. Walt Disney, Al Capp, Peter Arno – quem, agora,
poderia conquistar tanta fama apenas com uma caneta de pena
e um tinteiro?
(John Updike. “A mágica dos quadrinhos”. serrote: uma revista
de ensaios, ideias e literatura. n. 2, jul 2009. São Paulo: Instituto
Moreira Salles, p. 17)
Obs.: Al Capp e Peter Arno − cartunistas americanos
contemporâneos de Walt Disney.','{"A": "favorece as lembranças de sua infância em prejuízo de considerações sobre os quadrinhos.", "B": "recorre ao ator de cinema e ao inventor para demonstrar como desenhistas de quadrinhos foram sempre desconsiderados na cultura americana.", "C": "manifesta que, embora com poucos recursos, os desenhistas de quadrinhos de sua infância fascinavam o público.", "D": "vale-se de uma pergunta retórica para expressar sua crença: atualmente, quem não domina a alta tecnologia não consegue distrair a plateia.", "E": "critica o lugar de destaque que, no século passado, era concedido aleatoriamente a atores de cinema e inventores."}'::jsonb,'C','O autor lembra que, na infância dele, os desenhistas de quadrinhos fascinavam o público mesmo com recursos simples. Leia o que o texto diz, sem extrapolar com ''sempre desconsiderados'' ou ''critica''.

Gabarito oficial da banca: C.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 53× em 13 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 5',2,true,'fcc-trt4-2011',5,'[]'::jsonb,NULL,NULL,'O autor lembra que, na infância dele, os desenhistas de quadrinhos fascinavam o público mesmo com recursos simples. Leia o que o texto diz, sem extrapolar com ''sempre desconsiderados'' ou ''critica''.'),
('fcc-trt4-2011#6','lp','lp-interpretacao','Sobre o que se tem no excerto, é correto afirmar:','Nas décadas de 1930 e 40, enquanto eu crescia, o
desenhista de quadrinhos ocupava um lugar na hierarquia
cultural não muito inferior àquele ocupado pelo ator de cinema e
pelo inventor. Walt Disney, Al Capp, Peter Arno – quem, agora,
poderia conquistar tanta fama apenas com uma caneta de pena
e um tinteiro?
(John Updike. “A mágica dos quadrinhos”. serrote: uma revista
de ensaios, ideias e literatura. n. 2, jul 2009. São Paulo: Instituto
Moreira Salles, p. 17)
Obs.: Al Capp e Peter Arno − cartunistas americanos
contemporâneos de Walt Disney.','{"A": "Nas décadas de 1930 e 40 equivale a “Nas décadas precedentes”.", "B": "enquanto eu crescia marca o início da ação de “ocupar”.", "C": "Walt Disney, Al Capp, Peter Arno é sequência que descreve a hierarquia cultural citada, do posto mais elevado para o menos elevado.", "D": "tanta caracteriza a reputação dos desenhistas citados, tal como percebida pelo autor.", "E": "apenas denota que o autor deprecia a produção de muitos desenhistas de quadrinhos."}'::jsonb,'D','''Tanta'' (reputação) intensifica a fama dos desenhistas, tal como o autor a percebia na infância. ''Apenas'' não deprecia ninguém, e a sequência de nomes não segue hierarquia.

Gabarito oficial da banca: D.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 53× em 13 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 6',2,true,'fcc-trt4-2011',6,'[]'::jsonb,NULL,NULL,'''Tanta'' (reputação) intensifica a fama dos desenhistas, tal como o autor a percebia na infância. ''Apenas'' não deprecia ninguém, e a sequência de nomes não segue hierarquia.'),
('fcc-trt4-2011#7','lp','lp-interpretacao','Considerado o que se tem em I e II, a ÚNICA afirmação INCORRETA é:','I − Errata
•
(ed, dc) 1. Lista de retificação de erros que saíram
impressos em uma publicação. A errata é geralmente
impressa em página separada (colada no início ou no fim
do exemplar, ou simplesmente encartada solta) e em
papel diferente do que foi usado na publicação. Traz a
indicação de erros, o número das páginas onde se encontram
e as formas corrigidas. Alguns profissionais
distinguem errata de corrigenda: este último termo, no
caso, é aplicado para erros redacionais ou de conteúdo,
ao passo que errata diz respeito principalmente a erros de
composição ou de montagem, que escaparam aos
revisores e saíram impressos na publicação. 2. Cada um
dos erros relacionados nessa lista.
(Carlos Alberto Rabaça e Gustavo Guimarães Barbosa.
Dicionário de comunicação. 2. ed. rev. e atualizada.
Rio de Janeiro: Elsevier, 2001, p. 276)
II − O dicionário de onde foi extraído o verbete acima contém
uma página com o título CONVENÇÕES UTILIZADAS
NESTA OBRA, e nela se lê:
1. Áreas e acepções
Este dicionário inclui definições em 23 áreas, indicadas da
seguinte forma:
• (av) recursos audiovisuais
• (cn) cinema
• (co) teoria da comunicação
• (dc) documentação
• (ed) editoração, artes gráficas
etc.','{"A": "Retificações de textos publicados podem estar relacionadas tanto a questões de redação e de conteúdo, quanto a erros tipográficos que passam despercebidos aos revisores do material a ser impresso.", "B": "Há como entender a palavra “errata” em sentido mais amplo, e em sentido mais restrito; no primeiro caso, refere-se a qualquer tipo de erro numa publicação, e no segundo, somente aos erros de composição ou de montagem.", "C": "É legítima a inferência de que a palavra <u>corrigenda</u> pode ser usada fora do específico campo da editoração.", "D": "Embora se admitam variações na composição da errata, é obrigatório que seja impressa em papel diferente do usado na obra a que se refere e circule separado dela.", "E": "É legítima a inferência de que consulta a dicionário com vistas ao adequado entendimento de uma palavra num texto envolve a consulta, inclusive, ao modo como esse dicionário foi organizado."}'::jsonb,'D','O texto diz que a errata pode vir colada no início ou no fim do exemplar, ou encartada solta. Logo, NÃO é obrigatório imprimi-la em papel diferente e fazê-la circular separada, e (D) é a incorreta.

Gabarito oficial da banca: D.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 53× em 13 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 7',2,true,'fcc-trt4-2011',7,'[]'::jsonb,NULL,NULL,'O texto diz que a errata pode vir colada no início ou no fim do exemplar, ou encartada solta. Logo, NÃO é obrigatório imprimi-la em papel diferente e fazê-la circular separada, e (D) é a incorreta.'),
('fcc-trt4-2011#8','lp','lp-pontuacao','Considerado I, é correto afirmar:','I − Errata
•
(ed, dc) 1. Lista de retificação de erros que saíram
impressos em uma publicação. A errata é geralmente
impressa em página separada (colada no início ou no fim
do exemplar, ou simplesmente encartada solta) e em
papel diferente do que foi usado na publicação. Traz a
indicação de erros, o número das páginas onde se encontram
e as formas corrigidas. Alguns profissionais
distinguem errata de corrigenda: este último termo, no
caso, é aplicado para erros redacionais ou de conteúdo,
ao passo que errata diz respeito principalmente a erros de
composição ou de montagem, que escaparam aos
revisores e saíram impressos na publicação. 2. Cada um
dos erros relacionados nessa lista.
(Carlos Alberto Rabaça e Gustavo Guimarães Barbosa.
Dicionário de comunicação. 2. ed. rev. e atualizada.
Rio de Janeiro: Elsevier, 2001, p. 276)
II − O dicionário de onde foi extraído o verbete acima contém
uma página com o título CONVENÇÕES UTILIZADAS
NESTA OBRA, e nela se lê:
1. Áreas e acepções
Este dicionário inclui definições em 23 áreas, indicadas da
seguinte forma:
• (av) recursos audiovisuais
• (cn) cinema
• (co) teoria da comunicação
• (dc) documentação
• (ed) editoração, artes gráficas
etc.','{"A": "Os parênteses em (colada no início [...] solta) podem ser substituídos por travessões sem prejuízo do sentido e da correção originais.", "B": "A substituição de ao passo que por “conforme” mantém o sentido e a correção originais.", "C": "Tanto em (colada no início ou no fim do exemplar, ou simplesmente encartada solta), quanto em errata diz respeito principalmente a erros de composição ou de montagem, <u>ou</u> estabelece relação de exclusão entre os elementos associados.", "D": "A expressão diz respeito está também empregada em conformidade com o padrão culto escrito em “As manchetes desse jornal de hoje diz respeito sobretudo às enchentes que ocorrem no país”.", "E": "Se o que consta no segmento 2 fosse empregado na frase “Cada um dos erros relacionados nessa lista receberam a devida correção”, a concordância com o padrão culto escrito estaria assegurada."}'::jsonb,'A','Parênteses e travessões podem isolar uma explicação intercalada sem mudar sentido nem correção. Por isso (A) está correta. Erros nas outras: ''ao passo que'' indica contraste, não conformidade; ''As manchetes… diz respeito'' deveria ser ''dizem''; ''Cada um dos erros… receberam'' deveria ser ''recebeu''.

Gabarito oficial da banca: A.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 11× em 9 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 8',2,true,'fcc-trt4-2011',8,'[]'::jsonb,NULL,NULL,'Parênteses e travessões podem isolar uma explicação intercalada sem mudar sentido nem correção. Por isso (A) está correta. Erros nas outras: ''ao passo que'' indica contraste, não conformidade; ''As manchetes… diz respeito'' deveria ser ''dizem''; ''Cada um dos erros… receberam'' deveria ser ''recebeu''.'),
('fcc-trt4-2011#9','lp','lp-pontuacao','Em diferentes segmentos do texto foi inserida uma vírgula. O segmento que mantém a correção original é:','I − Errata
•
(ed, dc) 1. Lista de retificação de erros que saíram
impressos em uma publicação. A errata é geralmente
impressa em página separada (colada no início ou no fim
do exemplar, ou simplesmente encartada solta) e em
papel diferente do que foi usado na publicação. Traz a
indicação de erros, o número das páginas onde se encontram
e as formas corrigidas. Alguns profissionais
distinguem errata de corrigenda: este último termo, no
caso, é aplicado para erros redacionais ou de conteúdo,
ao passo que errata diz respeito principalmente a erros de
composição ou de montagem, que escaparam aos
revisores e saíram impressos na publicação. 2. Cada um
dos erros relacionados nessa lista.
(Carlos Alberto Rabaça e Gustavo Guimarães Barbosa.
Dicionário de comunicação. 2. ed. rev. e atualizada.
Rio de Janeiro: Elsevier, 2001, p. 276)
II − O dicionário de onde foi extraído o verbete acima contém
uma página com o título CONVENÇÕES UTILIZADAS
NESTA OBRA, e nela se lê:
1. Áreas e acepções
Este dicionário inclui definições em 23 áreas, indicadas da
seguinte forma:
• (av) recursos audiovisuais
• (cn) cinema
• (co) teoria da comunicação
• (dc) documentação
• (ed) editoração, artes gráficas
etc.','{"A": "A errata é geralmente<u>,</u> impressa em página separada...", "B": "em papel diferente<u>,</u> do que foi usado na publicação.", "C": "o número das páginas onde se encontram<u>,</u> e as formas corrigidas.", "D": "Alguns profissionais distinguem errata<u>,</u> de <u>corrigenda</u>...", "E": "ao passo que, errata diz respeito principalmente a erros de composição ou de montagem."}'::jsonb,'C','Em (C), a vírgula antes de ''e as formas corrigidas'' é facultativa e não separa termos ligados. Nas outras, a vírgula separa verbo e predicativo (''é geralmente, impressa''), termos regidos (''diferente, do que''), verbo e complemento (''distinguem errata, de corrigenda'') ou a conjunção de sua oração.

Gabarito oficial da banca: C.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 11× em 9 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 9',2,true,'fcc-trt4-2011',9,'[]'::jsonb,NULL,NULL,'Em (C), a vírgula antes de ''e as formas corrigidas'' é facultativa e não separa termos ligados. Nas outras, a vírgula separa verbo e predicativo (''é geralmente, impressa''), termos regidos (''diferente, do que''), verbo e complemento (''distinguem errata, de corrigenda'') ou a conjunção de sua oração.'),
('fcc-trt4-2011#10','lp','lp-tempos-modos','A frase em que o emprego das formas verbais está em harmonia com o padrão culto escrito é:',NULL,'{"A": "Estou disposta a revisar o texto, caso ele manifesta interesse quando vier aqui.", "B": "Esperamos que ele sentencie a nosso favor, já que nunca retorquimos suas decisões.", "C": "Eles ansiam tanto pelo aumento do salário, que sequer discutem o novo valor.", "D": "Se ele continui a se mostrar prestativo pouco importa, pois muitos já o odeiam por sua atuação irresponsável.", "E": "O desejo de todos é o de que premiamos de acordo com as regras que apusemos no cartaz."}'::jsonb,'B','Em (B), ''sentencie'' está no presente do subjuntivo após ''esperamos que'', e ''retorquimos'' está correto. Erros nas outras: ''caso ele manifesta'' (o certo é ''manifeste''), ''ansiam'' (ansiar se conjuga como odiar: ''anseiam''), ''continui'' (o certo é ''continue'') e ''premiamos'' (o certo é ''premiemos'').

Gabarito oficial da banca: B.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 9× em 8 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 10',2,true,'fcc-trt4-2011',10,'[]'::jsonb,NULL,NULL,'Em (B), ''sentencie'' está no presente do subjuntivo após ''esperamos que'', e ''retorquimos'' está correto. Erros nas outras: ''caso ele manifesta'' (o certo é ''manifeste''), ''ansiam'' (ansiar se conjuga como odiar: ''anseiam''), ''continui'' (o certo é ''continue'') e ''premiamos'' (o certo é ''premiemos'').'),
('fcc-trt4-2011#11','lp','lp-reescrita','O período redigido de forma clara e correta é:',NULL,'{"A": "Sugeriu que os privilégios concedidos a alguns do setor tivessem aplicação ampla e restrita, pois o sucesso era de todos, que nunca se degladiavam pelo serviço mais leve.", "B": "Quizeram mediar as pessoas da comunidade atingida junto aos órgãos públicos que lhe pudessem conceder ajuda imediata, para o quê foram incapazes.", "C": "Esse problema social tem caráter difuso, que impossibilita quem está fora o reconhecimento de suas vertentes, o que faz com que não podemos solucioná-lo logo.", "D": "Sua idoneidade é inconteste, por isso suas reivindicações são sempre analisadas com respeito, apreço comprovado pelo modo como o tratam à sua chegada no ministério.", "E": "Decidi resolutamente atrelar o meu trabalho a partir daquilo em que acredito ser verdade, o que me custou muito suor e lágrimas naquele excêntrico instituto."}'::jsonb,'D','(D) é clara e correta. Erros nas outras: ''ampla e restrita'' é contraditório e ''degladiavam'' deveria ser ''digladiavam''; ''Quizeram'' deveria ser ''Quiseram''; ''impossibilita quem… o reconhecimento'' e ''não podemos'' (o certo é ''possamos''); ''atrelar… a partir de'' (o certo é ''atrelar a'').

Gabarito oficial da banca: D.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 16× em 7 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 11',2,true,'fcc-trt4-2011',11,'[]'::jsonb,NULL,NULL,'(D) é clara e correta. Erros nas outras: ''ampla e restrita'' é contraditório e ''degladiavam'' deveria ser ''digladiavam''; ''Quizeram'' deveria ser ''Quiseram''; ''impossibilita quem… o reconhecimento'' e ''não podemos'' (o certo é ''possamos''); ''atrelar… a partir de'' (o certo é ''atrelar a'').'),
('fcc-trt4-2011#12','lp','lp-reescrita','A frase clara e correta é:',NULL,'{"A": "Não deixa de ser estranha, a meu ver, a trajetória desses artesãos que, desde o início da minha pesquisa, já mostravam de modo flagrante seu desprezo por regras e instituições.", "B": "O público alvo para o qual o programa se direciona admite em entrevistas que não dispõe dos recursos financeiros suficiente para o desenvolvimento das suas atividades.", "C": "Trabalhava com muitos imigrantes ilegais franco-canadenses, onde a maioria não se aceitava ou se via como tal, rejeitando fosse qual fossem as formas de discriminação.", "D": "Participou do grupo que fez o relatório, que estava sempre próximo devido aos horários de reunião coincidirem com suas folgas, que, aliás, não estão nada esparças.", "E": "O meio de transporte que usavam era com canoas sobre o riacho barrento, às quais eles mesmos fabricavam, ou à cavalo ou de carro de bois."}'::jsonb,'A','(A) é clara e correta. Erros nas outras: ''suficiente'' (o certo é ''suficientes''), ''onde'' sem ideia de lugar, ''fosse qual fossem'', ''esparças'' (o certo é ''esparsas''), ''às quais eles fabricavam'' (sem crase, porque é objeto direto) e ''à cavalo'' (sem crase antes de masculino).

Gabarito oficial da banca: A.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 16× em 7 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 12',2,true,'fcc-trt4-2011',12,'[]'::jsonb,NULL,NULL,'(A) é clara e correta. Erros nas outras: ''suficiente'' (o certo é ''suficientes''), ''onde'' sem ideia de lugar, ''fosse qual fossem'', ''esparças'' (o certo é ''esparsas''), ''às quais eles fabricavam'' (sem crase, porque é objeto direto) e ''à cavalo'' (sem crase antes de masculino).'),
('fcc-trt4-2011#13','mat','mat-operacoes-racionais','Dividir certo número por 0,00125 equivale a multiplicá-lo por um número inteiro',NULL,'{"A": "menor que 100.", "B": "compreendido entre 100 e 400.", "C": "compreendido entre 400 e 1 000.", "D": "compreendido entre 1 000 e 5 000.", "E": "maior que 5 000."}'::jsonb,'C','1/0,00125 = 1/(125/100.000) = 800. Dividir por 0,00125 é multiplicar por 800, que está entre 400 e 1.000.

Gabarito oficial da banca: C.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 14× em 9 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 13',2,true,'fcc-trt4-2011',13,'[]'::jsonb,NULL,NULL,'1/0,00125 = 1/(125/100.000) = 800. Dividir por 0,00125 é multiplicar por 800, que está entre 400 e 1.000.'),
('fcc-trt4-2011#14','mat','mat-porcentagem','Suponha que certo medicamento seja obtido adicionando-se uma substância A a uma mistura homogênea Ω, composta de apenas duas substâncias X e Y. Sabe-se que: − o teor de X em Ω é de 60%; − se pode obter tal medicamento retirando-se 15 de 50 litros de Ω e substituindo-os por 5 litros de A e 10 litros de Y, resultando em nova mistura homogênea. Nessas condições, o teor de Y no medicamento assim obtido é de',NULL,'{"A": "52%.", "B": "48%.", "C": "45%.", "D": "44%.", "E": "42%."}'::jsonb,'B','Em 50 L de Ω há 30 L de X e 20 L de Y. Retirando 15 L (30%), restam 35 L, com 21 de X e 14 de Y. Somando 5 L de A e 10 L de Y, Y fica com 24 L em 50 L, ou seja, 48%.

Gabarito oficial da banca: B.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 20× em 10 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 14',2,true,'fcc-trt4-2011',14,'[]'::jsonb,NULL,NULL,'Em 50 L de Ω há 30 L de X e 20 L de Y. Retirando 15 L (30%), restam 35 L, com 21 de X e 14 de Y. Somando 5 L de A e 10 L de Y, Y fica com 24 L em 50 L, ou seja, 48%.'),
('fcc-trt4-2011#15','mat','mat-porcentagem','Relativamente aos 75 funcionários de uma Unidade do Tribunal Regional do Trabalho, que participaram certo dia de um seminário sobre Primeiros Socorros, sabe-se que: − no período da manhã, 48% do total de participantes eram do sexo feminino; − todas as mulheres participaram do início ao fim do seminário; − no período da tarde foi notada a ausência de alguns funcionários do sexo masculino e, assim, a quantidade destes passou a ser igual a 3/7 do total de participantes na ocasião. Nessas condições, o número de homens que se ausentaram no período da tarde é:',NULL,'{"A": "6.", "B": "7.", "C": "9.", "D": "10.", "E": "12."}'::jsonb,'E','Mulheres: 48% de 75 = 36; homens: 39. À tarde, com m homens: m = (3/7)(36 + m), então 4m = 108 e m = 27. Ausentaram-se 39 − 27 = 12 homens.

Gabarito oficial da banca: E.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 20× em 10 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 15',2,true,'fcc-trt4-2011',15,'[]'::jsonb,NULL,NULL,'Mulheres: 48% de 75 = 36; homens: 39. À tarde, com m homens: m = (3/7)(36 + m), então 4m = 108 e m = 27. Ausentaram-se 39 − 27 = 12 homens.'),
('fcc-trt4-2011#16','mat','mat-razao-proporcao','Certo dia, Julião e Cosme foram incumbidos de arquivar alguns documentos e dividiram o total entre si na razão inversa de suas respectivas idades. Considerando que os dois executaram a sua parte da tarefa com a mesma capacidade operacional, então, se Julião levou 2 horas e 30 minutos para arquivar a sua parte, Cosme arquivou a sua em','Sabe-se que Julião tem 30 anos de idade e Cosme tem
45 e que ambos são Técnicos Judiciários de uma mesma Unidade
do Tribunal Regional do Trabalho da 4ª Região há 6 e
15 anos, respectivamente.','{"A": "2 horas e 40 minutos.", "B": "2 horas e 10 minutos.", "C": "1 hora e 50 minutos.", "D": "1 hora e 40 minutos.", "E": "1 hora e 30 minutos."}'::jsonb,'D','A divisão é inversa às idades: 1/30 : 1/45 = 3 : 2. Como os dois trabalham no mesmo ritmo, o tempo é proporcional à parte: Julião (3 partes) leva 150 min e Cosme (2 partes) leva 100 min, ou 1 h 40 min.

Gabarito oficial da banca: D.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 14× em 9 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 16',2,true,'fcc-trt4-2011',16,'[]'::jsonb,NULL,NULL,'A divisão é inversa às idades: 1/30 : 1/45 = 3 : 2. Como os dois trabalham no mesmo ritmo, o tempo é proporcional à parte: Julião (3 partes) leva 150 min e Cosme (2 partes) leva 100 min, ou 1 h 40 min.'),
('fcc-trt4-2011#17','mat','mat-razao-proporcao','Suponha que as quantidades de horas extras cumpridas por Julião e Cosme ao longo de certo mês eram diretamente proporcionais aos seus respectivos tempos de serviço no Tribunal. Assim sendo, se, juntos, eles cumpriram o total de 28 horas extras, é correto afirmar que','Sabe-se que Julião tem 30 anos de idade e Cosme tem
45 e que ambos são Técnicos Judiciários de uma mesma Unidade
do Tribunal Regional do Trabalho da 4ª Região há 6 e
15 anos, respectivamente.','{"A": "Julião cumpriu 12 horas extras a menos que Cosme.", "B": "Julião cumpriu 8 horas extras a mais do que Cosme.", "C": "o número de horas extras cumpridas por Julião era 30% do de Cosme.", "D": "o número de horas extras cumpridas por Cosme era 62% do de Julião.", "E": "Cosme cumpriu 4/7 do total de horas extras."}'::jsonb,'A','A divisão é direta ao tempo de serviço: 6 : 15 = 2 : 5, ou seja, 7 partes. 28/7 = 4, então Julião fez 8 h e Cosme 20 h. Julião cumpriu 12 h a menos.

Gabarito oficial da banca: A.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 14× em 9 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 17',2,true,'fcc-trt4-2011',17,'[]'::jsonb,NULL,NULL,'A divisão é direta ao tempo de serviço: 6 : 15 = 2 : 5, ou seja, 7 partes. 28/7 = 4, então Julião fez 8 h e Cosme 20 h. Julião cumpriu 12 h a menos.'),
('fcc-trt4-2011#18','mat','mat-porcentagem','Na compra de um par de sapatos, Lucimara pode optar por duas formas de pagamento: − à vista, por R$ 225,00; − R$ 125,00 no ato da compra mais uma parcela de R$ 125,00, um mês após a compra. Se Lucimara optar por fazer o pagamento parcelado, a taxa mensal de juros simples cobrada nesse financiamento é de',NULL,'{"A": "10%.", "B": "20%.", "C": "25%.", "D": "27%.", "E": "30%."}'::jsonb,'C','Financia-se 225 − 125 = 100 e se paga 125 um mês depois. O juro de 25 sobre 100 dá 25% ao mês.

Gabarito oficial da banca: C.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 20× em 10 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 18',2,true,'fcc-trt4-2011',18,'[]'::jsonb,NULL,NULL,'Financia-se 225 − 125 = 100 e se paga 125 um mês depois. O juro de 25 sobre 100 dá 25% ao mês.'),
('fcc-trt4-2011#19','mat','mat-equacoes','Curiosamente, após uma madrugada chuvosa, observou-se que no período das 9 às 18 horas a variação da temperatura em uma cidade decresceu linearmente. Se, nesse dia, às 9 horas os termômetros marcavam 32°C e, às 18 horas, 20°C, então às 12 horas a temperatura era de',NULL,'{"A": "25°C.", "B": "26,5°C.", "C": "27°C.", "D": "27,5°C.", "E": "28°C."}'::jsonb,'E','A queda é de 12 °C em 9 h, isto é, 4/3 °C por hora. Das 9h às 12h (3 h) cai 4 °C: 32 − 4 = 28 °C.

Gabarito oficial da banca: E.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 16× em 10 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 19',2,true,'fcc-trt4-2011',19,'[]'::jsonb,NULL,NULL,'A queda é de 12 °C em 9 h, isto é, 4/3 °C por hora. Das 9h às 12h (3 h) cai 4 °C: 32 − 4 = 28 °C.'),
('fcc-trt4-2011#20','mat','mat-equacoes','Um lote de x microcomputadores, todos de um mesmo tipo, foi comprado por R$ 18 000,00. Sabe-se que, se a compra tivesse sido feita em outra loja, com a mesma quantia, poderiam ser comprados 9 micros a mais. Considerando que, nas duas lojas, a diferença entre os preços unitários dos micros é de R$ 450,00, é correto afirmar que',NULL,'{"A": "cada microcomputador custou R$ 1 200,00.", "B": "na segunda loja, cada microcomputador sairia por R$ 900,00.", "C": "x > 20.", "D": "x < 12.", "E": "x + 9 = 20."}'::jsonb,'A','18.000/x − 18.000/(x + 9) = 450 leva a x(x + 9) = 360, logo x = 15. Cada micro custou 18.000/15 = R$ 1.200 (na outra loja, R$ 750).

Gabarito oficial da banca: A.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 16× em 10 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 20',2,true,'fcc-trt4-2011',20,'[]'::jsonb,NULL,NULL,'18.000/x − 18.000/(x + 9) = 450 leva a x(x + 9) = 360, logo x = 15. Cada micro custou 18.000/15 = R$ 1.200 (na outra loja, R$ 750).'),
('fcc-trt4-2011#21','dad','dad-agentes','Francisco foi nomeado em caráter efetivo para o cargo de Técnico Judiciário − Área Administrativa, enquanto Lúcia, servidor pública federal, foi promovida para outro cargo de hierarquia superior. Nesses casos, a nomeação e a promoção são, respectivamente, de natureza',NULL,'{"A": "originária e derivada.", "B": "derivada e vertical.", "C": "decorrente e horizontal.", "D": "derivada e originária.", "E": "vertical e horizontal."}'::jsonb,'A','A nomeação para cargo efetivo é forma de provimento originário, pois não depende de vínculo anterior. A promoção é provimento derivado, porque pressupõe vínculo prévio com a Administração.

Gabarito oficial da banca: A.
Atenção: questão correlata — Lei 8.112/1990 (correlata).
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 13× em 5 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 21',2,true,'fcc-trt4-2011',21,'[]'::jsonb,NULL,'Lei 8.112/1990 (correlata)','A nomeação para cargo efetivo é forma de provimento originário, pois não depende de vínculo anterior. A promoção é provimento derivado, porque pressupõe vínculo prévio com a Administração.'),
('fcc-trt4-2011#22','dad','dad-agentes','NÃO é considerado preceito para o deslocamento de cargo de provimento efetivo, ocupado ou vago, no âmbito do quadro geral de pessoal, para outro órgão ou entidade do mesmo Poder,',NULL,'{"A": "o mesmo nível de especialidade, escolaridade ou habilitação profissional.", "B": "a compatibilidade entre as atribuições do cargo e as finalidades institucionais do órgão.", "C": "o interesse do servidor público e a diferença de vencimentos.", "D": "a manutenção da essência das atribuições do cargo.", "E": "a vinculação entre os graus de responsabilidade e complexidade das atividades."}'::jsonb,'C','O enunciado descreve a redistribuição (Lei 8.112/90, art. 37). Seus preceitos são o interesse da administração (não do servidor) e a equivalência de vencimentos (não a diferença), além de manutenção da essência das atribuições, vinculação de responsabilidade e complexidade, mesmo nível de escolaridade e compatibilidade com as finalidades do órgão.

Gabarito oficial da banca: C.
Atenção: questão correlata — Lei 8.112/1990 (correlata).
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 13× em 5 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 22',2,true,'fcc-trt4-2011',22,'[]'::jsonb,NULL,'Lei 8.112/1990 (correlata)','O enunciado descreve a redistribuição (Lei 8.112/90, art. 37). Seus preceitos são o interesse da administração (não do servidor) e a equivalência de vencimentos (não a diferença), além de manutenção da essência das atribuições, vinculação de responsabilidade e complexidade, mesmo nível de escolaridade e compatibilidade com as finalidades do órgão.'),
('fcc-trt4-2011#23','dad','dad-agentes','Paulo, ao exercer o direito de petição deve saber que,',NULL,'{"A": "o prazo da prescrição será sempre contado da data do fato ou do ato impugnado, independentemente de publicação, por ser de ordem pública.", "B": "para o exercício desse direito é assegurada vista do processo em qualquer local, desde que ao servidor pessoalmente.", "C": "o pedido de reconsideração e o recurso, em qualquer situação, por terem efeito suspensivo não interrompem a prescrição.", "D": "o recurso, salvo a revisão, será cabível nas hipóteses de indeferimento ou deferimento do pedido de reconsideração.", "E": "caberá recurso das decisões sobre os recursos sucessivamente interpostos."}'::jsonb,'E','Lei 8.112/90, art. 107, §1º: o recurso cabe do indeferimento do pedido de reconsideração e das decisões sobre os recursos sucessivamente interpostos. (A) o prazo conta da publicação ou da ciência; (B) a vista é assegurada ao servidor ou ao procurador, na repartição; (C) o pedido de reconsideração e o recurso interrompem a prescrição (art. 111).

Gabarito oficial da banca: E.
Atenção: questão correlata — Lei 8.112/1990 (correlata).
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 13× em 5 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 23',2,true,'fcc-trt4-2011',23,'[]'::jsonb,NULL,'Lei 8.112/1990 (correlata)','Lei 8.112/90, art. 107, §1º: o recurso cabe do indeferimento do pedido de reconsideração e das decisões sobre os recursos sucessivamente interpostos. (A) o prazo conta da publicação ou da ciência; (B) a vista é assegurada ao servidor ou ao procurador, na repartição; (C) o pedido de reconsideração e o recurso interrompem a prescrição (art. 111).'),
('fcc-trt4-2011#24','dad','dad-agentes','Dentre outras proibições previstas ao servidor público federal, consta a de',NULL,'{"A": "aceitar pensão, emprego ou comissão da União Federal, seja na Administração direta ou indireta.", "B": "utilizar recursos materiais da repartição ou pessoal no serviço público.", "C": "recusar-se a atualizar os seus dados cadastrais quando solicitado por terceiros, que não a Administração.", "D": "atuar, como procurador, junto a repartições públicas, salvo quando se tratar de benefícios assistenciais de parentes até segundo grau.", "E": "manter sob sua chefia imediata, em função de confiança, primos."}'::jsonb,'D','Art. 117, XI: é proibido atuar como procurador junto a repartições públicas, salvo em benefícios previdenciários ou assistenciais de parentes até o 2º grau e de cônjuge ou companheiro. Manter sob chefia imediata cônjuge, companheiro ou parente até o 2º grau é proibido; primo é 4º grau, logo (E) está errada.

Gabarito oficial da banca: D.
Atenção: questão correlata — Lei 8.112/1990 (correlata).
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 13× em 5 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 24',2,true,'fcc-trt4-2011',24,'[]'::jsonb,NULL,'Lei 8.112/1990 (correlata)','Art. 117, XI: é proibido atuar como procurador junto a repartições públicas, salvo em benefícios previdenciários ou assistenciais de parentes até o 2º grau e de cônjuge ou companheiro. Manter sob chefia imediata cônjuge, companheiro ou parente até o 2º grau é proibido; primo é 4º grau, logo (E) está errada.'),
('fcc-trt4-2011#25','dad','dad-agentes','No que diz respeito ao vencimento e à remuneração, é certo que,',NULL,'{"A": "o desconto incidente sobre remuneração ou provento restringir-se-á aos casos de imposição legal de natureza administrativa.", "B": "quando o pagamento indevido houver ocorrido no mês anterior ao do processamento da folha, a reposição será feita imediatamente, em uma única parcela.", "C": "não poderá haver, em qualquer hipótese, a consignação em folha de pagamento a favor de terceiros.", "D": "não será passível de qualquer atualização os valores recebidos pelo servidor público em cumprimento de tutela antecipada.", "E": "todas as reposições e indenizações ao erário, em qualquer situação, deverão ser parceladas de ofício, para pagamento até noventa dias."}'::jsonb,'B','Art. 46, §1º: se o pagamento indevido ocorreu no mês anterior ao do processamento da folha, a reposição é feita de imediato, em uma única parcela. Há consignação a favor de terceiros (art. 45) e as reposições em geral são parceladas, com parcela mínima de 10% da remuneração.

Gabarito oficial da banca: B.
Atenção: questão correlata — Lei 8.112/1990 (correlata).
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 13× em 5 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 25',2,true,'fcc-trt4-2011',25,'[]'::jsonb,NULL,'Lei 8.112/1990 (correlata)','Art. 46, §1º: se o pagamento indevido ocorreu no mês anterior ao do processamento da folha, a reposição é feita de imediato, em uma única parcela. Há consignação a favor de terceiros (art. 45) e as reposições em geral são parceladas, com parcela mínima de 10% da remuneração.'),
('fcc-trt4-2011#26','inf','inf-hardware-software','Barramento é um conjunto de linhas de comunicação que permitem a interligação entre os componentes do computador. O barramento USB (Universal Serial Bus) é classificado como um barramento de',NULL,'{"A": "entrada e saída.", "B": "dados.", "C": "endereço.", "D": "cache.", "E": "memória."}'::jsonb,'A','O USB é um barramento de entrada e saída (E/S) para periféricos. Barramentos de dados, endereço e controle são internos, ligando CPU e memória.

Gabarito oficial da banca: A.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 7× em 4 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 26',2,true,'fcc-trt4-2011',26,'[]'::jsonb,NULL,NULL,'O USB é um barramento de entrada e saída (E/S) para periféricos. Barramentos de dados, endereço e controle são internos, ligando CPU e memória.'),
('fcc-trt4-2011#27','inf','inf-hardware-software','Numa rede LAN (Local Area Network), o recurso de hardware mínimo que deverá estar instalado no computador para permitir a comunicação com os demais elementos da rede é',NULL,'{"A": "o teclado.", "B": "o hub.", "C": "o cartão de memória.", "D": "o switch.", "E": "a placa de rede."}'::jsonb,'E','Para o computador se comunicar em uma LAN, o hardware mínimo instalado nele é a placa de rede (NIC). Hub e switch são equipamentos da rede, não do computador.

Gabarito oficial da banca: E.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 7× em 4 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 27',2,true,'fcc-trt4-2011',27,'[]'::jsonb,NULL,NULL,'Para o computador se comunicar em uma LAN, o hardware mínimo instalado nele é a placa de rede (NIC). Hub e switch são equipamentos da rede, não do computador.'),
('fcc-trt4-2011#28','inf','inf-internet-email','A principal finalidade dos navegadores de Internet é comunicar-se com servidores Web para efetuar pedidos de arquivos e processar as respostas recebidas. O principal protocolo utilizado para transferência dos hipertextos é o',NULL,'{"A": "HTML.", "B": "XML.", "C": "IMAP.", "D": "SMTP.", "E": "HTTP."}'::jsonb,'E','O HTTP (HyperText Transfer Protocol) transfere hipertextos entre navegador e servidor. HTML é linguagem de marcação; SMTP e IMAP são protocolos de e-mail.

Gabarito oficial da banca: E.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 13× em 7 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 28',2,true,'fcc-trt4-2011',28,'[]'::jsonb,NULL,NULL,'O HTTP (HyperText Transfer Protocol) transfere hipertextos entre navegador e servidor. HTML é linguagem de marcação; SMTP e IMAP são protocolos de e-mail.'),
('fcc-trt4-2011#29','inf','inf-word','O item Proteger Documento, presente no menu Ferramentas do Microsoft Word 2003 encontra sua correspondência no BrOffice Writer 3.2, no menu',NULL,'{"A": "Editar.", "B": "Exibir.", "C": "Inserir.", "D": "Ferramentas.", "E": "Janela."}'::jsonb,'C','Pelo gabarito oficial, a correspondência no BrOffice Writer 3.2 fica no menu Inserir (Inserir > Seção, com a opção de proteger a seção). Questão antiga de versão: o importante é saber que o Writer protege trechos por meio de seções.

Gabarito oficial da banca: C.
Atenção: questão correlata — BrOffice Writer (correlata).
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 11× em 7 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 29',2,true,'fcc-trt4-2011',29,'[]'::jsonb,NULL,'BrOffice Writer (correlata)','Pelo gabarito oficial, a correspondência no BrOffice Writer 3.2 fica no menu Inserir (Inserir > Seção, com a opção de proteger a seção). Questão antiga de versão: o importante é saber que o Writer protege trechos por meio de seções.'),
('fcc-trt4-2011#30','inf','inf-windows','No Windows XP, a janela Meu Computador pode ser configurada para exibir seus elementos de diversas formas, EXCETO',NULL,'{"A": "Listas.", "B": "Lado a Lado.", "C": "Ícones.", "D": "Conteúdo.", "E": "Detalhes."}'::jsonb,'D','No Windows XP, os modos de exibição eram Miniaturas, Lado a Lado, Ícones, Lista e Detalhes. ''Conteúdo'' surgiu só no Windows 7.

Gabarito oficial da banca: D.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 12× em 7 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 30',2,true,'fcc-trt4-2011',30,'[]'::jsonb,NULL,NULL,'No Windows XP, os modos de exibição eram Miniaturas, Lado a Lado, Ícones, Lista e Detalhes. ''Conteúdo'' surgiu só no Windows 7.'),
('fcc-trt4-2011#31','nap','nap-estrutura-organizacional','A característica básica da departamentalização funcional é',NULL,'{"A": "o agrupamento das atividades e tarefas de acordo com as funções principais desenvolvidas dentro da empresa.", "B": "a diferenciação lógica de acordo com as funções, seguindo o princípio da especialização ocupacional.", "C": "a estabilização de organizações que requerem desempenho constante e repetitivo de tarefas rotineiras.", "D": "o desenvolvimento do foco nas variáveis do ambiente externo.", "E": "a maior formalização da estrutura administrativa levando a uma hierarquia de autoridade com maior número de níveis."}'::jsonb,'B','A departamentalização funcional diferencia as unidades logicamente segundo as funções, aplicando o princípio da especialização ocupacional.

Gabarito oficial da banca: B.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 6× em 6 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 31',2,true,'fcc-trt4-2011',31,'[]'::jsonb,NULL,NULL,'A departamentalização funcional diferencia as unidades logicamente segundo as funções, aplicando o princípio da especialização ocupacional.'),
('fcc-trt4-2011#32','nap','nap-desempenho','Uma gestão adequada do desempenho em uma organização pressupõe que',NULL,'{"A": "os funcionários aceitem punições de acordo com o desempenho de cada um, caso necessário.", "B": "os funcionários já tenham as competências correspondentes aos desafios que lhes serão propostos.", "C": "o gestor deixe clara a razão da sua implantação e determine quais são os resultados esperados.", "D": "todos os que estão envolvidos no processo estejam bem treinados para alcançar as metas propostas.", "E": "a organização estabeleça previamente remunerações adequadas ao melhor desempenho esperado."}'::jsonb,'C','A gestão de desempenho começa com o gestor explicando por que ela existe e quais resultados espera (pactuação de metas e expectativas). Ela não pressupõe punição nem competências já prontas.

Gabarito oficial da banca: C.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 3× em 2 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 32',2,true,'fcc-trt4-2011',32,'[]'::jsonb,NULL,NULL,'A gestão de desempenho começa com o gestor explicando por que ela existe e quais resultados espera (pactuação de metas e expectativas). Ela não pressupõe punição nem competências já prontas.'),
('fcc-trt4-2011#33','nap','nap-processos-projetos','Com relação às melhores práticas de gestão de projetos, considere as afirmativas abaixo: I. Para realizar os projetos é necessário concentrar esforços em projetos menores, que tenham entregas alcançáveis e cujos prazos possam ser cumpridos. II. O gerente de projeto deve se posicionar de forma a que todas as áreas diretamente envolvidas no sucesso do projeto estejam comprometidas e disponíveis na medida da necessidade. III. Não existe um tamanho ideal para a equipe, mas uma boa regra é ter sempre mais de uma pessoa para cada papel ou mais de um papel para cada pessoa. IV. O planejamento deve garantir que as pessoas não estejam envolvidas em mais projetos do que seria racional, o que geraria disputa de recursos entre os projetos. V. Equipes de projeto que já estejam se esforçando para cumprir seus escopos e prazos devem se dedicar às atividades essenciais que agregam valor ao projeto, e a estrutura deve se esforçar para adaptar-se a estas condições. Estão corretas SOMENTE:',NULL,'{"A": "II e IV.", "B": "I, II e IV.", "C": "III, IV e V.", "D": "I, II, IV e V.", "E": "I, II, III e IV."}'::jsonb,'D','Segundo o gabarito oficial, são boas práticas: projetos menores com entregas alcançáveis (I), comprometimento das áreas envolvidas (II), não sobrecarregar as pessoas com projetos demais (IV) e concentrar a equipe nas atividades que agregam valor (V). O item III foi considerado incorreto.

Gabarito oficial da banca: D.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 10× em 5 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 33',2,true,'fcc-trt4-2011',33,'[]'::jsonb,NULL,NULL,'Segundo o gabarito oficial, são boas práticas: projetos menores com entregas alcançáveis (I), comprometimento das áreas envolvidas (II), não sobrecarregar as pessoas com projetos demais (IV) e concentrar a equipe nas atividades que agregam valor (V). O item III foi considerado incorreto.'),
('fcc-trt4-2011#36','nap','nap-qualidade','O Ciclo PDCA tem como objetivo',NULL,'{"A": "a melhoria contínua de processos de gestão.", "B": "a definição dos objetivos estratégicos da organização.", "C": "o aceleramento da qualificação do quadro funcional.", "D": "o aperfeiçoamento do benchmarking da organização.", "E": "a melhoria do ambiente concorrencial da organização."}'::jsonb,'A','O objetivo do PDCA é a melhoria contínua dos processos.

Gabarito oficial da banca: A.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-trt4-2011/prova.pdf','{}'::jsonb,'Tema caiu 6× em 4 das 17 provas analisadas','FCC · TRT-4 (RS) 2011 · Técnico Judiciário – Área Administrativa · Questão 36',2,true,'fcc-trt4-2011',36,'[]'::jsonb,NULL,NULL,'O objetivo do PDCA é a melhoria contínua dos processos.'),
('fcc-sabesp-2018#1','lp','lp-interpretacao','Na entrevista, Mona Suhrbier defende o argumento de que','Língua Portuguesa
Atenção: Considere o texto abaixo para responder às questões de números 1 a 8.
1 A partir de que momento uma obra é, de fato, arte? Mona Suhrbier, etnóloga e especialista em questões ligadas à Amazônia
do Museu de Culturas do Mundo de Frankfurt, explica em entrevista por que trabalhos de mulheres indígenas que vivem em zonas
não urbanas têm dificuldade de achar um lugar nos museus.
2 Qual tipo de arte pode ser classificado como “arte indigena”? Devo mencionar, de início, que aqui no Museu das
Culturas do Mundo não usamos o termo “arte indígena”. O Museu coleciona desde 1975 arte não europeia. Em cada exposição,
indicamos o nome da região de que a arte em questão vem. Mas para responder a sua pergunta com uma pequena provocação: arte
indígena é sempre aquela que não é nacional. É o tipo de arte que os países não querem usar para representá-los no exterior. É o
“folclore”, o “artesanato”. Para este tipo de arte foi criado no século 21 um espaço especial: o Museu do Folclore. Já me perguntei: por
que é que se precisa desse museu? Por que aquilo que é exibido nele não é considerado simplesmente arte?
3 E você encontrou uma resposta a essa pergunta? Quando uma produção deriva de formas de expressão rurais, coloca-se a obra no Museu do Folclore, sobretudo se for feita por mulheres. Mas se a obra for de autoria de um artista urbano, cujo currículo
seja adequado, ou seja, se tiver estudado com “as pessoas certas”, aí sim ele pode iniciar o caminho para que se torne um artista
reconhecido. Na minha opinião, o problema está nesses critérios “ocidentais”. Muitas vezes o próprio material já define: o mundo da
arte aceita com prazer a cerâmica (“sim, poderia ser arte”), enquanto um cesto trançado já é mais difícil.
4 Até que ponto especialistas em arte, socializados em culturas ocidentais, refletem a respeito do fato de que talvez
não possam julgar tradições artísticas que não conhecem? Acredito que as pessoas, inclusive os especialistas em arte, tendem a
julgar como bom aquilo que já conhecem. As pessoas, em sua maioria, não pensam que cresceram em um mundo visual específico.
Esse mundo serve como uma espécie de norma. É mais uma questão sensorial que intelectual. Acho que, entre nós, há muito pouco
autoquestionamento no que concerne ao que nos marcou esteticamente.
(Adaptado de: REKER, Judith. “Arte não europeia: ‘não queremos ser como vocês’”. Disponível em: https://www.goethe.de)','{"A": "as pessoas, quando desenvolvem critérios de apreciação de acordo com a cultura em que estão inseridas, podem apreciar a arte sem opiniões preconcebidas.", "B": "a arte nacional costuma ser marcada pelo folclore, ainda que tal identificação não seja aceita pelos que desejam se pautar em paradigmas europeus.", "C": "a arte indígena, ainda que não seja identificada como arte nacional, deve ter seu lugar de apreciação salvaguardado em instituições como o Museu do Folclore.", "D": "as noções do que seja arte devem libertar-se do modelo europeu, marcado por critérios ditos “ocidentais”, que consideram as outras modalidades artísticas como inferiores.", "E": "o artesanato feito por mulheres, em regiões como a Amazônia, deve ser exibido em centros urbanos, para servir de inspiração a artistas que se dedicam às técnicas universalmente aceitas."}'::jsonb,'D','A entrevistada critica o padrão europeu (''ocidental'') que trata outras artes, como a indígena, como inferiores. Defende libertar a noção de arte desse modelo.

Gabarito oficial da banca: D.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-sabesp-2018/prova.pdf','{}'::jsonb,'Tema caiu 53× em 13 das 17 provas analisadas','FCC · SABESP 2018 · Técnico em Gestão 01 · Questão 1',2,true,'fcc-sabesp-2018',1,'[]'::jsonb,NULL,NULL,'A entrevistada critica o padrão europeu (''ocidental'') que trata outras artes, como a indígena, como inferiores. Defende libertar a noção de arte desse modelo.'),
('fcc-sabesp-2018#2','lp','lp-pontuacao','As frases abaixo referem-se à pontuação do segundo parágrafo do texto. I. Em Mas para responder a sua pergunta com uma pequena provocação: arte indígena..., pode-se acrescentar uma vírgula logo após “Mas” e substituir os dois-pontos por vírgula, sem prejuízo da correção. II. Em ... arte indígena é sempre aquela que não é nacional. É o tipo de arte que..., pode-se substituir o ponto final por dois-pontos, uma vez que se segue uma explicação, fazendo-se as devidas alterações entre maiúsculas e minúsculas. III. Em É o “folclore”, o “artesanato”, a vírgula deve-se à inversão da ordem direta dos elementos da frase, que pode assim ser reescrita: O “folclore” é o “artesanato”. Está correto o que se afirma em','Língua Portuguesa
Atenção: Considere o texto abaixo para responder às questões de números 1 a 8.
1 A partir de que momento uma obra é, de fato, arte? Mona Suhrbier, etnóloga e especialista em questões ligadas à Amazônia
do Museu de Culturas do Mundo de Frankfurt, explica em entrevista por que trabalhos de mulheres indígenas que vivem em zonas
não urbanas têm dificuldade de achar um lugar nos museus.
2 Qual tipo de arte pode ser classificado como “arte indigena”? Devo mencionar, de início, que aqui no Museu das
Culturas do Mundo não usamos o termo “arte indígena”. O Museu coleciona desde 1975 arte não europeia. Em cada exposição,
indicamos o nome da região de que a arte em questão vem. Mas para responder a sua pergunta com uma pequena provocação: arte
indígena é sempre aquela que não é nacional. É o tipo de arte que os países não querem usar para representá-los no exterior. É o
“folclore”, o “artesanato”. Para este tipo de arte foi criado no século 21 um espaço especial: o Museu do Folclore. Já me perguntei: por
que é que se precisa desse museu? Por que aquilo que é exibido nele não é considerado simplesmente arte?
3 E você encontrou uma resposta a essa pergunta? Quando uma produção deriva de formas de expressão rurais, coloca-se a obra no Museu do Folclore, sobretudo se for feita por mulheres. Mas se a obra for de autoria de um artista urbano, cujo currículo
seja adequado, ou seja, se tiver estudado com “as pessoas certas”, aí sim ele pode iniciar o caminho para que se torne um artista
reconhecido. Na minha opinião, o problema está nesses critérios “ocidentais”. Muitas vezes o próprio material já define: o mundo da
arte aceita com prazer a cerâmica (“sim, poderia ser arte”), enquanto um cesto trançado já é mais difícil.
4 Até que ponto especialistas em arte, socializados em culturas ocidentais, refletem a respeito do fato de que talvez
não possam julgar tradições artísticas que não conhecem? Acredito que as pessoas, inclusive os especialistas em arte, tendem a
julgar como bom aquilo que já conhecem. As pessoas, em sua maioria, não pensam que cresceram em um mundo visual específico.
Esse mundo serve como uma espécie de norma. É mais uma questão sensorial que intelectual. Acho que, entre nós, há muito pouco
autoquestionamento no que concerne ao que nos marcou esteticamente.
(Adaptado de: REKER, Judith. “Arte não europeia: ‘não queremos ser como vocês’”. Disponível em: https://www.goethe.de)','{"A": "I e II, apenas.", "B": "I, II e III.", "C": "II, apenas.", "D": "III, apenas.", "E": "I e III, apenas."}'::jsonb,'A','I: a vírgula após ''Mas'' e a troca dos dois-pontos por vírgula mantêm a correção. II: o ponto final pode virar dois-pontos, porque segue uma explicação. III está errada: a vírgula em ''É o folclore, o artesanato'' marca uma enumeração ou aposto, não inversão, e ''O folclore é o artesanato'' muda o sentido.

Gabarito oficial da banca: A.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-sabesp-2018/prova.pdf','{}'::jsonb,'Tema caiu 11× em 9 das 17 provas analisadas','FCC · SABESP 2018 · Técnico em Gestão 01 · Questão 2',2,true,'fcc-sabesp-2018',2,'[]'::jsonb,NULL,NULL,'I: a vírgula após ''Mas'' e a troca dos dois-pontos por vírgula mantêm a correção. II: o ponto final pode virar dois-pontos, porque segue uma explicação. III está errada: a vírgula em ''É o folclore, o artesanato'' marca uma enumeração ou aposto, não inversão, e ''O folclore é o artesanato'' muda o sentido.'),
('fcc-sabesp-2018#3','lp','lp-crase','Quanto à ocorrência de crase, é correto afirmar:','Língua Portuguesa
Atenção: Considere o texto abaixo para responder às questões de números 1 a 8.
1 A partir de que momento uma obra é, de fato, arte? Mona Suhrbier, etnóloga e especialista em questões ligadas à Amazônia
do Museu de Culturas do Mundo de Frankfurt, explica em entrevista por que trabalhos de mulheres indígenas que vivem em zonas
não urbanas têm dificuldade de achar um lugar nos museus.
2 Qual tipo de arte pode ser classificado como “arte indigena”? Devo mencionar, de início, que aqui no Museu das
Culturas do Mundo não usamos o termo “arte indígena”. O Museu coleciona desde 1975 arte não europeia. Em cada exposição,
indicamos o nome da região de que a arte em questão vem. Mas para responder a sua pergunta com uma pequena provocação: arte
indígena é sempre aquela que não é nacional. É o tipo de arte que os países não querem usar para representá-los no exterior. É o
“folclore”, o “artesanato”. Para este tipo de arte foi criado no século 21 um espaço especial: o Museu do Folclore. Já me perguntei: por
que é que se precisa desse museu? Por que aquilo que é exibido nele não é considerado simplesmente arte?
3 E você encontrou uma resposta a essa pergunta? Quando uma produção deriva de formas de expressão rurais, coloca-se a obra no Museu do Folclore, sobretudo se for feita por mulheres. Mas se a obra for de autoria de um artista urbano, cujo currículo
seja adequado, ou seja, se tiver estudado com “as pessoas certas”, aí sim ele pode iniciar o caminho para que se torne um artista
reconhecido. Na minha opinião, o problema está nesses critérios “ocidentais”. Muitas vezes o próprio material já define: o mundo da
arte aceita com prazer a cerâmica (“sim, poderia ser arte”), enquanto um cesto trançado já é mais difícil.
4 Até que ponto especialistas em arte, socializados em culturas ocidentais, refletem a respeito do fato de que talvez
não possam julgar tradições artísticas que não conhecem? Acredito que as pessoas, inclusive os especialistas em arte, tendem a
julgar como bom aquilo que já conhecem. As pessoas, em sua maioria, não pensam que cresceram em um mundo visual específico.
Esse mundo serve como uma espécie de norma. É mais uma questão sensorial que intelectual. Acho que, entre nós, há muito pouco
autoquestionamento no que concerne ao que nos marcou esteticamente.
(Adaptado de: REKER, Judith. “Arte não europeia: ‘não queremos ser como vocês’”. Disponível em: https://www.goethe.de)','{"A": "Em o mundo da arte aceita com prazer <u>a</u> cerâmica (3º parágrafo), pode ser acrescentado o sinal indicativo de crase ao termo sublinhado, uma vez que a regência do verbo “aceitar” o permite.", "B": "Em o mundo da arte <u>aceita</u> com prazer <u>a</u> cerâmica (3º parágrafo), caso o verbo em destaque seja substituído por “prefere”, o termo sublinhado deverá ser também substituído por “à”.", "C": "Em especialista em questões ligadas à Amazônia (1º parágrafo), o sinal de crase pode ser suprimido, uma vez que se trata de uso opcional da preposição “a”.", "D": "Em o nome da região <u>de</u> que a arte em questão <u>vem</u> (2º parágrafo), caso se substitua o verbo em destaque por “advém”, o termo sublinhado terá de ser substituído por “à”.", "E": "Em E você encontrou uma resposta <u>a essa</u> pergunta? (3º parágrafo), pode-se substituir o segmento sublinhado por “à”, do mesmo modo que em para responder <u>a sua</u> pergunta (2º parágrafo)."}'::jsonb,'E','''Resposta a essa pergunta'' pode virar ''resposta à pergunta'' (prep. a + artigo a), assim como ''responder a sua pergunta'' admite crase facultativa antes de possessivo (''à sua''). Erros nas outras: aceitar e preferir são VTD, ''advir de'' não pede ''à'' e ''ligadas à Amazônia'' exige crase.

Gabarito oficial da banca: E.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-sabesp-2018/prova.pdf','{}'::jsonb,'Tema caiu 7× em 7 das 17 provas analisadas','FCC · SABESP 2018 · Técnico em Gestão 01 · Questão 3',2,true,'fcc-sabesp-2018',3,'[]'::jsonb,NULL,NULL,'''Resposta a essa pergunta'' pode virar ''resposta à pergunta'' (prep. a + artigo a), assim como ''responder a sua pergunta'' admite crase facultativa antes de possessivo (''à sua''). Erros nas outras: aceitar e preferir são VTD, ''advir de'' não pede ''à'' e ''ligadas à Amazônia'' exige crase.'),
('fcc-sabesp-2018#4','lp','lp-conectivos','Em <u>enquanto</u> um cesto trançado já é mais difícil (3º parágrafo), mantendo-se, em linhas gerais, o sentido original, o termo sublinhado pode ser substituído por:','Língua Portuguesa
Atenção: Considere o texto abaixo para responder às questões de números 1 a 8.
1 A partir de que momento uma obra é, de fato, arte? Mona Suhrbier, etnóloga e especialista em questões ligadas à Amazônia
do Museu de Culturas do Mundo de Frankfurt, explica em entrevista por que trabalhos de mulheres indígenas que vivem em zonas
não urbanas têm dificuldade de achar um lugar nos museus.
2 Qual tipo de arte pode ser classificado como “arte indigena”? Devo mencionar, de início, que aqui no Museu das
Culturas do Mundo não usamos o termo “arte indígena”. O Museu coleciona desde 1975 arte não europeia. Em cada exposição,
indicamos o nome da região de que a arte em questão vem. Mas para responder a sua pergunta com uma pequena provocação: arte
indígena é sempre aquela que não é nacional. É o tipo de arte que os países não querem usar para representá-los no exterior. É o
“folclore”, o “artesanato”. Para este tipo de arte foi criado no século 21 um espaço especial: o Museu do Folclore. Já me perguntei: por
que é que se precisa desse museu? Por que aquilo que é exibido nele não é considerado simplesmente arte?
3 E você encontrou uma resposta a essa pergunta? Quando uma produção deriva de formas de expressão rurais, coloca-se a obra no Museu do Folclore, sobretudo se for feita por mulheres. Mas se a obra for de autoria de um artista urbano, cujo currículo
seja adequado, ou seja, se tiver estudado com “as pessoas certas”, aí sim ele pode iniciar o caminho para que se torne um artista
reconhecido. Na minha opinião, o problema está nesses critérios “ocidentais”. Muitas vezes o próprio material já define: o mundo da
arte aceita com prazer a cerâmica (“sim, poderia ser arte”), enquanto um cesto trançado já é mais difícil.
4 Até que ponto especialistas em arte, socializados em culturas ocidentais, refletem a respeito do fato de que talvez
não possam julgar tradições artísticas que não conhecem? Acredito que as pessoas, inclusive os especialistas em arte, tendem a
julgar como bom aquilo que já conhecem. As pessoas, em sua maioria, não pensam que cresceram em um mundo visual específico.
Esse mundo serve como uma espécie de norma. É mais uma questão sensorial que intelectual. Acho que, entre nós, há muito pouco
autoquestionamento no que concerne ao que nos marcou esteticamente.
(Adaptado de: REKER, Judith. “Arte não europeia: ‘não queremos ser como vocês’”. Disponível em: https://www.goethe.de)','{"A": "portanto", "B": "concomitantemente", "C": "ao passo que", "D": "ao mesmo tempo em que", "E": "ainda que"}'::jsonb,'C','No trecho, ''enquanto'' contrapõe duas situações (um objeto é aceito, um cesto trançado já é mais difícil). O equivalente é ''ao passo que'' (contraste). ''Concomitantemente'' indica simultaneidade, e ''ainda que'', concessão.

Gabarito oficial da banca: C.
Prova original (cópia arquivada): https://github.com/guimirango/cetesb/blob/claude/relaxed-edison-2e27c1/seed/provas-reais/arquivos/fcc-sabesp-2018/prova.pdf','{}'::jsonb,'Tema caiu 19× em 10 das 17 provas analisadas','FCC · SABESP 2018 · Técnico em Gestão 01 · Questão 4',2,true,'fcc-sabesp-2018',4,'[]'::jsonb,NULL,NULL,'No trecho, ''enquanto'' contrapõe duas situações (um objeto é aceito, um cesto trançado já é mais difícil). O equivalente é ''ao passo que'' (contraste). ''Concomitantemente'' indica simultaneidade, e ''ainda que'', concessão.')
ON CONFLICT (id) DO UPDATE SET subject_id=EXCLUDED.subject_id,topic_id=EXCLUDED.topic_id,statement=EXCLUDED.statement,support_text=EXCLUDED.support_text,options=EXCLUDED.options,correct=EXCLUDED.correct,explanation=EXCLUDED.explanation,wrong_explanations=EXCLUDED.wrong_explanations,badge=EXCLUDED.badge,source_label=EXCLUDED.source_label,difficulty=EXCLUDED.difficulty,is_real=EXCLUDED.is_real,exam_id=EXCLUDED.exam_id,question_number=EXCLUDED.question_number,also_in=EXCLUDED.also_in,adapted_note=EXCLUDED.adapted_note,correlated_note=EXCLUDED.correlated_note,comment=EXCLUDED.comment;