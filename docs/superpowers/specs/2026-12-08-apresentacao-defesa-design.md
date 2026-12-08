# Apresentação da defesa do TCC — desenho

Data: 08/12/2026. Defesa: **09/12/2026, às 15h**. Banca: Prof. Rafael Silva Guimarães (orientador),
Prof. Everson Scherrer Borges e Prof. Igor Henrique Beloti Pizetta. Tempo: 25 minutos.

## Intenção

Apresentar o TCC à banca em HTML, numa sala escura, defendendo o trabalho com dados e sem esconder
o resultado: a H1 **não se sustentou nesta amostra** (D4). A apresentação precisa ser bonita,
usar recursos que só o HTML permite (animação, vídeo, anexos clicáveis) e deixar o Henrique pronto
para as perguntas prováveis.

Nesta primeira versão entram **todos** os tópicos do texto e da prévia da Jacitec. O Henrique corta
depois, ensaiando com o relógio. A duração de 25 minutos não restringe a primeira versão.

## Objetivos, não objetivos e o que seria fracasso

- **Objetivos:** cobrir o texto inteiro; contar o resultado de forma direta e defender o trabalho
  com números; mostrar as ferramentas de um jeito bonito; ter respostas prontas nos anexos.
- **Não objetivos:** editar o texto do TCC (fica para depois da defesa, decisão de 07/12); refazer
  análises; mudar qualquer decisão de `docs/decisoes.md`.
- **Fracasso, mesmo funcionando:** um fato no slide que não bate com `docs/` ou com a monografia;
  um slide claro que clareia a sala; a apresentação quebrar sem internet ou num projetor 4:3; o
  resultado da H1 aparecer escondido ou como "refutado" (a palavra é "não se sustenta nesta
  amostra").

## Restrições

- **Fonte dos fatos:** `docs/` e a monografia em `apresentações/Overleaf/TCC/`. Nunca copiar fato de
  `apresentações/anteriores/` (D13). A prévia da Jacitec é referência de tópicos e de visual, não
  de números.
- **Imagens do `test/`** podem ser usadas: o sigilo da auditoria acabou em 30/11. Avaliador novo
  continua cego, mas não há nenhum previsto antes da defesa.
- **`AI/dataset/` é só leitura.** Scripts novos de figura gravam fora dele.
- **Off-line:** fontes, imagens e vídeos dentro da pasta da apresentação. Tem de abrir com duplo
  clique, de um pendrive, sem internet.
- **Projetor desconhecido:** o slide é desenhado em 1600×900 e escalado inteiro para caber na tela,
  com faixas pretas se a proporção for outra. Correção fina, se precisar, fica para o fim.
- **Nomes dos braços:** Único, Regra-todas, Regra-autor, Ajustado (como no texto).

## Abordagens consideradas

**Para a narrativa da H1** (decidido: **mistura de A e B**):

- A. Resultado direto, depois o porquê, depois o que fica. Escolhido como estrutura.
- B. "A pergunta mudou": o experimento revelou que o problema é o *o quê*, não o *quanto*.
  Escolhido como fecho ("O limiar resolve o quanto. A palavra limita o o quê.").
- C. "Duas réguas", começando pela discordância entre avaliadores. Descartado: põe a culpa no
  avaliador logo de cara.

**Para as ferramentas em movimento** (decidido: **C, misto**, para comparar os dois e refazer um
como o outro se o Henrique preferir):

- A. Animação dentro do slide, com a interface real da ferramenta. Usada no **rock_viewer**.
- B. Gravação real e roteirizada (Playwright), com zoom aplicado no slide. Usada no **calibrador**
  e no **aplicativo da auditoria**.
- O Henrique aceita dizer que é uma demonstração. O que importa é ser bonito e com a interface das
  ferramentas.

**Para o estilo:** quatro direções (grafite, lâmina clara, mesa de inspeção, chapa em primeiro
plano) e depois quatro tons escuros. Decidido: **grafite com a serifa do B e tabelas**. Os
rascunhos estão em `apresentações/defesa/rascunhos/`.

## Estilo (decidido)

- Fundo grafite `#15181C`; texto `#ECECE7`, secundário `#A7ADB3`, terciário `#6f767d`.
- **Nenhum slide claro**: na Jacitec, o slide claro funcionou como um flash na sala escura.
- Títulos em **Newsreader** (serifa, peso 600); texto em **Public Sans**.
- Cores com significado fixo: **verde-azulado `#34D6C8` = precisão**, **âmbar `#E0913A` = recall**.
- Números em **tabela** (preferida às barras na prévia).
- Títulos como frase que já diz a conclusão do slide.
- Equilíbrio: não deixar sequência longa só de figuras; alternar com tabela e texto.
- Posições finas ajustadas slide a slide depois de construído.
- Referência aprovada: `apresentações/defesa/rascunhos/previa-grafite.html`.

## Slides

Numeração provisória. "Fazer" marca figura ou mídia que ainda não existe.

### Abertura

1. **Capa.** "ARIA", título completo do TCC (`macros.tex`), autor, orientador, curso, Ifes
   Cachoeiro, **banca, data e logo do Ifes** (`figuras/logoifes.png`). Se ficar feio, volta ao
   essencial.
2. **O problema.** O critério do inspetor varia: olho nu, turno, iluminação, cansaço mental e
   físico, experiência do profissional, comércio local, cliente. Não pode ser comparado nem
   auditado. **Sem o termo "ritmo de produção".** Com imagem de chapa. Atenção: comércio local e
   cliente não têm citação no texto (See 2012 cobre turno, cansaço e experiência).
3. **"Defeito ou desenho? Depende da rocha"** (título provisório, opção a). Figura
   `mesma_feicao.jpg` revelada em duas etapas: primeiro a ipanema_beige com "isto é defeito?",
   depois a white_olympus.
4. **Pergunta e hipótese.** A pergunta de pesquisa em duas partes e a H1 destacada (texto 1.2–1.3).
5. **Trabalhos relacionados** (DeepStoneAI, FracStoneAI e o posicionamento, texto 2.8), curto.

### Como o ARIA funciona

6. **Arquitetura.** `arquitetura_aria.png`; Xception → SAM3 (Professor, fora da linha) → YOLO
   (Aluno, futuro). "O ARIA não troca o YOLO pelo SAM3. Troca quem desenha os exemplos."
   Professor–Aluno e o papel dos rótulos ruidosos (2.4, 2.6).
7. **Dataset e faixas.** 34.630 fotos públicas, 45 rochas, 106 a 4.588 por rocha; quadro das
   faixas; faixa A = 11 rochas e 24.128 fotos; rename da `whte_liberdade`; movimentadas citadas;
   figura de estado do pipeline da Jacitec **se ainda estiver correta** (conferir).
8. **Xception.** Reprodução do DeepStoneAI com as quatro mudanças na receita; 96,72% nas partições
   originais × 99,92% sorteando por imagem (99,21% no original); vazamento do split; analogia da
   lista de exercícios. **Fazer:** figura da white_superiore (treino/validação brancas e
   ramificadas × teste acinzentado e paralelo).
9. **O SAM3 procura por palavras.** Quadro das sondas; sondas de recall, não rótulos (3.5.3);
   rotulagem binária; `white stain` entrou por necessidade. **Fazer:** a mesma chapa com todas as
   detecções no piso × num limiar alto.

### Calibração

10. **Quatro imagens, dois trabalhos.** `vagas_siena_white.jpg` + quadro das vagas; viés de seleção
    por visibilidade; a típica é a chapa comum e costuma ser limpa; só `train/`; seleção manual
    (usar o SAM seria circular).
11. **Vídeo — rock_viewer.** **Fazer:** animação no slide com a interface real (página gerada pelo
    `rock_viewer.build_html`, fotos e escolhas reais do `meta.json`): a câmera percorre a grade,
    destaca a chapa escolhida, mostra a etiqueta da vaga, passa à próxima.
12. **Vídeo — calibrador.** **Fazer:** gravação real do Streamlit, roteirizada, com zoom suave no
    slider, nas quatro imagens reagindo juntas e no critério escrito; fecha no `calibracao.json`.
13. **A regra do joelho, com o cálculo.** Construída em passos por clique: curva N(t) somando as
    três imagens → eixos normalizados (limiar em log) → corda → ponto mais distante = joelho.
    Fórmulas curtas ao lado (Eq. da curva, da normalização e do joelho). Constantes fixas (80
    limiares, início em 0,9 × a menor confiança), descoberta fora da conta, fixadas antes da
    primeira calibração. Por que log: tabela de confiança da siena_white (4.2.2). Base:
    `curva_joelho.png` ou redesenho no estilo.
14. **Varredura sem GPU (D18).** O limiar é filtro posterior; NMS não muda as de confiança alta;
    capturar uma vez no piso = reexecutar; minutos → milissegundos; verificado sem tolerância em
    duas versões. Analogia da foto e do recorte.
15. **Contornos fundidos (D21).** **Fazer:** figura antes (retas ligando os pedaços) × depois (um
    polígono por pedaço).
16. **Regra × autor.** 45 de 45 com o autor acima, cerca de 3,3×; imagem da ipanema_beige forte
    (23 × 4 marcações; `exemplo_ipanema_beige_forte.jpg`); **analogia do termômetro** (correlação
    0,71 nos logaritmos; está na `reflexao.md` 4.1, não no texto); `regra_x_autor.png`.
17. **Movimentadas: o que marcar, e não quanto.** `exemplo_white_mirage_forte.jpg`; razão
    autor/regra igual nos dois grupos (3,15 × 3,58); "sondas insuficientes" em 3 de 4
    movimentadas × 1 de 7; analogia do rádio.

### Experimento

18. **Os quatro braços.** Quadro dos braços (cada um muda um fator); o controle é "e se todas as
    rochas fossem uma só?", pela mesma regra; hipótese falseável. **Fazer:** figura dos braços
    encaixados (Ajustado ⊂ Regra-autor ⊂ Regra-todas; Único à parte).
19. **A auditoria cega.** **Fazer:** gravação do aplicativo da auditoria; se não ficar bonita, usa
    `auditoria_app.png`. Precisão e recall relativo (pooling); não mede recall absoluto nem IoU;
    avaliadora (referência) e autor, separados; kappa; 33 chapas do `test/`, 420 marcações.
20. **Como a hipótese é decidida**, fixado antes dos julgamentos: dominância, troca, empate; por
    que a precisão desempata (rótulo ruidoso; defeito raro); analogia do alarme de incêndio.
21. **Resultado.** Tabela aprovada na prévia (marcações, precisão, recall relativo, pela
    avaliadora); o Único vence por dominância; a H1 **não se sustenta nesta amostra**; ICs da
    diferença (+0,3 de precisão, IC −8,3 a 8,2; −31,4 de recall, IC −46,8 a −12,5).
22. **Os braços lado a lado.** **Fazer:** imagens qualitativas sobre chapas da auditoria. Gerar
    todas as candidatas e mostrar ao Henrique no navegador, cada uma com o argumento ao lado, antes
    de escolher: (1) uma chapa, quatro braços; (2) marcações com o "sim"/"não" da avaliadora;
    (3) uma marcação em que os dois discordaram; (4) uma movimentada confundindo desenho com defeito.
23. **Por que não se sustentou.** Vocabulário (precisão baixa em todos, `white stain`, sondas
    genéricas, sem conhecimento geológico); critério humano (kappa 0,32; pelo autor daria o
    contrário, +5,6 de precisão; ritmo do autor: mediana de 2 s, 59 respostas abaixo de 1 s, contra
    7,4 s da avaliadora); amostra (33 chapas; o IC sorteia marcações).
24. **O que fica de pé.** Ajustado com 48,7% de precisão × ~28% (avaliadora); as rochas são
    diferentes para o próprio modelo (limiar de `crack` varia 10× entre elas; o joelho desaba com
    as rochas misturadas); valor de um critério escrito independente da acurácia (1.5).
25. **"O limiar resolve o quanto. A palavra limita o o quê."** Slide só com a frase.

### Fechamento

26. **Contribuições** (1.6, da mais firme para a menos).
27. **Limitações e trabalhos futuros** (5.2–5.3): 644 pixels, uma avaliadora, só a faixa A;
    vocabulário de sondas, faixas B–D, Aluno YOLO, especialistas do setor, rótulo fraco por chapa
    para o recall absoluto.
28. **Obrigado / Perguntas**, com o índice dos anexos.

### Anexos (clicáveis a partir do slide 28; cada um volta ao índice)

- **Perguntas prováveis**, uma por cartão, cada uma levando a um slide de resposta. Base:
  `reflexao.md` seção 9 e `pendencias.md` item 6. Inclui: por que 644 pixels (motivo não
  registrado; 1.008 custa 57 s × 37 s; limiar muda > 10% em 42 de 45 pares; o limiar vale para uma
  resolução; o Professor roda fora da linha); você e a Marcelli (critério compartilhado; kappa
  tenderia a subir, e mesmo assim deu 0,32; ela marcou mais "sim" que você, 121 × 69); seu ritmo
  de julgamento; "a H1 foi refutada, então deu errado?".
- **Galeria de exemplos** como no Apêndice B: as 11 rochas, forte e típica
  (`figuras/exemplo_*.jpg`), navegável.
- **Tabela de limiares** do Apêndice A.
- **Configuração do SAM3 e do Xception.**
- **Análises secundárias** (4.4.3).
- **Sensibilidade da regra às constantes** (com início em 0,5, a regra muda em 33 de 45 pares).
- **Caracterização da confiança** e **ambiente experimental**.

## Como é feito (decidido e chamadas do construtor)

- **Onde:** `apresentações/defesa/` → `index.html` (a apresentação), `midia/` (vídeos e figuras
  novas), `fontes/` (Newsreader e Public Sans em woff2), `roteiro.md` (fala e tempo por slide,
  como o de PD1, feito depois de o Henrique cortar). Rascunhos ficam em `rascunhos/`. *Chamada do
  construtor.*
- **Um arquivo HTML** com CSS e JS embutidos, sem framework, no padrão da prévia: navegação por
  ← →, espaço, clique; **F** para tela cheia; âncora `#n` por slide; passos dentro do slide
  (revelações) avançam com a mesma tecla. *Chamada do construtor.*
- **Figuras novas** saem de scripts em `AI/SAM/` (como `figuras_tcc.py`), lendo cache e dados reais,
  gravando em `apresentações/defesa/midia/`. Assim cada número da figura é reproduzível. *Chamada
  do construtor.*
- **Gravações:** Playwright + `imageio-ffmpeg` instalados no `AI/.venv`; vídeo em `.mp4` ou
  `.webm`, sem som, em loop, com `<video>`; zoom feito no slide com transformações CSS. *Chamada do
  construtor.*
- **Fatos:** cada número do slide conferido contra a monografia ou o `resultados.json` antes de
  entregar.

## O que fica para o construtor

Posição fina de cada elemento, tamanhos, tempo das animações, escolha do slide de abertura de cada
bloco, e qual das figuras existentes é redesenhada no estilo versus usada como está. Tudo isso o
Henrique revê slide a slide.
