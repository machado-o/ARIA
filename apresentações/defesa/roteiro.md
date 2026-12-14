# Roteiro da defesa (14/12/2026, 13h)

O que dizer em cada slide, na ordem. Não é para decorar nem ler: leia em voz alta duas ou três vezes,
depois fale com as suas palavras olhando só a primeira frase de cada parágrafo. Os números conferem com
o texto e com os slides (`AI/SAM/verificar_fatos.py`). Reescrito por inteiro em 12/12/2026.

**Modo apresentador:** a fala que aparece na tela do apresentador (tecla P) sai daqui. Cada slide
começa com `**N. Título.**`, na ordem dos slides, e pode ter vários parágrafos (até o próximo item ou
bloco). Os blocos `## … (≈ N min)` e a linha **Tempo** dão o ritmo; ✂ marca o slide que dá para
encurtar. Entre parênteses, em verde no apresentador, vai o que fazer, não o que dizer: (clique),
(vídeo), (pausa), (aponte), (se perguntarem). Depois de editar, rodar `AI/SAM/notas_defesa.py`.

**Tempo:** 25 minutos para 31 slides. A fala completa tem cerca de 3.600 palavras: uns 26 minutos a
140 palavras por minuto, ou seja, passa um pouco. Os slides com ✂ (6, 9, 10, 17 e 30) somam uns
4 minutos; diga só a primeira frase de cada parágrafo deles e o tempo fecha.

**Cliques:** só três slides montam por partes: o 16 (joelho, quatro passos), o 23 (a conclusão da H1)
e o 24 (os braços sobre a chapa). Nos outros, um clique troca de slide. Os vídeos (14, 15 e 21) e a
animação (8) começam sozinhos ao entrar no slide.

---

## Abertura e problema (≈ 5 min)

**1. Capa.** Boa tarde. Obrigado, professor Everson e professor Igor, por aceitarem participar da banca, e obrigado, professor Rafael, pela orientação.

Eu sou o Henrique e vou apresentar meu trabalho de conclusão de curso, intitulado ARIA: Pipeline hierárquico de visão computacional para marcação automatizada de anomalias por pseudo-rotulagem em chapas de rochas ornamentais com critério parametrizado por litotipo, orientado, como eu disse, pelo professor doutor Rafael Silva Guimarães.

Em outras palavras: é um sistema que marca anomalias em chapas de rocha ornamental seguindo um critério diferente para cada litotipo. E quando eu digo litotipo, estou falando do nome comercial que aquela rocha tem, como o Preto São Gabriel, por exemplo.

**2. Rochas ornamentais no Espírito Santo.** Antes do problema, o contexto. O Espírito Santo é o maior produtor e exportador de rochas ornamentais do Brasil, e Cachoeiro de Itapemirim é um polo desse setor.

(aponte o fluxo) O ARIA entra em uma etapa do caminho da chapa que fica depois do beneficiamento: a inspeção de qualidade. (aponte a inspeção) É onde um inspetor olha a superfície da chapa polida e a classifica pela qualidade comercial, e é essa classe que define o preço de venda do produto.

**3. Hoje a decisão está na cabeça de quem olha.** E essa inspeção é manual, feita a olho nu. A decisão que o inspetor toma pode variar com o turno, com a iluminação do ambiente, com o cansaço ao longo do dia, seja físico ou mental, com a experiência do profissional e até com o mercado e o cliente, o que a torna muito subjetiva.

E esse é o maior risco: duas chapas equivalentes podem sair com classes diferentes, e não há onde conferir qual regra decidiu. Não dá para comparar inspetores, nem auditar a decisão tomada. Ou seja: o critério existe, mas está na cabeça de cada inspetor, e ninguém consegue consultá-lo.

**4. Defeito ou desenho? Depende da rocha.** E ainda existe mais uma dificuldade: as anomalias variam também com o litotipo. Nessas duas imagens vemos linhas cortando ambas as chapas. (aponte a da esquerda) Na ipanema_beige, por mais granulada que seja, a textura é uniforme, e a linha interrompe esse padrão. (aponte a da direita) Já na white_olympus, essas linhas são naturais e compõem o desenho da rocha.

Então não existe um critério só que sirva para todas as rochas. A mesma coisa é defeito numa e beleza na outra. E isso torna a automatização por visão computacional ainda mais difícil.

**5. Duas perguntas, uma hipótese.** Daí saem duas perguntas.

A primeira: dá para escrever esse critério? Tirar da cabeça do inspetor e colocar num conjunto de parâmetros explícito, versionável e específico por litotipo?

E a segunda: escrito desse jeito, ele marca melhor do que um critério único, aplicado a todas as rochas?

Essa segunda vira a hipótese: um critério de marcação parametrizado por litotipo produz marcações mais alinhadas ao julgamento humano, medido em auditoria cega, do que um critério único e global. E essa auditoria cega eu mostro mais adiante.

**6. De onde o ARIA parte.** ✂ Como trabalhos relacionados, eu trouxe três principais.

O DeepStoneAI, trabalho do qual eu fiz parte, classificou os 45 litotipos deste mesmo conjunto de dados com uma rede Xception. O ARIA reproduz esse classificador com alguns ajustes.

O FracStoneAI, do qual sou primeiro autor, segmentou defeitos com o YOLO11 a partir de anotação feita à mão. E ele mostrou como a anotação carrega o critério de quem anota.

E o Boxes2Pixels mostrou que um modelo de fundação pode gerar os rótulos para treinar um segmentador menor. Daí vem o arranjo de Professor e Aluno.

(aponte o quadro do ARIA) O ARIA contribui com a calibração por litotipo, a regra do limiar, a varredura offline, o experimento de quatro braços e as três ferramentas usadas na metodologia. Essas contribuições vão fazer mais sentido ao longo da apresentação.

## Como o sistema funciona (≈ 9 min)

**7. Professor e Aluno.** Esta é a arquitetura do ARIA. Ela tem duas linhas.

A de cima roda fora de produção, uma vez só por litotipo. A etapa de seleção escolhe quatro chapas de cada rocha, e com elas eu calibro as palavras e os limiares daquela rocha. Com esse critério, o SAM3, que é o modelo escolhido como Professor, marca as anomalias nas chapas. O resultado são polígonos que serviriam para treinar o Aluno.

A de baixo é a produção, chapa por chapa: o classificador identifica o litotipo, e o Aluno daquele litotipo específico, que utiliza YOLO11, marca rápido.

E por que dois modelos? O SAM3 é um modelo grande e pesado, mas tem duas vantagens: é zero-shot, ou seja, não precisa de um treinamento específico antes, e é guiado por texto. Em vez de exemplos desenhados à mão, o que chamamos de ground truth, ele recebe palavras para saber o que deve marcar. Mas é caro demais para rodar em cada chapa da linha. O YOLO é leve e roda em tempo real.

(aponte o destaque) Este TCC avalia a qualidade do Professor. O que está tracejado, o treino do Aluno, é parte do trabalho futuro.

**8. Do conjunto de dados às marcações.** (animação) Esta animação mostra o mesmo caminho em movimento.

As chapas saem do conjunto de dados e passam pelo classificador. É ele que manda cada chapa para o seu litotipo. Aqui aparecem apenas cinco para visualização.

Cada quadro desse (aponte) é o mesmo SAM3, mas configurado com as sondas e os limiares daquele litotipo. Mais para a frente eu explico o que são as sondas e os limiares; por enquanto, cada bolinha que acende é uma sonda, na cor da máscara que ela gera. E são essas máscaras que, no futuro, viram o treino do Aluno.

**9. Muito mais fotos de umas rochas que de outras.** ✂ O conjunto de dados é público: no total são 34.630 fotos de chapas polidas, de 45 litotipos diferentes, já divididas em treino, validação e teste, na proporção 70, 15 e 15.

O problema é o desequilíbrio: tem litotipo com 106 fotos e tem litotipo com 4.588. Por isso dividi os litotipos em quatro faixas pelo volume de fotos.

Esta versão trabalha a faixa A: os 11 litotipos com mais de mil imagens, que somam 24.128 fotos. (aponte a barra) Isso é 70% de todas as fotos. Quatro deles eu julguei como sendo movimentados, que são aquelas rochas cheias de veios e manchas naturais, onde quase sempre é mais difícil separar defeito de desenho.

**10. O classificador, reproduzido.** ✂ O primeiro estágio é a Xception do DeepStoneAI, reproduzida com alguns ajustes.

Mudei o arcabouço, de Keras para PyTorch, partindo dos mesmos pesos iniciais. A resolução ficou em 480 por 480, e a normalização segue a do ImageNet.

A diferença que importa é a das partições. O DeepStoneAI sorteou de novo as imagens entre treino, validação e teste. Eu usei as partições originais do conjunto. Parece um detalhe, mas o próximo slide mostra que muda o resultado.

**11. A acurácia depende de como se divide.** Com as partições originais, o classificador acerta 96,72%. Quando eu sorteio por imagem, como no original, chego a 99,92%, acima dos 99,21% do DeepStoneAI.

Por que a diferença? Muitas fotos de um litotipo são de chapas serradas do mesmo bloco, quase iguais entre si. No sorteio por imagem, chapas vizinhas caem no treino e no teste.

(aponte os quadros) Aqui cada cor é um bloco. À esquerda, no sorteio por foto, quase todas as cores do teste já apareceram no treino. À direita, na divisão original, o teste pode trazer uma cor nova, um bloco que o treino nunca viu.

(aponte as chapas) O caso mais claro é a white_superiore: acertou 35 de 37 na validação e zero de 36 no teste. As chapas de teste são mais acinzentadas, com veios retos e paralelos, enquanto as do treino são brancas, com veios ramificados. Parecem de outro bloco, e talvez fotografadas com outra iluminação.

Então os 96,72% são o número honesto para uma chapa nova.

**12. O SAM3 procura por palavras.** Agora o Professor. O SAM3 é um modelo de segmentação que recebe uma palavra e devolve as regiões da imagem que correspondem a ela.

Eu chamo cada palavra de sonda. São sete, nesta lista: vein, crack, stain, dark patches, light spot, scratch e white stain. Ao lado de cada uma está o que ela costuma ativar na prática, e cada uma tem a sua cor, a mesma das máscaras na chapa.

Para cada região encontrada, o SAM3 dá uma confiança, de zero a um. O limiar decide a partir de qual confiança a região vira marcação. (aponte a chapa) Nesta chapa da siena_white, no piso de confiança saem 531 detecções; no limiar que eu escolhi, 26. A mesma imagem, as mesmas palavras; só o limiar muda.

Um detalhe importante: a sonda serve para achar candidatos, não para dar nome ao defeito. Uma mancha pode ser achada por stain ou por dark patches. Por isso o rótulo final é uma classe só: anomalia.

**13. Quatro imagens por rocha.** Para calibrar cada rocha, escolho quatro imagens, cada uma com um papel.

A descoberta é a chapa mais rica em feições, a que tem o maior número de tipos diferentes de anomalia. Nela eu decido quais sondas entram para aquela rocha.

As outras três decidem o limiar: uma sutil, uma típica e uma forte. O limiar de cada sonda é um só e precisa funcionar nas três ao mesmo tempo. Ele tem que ser baixo o bastante para pegar os defeitos fracos da sutil, e continuar marcando os evidentes da forte, enquanto a típica dá uma visão da chapa mais comum daquele litotipo.

E a escolha é sempre manual, só da partição de treino. Usar o próprio SAM3 para escolher as imagens seria raciocínio circular.

**14. A ferramenta de seleção.** (vídeo) Para escolher as imagens, fiz esta ferramenta. É uma demonstração com a interface e as escolhas reais da siena_white.

Ela mostra as imagens do treino em grade. Primeiro eu passo por várias imagens para conhecer o conjunto: como são as anomalias e o que deveria ser marcado. Aos poucos, vou vendo qual imagem poderia entrar em cada uma das quatro vagas. Aí eu abro uma em tamanho grande, olho, e marco para a vaga. A ferramenta já passa para a próxima vaga e mostra no topo as que eu já escolhi, para comparar com as anteriores.

Tudo fica gravado num arquivo: qual imagem foi para qual vaga, e quando. Se eu trocar uma depois, a troca também fica registrada.

**15. A ferramenta de calibração.** (vídeo) Esta é a ferramenta de calibração, também com a siena_white.

Na lateral, eu escolho a rocha e as sondas que quero testar, e posso acrescentar uma sonda nova para explorar. Na aba Descoberta, eu vejo o que cada sonda acha na chapa mais rica, para decidir quais entram.

Na aba Limiar, o slider muda o limiar de confiança nas imagens de calibração, escondendo as marcações abaixo dele conforme eu passo. Ele abre no valor da regra, que eu explico mais para frente. Quando desço muito, a chapa alaga de marcações. Conforme subo, só ficam as de confiança mais alta.

Na aba Fechar, aparecem lado a lado o limiar da regra e o meu, com as contagens. E, para salvar, é obrigatório escrever o critério. Na siena_white eu escrevi: "subi até o ponto em que a vaga típica para de marcar matriz limpa". Tudo vai para o calibracao.json: os dois limiares, as contagens e o critério.

**16. A regra do joelho.** Agora falando sobre o limiar da regra: é basicamente um jeito automático de escolher o limiar de cada sonda, com a mesma regra para todas as rochas. Essa é uma curva real, da sonda vein na siena_white.

Primeiro, para cada limiar, é feita a contagem de quantas detecções passam desse limiar, somando as três imagens. Quanto mais alto o limiar, menos detecções: é a curva que desce.

(clique) Depois, os dois eixos são normalizados entre zero e um, e o limiar vai em escala logarítmica, porque a confiança se concentra nos valores baixos.

(clique) Após isso, é traçada uma corda, que é uma reta que liga as duas pontas da curva.

(clique) E por último, o joelho, que é o ponto da curva mais distante da corda. É onde a queda rápida termina: abaixo dele, cada passo acrescenta muita marcação; acima, subir o limiar tira pouca coisa. Aqui ele fica em 0,1453. O meu limiar, 0,3351, está mais à direita, ou seja, com ele ficam menos marcações.

(clique) E a regra foi fixada antes da primeira calibração, com as mesmas constantes para os 45 litotipos. Ela não foi ajustada depois de ver resultado.

**17. Rodar uma vez e filtrar depois.** ✂ Para o slider responder na hora, mudei a forma de rodar o SAM3.

O jeito ingênuo, em cima, é rodar o modelo de novo a cada valor do limiar. Isso leva minutos a cada ajuste.

O jeito do ARIA, embaixo: rodo o SAM3 uma vez, no piso de confiança, guardo todas as detecções com a confiança de cada uma, e o limiar vira só um filtro. Leva milissegundos, sem placa de vídeo.

Isso funciona porque o próprio modelo já aplica o limiar como um filtro, depois de detectar. É como fotografar uma vez e decidir o recorte depois, na própria foto.

Mas eu não quis só confiar no código, então fiz um teste. Peguei uma imagem e, para quatro sondas e oito limiares, fiz as duas coisas: rodei o SAM3 de verdade naquele limiar, e filtrei o que tinha capturado uma vez só. Isso dá 32 comparações. E eu comparei tudo: quantas detecções sobraram, a confiança de cada uma e cada ponto do contorno, sem tolerância, ou seja, tinha que ser idêntico, não parecido. Deu igual nas 32. E eu repeti isso três vezes, em duas versões da biblioteca.

## O que a calibração mostrou (≈ 2 min)

**18. A regra acha a posição; o humano define o nível.** Depois de calibrar as 11 rochas, eu comparei o limiar da regra com o meu.

(aponte as três imagens) Nesta chapa da ipanema_beige, com a mesma imagem e as mesmas palavras, a regra deu 23 marcações, e o meu limiar, 4. Essa mancha roxa grande é o fundo granulado da pedra, ou seja, a regra marcou o desenho da rocha como defeito.

Nem sempre a regra marcou a matriz, como aqui, mas eu sempre subi o limiar: o meu ficou acima do da regra em 45 de 45 pares de litotipo e sonda, com uma mediana de 3,3 vezes.

Mas os dois andam juntos: a correlação entre eles é de 0,71. O que quer dizer que onde a regra corta alto, eu também cortei alto. É como Celsius e Fahrenheit: os números são diferentes, mas concordam sobre qual dia foi mais quente. A regra acha a posição de cada sonda; o humano define o nível.

**19. O limite do vocabulário.** Nas rochas movimentadas, apareceu um problema diferente. (aponte a chapa) Esta é a white_mirage. No limiar da regra, a chapa fica quase toda coberta; no meu, 9 marcações.

Mas o problema ali não é o limiar. O SAM3 não foi treinado com conhecimento geológico nem comercial de rochas. Para algumas anomalias dessas rochas, nenhuma das sete palavras acerta. Subir ou descer o limiar só troca marcar demais por não marcar nada.

Aumentar o volume do rádio não faz tocar uma estação que ele não sintoniza. Guardem essa ideia: ela volta no fim.

## O experimento e o resultado (≈ 7 min)

**20. Quatro braços, cada um mudando uma coisa só.** Agora falando sobre o experimento. Ele compara quatro braços, que são basicamente quatro jeitos de configurar o Professor. E cada braço muda só uma coisa em relação ao de cima.

O Único usa todas as sondas, e o limiar sai da regra calculada com as 11 rochas juntas, como se fossem uma rocha só. O Regra-todas usa a mesma regra, só que calculada para cada rocha separada. O Regra-autor troca as sondas pelas que eu escolhi. E o Ajustado troca também o limiar pelo meu.

A H1 compara os dois primeiros. Os dois são automáticos, e a única diferença entre eles é calcular a regra por rocha ou com tudo junto. Então, se a H1 der errado, não tem como culpar outra coisa. Comparar com o Ajustado não seria justo, porque seria comparar o meu olho com uma regra.

(aponte os círculos) Os círculos mostram quanto cada braço marcou: o Único marcou 11.964 regiões nas 33 chapas de teste, e o Ajustado, só 474.

**21. A auditoria cega.** (vídeo) Para saber qual braço marca mais parecido com uma pessoa, eu fiz uma auditoria cega.

A avaliadora vê uma marcação por vez, como no vídeo, e responde uma pergunta só: você marcaria esta região como defeito? Sim, não ou não sei. Ela não sabe de qual braço veio a marcação. As marcações são reais, e as respostas que aparecem no vídeo são as dela.

Foram 33 chapas do teste, três de cada rocha, e 420 marcações sorteadas entre os quatro braços.

E aí eu tiro duas medidas. A precisão: de tudo o que o braço marcou, quanto ela aceitou. E o recall relativo funciona assim: eu junto tudo o que a avaliadora aceitou, vindo dos quatro braços. Digamos que deu 100 defeitos. Aí eu pergunto, para cada braço: desses 100, quantos ele também marcou? Se ele marcou 80, o recall dele é 80%. É relativo porque só conta o que algum braço achou: o defeito que nenhum braço marcou fica de fora.

A avaliadora é a referência, e ela não teve contato nenhum com a calibração. Eu também julguei, separado, mas o meu julgamento não decide a H1.

**22. A regra de decisão foi escrita antes.** Antes de mandar o pacote para a avaliadora, eu deixei escrito como ia decidir o resultado. Assim eu não podia escolher a regra depois de ver os números.

Comparando dois braços, podem acontecer três coisas.

A primeira é a dominância: um braço é melhor numa medida e não é pior na outra. Aí ele vence. E "melhor" aqui quer dizer melhor de verdade: o intervalo de confiança da diferença tem que ficar todo acima de zero, ou seja, não pode ser só sorte da amostra.

A segunda é a troca: cada braço ganha numa medida. Por exemplo, um acerta mais do que marca, e o outro acha mais coisas. Nesse caso, quem desempata é a precisão.

E a terceira é o empate: não tem diferença de verdade em nenhuma das duas medidas. Aí a H1 não é confirmada.

**23. O resultado da H1.** Esse é o resultado. Olhem primeiro a coluna da precisão: o Único teve 28,3%, e o Regra-todas, 28,6%. Ou seja, praticamente igual: a diferença é de 0,3 ponto, e o intervalo vai de menos 8 a mais 8.

Agora o recall: o Único achou 81,7% do que foi aceito, e o Regra-todas, 50,3%. São 31 pontos de diferença, com o intervalo todo abaixo de zero.

(clique) Pela regra que eu escrevi antes, isso é dominância do Único: empatou numa medida e ganhou na outra. Então a H1 não se sustenta nesta amostra. O Único marca 1,64 vez mais e acha 1,62 vez mais, com a mesma precisão.

(pausa) O que quer dizer que calcular a regra por rocha mudou o quanto se marca, mas não a qualidade do que se marca.

**24. Os quatro braços sobre a mesma chapa.** Para ver isso numa chapa de verdade: essa é uma shadow_white, uma chapa típica da amostra.

(clique) O Único fez 387 marcações, o Regra-todas, 254, o Regra-autor, 250, e o Ajustado, 30. A avaliadora aceitou 8 das 29 que foram sorteadas desta chapa, 28%, bem perto dos 29% da amostra inteira.

E dá para ver de onde vem o recall do Único: ele cobre mais da chapa. Marcando mais, ele acerta mais coisas, mas erra na mesma proporção.

**25. Por que a H1 não se sustentou.** Eu vejo três motivos para isso.

O primeiro: a regra não sabe o que é defeito. Ela só conta quantas detecções passam em cada limiar. Então, calculada por rocha, ela muda o quanto se marca, mas não o quê.

O segundo: o critério humano varia. A avaliadora e eu demos a mesma resposta em 75,5% dos itens, com um kappa de 0,32, que é acima do acaso, mas longe de uma concordância completa. Se valesse o meu julgamento, o resultado se inverteria, só que por pouco, e isso não se mantém quando as chapas também são sorteadas de novo. E isso é justamente o problema que o trabalho aponta lá no começo, aparecendo nas próprias marcações: o critério muda de pessoa para pessoa.

O terceiro: quem calibrou não é geólogo. Na nevada_black, eu calibrei a sonda light spot para marcar as partes brancas. Só que elas eram cristais de plagioclásio, que fazem parte da rocha e até dão valor a ela.

E a amostra é pequena: 33 chapas e 420 marcações. Com esse tamanho, o intervalo da precisão vai de menos 8 a mais 8 pontos, ou seja, uma diferença menor que isso não ia aparecer. E o ideal seria ter um ground truth, alguém desenhando à mão todos os defeitos de cada chapa. Sem isso, o recall só pode ser relativo, e a borda das marcações não foi medida.

**26. O que fica de pé.** Mesmo assim, três resultados ficam de pé.

O primeiro: o ajuste humano melhora a precisão. Com as mesmas sondas, ela sobe de 30,5% para 48,7%, mas o recall cai. E esse ganho também aparece no meu julgamento. A ressalva é que o experimento não separa conhecer a rocha de simplesmente marcar menos.

O segundo: as rochas são diferentes para o modelo. Quando eu junto as 11, o joelho de crack e de dark patches cai para perto do piso, e essas duas sondas fazem 77% das marcações do Único. E isso não depende de julgamento humano nenhum.

O terceiro: o erro tem endereço. O caso da nevada_black está escrito: uma sonda, um limiar e uma frase no calibracao.json. Então quem conhece a rocha pode ler, discordar e corrigir, sem precisar treinar nada de novo. Se o critério ficasse só na cabeça de quem marca, o mesmo erro ia se repetir sem ninguém saber por quê.

**27. Melhor caso da amostra.** Quando a sonda conhece a rocha, a marcação já serve. Nesta siena_white, a avaliadora aceitou 17 das 19 marcações sorteadas. Em verde, as aceitas.

Mas faço questão de dizer: esse é o melhor caso entre as chapas com mais de dez marcações julgadas, e não o típico. O típico é o da shadow_white, perto de 29%.

É parecido com o FracStoneAI: a precisão geral não é a melhor, mas já tem casos em que o sistema entrega uma marcação útil, e eles mostram o caminho.

## Fechamento (≈ 2 min)

**28. O limiar resolve o quanto. A palavra limita o quê.** (pausa) Se eu fosse resumir o trabalho numa frase, seria esta.

O limiar, calibrado por rocha, controla o quanto se marca. Mas mexer no corte não faz uma sonda marcar o que ela não reconhece. Então o próximo passo é o vocabulário, e trazer para a calibração quem conhece as rochas.

**29. Contribuições.** São cinco contribuições, e nenhuma depende de a H1 ter dado certo.

Primeiro, um protocolo de calibração em duas etapas: as sondas escolhidas pela imagem de descoberta, e o limiar conferido em três imagens.

Segundo, uma regra de limiar igual para todas as rochas, com cada vez que eu discordei dela registrada por escrito.

Terceiro, a prova de que filtrar o que foi capturado dá exatamente o mesmo que rodar o modelo de novo, o que leva a calibração de minutos para milissegundos.

Quarto, um experimento de quatro braços, cada um mudando uma coisa só, avaliado às cegas e com a decisão escrita antes.

E quinto, três ferramentas, de seleção, de calibração e de auditoria, que garantem o protocolo e gravam cada decisão.

E de brinde, o que apareceu no classificador: a acurácia neste conjunto público depende de as chapas virem de blocos que o modelo já viu.

**30. Limites e trabalhos futuros.** ✂ As imagens foram reduzidas a 644 pixels, então um defeito muito fino pode sumir. Eu não tenho formação em geologia. Não existe uma referência desenhada à mão, então o recall é só relativo, e a borda das marcações não foi medida. São três chapas por rocha, uma avaliadora, que não é inspetora, e só a faixa A.

E os trabalhos futuros saem desses limites: especialistas fazendo a calibração, podendo vetar feições como o plagioclásio; uma regra calibrada por julgamentos, e não por contagem; vocabulário para as rochas movimentadas, inclusive ensinando ao modelo os termos geológicos e comerciais; as outras faixas; e treinar o Aluno, comparando um especialista por rocha com um generalista.

**31. Obrigado.** Muito obrigado pela atenção. O código e os dados de calibração estão no repositório. Fico à disposição para as perguntas.

(se perguntarem algo que tem anexo: clique no tema nesta tela e use o "← voltar" para retornar.)

---

## Anexos, para as perguntas

- **Perguntas prováveis:** respostas prontas (por que 644 pixels, a avaliadora e o autor, o ritmo do
  julgamento, a H1, a regra, o gabarito).
- **Sete chapas com os quatro braços:** clique na linha e nos botões. Útil se perguntarem "o Único
  sempre marca mais?" (não: na ipanema_beige 213 o Regra-todas marca mais).
- **As 33 chapas:** a tabela completa.
- **Marcações nas 11 rochas, limiares, configuração, secundárias, sensibilidade, escala log, duas
  máquinas:** cada um responde a uma pergunta técnica específica.
