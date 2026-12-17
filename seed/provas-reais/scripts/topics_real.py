# Conteúdo da aba Estudos reescrito a partir das 421 questões reais.
# Cada tópico: "how" = como a banca cobrou (texto corrido); "fp" = lista (ponto, [ids de questões reais]).
T = {}
def t(tid, how, fp): T[tid] = (how, fp)

# ---------------- LÍNGUA PORTUGUESA ----------------
t('lp-interpretacao', "É o assunto que mais cai: 51 questões em 12 das 16 provas. A banca dá um texto (crônica, poema, notícia, artigo, fábula) e pergunta o sentido global, a intenção do autor, o gênero e o tom (nostálgico, irônico, amargurado). Também pede o que se pode concluir. Os erros das alternativas são extrapolar ('sempre', 'único', 'jamais') ou inverter o que o texto diz.", [
 ("Identificar o sentimento ou atitude do eu lírico/narrador (nostálgico, amargurado, ardiloso)", ['fcc-trt4-2022#2','fcc-manausprev-2021#1','fcc-manausprev-2021#12']),
 ("Reconhecer o gênero pelo formato e finalidade (notícia x artigo de opinião x crônica)", ['fcc-cremesp-2016#1','fcc-cremesp-2016#13']),
 ("Achar onde o texto se dirige ao leitor: imperativo, 'você', 'vós'", ['fcc-trt4-2022#3','fcc-manausprev-2021#2']),
 ("Moral ou ideia central de fábulas e textos argumentativos", ['fcc-manausprev-2021#11','fcc-trt4-2015#1','fcc-sabesp-2018#1']),
 ("Fato x opinião (juízo de valor) e relação de causa e consequência no texto", ['fcc-metro-2014-aa#12','fcc-metro-2014-aa#11','fcc-bb-2013#10']),
 ("Desconfiar de alternativas absolutas ou que trazem dado que não está no texto", ['fcc-trt4-2011#1','fcc-bb-2013#9','vunesp-cetesb-2009#2']),
])
t('lp-conectivos', "17 questões em 9 provas. A banca destaca um conectivo e pede o valor (causa, concessão, condição, consequência, proporção, conformidade) ou um substituto de mesmo valor. A pegadinha é trocar por uma palavra de valor parecido, mas diferente: 'conquanto' x 'contanto que', 'a menos que' x 'uma vez que'.", [
 ("Concessivas: embora = conquanto = ainda que = apesar de (com subjuntivo)", ['fcc-trt4-2022#4','fcc-bb-2013#15','fcc-metro-2014-aa#10']),
 ("Causais: visto que, uma vez que, já que, como (no início da frase)", ['fcc-manausprev-2021#14','fcc-metro-2014-aa#8','vunesp-cetesb-2013#9']),
 ("Condicionais: se, a menos que = a não ser que, contanto que", ['fcc-manausprev-2021#15','fcc-cremesp-2016#6']),
 ("Consecutivas e conclusivas: tão… que, de tal forma que, portanto", ['fcc-metro-2014-aa#2','vunesp-cetesb-2013-esc#20','fcc-cremesp-2016#9']),
 ("Proporção (à medida que), contraste (ao passo que, enquanto) e conformidade (de acordo com)", ['vunesp-cetesb-2009#7','fcc-sabesp-2018#4','vunesp-cetesb-2009#5']),
])
t('lp-semantica', "16 questões em 7 provas. A banca pede o sinônimo de uma palavra no contexto ('consubstancial' = intrínseca, 'onírico' = de sonho, 'viabilizar' = tornar exequível) ou o antônimo. Também pede figuras de linguagem: paradoxo, personificação, metáfora e expressão coloquial.", [
 ("Sinônimo pelo contexto, não pelo dicionário: teste a troca na frase", ['fcc-trt4-2022#9','fcc-inss-2012#10','fcc-cremesp-2016#5','vunesp-cetesb-2009#16']),
 ("Antônimos (concreto x abstrato, complexo x simples, deteriorado x conservado)", ['fcc-trt4-2022#8','vunesp-cetesb-2013#8','vunesp-cetesb-2009#4']),
 ("Figuras: paradoxo ('ilustres desconhecidos'), personificação, metáfora", ['fcc-trt4-2022#5','fcc-manausprev-2021#3','vunesp-cetesb-2013#14']),
 ("Linguagem coloquial e expressões idiomáticas ('entregar os pontos')", ['fcc-manausprev-2021#4']),
])
t('lp-reescrita', "15 questões em 6 provas. A banca pede a frase 'clara e correta' ou a reescrita que mantém sentido e correção. Cada alternativa costuma ter um erro de concordância, regência, crase, colocação pronominal ou grafia ('extirpe', 'disfrutando', 'Quizeram'). Também pede juntar várias frases num único período bem conectado.", [
 ("Caçar o erro em cada alternativa: concordância, regência, crase, pronome, grafia", ['fcc-cremesp-2016#15','fcc-trt4-2011#11','fcc-trt4-2011#12']),
 ("Reescrita que mantém o sentido: não pode inverter a ideia (refratários = que se opunham)", ['fcc-bb-2013#6','fcc-bb-2013#13','fcc-metro-2014-aa#4']),
 ("Juntar frases em um período com orações adjetivas e conectivos coerentes", ['fcc-trt4-2015#12','fcc-sabesp-2018#6']),
 ("Linguagem formal: uniformidade de tratamento e nada de oblíquo no início da frase", ['fcc-cremesp-2016#11']),
 ("'Em função de o Catar viver': não contrair preposição com sujeito de infinitivo", ['fcc-trt4-2011#3']),
])
t('lp-pontuacao', "10 questões em 8 provas. A banca pergunta se uma vírgula pode ser retirada ou trocada, se travessões, parênteses ou dois-pontos podem substituir vírgulas e qual frase está bem pontuada. A regra que mais elimina alternativas é a vírgula proibida entre sujeito e verbo e entre verbo e complemento.", [
 ("Nunca separar sujeito de verbo nem verbo de complemento com vírgula", ['vunesp-cetesb-2009#8','fcc-trt4-2011#9','fcc-manausprev-2021#10']),
 ("Intercalações: vírgulas, travessões e parênteses se equivalem e vão aos pares", ['fcc-trt4-2011#8','fcc-bb-2013#5','fcc-metro-2014-aa#7']),
 ("Vocativo sempre isolado por vírgula", ['fcc-cremesp-2016#10']),
 ("Dois-pontos antes de enumeração, explicação ou citação; troca por ponto final ou 'que'", ['fcc-sabesp-2018#2','fcc-metro-2014-aa#15']),
])
t('lp-morfossintaxe', "9 questões em 6 provas. A banca pede a função sintática de um termo (sujeito oracional, objeto direto pleonástico, complemento nominal) ou a classe de uma palavra ('mais' advérbio, 'depois' advérbio de tempo). Costuma pedir a mesma função em outra frase.", [
 ("Sujeito oracional ('[insistir na recusa] seria indelicado') e oração substantiva objetiva direta", ['fcc-trt4-2022#14','fcc-sabesp-2018#12']),
 ("Objeto direto x indireto; objeto direto pleonástico ('Esta escada, eu a subia')", ['fcc-inss-2012#11','fcc-manausprev-2021#5']),
 ("Complemento nominal (nome derivado de verbo + 'de': 'fornecedora de alimentos')", ['fcc-trt4-2015#10']),
 ("Classe de palavras: advérbios de tempo, substantivo x adjetivo", ['fcc-manausprev-2021#9','vunesp-cetesb-2013#6','fcc-trt4-2022#1']),
])
t('lp-pronomes', "9 questões em 7 provas. O mais cobrado é o referente: a que termo o pronome se refere ('o', 'lhe', 'isso', 'cujo', 'que'). Também cai substituir um complemento por pronome ('transmitir-lhes', 'o emociona') e colocação pronominal ('Não se aceitou', 'para eu fazer').", [
 ("Referente de pronomes: leia a frase trocando o pronome pelo termo", ['fcc-trt4-2022#12','fcc-manausprev-2021#13','fcc-sabesp-2018#8','fcc-metro-2014-aa#5']),
 ("Demonstrativo 'isso' resume uma ideia anterior", ['fcc-bb-2013#3']),
 ("Substituição: OD → o/a/os/as; OI → lhe/lhes", ['vunesp-cetesb-2009#10','vunesp-cetesb-2013#16']),
 ("Colocação: negação, 'que' e advérbios atraem (próclise); 'para eu' + infinitivo", ['vunesp-cetesb-2009#19']),
])
t('lp-concordancia', "8 questões em 5 provas. O mais cobrado é o sujeito posposto ('acontecem coisas', 'está o escultor'), seguido de haver impessoal, voz passiva e núcleo distante do verbo ('trabalhos de mulheres… têm').", [
 ("Sujeito depois do verbo também manda na concordância", ['fcc-trt4-2022#13','fcc-inss-2012#14']),
 ("Núcleo do sujeito distante do verbo: ache o núcleo", ['fcc-sabesp-2018#5','fcc-metro-2014-aa#6']),
 ("Haver = existir e fazer (tempo) são impessoais: 'havia riscos', 'faz dez anos'", ['vunesp-cetesb-2013#10','fcc-inss-2012#14']),
 ("Passiva sintética e analítica: 'buscam-se soluções', 'histórias são disseminadas'", ['fcc-metro-2014-aa#20','vunesp-cetesb-2013#13']),
])
t('lp-regencia', "8 questões em 6 provas. A banca cobra quase sempre a preposição antes do pronome relativo: 'a quem', 'por quem', 'com o qual', 'a que'. Também cobra regência de lembrar/recordar e regência nominal (vontade de, potencial para).", [
 ("Preposição antes do relativo vem da regência do verbo seguinte: 'fazer justiça a' → 'a quem'", ['fcc-inss-2012#13','fcc-metro-2014-aa#18','fcc-sabesp-2018#15','vunesp-cetesb-2009#13']),
 ("Lembrar-se DE algo = recordar algo (sem preposição)", ['vunesp-cetesb-2013-esc#19']),
 ("Regência nominal e locuções prepositivas ('ao lado de', 'vontade de')", ['fcc-metro-2014-aa#17','vunesp-cetesb-2013-esc#21']),
 ("Haver = existir é transitivo direto", ['fcc-trt4-2015#7']),
])
t('lp-tempos-modos', "8 questões em 7 provas. A banca pede a correlação 'se + imperfeito do subjuntivo → futuro do pretérito', identificação de tempo (imperfeito, mais-que-perfeito) e conjugação de verbos irregulares (mantivesse, quiser, puser, anseiam).", [
 ("Correlação hipotética: se mantivesse… seria; se comessem… se surpreenderiam", ['fcc-cremesp-2016#8','fcc-sabesp-2018#14']),
 ("Mais-que-perfeito (pedira) = passado anterior a outro passado", ['fcc-trt4-2022#10']),
 ("Identificar o pretérito imperfeito (descortinavam, conciliava, eram)", ['fcc-manausprev-2021#6','fcc-metro-2014-aa#13']),
 ("Irregulares no subjuntivo: quiser, puser, mantivermos, virmos; ansiar → anseiam", ['vunesp-cetesb-2009#20','vunesp-cetesb-2009#9','fcc-trt4-2011#10']),
])
t('lp-crase', "7 questões em 7 provas: cai em quase toda prova, uma por vez. O formato típico é preencher lacunas 'a/à/há' ou dizer onde o acento é correto.", [
 ("Crase = preposição 'a' + artigo 'a': troque por masculino ('ao')", ['fcc-trt4-2015#11','fcc-metro-2014-aa#9']),
 ("Sem crase antes de verbo, 'uma', 'quem', 'alguém', pronomes indefinidos e demonstrativos 'esta/essa'", ['fcc-trt4-2022#15','vunesp-cetesb-2009#18']),
 ("Locuções femininas levam crase: às vezes, em meio à", ['vunesp-cetesb-2009#18','fcc-inss-2012#12']),
 ("Nomes de lugar: 'vim da' → 'vou à' (à Nigéria)", ['vunesp-cetesb-2013#18']),
 ("Crase facultativa antes de possessivo", ['fcc-sabesp-2018#3']),
])
t('lp-vozes-verbais', "6 questões em 6 provas. A banca pede a transposição ativa ↔ passiva mantendo o tempo verbal ('convidou' → 'foram convidados'; 'indicava as músicas' → 'eram indicadas') e o reconhecimento de passiva sintética.", [
 ("Na transposição, o tempo do verbo se mantém no auxiliar 'ser'", ['fcc-trt4-2022#7','fcc-metro-2014-aa#3','fcc-sabesp-2018#11']),
 ("Só verbo transitivo direto vai para a passiva", ['fcc-trt4-2015#3']),
 ("Passiva sintética: VTD + se + sujeito ('fabricaram-se automóveis')", ['fcc-manausprev-2021#8','fcc-cremesp-2016#7']),
])
t('lp-discurso', "3 questões em 2 provas (TRT-4 2022 e Manausprev 2021). A banca pede para reconhecer o discurso indireto livre e passar do direto para o indireto, mudando tempo verbal e advérbios.", [
 ("Indireto livre: fala ou pensamento do personagem sem travessão nem verbo de elocução", ['fcc-trt4-2022#6']),
 ("Direto → indireto: é → era; posso → podia; comprei → tinha comprado; aqui → lá", ['fcc-trt4-2022#11','fcc-manausprev-2021#7']),
])

# ---------------- MATEMÁTICA E RL ----------------
t('mat-porcentagem', "É o assunto de matemática que mais cai: 20 questões em 10 provas. Problemas com aumentos e descontos sucessivos, porcentagem de parte do total, juros simples e compostos, preço de venda com impostos e lucro. A pegadinha clássica é somar percentuais sucessivos (20% + 10% + 5% não é 35%).", [
 ("Aumentos e descontos sucessivos: multiplique os fatores (1,20 × 1,10 × 1,05)", ['fcc-sabesp-2018#18','fcc-bb-2013#25','fcc-sabesp-2018#21']),
 ("Porcentagem de uma parte do total (10% de economia em 60% dos custos = 6%)", ['fcc-cremesp-2016#19','vunesp-cetesb-2009#21','fcc-trt4-2011#15']),
 ("Juros simples: J = C·i·t", ['vunesp-cetesb-2009#24','vunesp-cetesb-2013#22','fcc-trt4-2011#18']),
 ("Juros compostos: (1 + i)^n", ['fcc-cremesp-2016#20']),
 ("Preço de venda com percentuais sobre o próprio preço (0,7P = custo)", ['fcc-metro-2014-aa#27','fcc-trt4-2015#14']),
])
t('mat-equacoes', "15 questões em 9 provas. São problemas em texto que viram equação de 1º grau ou sistema com duas incógnitas (carros e caminhonetes, pães e preços), às vezes de 2º grau (n(n + 2) = 48).", [
 ("Traduzir o texto em equação: defina a incógnita antes de tudo", ['fcc-trt4-2022#17','vunesp-cetesb-2013-esc#34','vunesp-cetesb-2013-esc#31']),
 ("Sistemas 2×2 por adição ou substituição", ['fcc-trt4-2022#19','vunesp-cetesb-2009#26','fcc-bb-2013#21']),
 ("Equação de 2º grau em problema (produto ou raiz)", ['fcc-trt4-2011#20','vunesp-cetesb-2013-esc#35']),
 ("Problemas com horários e intervalos de tempo (base 60)", ['fcc-trt4-2015#20','fcc-trt4-2011#19']),
])
t('mat-operacoes-racionais', "14 questões em 9 provas. Contas com frações e decimais, fração do restante, divisão por decimal pequeno (1/0,00125), comparação de números negativos e frações.", [
 ("Fração do restante: multiplique as frações que sobram", ['vunesp-cetesb-2013-esc#46','fcc-metro-2014-aa#29']),
 ("Decimais: divisão por número pequeno = multiplicar pelo inverso", ['fcc-trt4-2011#13','fcc-sabesp-2018#20']),
 ("Operações com negativos e frações; maior e menor valor de expressões", ['fcc-metro-2014-aa#23','fcc-metro-2014-aa#24','fcc-metro-2014-aa#22']),
 ("Contas do dia a dia (troco, consumo, horários)", ['vunesp-cetesb-2013#19','vunesp-cetesb-2009#30','fcc-manausprev-2021#18']),
])
t('mat-razao-proporcao', "13 questões em 8 provas. O mais cobrado é a divisão proporcional (direta e inversa: herança, prêmios, cotas) e a razão entre grandezas.", [
 ("Divisão diretamente proporcional: some as partes e ache a constante", ['fcc-trt4-2011#17','fcc-bb-2013#24','fcc-cremesp-2016#18']),
 ("Divisão inversamente proporcional: use os inversos (1/30 : 1/45 = 3 : 2)", ['fcc-trt4-2011#16']),
 ("Razão e proporção em problemas (engrenagens, misturas, frações de grupos)", ['fcc-metro-2014-aa#28','vunesp-cetesb-2013-esc#29','vunesp-cetesb-2013#20']),
 ("Divisão proporcional por critério inventado (vogais do nome, letras numeradas)", ['fcc-manausprev-2021#19','fcc-metro-2014-aa#32']),
])
t('mat-medidas', "8 questões em 3 provas: Metrô 2014 Almoxarifado, Metrô 2014 Agente Adm. e CETESB 2013. Conversões de unidades (t, kg, m³, L, mL, cm³), prefixos do SI, graus, minutos e segundos, e intervalos de horário.", [
 ("1 m³ = 1.000 L; 1 mL = 1 cm³; 1 t = 1.000 kg", ['fcc-metro-2014-almx#51','vunesp-cetesb-2013#24','fcc-metro-2014-almx#45']),
 ("Prefixos e unidades de base do SI (quilo = 10³, centi = 10⁻²)", ['fcc-metro-2014-almx#46','fcc-metro-2014-almx#47']),
 ("Base 60: horas/minutos e graus/minutos/segundos", ['fcc-metro-2014-aa#21','fcc-metro-2014-almx#50']),
])
t('mat-mmc-mdc', "6 questões em 5 provas. MMC quando os eventos se repetem e coincidem; MDC quando se divide em partes iguais do maior tamanho possível.", [
 ("Eventos periódicos que coincidem → MMC", ['fcc-cremesp-2016#16','vunesp-cetesb-2013-esc#26']),
 ("Maior pedaço ou quadrado sem sobra → MDC", ['vunesp-cetesb-2013-esc#27','vunesp-cetesb-2009#23']),
 ("Restos da divisão e divisibilidade", ['fcc-bb-2013#18','fcc-sabesp-2018#19']),
])
t('mat-tabelas-graficos', "5 questões em 5 provas. Leitura de tabela com cálculo de média (inclusive achar o valor que falta para dar certa média) e totais.", [
 ("Média: soma = média × quantidade; ache o valor que falta", ['fcc-manausprev-2021#17','fcc-metro-2014-aa#35']),
 ("Ler tabela e calcular totais e diferenças", ['fcc-bb-2013#22','vunesp-cetesb-2013#26','vunesp-cetesb-2009#27']),
])
t('mat-regra-tres', "4 questões em 4 provas. Regra de três simples e composta (máquinas × horas × produção; pessoas × consumo).", [
 ("Simples: ache a taxa unitária (por hora, por pessoa)", ['fcc-sabesp-2018#22','fcc-trt4-2015#15','vunesp-cetesb-2009#22']),
 ("Composta: verifique se cada grandeza é direta ou inversa", ['vunesp-cetesb-2013#27']),
])
t('rl-logica-argumentacao', "14 questões em 6 provas. As FCC adoram problemas de associação e ordenação (quem é mais velho, quem senta onde) e de verdade ou mentira. Também caem negação de 'todo' com De Morgan, contrapositiva e modus tollens, e contagem.", [
 ("Negação: 'Todo A é B e C' → 'Algum A não é B ou não é C'", ['fcc-metro-2014-aa#30']),
 ("Condicional: contrapositiva (p → q ≡ ~q → ~p) e modus tollens", ['fcc-metro-2014-aa#36','fcc-cremesp-2016#30']),
 ("Ordenação e associação: monte tabela e teste hipóteses", ['fcc-trt4-2022#18','fcc-trt4-2015#17','fcc-trt4-2015#18','fcc-inss-2012#15']),
 ("Posições (norte/leste, cadeiras em círculo)", ['fcc-metro-2014-aa#34','fcc-metro-2014-aa#40']),
 ("Contagem e probabilidade simples", ['fcc-trt4-2015#13','fcc-cremesp-2016#27','fcc-manausprev-2021#16']),
])
t('rl-sequencias', "5 questões em 4 provas. Sequências numéricas com padrão alternado, ciclos (posição = resto da divisão pelo período) e figuras.", [
 ("Ciclos: posição = resto da divisão pelo tamanho do ciclo", ['fcc-trt4-2015#19','vunesp-cetesb-2013-esc#43']),
 ("Padrão alternado (×−4, ÷−2…)", ['fcc-metro-2014-aa#38']),
 ("Padrão com divisibilidade e figuras (cubos)", ['fcc-metro-2014-aa#37','fcc-trt4-2022#16']),
])
t('rl-diagramas', "1 questão em 1 prova (Metrô 2014: medalhas). Monte o diagrama começando pela interseção.", [
 ("Começar pela interseção e subtrair das regiões", ['fcc-metro-2014-aa#31']),
 ("n(A ∪ B) = n(A) + n(B) − n(A ∩ B)", []),
])

# ---------------- INFORMÁTICA ----------------
t('inf-windows', "11 questões em 6 provas. Atalhos (Ctrl+Z, Alt+F4, Ctrl+Alt+Del), copiar x mover ao arrastar, Painel de Controle e configurações, prompt de comando. As provas antigas usavam Windows 7/XP; o edital 2026 cobra Windows 11, então estude os mesmos conceitos na versão nova.", [
 ("Arrastar: mesma unidade = mover; unidades diferentes = copiar", ['fcc-trt4-2015#27']),
 ("Atalhos: Ctrl+Z desfaz, Alt+F4 fecha a janela, Ctrl+Shift+Esc abre o Gerenciador de Tarefas", ['fcc-sabesp-2018#23','fcc-cremesp-2016#44','fcc-sabesp-2018#24']),
 ("Programas que iniciam com o Windows, desinstalar programas, configurações de som", ['fcc-cremesp-2016#46','fcc-bb-2013#52','fcc-cremesp-2016#35']),
 ("Área de transferência (Win+V no Windows 11) e modos de exibição do Explorador", ['vunesp-cetesb-2013#29','fcc-trt4-2011#30']),
 ("Prompt: cd \\ e md; dual boot exige partições", ['fcc-cremesp-2016#36','fcc-trt4-2015#30']),
])
t('inf-word', "11 questões em 7 provas. Onde fica cada comando (guia Início: grupos Fonte e Parágrafo; guia Revisão: Controlar Alterações; guia Inserir: Hiperlink) e atalhos em português (Ctrl+J justificar, Ctrl+K hiperlink).", [
 ("Guia Página Inicial: grupo Fonte (negrito, sobrescrito) x grupo Parágrafo (alinhamento, espaçamento)", ['fcc-bb-2013#49','fcc-cremesp-2016#42','fcc-cremesp-2016#38']),
 ("Revisão > Controlar Alterações", ['fcc-sabesp-2018#25']),
 ("Inserir > Hiperlink (Ctrl+K)", ['fcc-cremesp-2016#37']),
 ("AutoCorreção x AutoFormatação ao digitar; Modo de Leitura; contagem de palavras", ['vunesp-cetesb-2009#32','fcc-trt4-2015#28','fcc-trt4-2015#29']),
])
t('inf-internet-email', "11 questões em 6 provas. Configurações e privacidade do navegador (chrome://settings, bloqueador de pop-ups, excluir histórico), protocolos (HTTP/HTTPS), intranet, Cco e cota de e-mail.", [
 ("Configurações do navegador: chrome://settings, histórico, pop-ups, impressão", ['fcc-trt4-2015#26','fcc-cremesp-2016#43','vunesp-cetesb-2013#42','fcc-bb-2013#51']),
 ("HTTP x HTTPS, certificado digital e cadeado", ['fcc-trt4-2011#28','vunesp-cetesb-2013#36']),
 ("Intranet usa as mesmas tecnologias da internet, mas é restrita", ['fcc-cremesp-2016#45']),
 ("E-mail: Cco, encaminhar, liberar espaço da caixa", ['fcc-cremesp-2016#48','fcc-inss-2012#18']),
])
t('inf-hardware-software', "7 questões em 4 provas. Componentes (processador em GHz, SSD x HD, ROM/BIOS), barramentos (USB), rede (placa de rede, topologia estrela) e Bluetooth.", [
 ("Processador (GHz), memória e armazenamento: SSD é mais rápido que HD", ['fcc-bb-2013#53','fcc-cremesp-2016#41','fcc-cremesp-2016#47']),
 ("USB = barramento de E/S; placa de rede = hardware mínimo para LAN", ['fcc-trt4-2011#26','fcc-trt4-2011#27']),
 ("Topologia estrela e Bluetooth", ['fcc-inss-2012#19','fcc-cremesp-2016#32']),
])
t('inf-seguranca', "6 questões em 3 provas. LGPD (direitos do titular, bloqueio x eliminação), senha forte, princípios (não repúdio), logs e backup em nuvem. O edital 2026 dá destaque a phishing, malware e engenharia social; estude esses temas também.", [
 ("LGPD: direitos do titular (art. 18) e conceitos (bloqueio, eliminação, anonimização)", ['fcc-trt4-2022#29','fcc-trt4-2022#28']),
 ("Senha forte; não repúdio (irretratabilidade) x autenticidade x integridade", ['vunesp-cetesb-2013#37','vunesp-cetesb-2013#38']),
 ("Logs e backup em nuvem", ['fcc-cremesp-2016#31','fcc-cremesp-2016#34']),
 ("Edital 2026: phishing, engenharia social, malware e autenticação em dois fatores", []),
])
t('inf-excel', "5 questões em 3 provas. Funções (MOD, média ponderada com SOMARPRODUTO), formatação condicional e quebra de texto. O edital 2026 cobra Excel 2024: estude também PROCV/PROCX e CONT.SE.", [
 ("Funções: =MOD, =SOMARPRODUTO()/SOMA() (média ponderada)", ['fcc-bb-2013#17','fcc-bb-2013#50']),
 ("Formatação condicional e Formatar Células (Ctrl+1) > quebrar texto", ['fcc-sabesp-2018#26','fcc-sabesp-2018#27']),
 ("Referências relativas e absolutas ($A$1), SE, CONT.SE, PROCV", []),
])
t('inf-powerpoint', "1 questão em 1 prova (CETESB 2009, versão antiga). O edital 2026 cobra PowerPoint 2024: estude guia Design, transições x animações e Slide Mestre.", [
 ("Guia Design: temas, variantes e cores", ['vunesp-cetesb-2009#39']),
 ("F5 inicia do começo; Shift+F5 inicia do slide atual", []),
 ("Transição (entre slides) x animação (objetos); Slide Mestre", []),
])
t('inf-nuvem-colaboracao', "1 questão em 1 prova (compactação de arquivos). Nuvem e colaboração (OneDrive, Google Drive, Teams, Meet) são novidade no edital 2026 e não caíram nas provas analisadas: estude o básico.", [
 ("Compactar arquivos (.zip)", ['fcc-cremesp-2016#49']),
 ("Permissões de compartilhamento (ver, comentar, editar) e histórico de versões", []),
 ("Teams (equipes, canais, chats) e Meet (reuniões por link)", []),
])
t('inf-ia', "Não caiu em nenhuma das 16 provas: é novidade do edital 2026. Estude o básico pelo edital: conceitos, uso responsável, privacidade e limitações (alucinação).", [])

# ---------------- NOÇÕES DE ADMINISTRAÇÃO PÚBLICA ----------------
t('nap-processos-projetos', "10 questões em 5 provas. É o tema de administração que mais cai. Projeto (temporário, único, EAP/WBS, escopo pelo PMBOK) e processo (entradas → saídas, processos finalísticos x de apoio, ERP, maturidade).", [
 ("Projeto: temporário e único, com objetivo definido (PMI)", ['fcc-sabesp-2018#48','fcc-sabesp-2018#47']),
 ("EAP/WBS e gerenciamento do escopo", ['fcc-trt4-2015#34','fcc-manausprev-2021#30']),
 ("Processo: entradas → atividades → saídas de valor ao cliente; processos finalísticos", ['fcc-sabesp-2018#46','fcc-trt4-2015#33']),
 ("ERP integra processos; O&M racionaliza rotinas", ['fcc-manausprev-2021#35','vunesp-cetesb-2013-sec#43']),
])
t('nap-qualidade', "6 questões em 4 provas. O PDCA caiu 4 vezes (definição, objetivo de melhoria contínua, Deming). Também caíram critérios de excelência da FNQ e ISO 14000.", [
 ("PDCA: Plan, Do, Check, Act; melhoria contínua; roda de Deming", ['fcc-trt4-2022#33','fcc-trt4-2022#36','fcc-trt4-2015#36','fcc-trt4-2011#36']),
 ("Modelo de Excelência da Gestão (FNQ)", ['fcc-trt4-2015#31']),
 ("ISO 14000 = gestão ambiental (relevante para a CETESB)", ['fcc-sabesp-2018#37']),
])
t('nap-estrutura-organizacional', "5 questões em 5 provas. Departamentalização funcional (caiu 2×), divisão horizontal x vertical, estrutura divisional e níveis hierárquicos.", [
 ("Departamentalização funcional: agrupa por especialidade", ['fcc-trt4-2015#35','fcc-trt4-2011#31']),
 ("Divisão horizontal (departamentos) x vertical (níveis hierárquicos)", ['fcc-trt4-2022#35','vunesp-cetesb-2009#42']),
 ("Estrutura divisional (Sloan/GM): divisões autônomas com lucro próprio", ['fcc-sabesp-2018#36']),
])
t('nap-motivacao-lideranca', "3 questões em 1 prova (Manausprev 2021): sistemas de Likert, expectância de Vroom e Teoria X de McGregor. Estude também Maslow e Herzberg, clássicos da FCC.", [
 ("Likert: 4 sistemas (autoritário-coercitivo → participativo)", ['fcc-manausprev-2021#26']),
 ("Vroom: expectância, instrumentalidade e valência", ['fcc-manausprev-2021#28']),
 ("McGregor: Teoria X (controle) x Y (autonomia)", ['fcc-manausprev-2021#39']),
 ("Maslow e Herzberg (higiênicos x motivacionais)", []),
])
t('nap-desempenho', "3 questões em 2 provas. Avaliação 360°, erros do avaliador (efeito halo) e etapas da gestão de desempenho.", [
 ("Avaliação 360°: todos que interagem com o avaliado + autoavaliação", ['fcc-manausprev-2021#24']),
 ("Efeito halo e outros vieses do avaliador", ['fcc-manausprev-2021#37']),
 ("Começa pela pactuação de metas e expectativas", ['fcc-trt4-2011#32']),
])
t('nap-gestao-publica-privada', "2 questões em 2 provas: eficiência x eficácia (SABESP 2018) e responsabilidade social (TRT-4 2022).", [
 ("Eficácia (atingir objetivos) x eficiência (uso dos recursos) x efetividade (impacto)", ['fcc-sabesp-2018#31']),
 ("Responsabilidade social no planejamento", ['fcc-trt4-2022#31']),
 ("Modelos patrimonialista, burocrático e gerencial", []),
])
t('nap-planejamento-niveis', "2 questões em 2 provas: diagnóstico SWOT e missão.", [
 ("Planejamento estratégico parte do diagnóstico interno e externo (SWOT)", ['fcc-trt4-2022#32']),
 ("Missão = razão de ser; orienta o longo prazo", ['fcc-trt4-2015#32']),
 ("Estratégico (longo prazo, cúpula) x tático (médio, departamentos) x operacional (curto, tarefas)", []),
])
t('nap-principios', "1 questão em 1 prova (TRT-4 2022): os princípios do art. 37 da CF (LIMPE). A pegadinha foi trocar 'eficiência' por 'eficácia'.", [
 ("LIMPE: legalidade, impessoalidade, moralidade, publicidade, eficiência", ['fcc-trt4-2022#34']),
])
t('nap-decisao', "1 questão em 1 prova (Manausprev 2021): estilos de decisão do líder.", [
 ("Decisão consultiva: o líder ouve a equipe, mas decide sozinho", ['fcc-manausprev-2021#31']),
 ("Decisões programadas x não programadas", []),
])
t('nap-processo-organizacional', "Não caiu nas 16 provas como tópico isolado, mas está no edital. Estude o PODC (planejar, organizar, dirigir, controlar).", [])
t('nap-teorias-organizacoes', "Não caiu em NAP nas 16 provas, mas as teorias caíram em Administração Geral (veja 'TGA: principais abordagens'). Estude as duas juntas.", [])
t('nap-comunicacao-redes', "Não caiu nas 16 provas. Estude o básico pelo edital: fluxos de comunicação, barreiras e redes organizacionais.", [])
t('nap-gestao-pessoas', "Está no edital de NAP ('Gestão de pessoas do quadro próprio e terceirizadas'), mas não caiu como tema próprio nas 16 provas. Os conceitos de gestão de pessoas que caíram estão na matéria Gestão de Pessoas (Conhecimentos Específicos).", [
 ("Quadro próprio x terceirizado: quem contrata, quem dirige, quem paga", []),
 ("Na terceirização não pode haver subordinação direta ao tomador do serviço", []),
 ("Fiscalização do contrato de terceirização pelo gestor/fiscal", []),
])

# ---------------- CONHECIMENTOS ESPECÍFICOS ----------------
t('dad-agentes', "11 questões em 4 provas (TRT-4 2022/2015/2011 e INSS 2012). Atenção: quase todas cobram a Lei 8.112/90, dos servidores federais estatutários. Na CETESB (sociedade de economia mista) o vínculo é CLT, de emprego público. Para o edital 2026, priorize os conceitos da CF: cargo x emprego x função, acumulação (art. 37, XVI-XVII) e estabilidade (art. 41). Use as questões da 8.112 para treinar o raciocínio.", [
 ("Estabilidade: 3 anos + avaliação especial; não se aplica a emprego público celetista", ['fcc-inss-2012#5']),
 ("Acumulação: só 2 cargos de professor, 1 professor + 1 técnico/científico, 2 de saúde, com compatibilidade de horários", ['fcc-inss-2012#5']),
 ("Provimento originário (nomeação) x derivado (promoção, recondução)", ['fcc-trt4-2011#21','fcc-trt4-2015#22']),
 ("Proibições e penalidades do servidor (correlata: 8.112)", ['fcc-trt4-2015#21','fcc-trt4-2011#24','fcc-trt4-2022#24']),
 ("Remoção, redistribuição e exoneração de ofício (correlata: 8.112)", ['fcc-trt4-2022#23','fcc-trt4-2011#22']),
])
t('dad-atos', "3 questões em 2 provas. Controle dos atos discricionários (o Judiciário controla a legalidade, não o mérito) e motivação obrigatória (Lei 9.784, art. 50).", [
 ("Discricionário: Judiciário controla legalidade, não mérito (conveniência e oportunidade)", ['fcc-inss-2012#8','fcc-manausprev-2021#48']),
 ("Motivação obrigatória (dispensa e inexigibilidade de licitação, entre outros)", ['fcc-manausprev-2021#47']),
 ("Requisitos (competência, finalidade, forma, motivo, objeto) e atributos; anulação x revogação", []),
])
t('dad-indireta', "1 questão em 1 prova: autarquia (Manausprev 2021). Para a CETESB, saiba bem o que é sociedade de economia mista, que é o que ela é.", [
 ("Autarquia: pessoa de direito público criada por lei", ['fcc-manausprev-2021#45']),
 ("Empresa pública x sociedade de economia mista (capital, forma societária, regime CLT)", []),
])
t('dad-poderes', "1 questão em 1 prova (TRT-4 2015): delegação e avocação (Lei 9.784).", [
 ("Avocação: temporária, excepcional e justificada; delegação revogável a qualquer tempo", ['fcc-trt4-2015#23']),
 ("Poder de polícia, hierárquico, disciplinar e regulamentar; excesso x desvio de poder", []),
])
t('dad-principios', "1 questão em 1 prova (TRT-4 2015): desvio de finalidade.", [
 ("Desvio de finalidade: ato com fim diverso do previsto em lei", ['fcc-trt4-2015#24']),
 ("Supremacia e indisponibilidade do interesse público; autotutela (Súmula 473)", []),
])
t('dad-organizacao', "Não caiu nas 16 provas, mas é base do Direito Administrativo e está no edital. Estude descentralização (outra pessoa jurídica) x desconcentração (órgãos dentro da mesma pessoa).", [])
t('tga-abordagens', "3 questões em 1 prova (Manausprev 2021): Contingência, Burocracia de Weber e Administração Científica.", [
 ("Contingência: não há forma única ótima; depende do ambiente", ['fcc-manausprev-2021#21']),
 ("Burocracia (Weber): meritocracia, impessoalidade, profissionalização", ['fcc-manausprev-2021#22']),
 ("Administração Científica (Taylor) foi a primeira teoria", ['fcc-manausprev-2021#38']),
])
t('tga-funcoes', "3 questões em 2 provas: coordenação por ajuste mútuo, habilidades de Katz e níveis de planejamento.", [
 ("Habilidades de Katz: técnica, humana, conceitual", ['fcc-sabesp-2018#32']),
 ("Coordenação por ajuste mútuo (Mintzberg)", ['fcc-manausprev-2021#23']),
 ("Planejamento estratégico x tático x operacional", ['fcc-sabesp-2018#34']),
])
t('tga-tipos-org', "1 questão em 1 prova (CETESB 2009): modelo mecanicista x orgânico (Burns e Stalker).", [
 ("Mecanicista (rígido, centralizado) x orgânico (flexível, descentralizado)", ['vunesp-cetesb-2009#41']),
])
t('ges-abordagens', "3 questões em 2 provas: BSC, estratégias genéricas e 5 forças de Porter.", [
 ("BSC: financeira, clientes, processos internos, aprendizado e crescimento", ['fcc-manausprev-2021#34']),
 ("Porter: liderança em custo, diferenciação, enfoque", ['fcc-bb-2013#45']),
 ("5 forças: ameaça de novos entrantes quando as barreiras são baixas", ['fcc-bb-2013#46']),
])
t('ges-fundamentos', "2 questões em 1 prova (Manausprev 2021): SWOT e visão.", [
 ("SWOT: forças/fraquezas (interno) x oportunidades/ameaças (externo)", ['fcc-manausprev-2021#32']),
 ("Missão (razão de ser) x visão (futuro desejado) x valores", ['fcc-manausprev-2021#33']),
])
t('ges-5ps', "Não caiu nas 16 provas, mas é item explícito do edital 2026. Estude os 5 Ps de Mintzberg: plano, pretexto, padrão, posição, perspectiva.", [])
t('ges-escolas', "Não caiu nas 16 provas, mas é item explícito do edital 2026. Estude as 10 escolas de Mintzberg, sobretudo design, planejamento, posicionamento e aprendizado.", [])
t('gpe-conceitos-fases', "3 questões em 3 provas: processos de RH, gestão por competências e pessoas como parceiras.", [
 ("Processos/políticas: agregar (provisão), aplicar, recompensar, desenvolver, manter, monitorar", ['fcc-sabesp-2018#35']),
 ("Gestão por competências começa pelo mapeamento", ['fcc-manausprev-2021#36']),
 ("Pessoas como parceiras, não recursos", ['fcc-metro-2014-sec#60']),
])
t('gpe-recrutamento-selecao', "2 questões em 1 prova (SABESP 2018): recrutamento misto e efeito halo na seleção.", [
 ("Recrutamento interno x externo x misto", ['fcc-sabesp-2018#38']),
 ("Efeito halo na avaliação de candidatos", ['fcc-sabesp-2018#39']),
])
t('gpe-treinamento', "1 questão em 1 prova (SABESP 2018): técnicas de T&D.", [
 ("Mentoria e job rotation como técnicas de T&D", ['fcc-sabesp-2018#45']),
 ("Etapas: diagnóstico (LNT), programação, execução, avaliação", []),
])
t('gpe-cargos-salarios', "1 questão em 1 prova (SABESP 2018): remuneração funcional (por cargo).", [
 ("Remuneração funcional: avaliação de cargos (equilíbrio interno) + pesquisa salarial (externo)", ['fcc-sabesp-2018#50']),
])
t('gpe-qvt', "Não caiu nas 16 provas, mas está no edital. Estude o modelo de Walton e QVT.", [])
t('cor-conceitos', "4 questões em 3 provas, todas sobre conflito: visão interacionista, conflito latente, abordagem estrutural e técnicas de DO.", [
 ("Visão interacionista: um nível ótimo de conflito é positivo", ['fcc-sabesp-2018#49']),
 ("Conflito latente x percebido x manifesto", ['fcc-metro-2014-sec#59']),
 ("Administração do conflito (abordagem estrutural) e técnicas de DO", ['fcc-manausprev-2021#27','fcc-manausprev-2021#40']),
])
t('cor-cultura', "3 questões em 3 provas: níveis de Schein e dimensões da cultura.", [
 ("Schein: artefatos (visíveis) → valores → pressupostos básicos", ['fcc-manausprev-2021#25']),
 ("Dimensões material, psicossocial e ideológica", ['fcc-bb-2013#32']),
 ("Orientação empreendedora", ['fcc-sabesp-2018#41']),
])
t('cor-clima', "1 questão em 1 prova (SABESP 2018): clima x cultura.", [
 ("Clima = percepção momentânea, mais mutável; cultura = mais profunda e estável", ['fcc-sabesp-2018#40']),
])
t('cor-percepcao-decisao', "Não caiu nas 16 provas, mas está no edital. Estude vieses de percepção (halo, estereótipo, projeção) e personalidade.", [])
t('cor-atitudes-satisfacao', "Não caiu nas 16 provas, mas está no edital. Estude atitudes, satisfação, emoções e diversidade.", [])
t('aml-almoxarifado', "6 questões em 1 prova (Metrô 2014 Almoxarifado): inventário, codificação, regras de empilhamento (NR-11) e fornecimento a granel.", [
 ("Inventário: contagem física confrontada com os registros", ['fcc-metro-2014-almx#31']),
 ("Codificação decimal: código aglutinante (classe) x individualizador", ['fcc-metro-2014-almx#32']),
 ("Armazenagem e empilhamento (NR-11: afastamentos, sacarias)", ['fcc-metro-2014-almx#35','fcc-metro-2014-almx#36','fcc-metro-2014-almx#38']),
 ("Fornecimento a granel", ['fcc-metro-2014-almx#54']),
])
t('aml-compras', "2 questões em 1 prova (CETESB 2009): especificação do material e padronização.", [
 ("Especificação correta evita dúvidas entre comprador e fornecedor", ['vunesp-cetesb-2009#43']),
 ("Padronização", ['vunesp-cetesb-2009#44']),
 ("Seleção de fornecedores, condições de compra e negociação (edital 2026)", []),
])
t('aml-curva-abc', "1 questão em 1 prova (TRT-4 2022): nível de serviço, giro e curva ABC.", [
 ("Nível de serviço = pedidos atendidos ÷ pedidos efetuados", ['fcc-trt4-2022#39']),
 ("Curva ABC classifica por valor de consumo; classe A = poucos itens, muito valor", ['fcc-trt4-2022#39']),
])
t('aml-estoques', "Não caiu nas 16 provas, mas o edital 2026 detalha muito este item (níveis de estoque, estoque mínimo, ponto de pedido, custos). Estude bem as fórmulas.", [])
t('aml-transportes', "Não caiu nas 16 provas. Estude o básico: modais e intermodal x multimodal.", [])
t('ctr-licitacoes', "4 questões em 4 provas, mas sobre a Lei 8.666, a 10.520 (pregão) e a 14.133, não sobre a Lei 13.303 que o edital 2026 cobra (arts. 28 a 90). Os conceitos se repetem: dispensa x inexigibilidade, inversão de fases e definições. Estude-os NO TEXTO DA 13.303.", [
 ("Dispensa (rol taxativo; 13.303, art. 29) x inexigibilidade (inviabilidade de competição; art. 30)", ['fcc-sabesp-2018#44']),
 ("Julgamento antes da habilitação (13.303, art. 51)", ['fcc-trt4-2015#40']),
 ("Definições: obra, serviço, compra", ['vunesp-cetesb-2009#45']),
 ("13.303, art. 28 §3º: quando a licitação não se aplica (atividade-fim, oportunidades de negócio)", []),
])
t('ctr-contratos', "2 questões em 2 provas, sobre a 8.666 e a 14.133 (correlatas). Para o edital 2026, estude na 13.303: duração de até 5 anos (art. 71), garantias (art. 70) e alterações (art. 72 e 81).", [
 ("Contratante x contratado", ['vunesp-cetesb-2009#46']),
 ("Agentes da contratação e segregação de funções", ['fcc-manausprev-2021#46']),
 ("13.303: duração (art. 71), garantias (art. 70), alterações e limites de 25%/50% (art. 81)", []),
])
t('ctr-sancoes-fiscalizacao', "Não caiu nas 16 provas, mas é item do edital (13.303, arts. 82 a 90). Leia a lei seca.", [])
t('eti-servico-publico', "4 questões em 3 provas: deveres do servidor, comissões de ética, conflito de interesses e condutas éticas na empresa.", [
 ("Dever de levar irregularidades ao conhecimento da autoridade", ['fcc-inss-2012#2']),
 ("Comissão de Ética Pública (Decreto 6.029/2007)", ['fcc-inss-2012#1']),
 ("Conflito de interesses (Código de Conduta da Alta Administração)", ['fcc-bb-2013#34']),
 ("Condutas éticas e antiéticas na empresa", ['fcc-sabesp-2018#33']),
])
