# Roteiro da defesa (14/12/2026, 13h)

O que se espera dizer em cada slide. É um ponto de partida para ensaiar, não um texto para ler:
fale com as suas palavras. Os números conferem com o texto (`AI/SAM/verificar_fatos.py`).

**Modo apresentador:** a fala que aparece na tela do apresentador (tecla P) sai daqui, um parágrafo
`**N. Título.**` por slide, na ordem dos slides; os blocos `## … (≈ N min)` e a linha **Tempo** dão o
ritmo, e ✂ marca o que dá para cortar. Depois de editar, rodar `AI/SAM/notas_defesa.py`.

**Tempo:** 25 minutos para 31 slides dá menos de 1 minuto por slide. Os blocos abaixo têm um tempo
sugerido; se estourar, os candidatos a corte estão marcados com ✂.

**Cliques:** só três slides montam por partes: o 15 (joelho, quatro passos), o 23 e o 24. Nos outros,
um clique troca de slide. Os vídeos (13, 14 e 21) e a animação (7) começam sozinhos ao entrar no slide.

---

## Abertura e problema (≈ 4 min)

**1. Capa.** Boa tarde; nome, título curto ("o ARIA"), orientador, agradecer à banca.

**2. Cada inspetor carrega um critério que ninguém consegue consultar.** Hoje a chapa polida é
inspecionada a olho nu e a classe define o preço. A decisão muda com o turno, a luz, o cansaço, a
experiência de quem olha, o mercado e o cliente. E o problema maior: não dá para comparar nem
auditar. Duas chapas iguais podem sair com classes diferentes, e ninguém sabe qual regra decidiu.

**3. Defeito ou desenho? Depende da rocha.** A mesma feição, uma linha
escura. Na ipanema_beige, ela quebra uma textura uniforme: é defeito, foi marcada. Na white_olympus,
linhas assim são o desenho da pedra: nenhuma foi marcada. Então o critério não pode ser um só para
todas as rochas. Essa é a ideia do trabalho inteiro.

**4. A pergunta tem duas partes.** Primeiro: dá para escrever esse critério, de forma explícita,
versionável e por litotipo? Segundo: escrito, ele marca melhor que um critério único? A H1 é a
segunda parte, medida por auditoria cega.

**5. De onde o ARIA parte.** ✂ DeepStoneAI: o classificador de litotipo, que reproduzi. FracStoneAI,
meu trabalho anterior: anotar à mão mostrou que a anotação carrega o critério de quem anota, e que o
modelo de todas as rochas perdeu para modelos de três rochas isoladas. Boxes2Pixels: a ideia de usar
um modelo de fundação como professor. O que é novo: o professor seguir um critério por litotipo,
escrito num arquivo.

## Como o sistema funciona (≈ 7 min)

**6. O ARIA não troca o YOLO pelo SAM3; troca quem desenha os exemplos.** Leia a analogia: o
Professor (SAM3) é o especialista caro que prepara as provas uma vez; o Aluno (YOLO) aprende com elas
e trabalha rápido todo dia. Este TCC avalia a qualidade das provas. O tracejado é trabalho futuro.

**7. Do conjunto de dados às marcações (animação).** (provisório) Do jeito simples: as imagens saem do dataset, cada uma segue o caminho do seu litotipo, passa pelo critério daquele litotipo e sai com as máscaras.

**8. Muito mais fotos de umas rochas que de outras.** ✂ 34.630 fotos, 45 litotipos, de 106 a 4.588
por rocha. Dividi em faixas; esta versão faz a faixa A, 11 litotipos. Quatro delas são movimentadas,
onde é difícil separar defeito de desenho. (Se perguntarem: corrigi o nome whte_liberdade.)

**9. O classificador acerta 96,72%.** ✂ A diferença para os 99,21% do original vem da divisão: lá
as partições foram sorteadas de novo por imagem, e chapas do mesmo bloco caíram no treino e no teste.
Sorteando assim, chego a 99,92%. Mostrar a white_superiore: 35 de 37 na validação, 0 de 36 no
teste; as de teste parecem de outro bloco. "É uma prova com questões quase iguais às da lista."

**10. Resultado do classificador.** (provisório) 96,72% nas partições originais; sorteando por imagem, 99,92%, acima dos 99,21% do original. A white_superiore: 35 de 37 na validação, 0 de 36 no teste.

**11. O SAM3 procura por palavras, e cada palavra é uma isca.** Sete sondas. Para cada detecção vem
uma confiança, e o limiar decide o que vira marcação. A imagem mostra a diferença: no piso, 531
detecções; no limiar do autor, 26. As sondas servem para achar candidatos, não para dar nome ao
defeito; por isso o rótulo é uma classe só.

**12. Quatro imagens por rocha.** A descoberta decide quais sondas entram. Sutil, típica e forte
decidem o limiar, que precisa funcionar nas três. A típica é a chapa comum, que costuma ser limpa:
se o limiar marca a matriz limpa, está marcando o desenho. Escolhidas à mão, só do treino; usar o
SAM para escolher seria circular.

**13. A ferramenta de seleção (vídeo).** É uma demonstração com a interface e as escolhas reais da
siena_white: a grade, a imagem grande, "marcar esta", e a próxima vaga já com as anteriores no topo.
Deixe o vídeo correr e narre por cima; não precisa esperar o fim.

**14. Calibrar (vídeo).** O slider muda o limiar nas quatro imagens ao mesmo tempo. No vídeo: o
limiar da regra (0,1453), depois um limiar baixo em que a chapa alaga, depois o limiar que escolhi
(0,3351). Para salvar, é obrigatório escrever o critério; leia a frase da siena_white.

**15. A regra do joelho.** (quatro cliques) Contar quantas detecções passam em cada limiar; normalizar
os eixos, o limiar em log; traçar a corda; o joelho é o ponto mais longe da corda, onde a queda
rápida termina. A regra foi fixada antes da primeira calibração, igual para todas as rochas.

**16. Rodar o SAM uma vez e filtrar depois dá o mesmo resultado.** ✂ O limiar é um filtro aplicado
depois da inferência; então capturo uma vez no piso e filtro. Comparei vértice por vértice, sem
tolerância: 32 de 32 idênticas. A analogia: fotografar uma vez e decidir o recorte na foto. A
calibração passou de minutos para milissegundos.

**17. Uma detecção, vários pedaços.** ✂ A biblioteca ligava os pedaços com pontes. Agora cada
pedaço é um polígono, e a marcação continua sendo a detecção.

## O que a calibração mostrou (≈ 2 min)

**18. O autor ficou acima da regra nos 45 de 45 pares.** Na imagem, 23 marcações pela regra contra
4 pelo autor. Em média, o meu limiar ficou cerca de 3 vezes o da regra, mas os dois andam juntos
(correlação 0,71 nos logaritmos). Celsius e Fahrenheit: números diferentes, mesma ordem. A regra
acha a posição de cada sonda; o humano define o nível.

**19. Nas movimentadas, faltou palavra, não limiar.** O quanto marcar seguiu o mesmo padrão; o que
faltou foi sonda para o que essas rochas têm. Na white_mirage, no limiar da regra, a chapa fica
quase toda coberta. "Aumentar o volume do rádio não faz tocar uma estação que ele não sintoniza."

## O experimento e o resultado (≈ 6 min)

**20. Quatro braços, cada um mudando uma coisa só.** O controle não é um número que eu escolhi: é a
mesma regra, aplicada como se as 11 rochas fossem uma só. Por isso a H1 podia dar errado, e é
falseável. A H1 compara Regra-todas com Único. Os círculos mostram o volume de cada braço.

**21. A auditoria cega (vídeo).** Uma marcação por vez: "você marcaria isto como defeito?", sem saber
de que braço veio. 33 chapas do teste, 420 marcações sorteadas. Precisão: do que o braço marcou,
quanto foi aceito. Recall relativo: do que foi aceito, quanto este braço achou. Ele não mede o que
nenhum braço achou. A avaliadora é a referência; eu também julguei, separado.

**22. A regra de decisão foi escrita antes.** Dominância, troca, empate, registrada em 25/11, antes de
enviar o pacote. A precisão desempata porque rótulo errado é aprendido pelo Aluno. O alarme de
incêndio que dispara toda semana.

**23. O Único vence por volume, não por acerto.** Mostre a tabela antes do clique: a precisão é a
mesma, em torno de 28%; o recall do Único é bem maior. (clique) Pela regra fixada antes, o Único
vence por dominância: a H1 não se sustenta nesta amostra. Diga com calma, sem se desculpar.

**24. Os quatro braços sobre a mesma chapa.** (clique mostra os braços) Uma chapa típica: a avaliadora
aceitou 8 de 29 aqui, perto dos 29% da amostra. O Único cobre mais da chapa; é daí que vem o recall.

**25. Por que não se sustentou.** Três razões. A regra só conta detecções: muda quanto se marca, não o
quê. O critério humano varia: kappa de 0,32, e pelo meu julgamento o resultado seria o contrário. E
quem calibrou não é geólogo: na nevada_black calibrei light spot para as partes brancas, e eram
cristais de plagioclásio, que dão valor à rocha. A amostra é pequena; a forma mais forte da H1, com
quem conhece as rochas, ficou sem teste.

**26. O que fica de pé.** O ajuste humano sobe a precisão (30,5% → 48,7%), mesmo que o experimento não
separe isso de marcar menos. As rochas são diferentes para o modelo: misturadas, o joelho desaba. E o
erro tem endereço: o caso da nevada_black está escrito num arquivo, e quem conhece a rocha pode
corrigir sem retreinar nada.

**27. Quando a sonda conhece a rocha, a marcação já serve.** Como no FracStoneAI: a precisão geral
não é a melhor, mas qualitativamente há pontos interessantes. Esta é a melhor chapa entre as que
tiveram mais de dez marcações julgadas: 17 de 19 aceitas. Diga que é o melhor caso, não o típico,
antes que alguém pergunte.

## Fechamento (≈ 3 min)

**28. "O limiar resolve o quanto. A palavra limita o quê."** Pausa. Uma frase: o próximo passo é o
vocabulário, e quem conhece as rochas.

**29. Cinco contribuições que não dependem do resultado.** O protocolo, a regra com divergência
registrada, a prova da varredura exata, o experimento de quatro braços às cegas, as três
ferramentas. E de brinde, a acurácia do conjunto público depender dos blocos.

**30. Limites e futuro.** ✂ Leia os limites você mesmo, antes da banca: 644 pixels, não sou geólogo,
sem referência desenhada, três chapas por rocha, só a faixa A. Futuro: especialistas calibrando com
veto, regra calibrada por julgamento, vocabulário para as movimentadas, as outras faixas, treinar o
Aluno.

**31. Obrigado.** Os anexos ficam aqui. Na pergunta, clique no tema e use o "← voltar".

---

## Anexos, para as perguntas

- **Perguntas prováveis:** respostas prontas (por que 644 pixels, a Marcelli, o gabarito, a regra…).
- **Uma chapa não é a amostra:** sete chapas bem diferentes; clique na linha e nos botões. Útil se
  perguntarem "o Único sempre marca mais?" (não: na ipanema_beige-213 o Regra-todas marca mais).
- **As 33 chapas:** a tabela completa.
- **Exemplos de marcação, limiares, configuração, secundárias, sensibilidade, escala log, duas
  máquinas:** cada um responde a uma pergunta técnica específica.
