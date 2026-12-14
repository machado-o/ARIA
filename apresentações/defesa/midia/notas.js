// gerado por AI/SAM/notas_defesa.py a partir do roteiro.md; não editar à mão
window.NOTAS = {
 "gerado_em": "13/12/2026 22:51",
 "total_min": 25,
 "blocos": [
  {
   "nome": "Abertura e problema",
   "min": 5,
   "ids": [
    "s1",
    "s1b",
    "s2",
    "s3",
    "s4",
    "s5"
   ]
  },
  {
   "nome": "Como o sistema funciona",
   "min": 9,
   "ids": [
    "s6",
    "s6b",
    "s7",
    "s8",
    "s8b",
    "s9",
    "s10",
    "s11",
    "s12",
    "s13",
    "s14"
   ]
  },
  {
   "nome": "O que a calibração mostrou",
   "min": 2,
   "ids": [
    "s16",
    "s17"
   ]
  },
  {
   "nome": "O experimento e o resultado",
   "min": 7,
   "ids": [
    "s18",
    "s19",
    "s20",
    "s21",
    "s22",
    "s23",
    "s24",
    "s24b"
   ]
  },
  {
   "nome": "Fechamento",
   "min": 2,
   "ids": [
    "s25",
    "s26",
    "s27",
    "s28"
   ]
  }
 ],
 "falas": {
  "s1": {
   "n": 1,
   "titulo": "Capa.",
   "texto": "Boa tarde. Obrigado, professor Everson e professor Igor, por aceitarem participar da banca, e obrigado, professor Rafael, pela orientação.\n\nEu sou o Henrique e vou apresentar meu trabalho de conclusão de curso, intitulado ARIA: Pipeline hierárquico de visão computacional para marcação automatizada de anomalias por pseudo-rotulagem em chapas de rochas ornamentais com critério parametrizado por litotipo, orientado, como eu disse, pelo professor doutor Rafael Silva Guimarães.\n\nEm outras palavras: é um sistema que marca anomalias em chapas de rocha ornamental seguindo um critério diferente para cada litotipo. E quando eu digo litotipo, estou falando do nome comercial que aquela rocha tem, como o Preto São Gabriel, por exemplo.",
   "corte": false
  },
  "s1b": {
   "n": 2,
   "titulo": "Rochas ornamentais no Espírito Santo.",
   "texto": "Antes do problema, o contexto. O Espírito Santo é o maior produtor e exportador de rochas ornamentais do Brasil, e Cachoeiro de Itapemirim é um polo desse setor.\n\n(aponte o fluxo) O ARIA entra em uma etapa do caminho da chapa que fica depois do beneficiamento: a inspeção de qualidade. (aponte a inspeção) É onde um inspetor olha a superfície da chapa polida e a classifica pela qualidade comercial, e é essa classe que define o preço de venda do produto.",
   "corte": false
  },
  "s2": {
   "n": 3,
   "titulo": "Hoje a decisão está na cabeça de quem olha.",
   "texto": "E essa inspeção é manual, feita a olho nu. A decisão que o inspetor toma pode variar com o turno, com a iluminação do ambiente, com o cansaço ao longo do dia, seja físico ou mental, com a experiência do profissional e até com o mercado e o cliente, o que a torna muito subjetiva.\n\nE esse é o maior risco: duas chapas equivalentes podem sair com classes diferentes, e não há onde conferir qual regra decidiu. Não dá para comparar inspetores, nem auditar a decisão tomada. Ou seja: o critério existe, mas está na cabeça de cada inspetor, e ninguém consegue consultá-lo.",
   "corte": false
  },
  "s3": {
   "n": 4,
   "titulo": "Defeito ou desenho? Depende da rocha.",
   "texto": "E ainda existe mais uma dificuldade: as anomalias variam também com o litotipo. Nessas duas imagens vemos linhas cortando ambas as chapas. (aponte a da esquerda) Na ipanema_beige, por mais granulada que seja, a textura é uniforme, e a linha interrompe esse padrão. (aponte a da direita) Já na white_olympus, essas linhas são naturais e compõem o desenho da rocha.\n\nEntão não existe um critério só que sirva para todas as rochas. A mesma coisa é defeito numa e beleza na outra. E isso torna a automatização por visão computacional ainda mais difícil.",
   "corte": false
  },
  "s4": {
   "n": 5,
   "titulo": "Duas perguntas, uma hipótese.",
   "texto": "Daí saem duas perguntas.\n\nA primeira: dá para escrever esse critério? Tirar da cabeça do inspetor e colocar num conjunto de parâmetros explícito, versionável e específico por litotipo?\n\nE a segunda: escrito desse jeito, ele marca melhor do que um critério único, aplicado a todas as rochas?\n\nEssa segunda vira a hipótese: um critério de marcação parametrizado por litotipo produz marcações mais alinhadas ao julgamento humano, medido em auditoria cega, do que um critério único e global. E essa auditoria cega eu mostro mais adiante.",
   "corte": false
  },
  "s5": {
   "n": 6,
   "titulo": "De onde o ARIA parte.",
   "texto": "Como trabalhos relacionados, eu trouxe três principais.\n\nO DeepStoneAI, trabalho do qual eu fiz parte, classificou os 45 litotipos deste mesmo conjunto de dados com uma rede Xception. O ARIA reproduz esse classificador com alguns ajustes.\n\nO FracStoneAI, do qual sou primeiro autor, segmentou defeitos com o YOLO11 a partir de anotação feita à mão. E ele mostrou como a anotação carrega o critério de quem anota.\n\nE o Boxes2Pixels mostrou que um modelo de fundação pode gerar os rótulos para treinar um segmentador menor. Daí vem o arranjo de Professor e Aluno.\n\n(aponte o quadro do ARIA) O ARIA contribui com a calibração por litotipo, a regra do limiar, a varredura offline, o experimento de quatro braços e as três ferramentas usadas na metodologia. Essas contribuições vão fazer mais sentido ao longo da apresentação.",
   "corte": true
  },
  "s6": {
   "n": 7,
   "titulo": "Professor e Aluno.",
   "texto": "Esta é a arquitetura do ARIA. Ela tem duas linhas.\n\nA de cima roda fora de produção, uma vez só por litotipo. A etapa de seleção escolhe quatro chapas de cada rocha, e com elas eu calibro as palavras e os limiares daquela rocha. Com esse critério, o SAM3, que é o modelo escolhido como Professor, marca as anomalias nas chapas. O resultado são polígonos que serviriam para treinar o Aluno.\n\nA de baixo é a produção, chapa por chapa: o classificador identifica o litotipo, e o Aluno daquele litotipo específico, que utiliza YOLO11, marca rápido.\n\nE por que dois modelos? O SAM3 é um modelo grande e pesado, mas tem duas vantagens: é zero-shot, ou seja, não precisa de um treinamento específico antes, e é guiado por texto. Em vez de exemplos desenhados à mão, o que chamamos de ground truth, ele recebe palavras para saber o que deve marcar. Mas é caro demais para rodar em cada chapa da linha. O YOLO é leve e roda em tempo real.\n\n(aponte o destaque) Este TCC avalia a qualidade do Professor. O que está tracejado, o treino do Aluno, é parte do trabalho futuro.",
   "corte": false
  },
  "s6b": {
   "n": 8,
   "titulo": "Do conjunto de dados às marcações.",
   "texto": "(animação) Esta animação mostra o mesmo caminho em movimento.\n\nAs chapas saem do conjunto de dados e passam pelo classificador. É ele que manda cada chapa para o seu litotipo. Aqui aparecem apenas cinco para visualização.\n\nCada quadro desse (aponte) é o mesmo SAM3, mas configurado com as sondas e os limiares daquele litotipo. Mais para a frente eu explico o que são as sondas e os limiares; por enquanto, cada bolinha que acende é uma sonda, na cor da máscara que ela gera. E são essas máscaras que, no futuro, viram o treino do Aluno.",
   "corte": false
  },
  "s7": {
   "n": 9,
   "titulo": "Muito mais fotos de umas rochas que de outras.",
   "texto": "O conjunto de dados é público: no total são 34.630 fotos de chapas polidas, de 45 litotipos diferentes, já divididas em treino, validação e teste, na proporção 70, 15 e 15.\n\nO problema é o desequilíbrio: tem litotipo com 106 fotos e tem litotipo com 4.588. Por isso dividi os litotipos em quatro faixas pelo volume de fotos.\n\nEsta versão trabalha a faixa A: os 11 litotipos com mais de mil imagens, que somam 24.128 fotos. (aponte a barra) Isso é 70% de todas as fotos. Quatro deles eu julguei como sendo movimentados, que são aquelas rochas cheias de veios e manchas naturais, onde quase sempre é mais difícil separar defeito de desenho.",
   "corte": true
  },
  "s8": {
   "n": 10,
   "titulo": "O classificador, reproduzido.",
   "texto": "O primeiro estágio é a Xception do DeepStoneAI, reproduzida com alguns ajustes.\n\nMudei o arcabouço, de Keras para PyTorch, partindo dos mesmos pesos iniciais. A resolução ficou em 480 por 480, e a normalização segue a do ImageNet.\n\nA diferença que importa é a das partições. O DeepStoneAI sorteou de novo as imagens entre treino, validação e teste. Eu usei as partições originais do conjunto. Parece um detalhe, mas o próximo slide mostra que muda o resultado.",
   "corte": true
  },
  "s8b": {
   "n": 11,
   "titulo": "A acurácia depende de como se divide.",
   "texto": "Com as partições originais, o classificador acerta 96,72%. Quando eu sorteio por imagem, como no original, chego a 99,92%, acima dos 99,21% do DeepStoneAI.\n\nPor que a diferença? Muitas fotos de um litotipo são de chapas serradas do mesmo bloco, quase iguais entre si. No sorteio por imagem, chapas vizinhas caem no treino e no teste.\n\n(aponte os quadros) Aqui cada cor é um bloco. À esquerda, no sorteio por foto, quase todas as cores do teste já apareceram no treino. À direita, na divisão original, o teste pode trazer uma cor nova, um bloco que o treino nunca viu.\n\n(aponte as chapas) O caso mais claro é a white_superiore: acertou 35 de 37 na validação e zero de 36 no teste. As chapas de teste são mais acinzentadas, com veios retos e paralelos, enquanto as do treino são brancas, com veios ramificados. Parecem de outro bloco, e talvez fotografadas com outra iluminação.\n\nEntão os 96,72% são o número honesto para uma chapa nova.",
   "corte": false
  },
  "s9": {
   "n": 12,
   "titulo": "O SAM3 procura por palavras.",
   "texto": "Agora o Professor. O SAM3 é um modelo de segmentação que recebe uma palavra e devolve as regiões da imagem que correspondem a ela.\n\nEu chamo cada palavra de sonda. São sete, nesta lista: vein, crack, stain, dark patches, light spot, scratch e white stain. Ao lado de cada uma está o que ela costuma ativar na prática, e cada uma tem a sua cor, a mesma das máscaras na chapa.\n\nPara cada região encontrada, o SAM3 dá uma confiança, de zero a um. O limiar decide a partir de qual confiança a região vira marcação. (aponte a chapa) Nesta chapa da siena_white, no piso de confiança saem 531 detecções; no limiar que eu escolhi, 26. A mesma imagem, as mesmas palavras; só o limiar muda.\n\nUm detalhe importante: a sonda serve para achar candidatos, não para dar nome ao defeito. Uma mancha pode ser achada por stain ou por dark patches. Por isso o rótulo final é uma classe só: anomalia.",
   "corte": false
  },
  "s10": {
   "n": 13,
   "titulo": "Quatro imagens por rocha.",
   "texto": "Para calibrar cada rocha, escolho quatro imagens, cada uma com um papel.\n\nA descoberta é a chapa mais rica em feições, a que tem o maior número de tipos diferentes de anomalia. Nela eu decido quais sondas entram para aquela rocha.\n\nAs outras três decidem o limiar: uma sutil, uma típica e uma forte. O limiar de cada sonda é um só e precisa funcionar nas três ao mesmo tempo. Ele tem que ser baixo o bastante para pegar os defeitos fracos da sutil, e continuar marcando os evidentes da forte, enquanto a típica dá uma visão da chapa mais comum daquele litotipo.\n\nE a escolha é sempre manual, só da partição de treino. Usar o próprio SAM3 para escolher as imagens seria raciocínio circular.",
   "corte": false
  },
  "s11": {
   "n": 14,
   "titulo": "A ferramenta de seleção.",
   "texto": "(vídeo) Para escolher as imagens, fiz esta ferramenta. É uma demonstração com a interface e as escolhas reais da siena_white.\n\nEla mostra as imagens do treino em grade. Primeiro eu passo por várias imagens para conhecer o conjunto: como são as anomalias e o que deveria ser marcado. Aos poucos, vou vendo qual imagem poderia entrar em cada uma das quatro vagas. Aí eu abro uma em tamanho grande, olho, e marco para a vaga. A ferramenta já passa para a próxima vaga e mostra no topo as que eu já escolhi, para comparar com as anteriores.\n\nTudo fica gravado num arquivo: qual imagem foi para qual vaga, e quando. Se eu trocar uma depois, a troca também fica registrada.",
   "corte": false
  },
  "s12": {
   "n": 15,
   "titulo": "A ferramenta de calibração.",
   "texto": "(vídeo) Esta é a ferramenta de calibração, também com a siena_white.\n\nNa lateral, eu escolho a rocha e as sondas que quero testar, e posso acrescentar uma sonda nova para explorar. Na aba Descoberta, eu vejo o que cada sonda acha na chapa mais rica, para decidir quais entram.\n\nNa aba Limiar, o slider muda o limiar de confiança nas imagens de calibração, escondendo as marcações abaixo dele conforme eu passo. Ele abre no valor da regra, que eu explico mais para frente. Quando desço muito, a chapa alaga de marcações. Conforme subo, só ficam as de confiança mais alta.\n\nNa aba Fechar, aparecem lado a lado o limiar da regra e o meu, com as contagens. E, para salvar, é obrigatório escrever o critério. Na siena_white eu escrevi: \"subi até o ponto em que a vaga típica para de marcar matriz limpa\". Tudo vai para o calibracao.json: os dois limiares, as contagens e o critério.",
   "corte": false
  },
  "s13": {
   "n": 16,
   "titulo": "A regra do joelho.",
   "texto": "Agora falando sobre o limiar da regra: é basicamente um jeito automático de escolher o limiar de cada sonda, com a mesma regra para todas as rochas. Essa é uma curva real, da sonda vein na siena_white.\n\nPrimeiro, para cada limiar, é feita a contagem de quantas detecções passam desse limiar, somando as três imagens. Quanto mais alto o limiar, menos detecções: é a curva que desce.\n\n(clique) Depois, os dois eixos são normalizados entre zero e um, e o limiar vai em escala logarítmica, porque a confiança se concentra nos valores baixos.\n\n(clique) Após isso, é traçada uma corda, que é uma reta que liga as duas pontas da curva.\n\n(clique) E por último, o joelho, que é o ponto da curva mais distante da corda. É onde a queda rápida termina: abaixo dele, cada passo acrescenta muita marcação; acima, subir o limiar tira pouca coisa. Aqui ele fica em 0,1453. O meu limiar, 0,3351, está mais à direita, ou seja, com ele ficam menos marcações.\n\n(clique) E a regra foi fixada antes da primeira calibração, com as mesmas constantes para os 45 litotipos. Ela não foi ajustada depois de ver resultado.",
   "corte": false
  },
  "s14": {
   "n": 17,
   "titulo": "Rodar uma vez e filtrar depois.",
   "texto": "Para o slider responder na hora, mudei a forma de rodar o SAM3.\n\nO jeito ingênuo, em cima, é rodar o modelo de novo a cada valor do limiar. Isso leva minutos a cada ajuste.\n\nO jeito do ARIA, embaixo: rodo o SAM3 uma vez, no piso de confiança, guardo todas as detecções com a confiança de cada uma, e o limiar vira só um filtro. Leva milissegundos, sem placa de vídeo.\n\nIsso funciona porque o próprio modelo já aplica o limiar como um filtro, depois de detectar. É como fotografar uma vez e decidir o recorte depois, na própria foto.\n\nMas eu não quis só confiar no código, então fiz um teste. Peguei uma imagem e, para quatro sondas e oito limiares, fiz as duas coisas: rodei o SAM3 de verdade naquele limiar, e filtrei o que tinha capturado uma vez só. Isso dá 32 comparações. E eu comparei tudo: quantas detecções sobraram, a confiança de cada uma e cada ponto do contorno, sem tolerância, ou seja, tinha que ser idêntico, não parecido. Deu igual nas 32. E eu repeti isso três vezes, em duas versões da biblioteca.",
   "corte": true
  },
  "s16": {
   "n": 18,
   "titulo": "A regra acha a posição; o humano define o nível.",
   "texto": "Depois de calibrar as 11 rochas, eu comparei o limiar da regra com o meu.\n\n(aponte as três imagens) Nesta chapa da ipanema_beige, com a mesma imagem e as mesmas palavras, a regra deu 23 marcações, e o meu limiar, 4. Essa mancha roxa grande é o fundo granulado da pedra, ou seja, a regra marcou o desenho da rocha como defeito.\n\nNem sempre a regra marcou a matriz, como aqui, mas eu sempre subi o limiar: o meu ficou acima do da regra em 45 de 45 pares de litotipo e sonda, com uma mediana de 3,3 vezes.\n\nMas os dois andam juntos: a correlação entre eles é de 0,71. O que quer dizer que onde a regra corta alto, eu também cortei alto. É como Celsius e Fahrenheit: os números são diferentes, mas concordam sobre qual dia foi mais quente. A regra acha a posição de cada sonda; o humano define o nível.",
   "corte": false
  },
  "s17": {
   "n": 19,
   "titulo": "O limite do vocabulário.",
   "texto": "Nas rochas movimentadas, apareceu um problema diferente. (aponte a chapa) Esta é a white_mirage. No limiar da regra, a chapa fica quase toda coberta; no meu, 9 marcações.\n\nMas o problema ali não é o limiar. O SAM3 não foi treinado com conhecimento geológico nem comercial de rochas. Para algumas anomalias dessas rochas, nenhuma das sete palavras acerta. Subir ou descer o limiar só troca marcar demais por não marcar nada.\n\nAumentar o volume do rádio não faz tocar uma estação que ele não sintoniza. Guardem essa ideia: ela volta no fim.",
   "corte": false
  },
  "s18": {
   "n": 20,
   "titulo": "Quatro braços, cada um mudando uma coisa só.",
   "texto": "Agora falando sobre o experimento. Ele compara quatro braços, que são basicamente quatro jeitos de configurar o Professor. E cada braço muda só uma coisa em relação ao de cima.\n\nO Único usa todas as sondas, e o limiar sai da regra calculada com as 11 rochas juntas, como se fossem uma rocha só. O Regra-todas usa a mesma regra, só que calculada para cada rocha separada. O Regra-autor troca as sondas pelas que eu escolhi. E o Ajustado troca também o limiar pelo meu.\n\nA H1 compara os dois primeiros. Os dois são automáticos, e a única diferença entre eles é calcular a regra por rocha ou com tudo junto. Então, se a H1 der errado, não tem como culpar outra coisa. Comparar com o Ajustado não seria justo, porque seria comparar o meu olho com uma regra.\n\n(aponte os círculos) Os círculos mostram quanto cada braço marcou: o Único marcou 11.964 regiões nas 33 chapas de teste, e o Ajustado, só 474.",
   "corte": false
  },
  "s19": {
   "n": 21,
   "titulo": "A auditoria cega.",
   "texto": "(vídeo) Para saber qual braço marca mais parecido com uma pessoa, eu fiz uma auditoria cega.\n\nA avaliadora vê uma marcação por vez, como no vídeo, e responde uma pergunta só: você marcaria esta região como defeito? Sim, não ou não sei. Ela não sabe de qual braço veio a marcação. As marcações são reais, e as respostas que aparecem no vídeo são as dela.\n\nForam 33 chapas do teste, três de cada rocha, e 420 marcações sorteadas entre os quatro braços.\n\nE aí eu tiro duas medidas. A precisão: de tudo o que o braço marcou, quanto ela aceitou. E o recall relativo funciona assim: eu junto tudo o que a avaliadora aceitou, vindo dos quatro braços. Digamos que deu 100 defeitos. Aí eu pergunto, para cada braço: desses 100, quantos ele também marcou? Se ele marcou 80, o recall dele é 80%. É relativo porque só conta o que algum braço achou: o defeito que nenhum braço marcou fica de fora.\n\nA avaliadora é a referência, e ela não teve contato nenhum com a calibração. Eu também julguei, separado, mas o meu julgamento não decide a H1.",
   "corte": false
  },
  "s20": {
   "n": 22,
   "titulo": "A regra de decisão foi escrita antes.",
   "texto": "Antes de mandar o pacote para a avaliadora, eu deixei escrito como ia decidir o resultado. Assim eu não podia escolher a regra depois de ver os números.\n\nComparando dois braços, podem acontecer três coisas.\n\nA primeira é a dominância: um braço é melhor numa medida e não é pior na outra. Aí ele vence. E \"melhor\" aqui quer dizer melhor de verdade: o intervalo de confiança da diferença tem que ficar todo acima de zero, ou seja, não pode ser só sorte da amostra.\n\nA segunda é a troca: cada braço ganha numa medida. Por exemplo, um acerta mais do que marca, e o outro acha mais coisas. Nesse caso, quem desempata é a precisão.\n\nE a terceira é o empate: não tem diferença de verdade em nenhuma das duas medidas. Aí a H1 não é confirmada.",
   "corte": false
  },
  "s21": {
   "n": 23,
   "titulo": "O resultado da H1.",
   "texto": "Esse é o resultado. Olhem primeiro a coluna da precisão: o Único teve 28,3%, e o Regra-todas, 28,6%. Ou seja, praticamente igual: a diferença é de 0,3 ponto, e o intervalo vai de menos 8 a mais 8.\n\nAgora o recall: o Único achou 81,7% do que foi aceito, e o Regra-todas, 50,3%. São 31 pontos de diferença, com o intervalo todo abaixo de zero.\n\n(clique) Pela regra que eu escrevi antes, isso é dominância do Único: empatou numa medida e ganhou na outra. Então a H1 não se sustenta nesta amostra. O Único marca 1,64 vez mais e acha 1,62 vez mais, com a mesma precisão.\n\n(pausa) O que quer dizer que calcular a regra por rocha mudou o quanto se marca, mas não a qualidade do que se marca.",
   "corte": false
  },
  "s22": {
   "n": 24,
   "titulo": "Os quatro braços sobre a mesma chapa.",
   "texto": "Para ver isso numa chapa de verdade: essa é uma shadow_white, uma chapa típica da amostra.\n\n(clique) O Único fez 387 marcações, o Regra-todas, 254, o Regra-autor, 250, e o Ajustado, 30. A avaliadora aceitou 8 das 29 que foram sorteadas desta chapa, 28%, bem perto dos 29% da amostra inteira.\n\nE dá para ver de onde vem o recall do Único: ele cobre mais da chapa. Marcando mais, ele acerta mais coisas, mas erra na mesma proporção.",
   "corte": false
  },
  "s23": {
   "n": 25,
   "titulo": "Por que a H1 não se sustentou.",
   "texto": "Eu vejo três motivos para isso.\n\nO primeiro: a regra não sabe o que é defeito. Ela só conta quantas detecções passam em cada limiar. Então, calculada por rocha, ela muda o quanto se marca, mas não o quê.\n\nO segundo: o critério humano varia. A avaliadora e eu demos a mesma resposta em 75,5% dos itens, com um kappa de 0,32, que é acima do acaso, mas longe de uma concordância completa. Se valesse o meu julgamento, o resultado se inverteria, só que por pouco, e isso não se mantém quando as chapas também são sorteadas de novo. E isso é justamente o problema que o trabalho aponta lá no começo, aparecendo nas próprias marcações: o critério muda de pessoa para pessoa.\n\nO terceiro: quem calibrou não é geólogo. Na nevada_black, eu calibrei a sonda light spot para marcar as partes brancas. Só que elas eram cristais de plagioclásio, que fazem parte da rocha e até dão valor a ela.\n\nE a amostra é pequena: 33 chapas e 420 marcações. Com esse tamanho, o intervalo da precisão vai de menos 8 a mais 8 pontos, ou seja, uma diferença menor que isso não ia aparecer. E o ideal seria ter um ground truth, alguém desenhando à mão todos os defeitos de cada chapa. Sem isso, o recall só pode ser relativo, e a borda das marcações não foi medida.",
   "corte": false
  },
  "s24": {
   "n": 26,
   "titulo": "O que fica de pé.",
   "texto": "Mesmo assim, três resultados ficam de pé.\n\nO primeiro: o ajuste humano melhora a precisão. Com as mesmas sondas, ela sobe de 30,5% para 48,7%, mas o recall cai. E esse ganho também aparece no meu julgamento. A ressalva é que o experimento não separa conhecer a rocha de simplesmente marcar menos.\n\nO segundo: as rochas são diferentes para o modelo. Quando eu junto as 11, o joelho de crack e de dark patches cai para perto do piso, e essas duas sondas fazem 77% das marcações do Único. E isso não depende de julgamento humano nenhum.\n\nO terceiro: o erro tem endereço. O caso da nevada_black está escrito: uma sonda, um limiar e uma frase no calibracao.json. Então quem conhece a rocha pode ler, discordar e corrigir, sem precisar treinar nada de novo. Se o critério ficasse só na cabeça de quem marca, o mesmo erro ia se repetir sem ninguém saber por quê.",
   "corte": false
  },
  "s24b": {
   "n": 27,
   "titulo": "Melhor caso da amostra.",
   "texto": "Quando a sonda conhece a rocha, a marcação já serve. Nesta siena_white, a avaliadora aceitou 17 das 19 marcações sorteadas. Em verde, as aceitas.\n\nMas faço questão de dizer: esse é o melhor caso entre as chapas com mais de dez marcações julgadas, e não o típico. O típico é o da shadow_white, perto de 29%.\n\nÉ parecido com o FracStoneAI: a precisão geral não é a melhor, mas já tem casos em que o sistema entrega uma marcação útil, e eles mostram o caminho.",
   "corte": false
  },
  "s25": {
   "n": 28,
   "titulo": "O limiar resolve o quanto. A palavra limita o quê.",
   "texto": "(pausa) Se eu fosse resumir o trabalho numa frase, seria esta.\n\nO limiar, calibrado por rocha, controla o quanto se marca. Mas mexer no corte não faz uma sonda marcar o que ela não reconhece. Então o próximo passo é o vocabulário, e trazer para a calibração quem conhece as rochas.",
   "corte": false
  },
  "s26": {
   "n": 29,
   "titulo": "Contribuições.",
   "texto": "São cinco contribuições, e nenhuma depende de a H1 ter dado certo.\n\nPrimeiro, um protocolo de calibração em duas etapas: as sondas escolhidas pela imagem de descoberta, e o limiar conferido em três imagens.\n\nSegundo, uma regra de limiar igual para todas as rochas, com cada vez que eu discordei dela registrada por escrito.\n\nTerceiro, a prova de que filtrar o que foi capturado dá exatamente o mesmo que rodar o modelo de novo, o que leva a calibração de minutos para milissegundos.\n\nQuarto, um experimento de quatro braços, cada um mudando uma coisa só, avaliado às cegas e com a decisão escrita antes.\n\nE quinto, três ferramentas, de seleção, de calibração e de auditoria, que garantem o protocolo e gravam cada decisão.\n\nE de brinde, o que apareceu no classificador: a acurácia neste conjunto público depende de as chapas virem de blocos que o modelo já viu.",
   "corte": false
  },
  "s27": {
   "n": 30,
   "titulo": "Limites e trabalhos futuros.",
   "texto": "As imagens foram reduzidas a 644 pixels, então um defeito muito fino pode sumir. Eu não tenho formação em geologia. Não existe uma referência desenhada à mão, então o recall é só relativo, e a borda das marcações não foi medida. São três chapas por rocha, uma avaliadora, que não é inspetora, e só a faixa A.\n\nE os trabalhos futuros saem desses limites: especialistas fazendo a calibração, podendo vetar feições como o plagioclásio; uma regra calibrada por julgamentos, e não por contagem; vocabulário para as rochas movimentadas, inclusive ensinando ao modelo os termos geológicos e comerciais; as outras faixas; e treinar o Aluno, comparando um especialista por rocha com um generalista.",
   "corte": true
  },
  "s28": {
   "n": 31,
   "titulo": "Obrigado.",
   "texto": "Muito obrigado pela atenção. O código e os dados de calibração estão no repositório. Fico à disposição para as perguntas.\n\n(se perguntarem algo que tem anexo: clique no tema nesta tela e use o \"← voltar\" para retornar.)",
   "corte": false
  }
 }
};
