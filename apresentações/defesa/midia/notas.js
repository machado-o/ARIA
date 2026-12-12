// gerado por AI/SAM/notas_defesa.py a partir do roteiro.md; não editar à mão
window.NOTAS = {
 "gerado_em": "11/12/2026 20:36",
 "total_min": 25,
 "blocos": [
  {
   "nome": "Abertura e problema",
   "min": 4,
   "ids": [
    "s1",
    "s2",
    "s3",
    "s4",
    "s5"
   ]
  },
  {
   "nome": "Como o sistema funciona",
   "min": 7,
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
    "s14",
    "s15"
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
   "min": 6,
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
   "min": 3,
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
   "texto": "Boa tarde; nome, título curto (\"o ARIA\"), orientador, agradecer à banca.",
   "corte": false
  },
  "s2": {
   "n": 2,
   "titulo": "Cada inspetor carrega um critério que ninguém consegue consultar.",
   "texto": "Hoje a chapa polida é inspecionada a olho nu e a classe define o preço. A decisão muda com o turno, a luz, o cansaço, a experiência de quem olha, o mercado e o cliente. E o problema maior: não dá para comparar nem auditar. Duas chapas iguais podem sair com classes diferentes, e ninguém sabe qual regra decidiu.",
   "corte": false
  },
  "s3": {
   "n": 3,
   "titulo": "Defeito ou desenho? Depende da rocha.",
   "texto": "A mesma feição, uma linha escura. Na ipanema_beige, ela quebra uma textura uniforme: é defeito, foi marcada. Na white_olympus, linhas assim são o desenho da pedra: nenhuma foi marcada. Então o critério não pode ser um só para todas as rochas. Essa é a ideia do trabalho inteiro.",
   "corte": false
  },
  "s4": {
   "n": 4,
   "titulo": "A pergunta tem duas partes.",
   "texto": "Primeiro: dá para escrever esse critério, de forma explícita, versionável e por litotipo? Segundo: escrito, ele marca melhor que um critério único? A H1 é a segunda parte, medida por auditoria cega.",
   "corte": false
  },
  "s5": {
   "n": 5,
   "titulo": "De onde o ARIA parte.",
   "texto": "DeepStoneAI: o classificador de litotipo, que reproduzi. FracStoneAI, meu trabalho anterior: anotar à mão mostrou que a anotação carrega o critério de quem anota, e que o modelo de todas as rochas perdeu para modelos de três rochas isoladas. Boxes2Pixels: a ideia de usar um modelo de fundação como professor. O que é novo: o professor seguir um critério por litotipo, escrito num arquivo.",
   "corte": true
  },
  "s6": {
   "n": 6,
   "titulo": "O ARIA não troca o YOLO pelo SAM3; troca quem desenha os exemplos.",
   "texto": "Leia a analogia: o Professor (SAM3) é o especialista caro que prepara as provas uma vez; o Aluno (YOLO) aprende com elas e trabalha rápido todo dia. Este TCC avalia a qualidade das provas. O tracejado é trabalho futuro.",
   "corte": false
  },
  "s6b": {
   "n": 7,
   "titulo": "Do conjunto de dados às marcações (animação).",
   "texto": "(provisório) Do jeito simples: as imagens saem do dataset, cada uma segue o caminho do seu litotipo, passa pelo critério daquele litotipo e sai com as máscaras.",
   "corte": false
  },
  "s7": {
   "n": 8,
   "titulo": "Muito mais fotos de umas rochas que de outras.",
   "texto": "34.630 fotos, 45 litotipos, de 106 a 4.588 por rocha. Dividi em faixas; esta versão faz a faixa A, 11 litotipos. Quatro delas são movimentadas, onde é difícil separar defeito de desenho. (Se perguntarem: corrigi o nome whte_liberdade.)",
   "corte": true
  },
  "s8": {
   "n": 9,
   "titulo": "O classificador acerta 96,72%.",
   "texto": "A diferença para os 99,21% do original vem da divisão: lá as partições foram sorteadas de novo por imagem, e chapas do mesmo bloco caíram no treino e no teste. Sorteando assim, chego a 99,92%. Mostrar a white_superiore: 35 de 37 na validação, 0 de 36 no teste; as de teste parecem de outro bloco. \"É uma prova com questões quase iguais às da lista.\"",
   "corte": true
  },
  "s8b": {
   "n": 10,
   "titulo": "Resultado do classificador.",
   "texto": "(provisório) 96,72% nas partições originais; sorteando por imagem, 99,92%, acima dos 99,21% do original. A white_superiore: 35 de 37 na validação, 0 de 36 no teste.",
   "corte": false
  },
  "s9": {
   "n": 11,
   "titulo": "O SAM3 procura por palavras, e cada palavra é uma isca.",
   "texto": "Sete sondas. Para cada detecção vem uma confiança, e o limiar decide o que vira marcação. A imagem mostra a diferença: no piso, 531 detecções; no limiar do autor, 26. As sondas servem para achar candidatos, não para dar nome ao defeito; por isso o rótulo é uma classe só.",
   "corte": false
  },
  "s10": {
   "n": 12,
   "titulo": "Quatro imagens por rocha.",
   "texto": "A descoberta decide quais sondas entram. Sutil, típica e forte decidem o limiar, que precisa funcionar nas três. A típica é a chapa comum, que costuma ser limpa: se o limiar marca a matriz limpa, está marcando o desenho. Escolhidas à mão, só do treino; usar o SAM para escolher seria circular.",
   "corte": false
  },
  "s11": {
   "n": 13,
   "titulo": "A ferramenta de seleção (vídeo).",
   "texto": "É uma demonstração com a interface e as escolhas reais da siena_white: a grade, a imagem grande, \"marcar esta\", e a próxima vaga já com as anteriores no topo. Deixe o vídeo correr e narre por cima; não precisa esperar o fim.",
   "corte": false
  },
  "s12": {
   "n": 14,
   "titulo": "Calibrar (vídeo).",
   "texto": "O slider muda o limiar nas quatro imagens ao mesmo tempo. No vídeo: o limiar da regra (0,1453), depois um limiar baixo em que a chapa alaga, depois o limiar que escolhi (0,3351). Para salvar, é obrigatório escrever o critério; leia a frase da siena_white.",
   "corte": false
  },
  "s13": {
   "n": 15,
   "titulo": "A regra do joelho.",
   "texto": "(quatro cliques) Contar quantas detecções passam em cada limiar; normalizar os eixos, o limiar em log; traçar a corda; o joelho é o ponto mais longe da corda, onde a queda rápida termina. A regra foi fixada antes da primeira calibração, igual para todas as rochas.",
   "corte": false
  },
  "s14": {
   "n": 16,
   "titulo": "Rodar o SAM uma vez e filtrar depois dá o mesmo resultado.",
   "texto": "O limiar é um filtro aplicado depois da inferência; então capturo uma vez no piso e filtro. Comparei vértice por vértice, sem tolerância: 32 de 32 idênticas. A analogia: fotografar uma vez e decidir o recorte na foto. A calibração passou de minutos para milissegundos.",
   "corte": true
  },
  "s15": {
   "n": 17,
   "titulo": "Uma detecção, vários pedaços.",
   "texto": "A biblioteca ligava os pedaços com pontes. Agora cada pedaço é um polígono, e a marcação continua sendo a detecção.",
   "corte": true
  },
  "s16": {
   "n": 18,
   "titulo": "O autor ficou acima da regra nos 45 de 45 pares.",
   "texto": "Na imagem, 23 marcações pela regra contra 4 pelo autor. Em média, o meu limiar ficou cerca de 3 vezes o da regra, mas os dois andam juntos (correlação 0,71 nos logaritmos). Celsius e Fahrenheit: números diferentes, mesma ordem. A regra acha a posição de cada sonda; o humano define o nível.",
   "corte": false
  },
  "s17": {
   "n": 19,
   "titulo": "Nas movimentadas, faltou palavra, não limiar.",
   "texto": "O quanto marcar seguiu o mesmo padrão; o que faltou foi sonda para o que essas rochas têm. Na white_mirage, no limiar da regra, a chapa fica quase toda coberta. \"Aumentar o volume do rádio não faz tocar uma estação que ele não sintoniza.\"",
   "corte": false
  },
  "s18": {
   "n": 20,
   "titulo": "Quatro braços, cada um mudando uma coisa só.",
   "texto": "O controle não é um número que eu escolhi: é a mesma regra, aplicada como se as 11 rochas fossem uma só. Por isso a H1 podia dar errado, e é falseável. A H1 compara Regra-todas com Único. Os círculos mostram o volume de cada braço.",
   "corte": false
  },
  "s19": {
   "n": 21,
   "titulo": "A auditoria cega (vídeo).",
   "texto": "Uma marcação por vez: \"você marcaria isto como defeito?\", sem saber de que braço veio. 33 chapas do teste, 420 marcações sorteadas. Precisão: do que o braço marcou, quanto foi aceito. Recall relativo: do que foi aceito, quanto este braço achou. Ele não mede o que nenhum braço achou. A avaliadora é a referência; eu também julguei, separado.",
   "corte": false
  },
  "s20": {
   "n": 22,
   "titulo": "A regra de decisão foi escrita antes.",
   "texto": "Dominância, troca, empate, registrada em 25/11, antes de enviar o pacote. A precisão desempata porque rótulo errado é aprendido pelo Aluno. O alarme de incêndio que dispara toda semana.",
   "corte": false
  },
  "s21": {
   "n": 23,
   "titulo": "O Único vence por volume, não por acerto.",
   "texto": "Mostre a tabela antes do clique: a precisão é a mesma, em torno de 28%; o recall do Único é bem maior. (clique) Pela regra fixada antes, o Único vence por dominância: a H1 não se sustenta nesta amostra. Diga com calma, sem se desculpar.",
   "corte": false
  },
  "s22": {
   "n": 24,
   "titulo": "Os quatro braços sobre a mesma chapa.",
   "texto": "(clique mostra os braços) Uma chapa típica: a avaliadora aceitou 8 de 29 aqui, perto dos 29% da amostra. O Único cobre mais da chapa; é daí que vem o recall.",
   "corte": false
  },
  "s23": {
   "n": 25,
   "titulo": "Por que não se sustentou.",
   "texto": "Três razões. A regra só conta detecções: muda quanto se marca, não o quê. O critério humano varia: kappa de 0,32, e pelo meu julgamento o resultado seria o contrário. E quem calibrou não é geólogo: na nevada_black calibrei light spot para as partes brancas, e eram cristais de plagioclásio, que dão valor à rocha. A amostra é pequena; a forma mais forte da H1, com quem conhece as rochas, ficou sem teste.",
   "corte": false
  },
  "s24": {
   "n": 26,
   "titulo": "O que fica de pé.",
   "texto": "O ajuste humano sobe a precisão (30,5% → 48,7%), mesmo que o experimento não separe isso de marcar menos. As rochas são diferentes para o modelo: misturadas, o joelho desaba. E o erro tem endereço: o caso da nevada_black está escrito num arquivo, e quem conhece a rocha pode corrigir sem retreinar nada.",
   "corte": false
  },
  "s24b": {
   "n": 27,
   "titulo": "Quando a sonda conhece a rocha, a marcação já serve.",
   "texto": "Como no FracStoneAI: a precisão geral não é a melhor, mas qualitativamente há pontos interessantes. Esta é a melhor chapa entre as que tiveram mais de dez marcações julgadas: 17 de 19 aceitas. Diga que é o melhor caso, não o típico, antes que alguém pergunte.",
   "corte": false
  },
  "s25": {
   "n": 28,
   "titulo": "\"O limiar resolve o quanto. A palavra limita o quê.\"",
   "texto": "Pausa. Uma frase: o próximo passo é o vocabulário, e quem conhece as rochas.",
   "corte": false
  },
  "s26": {
   "n": 29,
   "titulo": "Cinco contribuições que não dependem do resultado.",
   "texto": "O protocolo, a regra com divergência registrada, a prova da varredura exata, o experimento de quatro braços às cegas, as três ferramentas. E de brinde, a acurácia do conjunto público depender dos blocos.",
   "corte": false
  },
  "s27": {
   "n": 30,
   "titulo": "Limites e futuro.",
   "texto": "Leia os limites você mesmo, antes da banca: 644 pixels, não sou geólogo, sem referência desenhada, três chapas por rocha, só a faixa A. Futuro: especialistas calibrando com veto, regra calibrada por julgamento, vocabulário para as movimentadas, as outras faixas, treinar o Aluno.",
   "corte": true
  },
  "s28": {
   "n": 31,
   "titulo": "Obrigado.",
   "texto": "Os anexos ficam aqui. Na pergunta, clique no tema e use o \"← voltar\".",
   "corte": false
  }
 }
};
