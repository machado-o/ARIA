# Pendências

Caixa de entrada do que está em aberto. Decisões fechadas ficam no [`decisoes.md`](decisoes.md);
o estado de cada parte do sistema, no [`roadmap.md`](roadmap.md).

Regra da casa: item fechado sai daqui. Se ele deixou um fato que precisa ser lembrado, o fato vai
para o documento certo (decisão, dataset, arquitetura). O histórico completo está no git; a
versão anterior a esta reorganização é a do commit `fb24729`.

Última atualização: 07/12/2026

---

## Por onde retomar

➡️ **Próximo (desde 07/12/2026): preparar a defesa, em 14/12/2026 às 13h** (adiada de 09/12, 15h;
informado em 10/12). O texto foi
entregue à banca (confirmado pelo Henrique em 07/12). Edições no texto ficam
para depois da defesa (decisão do Henrique, 07/12): as melhorias abertas abaixo esperam até lá.
Para a defesa, rever a *Leitura de banca* (item 6 da revisão em sessões) e preparar a resposta
sobre a Marcelli e o critério compartilhado (mesmo item).
A apresentação está em `apresentações/defesa/index.html` (abrir no navegador; **F** tela cheia,
setas para navegar), com o roteiro em `apresentações/defesa/roteiro.md`. Figuras e vídeos saem de
`AI/SAM/figuras_defesa.py`, `figuras_defesa_qualitativas.py` e `videos_defesa.py`; os números do
slide se conferem com `AI/SAM/verificar_fatos.py`. **Revisão final feita (11/12):** o vídeo da
auditoria fica. **Rodada do Henrique (11/12):** títulos curtos (de tema, não de frase), menos texto,
animação do caminho dataset → litotipo → máscaras (novo slide 7), classificador em dois slides
(configuração e resultado). Em 12/12 saiu o slide "Detecções com vários pedaços" (D21, era o 17): agora são 30 slides; no mesmo dia entrou um slide 2 novo, "Rochas ornamentais no Espírito Santo" (cadeia lavra → beneficiamento → inspeção → venda), e são 31. **Roteiro reescrito por inteiro (12/12)**, a pedido do Henrique, que no ensaio não sabia o que falar em vários slides: fala completa em parágrafos, com transições e indicações (clique, vídeo, se perguntarem); cerca de 3.600 palavras, uns 26 min, com ✂ nos slides 6, 9, 10, 17 e 30. O `notas_defesa.py` e o apresentador passaram a aceitar vários parágrafos por fala. **Próximo:** o Henrique grava uma passada falando
"slide N" a cada troca; a transcrição (faster-whisper no `.venv`) dá a fala e o tempo por slide, e é
dela que saem os cortes (decisão dele) e o `roteiro.md` com as palavras dele. O roteiro atual só ganhou
falas provisórias para os slides novos. O `verificar_apresentador.py` tem números do deck antigo
(29 slides, joelho no 13): atualizar quando os slides estabilizarem.
**Vídeo do calibrador refeito (11/12, 70 s):** barra lateral (sondas em exame, sonda exploratória),
Descoberta, Limiar e Fechar; sai de `videos_defesa.py calibrador`, sem tocar em Capturar, Adicionar
ou Salvar. Todo vídeo tem agora uma barra clicável embaixo e as teclas `,` (−5 s), `.` (+5 s) e `K`
(pausa), que funcionam também pela tela do apresentador.
**Animação do slide 7 (11–12/12):** banco de dados → classificador → 5 litotipos (cada quadro com
"SAM3" e as sondas calibradas, na cor das máscaras) → pilhas de chapas marcadas. Miniaturas e sondas
saem do `fluxo_defesa.py` (7 chapas por litotipo: 4 de calibração + 3 do teste). Fala combinada: a
animação mostra a **arquitetura**; no experimento o litotipo veio da pasta do dataset, não do
Xception; é **um** SAM3 configurado por litotipo; as marcações viram treino do Aluno (futuro).
**Ainda a fazer:** fala do vídeo do calibrador no `roteiro.md` (agora 70 s). As explicações
adiadas de 11/12 estão na seção "Para estudar antes da defesa", abaixo.
A versão preparada para 09/12 está guardada em `apresentações/defesa/versao-09-12.html` (usa as mesmas
`midia/` e `fontes/`; a cópia exata, com as figuras daquele dia, é o commit `ae103db`). O número do
rodapé dos slides é automático (posição do slide), desde 10/12.
**Modo apresentador (10/12):** no `index.html`, a tecla **P** abre a tela do apresentador (slide atual
e próximo, fala do roteiro, relógio com ritmo no rodapé: **I** inicia/pausa, **R** zera; **A** lista de
slides e anexos). No dia: abrir o `index.html` no monitor, P, arrastar a apresentação para o projetor
e apertar F; conduzir pela tela do apresentador. **Testar antes, no PC da sala, o Win+P → Estender**
(é a única parte que não deu para testar daqui). Depois de mexer no roteiro ou nos slides, rodar
`AI/SAM/notas_defesa.py`. Desenho e plano em `docs/superpowers/specs/2026-12-10-modo-apresentador-design.md`
e `docs/superpowers/plans/2026-12-10-modo-apresentador.md`.

**Plano do Henrique (22/11/2026), nesta ordem:**

1. tratar as pendências que faltam, uma a uma;
2. rever o texto do TCC parágrafo por parágrafo com o Claude (bom momento para a skill
   `humanizer`, usando só a parte que tira vícios de texto de IA: o TCC continua em terceira
   pessoa e tom acadêmico);
3. mandar uma versão ao Rafael, ainda sem os resultados da auditoria (ele não pediu nem deu data);
4. o Henrique faz os julgamentos dele na auditoria.

**Prazos:** versão escrita para a banca em **03/12/2026** (o Rafael adiou de 02/12);
defesa em **14/12/2026, às 13h** (era 09/12, 15h, confirmada em 30/11; adiada, informado em 10/12).
Publicação até fevereiro de 2027 (informada em
19/11).

**Ideias e análises da sessão de 25/11:** ver [`reflexao.md`](reflexao.md), seção 12 (próximos
passos sugeridos). As que forem aceitas entram aqui como itens.

---

## Para estudar antes da defesa (o Claude explica)

Assuntos em que o Henrique pediu uma explicação antes de 14/12, para responder se a banca perguntar.
Riscar quando explicado. As perguntas prováveis da banca, com respostas curtas, já estão em
[`reflexao.md`](reflexao.md), seção 9 (lidas em 30/11; o texto foi revisto por elas, item 6 da
revisão em sessões); os anexos da defesa têm seis delas em slide ("Perguntas prováveis").

Pedidas em 11/12 (mensagem da rodada de revisão; numeração dos slides de hoje, 31 slides):

- [ ] **Slide 16, a regra do joelho:** explicar cada frase do slide ("entendo em partes").
- [ ] **Slide 17, rodar uma vez e filtrar depois:** pesquisar se a varredura offline do limiar já
  existe na literatura; se não, ela entra como contribuição (já está na lista do slide 6).
- [ ] **Slide 23, o resultado da H1:** como dizer o resultado ("minha maior preocupação para a
  apresentação").
- [ ] **Slide 24, os braços sobre a mesma chapa:** por que o recall do Único é 81,7% e não 100%,
  se ele marca tudo.
- [ ] **Slide 25, por que a H1 não se sustentou:** o que quer dizer "a regra não sabe o que é
  defeito".
- [ ] **Slide 26, o que fica de pé:** explicar o slide.
- [ ] **D21 (o slide "Detecções com vários pedaços" saiu em 12/12):** o que mudou para os contornos
  pararem de ser ligados por retas. Só se a banca perguntar.

Do dia 13/12 e de antes:

- [ ] **Perguntas prováveis da banca** (`reflexao.md`, seção 9): repassar uma a uma, em simulação
  (o Claude pergunta, o Henrique responde). Inclui hipótese que mudou, autor que calibrou e julgou,
  recall relativo, regra rejeitada 45 vezes, critério único "feito para perder", três chapas por
  rocha, `train/` × `test/`, a `white stain`, o lado esquerdo da curva e os 644 *pixels*.
- [ ] **A Marcelli e o critério compartilhado** (item 6 da revisão em sessões): os agradecimentos
  dizem que o Henrique aprendeu a enxergar defeitos ao lado dela; a banca pode perguntar se os dois
  têm o mesmo critério. Há slide no anexo ("Você aprendeu com a avaliadora…"); ensaiar a resposta.
- [ ] **Boxes2Pixels** (Lendering, Akdag e Bondarev, arXiv 2026; Seção 2.8): como funciona (caixa
  desenhada → SAM → máscara ruidosa → segmentador compacto), como trata o ruído das máscaras e em que
  o ARIA difere. Pedido em 13/12. Resumo no anexo "Trabalhos relacionados, em detalhe" da defesa.

## Auditoria cega do experimento

O pacote `AI/SAM/auditoria/pacote_aria-auditoria-20261119.zip` (16,8 MB, fora do git) tem 420
marcações, 60 por estrato, de 32 das 33 chapas sorteadas do `test/` (uma chapa entrou no sorteio
mas nenhuma marcação dela foi sorteada). Em 23/11 o aplicativo passou a afastar até a chapa
inteira; desde 24/11 os dois PCs têm o mesmo `.zip` (conferido por hash: só o `index.html` mudou).
O sorteio não se refaz (ver `CLAUDE.md`).

- [X] Mandar o `.zip` para a avaliadora, **Marcelli da Fonseca Carvalho** (estudante de
  Engenharia de Minas). Ela extrai, abre o `index.html`, julga quantas conseguir e devolve o
  `.json` exportado. Enviado em 26/11.
- [X] (30/11, 420 de 420, em `auditoria/respostas/`) A Marcelli julgou e devolveu.
- [X] (30/11, 420 de 420, em `auditoria/respostas/`) O Henrique julga a mesma amostra, separado: cada um na sua tela, sem ver nem comentar a
  resposta do outro, e sem abrir `itens.json` nem `limiares.json` antes.
- [X] (01/12) `auditoria_analisar.py` rodado com os dois `.json`.
- [X] (01/12) As sete análises secundárias da emenda de 25/11 da **D4**: `auditoria_secundarias.py`
  (um avaliador por vez) e `auditoria_concordancia.py` (as que exigem os dois).
- [X] (01/12) Resultado da avaliadora e decisão da H1 na 4.4.1; o do autor passou à 4.4.2;
  concordância e análises secundárias na 4.4.3; 5.1, resumo e abstract atualizados.

**Previsão do Henrique, registrada antes dos julgamentos (25/11):** a Marcelli deve marcar menos
coisas como defeito do que ele. Não se confirmou: ela respondeu "sim" em 121, ele em 69.

---

## Texto do TCC

### Falta para fechar

- [X] **Resultado do experimento** (01/12): H1 refutada, com número no texto, no resumo, no
  abstract e na conclusão.
- [X] **Data da defesa** (30/11): envio à banca em 03/12 (adiado de 02/12), defesa em **09/12/2026**, adiada para **14/12/2026, às 13h** (informado em 10/12). O
  `\approvaldate` está em 14/12. **Aprovado em 14/12/2026.** A folha de aprovação oficial (SIPAC,
  assinada pela banca) entrou como `pre_textuais/aprovacao.pdf` em 16/12. O termo de autorização do
  repositório fica para o depósito na biblioteca: falta preencher campus e dados do autor, e
  conferir a marcação "FAPES" em agência de fomento.
- [X] **Título definitivo** (30/11): o do `macros.tex`.
- [X] **`white stain`**: sem frase no texto (30/11). Resposta do Henrique para a banca: ao testá-la
  na calibração viu que era uma boa sonda, mas não para a `san_francisco_green`.

- Conferências na fonte (página da epígrafe; ancoragem em Tversky e Kahneman): dispensadas pelo
  Henrique em 30/11.

### Conferir no Overleaf

O Overleaf é ligado ao GitHub (`machado-o/ARIA`), mas não puxa sozinho: commit novo só aparece lá
depois de *Menu → GitHub → Pull*.

- [X] Puxar o que está no git.

- Conferência visual no Overleaf dispensada pelo Henrique (30/11). O Claude olhou as miniaturas das
  páginas do PDF local de 30/11: capa, figuras e Apêndice A cabem na página.

### Revisão em sessões (plano de 28/11/2026)

O Henrique revisa o texto com o Claude em sessões separadas, cada uma olhando uma coisa só.
**Como cada sessão funciona** (ciclo, parecer antes de editar, ferramentas, compilação):
[`revisao/README.md`](../revisao/README.md). Aqui fica só o estado.
Os `.json` de marcas citados abaixo foram apagados em 01/12 (sessões encerradas); estão no git, no
commit `452d538`.

1. [X] **Estrutura** (28/11). 20 marcas, todas tratadas, com a opinião do Henrique em cada uma.
    Mudou: Introdução com lista de **Contribuições** (1.6) e objetivo 2 reescrito; Cap. 2 sem o
    parágrafo dos prompts contextuais, YOLO logo depois de Professor–Aluno, kappa definido em
    Métricas; Cap. 3 com a subseção "Litotipos de padrão movimentado" em Conjunto de Dados e uma
    seção nova **"Estágio 2 — Professor"** (configuração, "Do contorno ao polígono" e as Sondas);
    Cap. 4 na ordem do Cap. 3 (classificador primeiro), a 4.4 só com as medições dos contornos;
    Cap. 5 retoma a pergunta, os objetivos e as contribuições, ganha **"Escopo e Limitações"** e
    os trabalhos futuros em ordem; "escore" virou "confiança" em todo o texto; resumo com o
    classificador antes da calibração. Marcas: `revisao/marcas/claude_estrutura_2026-11-28.json`.
    - [X] **Segunda passada de estrutura** (28/11, feita pelo Claude sobre o texto já mudado): 6
      marcas em `revisao/marcas/claude_estrutura2_2026-11-28.json`, discutidas e **aplicadas em
      28/11**: (a) "pré-processar" saiu do objetivo 1 e da 3.2 (não houve pré-processamento); (b)
      "três ferramentas" na contribuição 5, no resumo/abstract ("feita numa terceira ferramenta")
      e uma frase na 3.9 remetendo à 3.10; (c) a abertura da 3.5 só remete ao Protocolo; (d) a
      Varredura virou a 3.5.1, primeira subseção do Estágio 2; (e) a 4.2 é "Verificações do
      Professor", com varredura, confiança e contornos como 4.2.1–4.2.3; (f) TODO da H1 movido.
      Compilado: 79 páginas, sem erro, resumo e abstract em uma página. Resumo original: (a) objetivo 1 promete "pré-processar", mas
      só houve o rename da pasta; (b) contribuição 5 e resumo dizem "duas ferramentas", e o
      aplicativo da auditoria é a terceira; (c) a abertura do Protocolo (3.6) e a da nova 3.5
      repetem a ideia de adaptação sem mexer nos pesos; (d) talvez a Varredura (3.8) vire
      subseção do Estágio 2; (e) agrupar 4.2–4.4 numa seção "Verificações do Professor"; (f) mover
      o comentário TODO do resultado da H1, na conclusão, para depois do parágrafo da pergunta de
      pesquisa.
    - [X] **Terceira passada de estrutura** (28/11, noite): 10 marcas em
      `revisao/marcas/claude_estrutura3_2026-11-28.json`, 9 aplicadas: objetivos 3 (Professor) e 4
      (protocolo) trocados, na introdução e na lista da conclusão; Organização do Trabalho com a
      varredura dentro do Professor; tamanho das imagens na 3.2; a 3.9.1 apresenta os braços antes de
      usá-los; o procedimento que verifica a varredura saiu da 3.11 para a 3.5.1 (o label da 3.11
      virou `sec:ambiente`) e a 4.2.1 perdeu o parágrafo repetido; na 5.1, o parágrafo da auditoria
      juntou-se ao da pergunta de pesquisa e os resultados seguem a ordem do Cap. 4, com o do
      classificador como primeiro (redação desse trecho ainda confusa: ver na sessão de escrita).
      **Não aplicada, por decisão do Henrique:** limitações da avaliação (uma só avaliadora,
      autor calibrador e avaliador, "movimentado" classificado pelo autor). Ele trata na defesa, e
      o número de avaliadores vai crescer até a versão final. Compilado: 79 páginas, sem erro.
    - [X] **Quarta passada de estrutura: repetições** (29/11): 15 marcas em
      `revisao/marcas/claude_estrutura4_2026-11-28.json`, todas aplicadas pelo Claude seguindo a
      própria recomendação (pedido do Henrique), com o humanizer. Cada ideia ficou num lugar só:
      FracStoneAI contado na 1.1 (a 2.8 só remete); reprodutibilidade do conjunto público só na 1.5;
      números da escala log só na 4.2.2; a justificativa do braço do autor passou da 3.7 para a 3.10;
      a ancoragem tem o fato na 3.8.2 e a interpretação na 4.3.1; "matriz limpa" só na 3.6; "um
      Professor, braços como filtros" só na 3.9.1; "minutos → milissegundos" saiu da 4.2.1; "retas
      atravessando a chapa" só na 3.5.2; a 4.3.1 perdeu a repetição do registro e da siena_white;
      a white stain é contada na 3.5.3; a 5.1 retoma a 1.1 sem copiar a frase; a 5.2 diz o recall e
      o contorno uma vez só; a 5.3 não repete a 1.3 nem as Limitações (label novo `sec:hipotese`).
      Compilado: 78 páginas, sem erro. **Em aberto:** a 5.2 diz que levar a avaliação a
      profissionais do setor "fica como desdobramento", mas a 5.3 não tem esse item (decidir na
      sessão de consistência, junto com o plano de mais avaliadores).
2. [X] **Fatos: números** (feita em 29/11/2026, direto no terminal, sem marcas no PDF): cada
    número recalculado da fonte (os 11 `calibracao.json`, o cache das vagas pelo `sam_cache`, só
    detecção com peça, os `runs/` do Xception, as pastas do `dataset/`, o `d18_verificado.json` e,
    para a 4.4, o código da preparação da auditoria, imprimindo só os totais que o texto já traz;
    nada de `itens.json` ou `limiares.json` na tela). Quase tudo bateu, inclusive o Apêndice A
    inteiro. Corrigido:
    - 4.4: limiar da regra da *Dark patches* "0,018 a 0,238" → **0,040** a 0,238 (o 0,018 era o
      mínimo do *crack*; o da *Dark patches* é 0,0395, shadow_white).
    - 4.3: "a regra produziu 4.093" → **4.077** (o 4.093 contava 16 detecções sem peça; a razão
      continua ~7×).
    - 4.3.1: quartis "2,1 e 4,7" → **2,3** e 4,7 (método padrão; 2,1 só sai pelo de Weibull).
    - 3.2 e 5.2: "cerca de 1.300 por 800" → **1.360 por 830** (1.386 imagens, 1 em 25 do conjunto:
      mediana 1.361 × 825, de 928–1.733 × 599–1.129); a 3.2 diz "variando de imagem para imagem".
    - Resumo, *abstract*, 4.3.1 e 5.1: os "sete" são 7 dos 11 litotipos (não dos 45 pares), e o
      critério é a matriz limpa deixar de ser marcada. Dos sete registros, três nomeiam a típica,
      um a sutil (santa_cecilia) e três não dizem a imagem; o texto agora diz isso.
      Ficou como está, de propósito: as Tabelas 4.1 e 4.2 contam o que o modelo devolve (inclusive
      detecção sem peça), e o "45 de 76, 18 contornos" (4.2.3) é a medição de antes da D21 (com o
      cache de hoje daria 38 de 76). Compilado sem erro.
      Nota original da sessão: a frase
      "o autor observou que a maior parte das chapas tem a matriz limpa" (3.6 e 3.11.1) foi
      **confirmada pelo Henrique em 28/11**: no `rock_viewer`, alguns litotipos tinham várias
      imagens seguidas com anomalias (o mesmo bloco com defeito), mas no geral predominava a matriz
      limpa.
3. [X] **Fatos: citações** (29/11/2026). 16 marcas em `revisao/marcas/claude_citacoes_2026-11-29.json`,
    respondidas pelo Henrique e aplicadas. Conferiram: epígrafe (Box e Draper), Camargo, Kneedle, Zobel,
    Cohen, Efron, Tversky e Kahneman, VOC, Arpit, Hinton, Soft Teacher, Boxes2Pixels, SAM 3 e FracStoneAI
    (números e "falsos positivos eram defeitos reais", contra o PDF publicado). Mudou:
    - Introdução: "determina o preço da chapa" (saiu "fração relevante da margem", sem página no Vidal);
      López e Tereso passam a ser "classificação de rochas por aprendizado de máquina", não inspeção
      (o López classifica granito por espectrofotômetro, sem imagem).
    - 2.1: "concentram-se na classificação da rocha" (saiu "detecção de descontinuidades"); Castro e
      Frascá ficam, por decisão do Henrique, mas sem "e entre turnos"; concreto e têxteis trocados por
      Koch et al. (2015) e Ngan, Pang e Yung (2011), revisões de inspeção por imagem (Waqar e Sikka
      não eram inspeção).
    - 2.2: Xception em uma frase ("construída sobre convoluções separáveis em profundidade"; a de antes
      dizia que reduz parâmetros, o contrário do artigo); a frase do DeepStoneAI não cita mais o TCC do
      João Victor Araujo, que não é do grupo (ele segue citado como autor do conjunto de dados).
    - 2.3: SAM 1 com "ponto, caixa ou máscara"; a ponte texto–imagem do SAM 3 é "na linha do CLIP", não
      o CLIP.
    - 2.4: pseudo-rotulagem do Lee sem modelo grande/pequeno; YOLO "em tempo real"; Unbiased Teacher
      pelo que ele trata (pseudo-rótulos concentrados nas classes frequentes).
    - `.bib`: Castro e Frascá como organizadoras (`editor` + `editortype = {Org.}`, título e local reais);
      Vidal et al. como editores; Xception no CVPR 2017; Minaee 2022; páginas do Lee (2014). Apagadas as
      entradas sem citação: Rogers, Mahmood, Trist, Davis, Waqar, Sikka e o TCC do Araujo (2022).
      Compilado: 78 páginas, sem erro nem citação indefinida.
      **Não verificado:** o texto do Vidal (2013), porque o repositório do CETEM estava em manutenção (as
      duas citações seguem sem página, por decisão do Henrique), e o artigo do Bahiense (2023), que não
      abriu (dados do governo do ES confirmam a liderança nas exportações).
4. [X] **Consistência** (29/11/2026). 38 marcas em `revisao/marcas/claude_consistencia_2026-11-29.json`
    (achados em `achados_consistencia.json`), respondidas pelo Henrique e aplicadas; uma retirada
    pelo Claude (a 11: um Aluno por litotipo é o plano, D6, e o classificador escolher as sondas
    também está certo). Mudou:
    - **Termos.** Braços com nome curto em todo o texto: **Único, Regra-todas, Regra-autor,
      Ajustado** ("Calibrado" confundiria com "critério calibrado"). "Fora de linha" saiu: o
      Professor roda "fora da linha de produção" e a varredura é "sobre a captura" (captura =
      a execução única no piso, definida na 3.5; títulos da 3.5.1 e 4.2.1 mudaram). Sondas em
      minúscula (*stain*, *dark patches*): o tokenizador do CLIP já rebaixa a caixa; o Código 1
      segue o arquivo real. "Vaga" definida na 3.6; Quadro 5 com Descoberta/Sutil/Típica/Forte;
      contagens são de detecções/marcações, não de "regiões"; "arcabouço" só para o PyTorch.
    - **Remissões.** 3.8.2 (duas) → 3.6; 2.3 → 4.2.2; "(Seção 3.10)" repetido na 3.9.1 saiu.
    - **Fatos entre seções.** Verificação da varredura "para um conjunto de sondas"; braço Único
      sobre "os litotipos calibrados (os onze da faixa A)"; "33 imagens de limiar (três por
      litotipo, do treinamento)"; curva do calibrador descrita como é (quatro curvas, duas linhas).
    - **Figura 1 refeita** por `AI/SAM/figura_arquitetura.py` (novo): litotipo, SAM 3, um Aluno
      por litotipo; "dataset" e "train" ficam em inglês, por decisão do Henrique.
    - **ABNT.** Fontes "Elaborado pelo autor (2026)", Nota em linha própria, sem ponto duplo;
      Código numerado em sequência e com Fonte, "[...]" no campo protocolo; Meyer com apud;
      citação da 1.1 em ordem alfabética; palavra-chave "Segmentação de Imagens" / "Image
      Segmentation", "Pseudo-labelling". `.bib`: partículas (da, de), {E}spírito {S}anto,
      {Industry 4.0}, TCC do Pedro como `@thesis`, Boxes2Pixels como arXiv igual aos outros,
      editoras fora dos artigos. **Sem "Acesso em"**, por decisão do Henrique.
    - 5.3 ganhou "Avaliação por profissionais do setor" (fecha o aberto da estrutura 4).
      Não mudou, por decisão do Henrique: "mais de mil imagens" na 5.2. Ficou como estava: a
      Carion sai com "[s.n.]" em vez de "[S.l.: s.n.]" (efeito do estilo com URL; sem local a pôr).
      Compilado: 79 páginas, sem erro nem referência indefinida.
5. [X] **Escrita** (29/11/2026), aplicada pelo Claude por delegação do Henrique, com o humanizer.
    62 marcas em `revisao/marcas/claude_escrita_2026-11-29.json` (achados em `achados_escrita.json`),
    sobre o PDF do commit `d7ddf1f`. Mudou, sem mudar o sentido:
    - a construção "X, e não Y" ficou só onde o contraste é o ponto; saíram anúncios e aberturas
      que repetiam o sumário (1.7, abertura dos Caps. 2, 3 e 4);
    - frases longas divididas; as sete análises secundárias (3.10.1) viraram lista; três parágrafos
      colados foram separados; o último trecho repetido da 3.11 saiu;
    - palavras que confundiam: "sondagem", "merece uma precisão", "duas grandezas"; e o último
      "varredura fora de linha" (3.8.3), que escapou da consistência;
    - na 5.1, os quatro resultados abrem pelo assunto (o trecho confuso da estrutura 3).
    - Decisões do Henrique: motivo do YOLO11 (ver D10) e "sem parâmetro livre" → "sem parâmetro
      ajustado por litotipo" (1.6 e 3.7), com a sensibilidade na 4.3.1 (script novo).
      Compilado: 77 páginas, sem erro nem referência indefinida.
6. [X] **Leitura de banca** — perguntas prováveis, para a defesa. Texto lido inteiro em 30/11 pelo
    Claude; perguntas e respostas em [`reflexao.md`](reflexao.md), seção 9.
    - Aplicado (decisão do Henrique): a 3.9.2 diz que as medidas contam marcações, e não anomalias
      distintas, com os 57% de sobreposição entre sondas (`AI/SAM/sobreposicao_sondas.py`).
    - Aplicado também: o limite de 200 detecções (3.5), o alcance do intervalo de 95% (3.9.2) e os
      644 *pixels* (5.2, com item novo na 5.3; medição em `AI/SAM/comparar_resolucao.py`). A resolução
      não se troca agora: exigiria recalibrar as 11 rochas e refazer a auditoria.
    - Sem resposta: o motivo dos 644 (não registrado).
    - Achado na sessão de consistência (29/11): os agradecimentos dizem que a Marcelli ensinou o
      autor a "enxergar muitos dos defeitos" e que ele aprendeu "marcando chapas ao lado dela".
      A banca pode perguntar se avaliadora e autor/calibrador compartilham critério (afeta a
      leitura do kappa e a independência da referência). O texto (1.3, 3.9.3) só diz que ela
      não participou da calibração, o que é verdade. Preparar a resposta ou decidir se o texto
      comenta.
    - Parâmetros da regra (29/11): o texto dizia "sem parâmetro livre"; agora diz "sem parâmetro
      ajustado por litotipo", e a 4.3.1 reporta a sensibilidade às constantes 80 e 0,9, medida por
      `AI/SAM/sensibilidade_regra.py`. Na defesa: com início em 0,5 a regra muda em 33 dos 45 pares.
7. [X] **Leitura livre do Henrique** (03/12/2026, noite): 7 marcas dele sobre o `ARIA (9).pdf`,
    parecer do Claude e edição depois do OK, com o humanizer. Mudou:
    - 1.1: o inspetor "classifica a peça pela sua qualidade comercial" (saiu "segue para o cliente,
      é reclassificada ou é descartada"); no parágrafo seguinte, "conteste a classificação de uma
      chapa" e "classes diferentes".
    - 1.1: o inspetor "se cansa ao longo do turno" e a atenção "diminui com as horas de tarefa", e o
      critério depende também "da experiência que acumulou". Citação nova: See (2012), *Visual
      Inspection: A Review of the Literature*, Sandia SAND2012-8590 (conferida no PDF: seções 3.2.4,
      turno; 3.2.5, queda da vigilância; 3.3.7, experiência). A 2.1 ganhou uma frase com o mesmo
      apoio: a decisão varia também dentro de um mesmo inspetor. No `.bib` entrou como `@book`,
      porque o estilo trata `@techreport` como manual e não imprime a instituição.
    - 1.1: "lote" virou *bundle*, com aposto ("as chapas serradas de um mesmo bloco e
      vendidas juntas"). A "normalização em lote" da 3.3 é *batch normalization* e ficou. O resumo
      não ganhou o termo (decisão: jargão sem explicação).
    - 1.1: o FracStoneAI é dito "trabalho anterior do autor" também ali (a 2.8 já dizia).
    - 1.3: a frase do julgamento humano foi reordenada (para cada marcação, a avaliadora responde...).
    - 1.6: o protocolo é descrito em duas etapas, com "o limiar de cada sonda" (antes, "um único
      valor" sugeria um limiar por litotipo).
    - 2.3: "treinado de modo contrastivo" virou o que isso quer dizer (aproximar cada imagem da sua
      legenda e afastá-la das outras).
      Compilado: 89 páginas, sem erro nem referência indefinida.
    - **Leitura final do Claude** (03/12, noite), com o olhar das marcas acima, nos Caps. 3 a 5:
      9 marcas em `revisao/marcas/claude_leitura-final_2026-12-03.json`, todas aceitas e aplicadas.
      "Submetido a três casos" saiu da 3.6 e da 3.8.2 (um limiar só por sonda, conferido nas
      imagens); NMS explicada na 3.5.1; frases reordenadas na 3.5.2, na 3.9.3, na 4.2, na 4.2.1 e na
      5.1; o parágrafo longo da H1 na 5.1 virou dois. Compilado: 89 páginas, sem erro.

### Melhorias aceitas ou a decidir

- [X] **Figura no Cap. 1** (aceita na revisão de estrutura, 28/11): a mesma feição sendo defeito
  numa rocha e desenho valorizado em outra. Só imagens do `train/`. O Henrique escolhe as chapas,
  porque a figura afirma o que é defeito. Escolhido em 30/11: ipanema_beige forte ×
  white_olympus típica (`figuras_tcc.py`, `mesma_feicao`).
- [X] **Figura do aplicativo da auditoria** (30/11): na 3.9.1, tela montada com chapa do `train/`
  por `AI/SAM/figura_auditoria.py`.
- [ ] **Seção 4.4 (contornos) mais rica** (ideia do Henrique, 28/11): análise qualitativa com
  figuras (marcações que acertaram ou não), segmentações sobrepostas e o que isso implica, quais
  sondas geram mais polígonos, tamanho dos polígonos. Exige análise nova sobre o cache; hoje a
  seção tem só as medições da fusão dos contornos.
- [ ] **Figuras que ainda faltam.** Feitas em 26/11 (`AI/SAM/figuras_tcc.py`): as quatro imagens de
  calibração, a curva com o joelho, regra × autor, exemplos por rocha (capítulo 4 e Apêndice B).
  Candidata que falta: um desenho dos braços que se encaixam.
- [ ] **Figura "critério único × calibrado"** sobre uma chapa da amostra. Cuidados:
  1. o braço único foi calculado sobre as 11 rochas da faixa A, não sobre as 45: a legenda diz isso;
  2. chapa do `test/` **só depois do julgamento do Henrique** (antes disso, usar `train/` ou `val/`);
  3. é ilustração, não evidência da H1: incluir também um caso de empate ou em que o calibrado piora.
- [ ] **Parágrafos sugeridos em `reflexao.md`** que ainda não entraram: o trabalho seguindo a
  própria ideia (seção 2); o esforço humano comparado ao FracStoneAI (ideia G); no máximo uma
  leitura conceitual. Entraram em 26/11: a mistura no critério único (4.3), ordem × patamar (4.1),
  a ancoragem (seção 3) e os braços que se encaixam (5.1).
- [ ] **Outros trechos de código no texto.** Hoje só o `calibracao.json` entra. Candidatos: a
  filtragem fora de linha, o joelho, os contornos (D21). O Henrique decide.
- [ ] **`fracstoneai_oliveira2026`** está com `note = {No prelo}`. Quando os anais do Latinoware
  2026 saírem no SOL/SBC, trocar por páginas e DOI.
- [ ] **Ler antes de citar:** a dissertação de Meyer (2003) e o trabalho de Bolonha sobre
  caracterização estética de chapas, ambos vistos só em segunda mão.

---

## Rochas movimentadas

O que se decidiu está na **D20**; o tópico completo, em `dataset.md`.

- [ ] **Opinião de alguém que conheça rocha** sobre as quatro movimentadas, e a classificação
  homogênea × movimentada das rochas da faixa A. Decidido em 22/11: pedir à Marcelli **depois** da
  auditoria, se ela topar mais uma tarefa.
- [ ] **Critério de pertencimento** que outra pessoa consiga aplicar: classificação petrográfica ou
  uma medida tirada da imagem. Hoje a lista é impressão do autor.
- [ ] **Registrar a tentativa com exemplo visual.** O Henrique contou (25/11) que já se tentou
  guiar o SAM por um exemplo visual, em vez de palavra, e que pareceu marcar pior. Falta escrever
  quando foi, em que rocha e como se comparou. É um resultado negativo útil para os trabalhos
  futuros sobre vocabulário.

**A hipótese do autor sobre o vocabulário** (20/10/2026): buscar anomalias por palavras teria um
limite, porque não há palavras para todas as formas que a natureza, a lavra e o beneficiamento
produzem. Os dados apontam nessa direção (autor acima da regra nas 45 sondas, "parece faltar
sonda" em 4 critérios, a `white stain` criada por falta de palavra), e a forma honesta de dizer é:
o limiar resolve o "quanto"; a palavra limita o "o quê", e o limite aparece mais nas rochas com
desenho próprio. A auditoria **não** testa isso, porque só julga o que alguma sonda marcou; a
hipótese fica apoiada nos critérios escritos.

---

## Código (tudo opcional para a entrega)

- [ ] **YOLOE** como braço extra, sem treino, com as mesmas sondas (ideia de 06/11, depois da
  Jacitec). Daria número só com uma auditoria nova, porque o pacote de 19/11 não se refaz. Antes,
  conferir se o ultralytics de cada máquina tem o YOLOE.
- [ ] **Um YOLO generalista como demonstração** de que o pipeline fecha (figuras SAM × YOLO e
  FPS), sem hipótese.
- [ ] **A curva da regra deveria contar peças, e não detecções?** Em aberto na **D21**, com a
  primeira medição. Hoje conta detecções, e a forma da regra está fechada desde 26/09.

Do Experimento 2, agora trabalho futuro (**D6**), ficam sem prazo: o `sam_batch.py`, a área mínima
dos fragmentos, a regra de divisão dos dados do Aluno (por sequência ou por sorteio) e contra o que
ele seria avaliado.

---

## Artigo de PD1 e artigo da LatinoWare

O de PD1 (`apresentações/anteriores/`) fica como entrega, desatualizado (**D13**). O da LatinoWare
foi recusado (06/11/2026) e apagado (01/12; última versão no commit `452d538`). Esta lista só importa
se um dos dois for reaproveitado numa submissão.

Divergências conhecidas: orientador antigo; "SAM" onde é SAM3; "constituir o banco de imagens"
(**D9**); "45 especialistas" sem estratificação (**D6**); o argumento do veio natural (**D3**);
menções à startup (**D1**); TAM, Difusão de Inovações e Teoria Sociotécnica (**D16**); uma lacuna na
literatura que o Boxes2Pixels derruba. Detalhes menores: o abstract cita "ice leke" e o resumo não;
caixa inconsistente em "Stain"/"stain"; "aproximadamente 34.630 imagens"; falta mostrar um caso em
que a segmentação falhou. O material da monografia pode ser portado quando chegar a vez.

O parecer da LatinoWare (submissão #34865) foi encerrado pelo Henrique em 19/11: não orienta mais o
trabalho. A crítica principal, a hipótese sem teste com dados, é a que a auditoria responde.

---

## Registro do que já foi resolvido

Só os marcos, para orientar quem procura no git. Os fatos que importam estão nos documentos.

| Data      | O quê                                                                                                     | Onde ficou                                |
| --------- | ---------------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| 23/08     | Recomeço: decisões renumeradas, `selectRocks/` zerado, bugs de desbloqueio (casing, `class_id = -1`) | D1–D17, `roadmap.md`                   |
| 26/09     | Calibrador pronto; regra do joelho fechada; monografia reestruturada                                       | D17, D18                                  |
| 02–06/10 | Xception reproduzido; os dois números (96,72% e 99,92%)                                                   | D19, `dataset.md` (sequência e blocos) |
| 08/10     | Faixa A selecionada (44 vagas)                                                                             | `roadmap.md`                            |
| 09/10     | Contornos sem ponte; `rock_prompts.json` esvaziado                                                       | D21, D15                                  |
| 10/10     | Quarto braço; `white stain` registrada                                                                  | D5, D8                                    |
| 19/10     | Conferência pós-bug de 10/10 (a `santa_cecilia` refeita sem `vein`)                                  | `CLAUDE.md`                             |
| 20/10     | Faixa A calibrada: autor acima da regra nas 45 sondas                                                      | `resultados.tex`, seção 4.5           |
| 22/10     | Prévia na Jacitec (correu bem; daí a ideia do YOLOE)                                                     | `apresentações/jacitec/`              |
| 06/11     | Monografia compilada pela primeira vez; LatinoWare recusada; conjunto-ouro condicional                     | D7                                        |
| 19/11     | Auditoria cega no lugar do conjunto-ouro; seção 4.5 e Apêndice A; passada de tom                        | D7, D4                                    |
| 22/11     | Versões do texto de 06/11 e 19/11 juntadas (a de 06/11 está no commit `e402f75`)                       | git                                       |
| 23/11     | Experimento 2 e H2 viram trabalho futuro; agradecimentos                                                   | D6                                        |
| 24/11     | Epígrafe e banca (Everson e Igor) no `macros.tex`                                                       | `macros.tex`                            |
| 25/11     | Regra de decisão da H1; `reflexao.md`; apêndice dividido; documentos reorganizados                     | D4                                        |
| 26/11     | Revisão do TCC inteiro; regra da H1 na metodologia; 6 figuras novas e Apêndice B                         | `figuras_tcc.py`                        |
| 01/12     | Repositório organizado: modelos sem uso apagados, material antigo em `apresentações/anteriores/`      | git                                       |
| 01/12     | Auditoria da avaliadora analisada; H1 refutada                                                             | D4, seção 4.4                           |
| 02/12     | Leitura crítica externa: "não sustentada", três limitações novas, "regressão à média" corrigida        | D4, 3.9.3, 3.10, 4.4, 5.1, 5.2          |
| 02/12     | Bootstrap por chapa (exploratório): H1 não muda; ganho do ajuste do autor e vantagem do julgamento do autor ficam no limite | `auditoria_bootstrap_chapas.py`, 5.2 |
| 02-03/12  | Humanizer nos cinco capítulos, sem ponto e vírgula na prosa, revisão de ritmo, dedicatória, resumo enxuto | TCC inteiro, `diretrizes-escrita.md` §1.9 |
| 03/12     | Conferência com o template original (`9458ea9`): só a sigla IC faltava                                   | `siglas.tex`, `macros.tex`              |
