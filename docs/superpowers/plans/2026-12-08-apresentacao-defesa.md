# Apresentação da defesa — plano de construção

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** a apresentação da defesa (09/12/2026, 15h) em um HTML off-line, com 28 slides, anexos
clicáveis, figuras novas a partir dos dados reais e três demonstrações em movimento.

**Architecture:** um `index.html` sem framework (CSS e JS embutidos), slides de 1600×900 escalados
para a tela, passos por clique dentro do slide. Mídia em `midia/`, fontes em `fontes/`. Figuras
novas saem de scripts Python em `AI/SAM/`, que leem cache e resultados reais. Gravações por
Playwright.

**Tech Stack:** HTML/CSS/JS puros; Python do `AI/.venv` (numpy, opencv, matplotlib, ultralytics já
instalados); Playwright + imageio-ffmpeg (a instalar no `AI/.venv`, Tarefa 5).

**Spec:** `docs/superpowers/specs/2026-12-08-apresentacao-defesa-design.md`

## Global Constraints

- Fatos só de `docs/`, da monografia (`apresentações/Overleaf/TCC/`) e de
  `AI/SAM/auditoria/resultados.json`. Nunca de `apresentações/anteriores/`.
- Nenhum slide claro. Fundo `#15181C`; texto `#ECECE7` / `#A7ADB3` / `#6f767d`; precisão
  `#34D6C8`; recall `#E0913A`. Títulos Newsreader 600; texto Public Sans.
- Braços: Único, Regra-todas, Regra-autor, Ajustado. Resultado: "não se sustenta nesta amostra",
  nunca "refutada".
- Sem "ritmo de produção" no slide 2.
- Off-line: nenhum `http` em `src`/`href` do `index.html` final.
- `AI/dataset/` só leitura. Scripts gravam em `apresentações/defesa/`.
- Commit e push só quando o Henrique pedir (CLAUDE.md). Nenhuma tarefa comita sozinha.
- Ordem de prioridade (prazo): Tarefas 1–2 tornam a apresentação utilizável; 3–5 melhoram; o que
  faltar às 12h de 09/12 é cortado, e os vídeos caem para a figura existente.

## Review Focus

- Projetor 4:3 ou 16:10: slide inteiro visível, sem corte (Tarefa 1, conferência em 1024×768).
- Sala sem internet: fontes e mídia locais (Tarefa 1, busca por `http`).
- Um número no slide diferente do texto ou do `resultados.json` (Tarefa 2, `verificar_fatos.py`).
- Voltar de um anexo e cair no slide errado; clique acidental avançando dois passos (Tarefa 1).
- Vídeo que não toca ao abrir o arquivo de pendrive (`file://`): sem som, `autoplay muted loop
  playsinline`, formato `.mp4` H.264 (Tarefa 5).

---

### Tarefa 1: motor da apresentação e fontes off-line

**Files:**
- Create: `apresentações/defesa/index.html`
- Create: `apresentações/defesa/fontes/` (Newsreader 400/600/itálico, Public Sans 400/500/600, woff2)

**Interfaces:**
- Produces: `<section class="slide" id="sN">` por slide; dentro dele, elementos com
  `data-passo="k"` (k = 1, 2, …) aparecem em ordem a cada avanço; `<a href="#anexo-x">` navega
  para anexos e o botão "voltar" de cada anexo volta ao slide de origem (pilha de histórico). Estilo
  em variáveis CSS iguais às de `rascunhos/previa-grafite.html`.

- [ ] **Passo 1:** baixar as fontes (CSS do Google Fonts → woff2) para `fontes/` e declarar com
  `@font-face` local.
- [ ] **Passo 2:** escrever o motor: escala `min(innerWidth/1600, innerHeight/900)` centralizada;
  → / espaço / PageDown / clique na metade direita avançam (primeiro os passos do slide, depois o
  slide); ← volta; F tela cheia; Home/End; `#n` abre o slide n e o hash acompanha a navegação;
  vídeos do slide tocam ao entrar e pausam ao sair.
- [ ] **Passo 3: verificar** com o Chrome (claude-in-chrome) em 1600×900, 1024×768 e 1280×800:
  slide inteiro visível, sem barra de rolagem. Esperado: três capturas sem corte.
- [ ] **Passo 4: verificar off-line:** `grep -nE '(src|href)="https?:' apresentações/defesa/index.html`
  → nenhuma linha.

### Tarefa 2: os 28 slides e os anexos com o material existente

**Files:**
- Modify: `apresentações/defesa/index.html`
- Create: `apresentações/defesa/midia/` (cópias das figuras de `Overleaf/TCC/figuras/` usadas)
- Create: `AI/SAM/verificar_fatos.py`

**Interfaces:**
- Consumes: estrutura da Tarefa 1.
- Produces: slides `s1`…`s28` com o conteúdo do spec (seção "Slides"); figura a fazer marcada
  por `<div class="fazer">nome</div>` no lugar, para as Tarefas 3–5 trocarem; anexos `#anexo-*`.

- [ ] **Passo 1:** escrever `verificar_fatos.py`, que lê o `index.html` e confere uma lista fixa
  de pares (texto esperado no HTML, fonte): da avaliadora, 28,3 / 28,6 / 30,5 / 48,7 de precisão e
  81,7 / 50,3 / 22,8 / 5,6 de recall (arredondados a uma casa do `resultados.json`); 11.964 /
  7.289 / 3.086 / 474 marcações; kappa 0,32; 96,72 / 99,92 / 99,21; 34.630; 24.128; 45 de 45;
  3,15 / 3,58. Saída: lista de faltantes, código de saída 1 se houver.
- [ ] **Passo 2: rodar** `..\.venv\Scripts\python.exe verificar_fatos.py` antes de escrever os
  slides. Esperado: falha listando todos os números.
- [ ] **Passo 3:** escrever os slides 1–28 e os anexos segundo o spec, usando as figuras já
  existentes; título-frase em cada slide; tabela para números; slide 13 (joelho) com os passos da
  curva por `data-passo` sobre `curva_joelho.png` até a Tarefa 4 trocar.
- [ ] **Passo 4: rodar** `verificar_fatos.py`. Esperado: nenhum faltante.
- [ ] **Passo 5: verificar** pelo Chrome uma captura de cada slide em 1600×900: nada estoura o
  quadro, nenhum slide claro. Mostrar ao Henrique (ponto de ensaio possível).

### Tarefa 3: candidatas das imagens qualitativas (slide 22)

**Files:**
- Create: `AI/SAM/figuras_defesa_qualitativas.py`
- Create: `apresentações/defesa/rascunhos/qualitativas.html` e as imagens em
  `apresentações/defesa/rascunhos/qualitativas/`

**Interfaces:**
- Consumes: `auditoria/<rocha>/_cache/*.npz` (via `sam_cache.carregar`), `auditoria/itens.json`
  (braço de cada marcação), `auditoria/limiares.json`, `auditoria/respostas/*.json`.
- Produces: as quatro famílias de candidatas do spec (uma chapa × quatro braços; sim/não da
  avaliadora; discordância entre avaliadores; movimentada), várias por família, cada uma com o
  argumento escrito ao lado na página de escolha.

- [ ] **Passo 1:** gerar as candidatas com cores das sondas de `sondas.py`; abrir imagem com
  `np.fromfile` + `cv2.imdecode` se o script não importar o ultralytics.
- [ ] **Passo 2: verificar** que a contagem de marcações por braço em cada candidata bate com o
  filtro dos limiares (`limiares.json`) aplicado ao cache — o script imprime as contagens.
- [ ] **Passo 3:** abrir `qualitativas.html` no navegador para o Henrique escolher; as escolhidas
  vão para `midia/` e substituem o marcador do slide 22.

### Tarefa 4: figuras novas

**Files:**
- Create: `AI/SAM/figuras_defesa.py` (uma função por figura, `main()` gera todas)
- Modify: `apresentações/defesa/index.html` (trocar os marcadores)

**Interfaces:**
- Consumes: `selectRocks/<rocha>/_cache/`, `calibracao.json`, `sam_cache.joelho`,
  `sam_cache.limiares_sugeridos`, `figuras_tcc.curva_joelho` como referência de dados.
- Produces, em `apresentações/defesa/midia/`: `bracos_encaixados.svg` (ou SVG inline no slide 18),
  `joelho_passos_{1..4}.svg` (curva real da `vein` da siena_white, no estilo), `piso_x_limiar.jpg`
  (mesma chapa, todas as detecções no piso × limiar alto), `white_superiore.jpg` (treino/validação ×
  teste), `contornos_fundidos.jpg` (antes × depois da D21).

- [ ] **Passo 1:** gerar as figuras na ordem de peso: braços encaixados, joelho em passos, piso ×
  limiar, white_superiore, contornos.
- [ ] **Passo 2: verificar** o joelho: o limiar marcado na figura é igual ao `limiar_regra` da
  `vein` no `selectRocks/siena_white/calibracao.json` (o script para se não for, como o
  `figuras_tcc.py`).
- [ ] **Passo 3:** trocar os marcadores no `index.html` e capturar os slides afetados.

### Tarefa 5: demonstrações em movimento

**Files:**
- Create: `AI/SAM/gravar_demos.py` (Playwright: calibrador e aplicativo da auditoria)
- Create: `apresentações/defesa/midia/calibrador.mp4`, `auditoria.mp4`
- Modify: `apresentações/defesa/index.html` (slide 11: animação do rock_viewer; slides 12 e 19:
  `<video>`)

**Interfaces:**
- Consumes: `rock_viewer.build_html` (página real da grade) e `selectRocks/<rocha>/meta.json`
  (escolhas reais); calibrador via `streamlit run calibrator.py`; aplicativo em
  `auditoria/pacote/index.html`.

- [ ] **Passo 1:** instalar `playwright` e `imageio-ffmpeg` no `AI/.venv` e o Chromium do
  Playwright.
- [ ] **Passo 2:** slide 11: embutir a grade gerada pelo `build_html` de uma rocha da faixa A,
  com as fotos copiadas para `midia/rock_viewer/`, e animar câmera, destaque e etiqueta da vaga
  pelas quatro escolhas do `meta.json`.
- [ ] **Passo 3:** gravar o calibrador em 1600×900, cursor suave injetado, roteiro: escolher a
  rocha → mover o slider → as quatro imagens reagem → critério escrito. Converter para `.mp4`
  H.264 sem som.
- [ ] **Passo 4:** gravar o aplicativo da auditoria do mesmo jeito (algumas marcações respondidas,
  sem exportar nada para `respostas/`).
- [ ] **Passo 5: verificar** abrindo `index.html` por `file://` no Chrome: os vídeos tocam ao entrar
  no slide. Se a auditoria não ficar bonita, o slide 19 volta para `auditoria_app.png`.
