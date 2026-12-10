# Modo apresentador — plano de construção

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** tecla P na apresentação da defesa abre uma janela de apresentador (miniaturas do atual e
do próximo, fala do roteiro, relógio com ritmo no rodapé, lista de slides e anexos) sincronizada
com a janela do projetor.

**Architecture:** a apresentação (`index.html`) continua dona da navegação e expõe `window.ARIA`.
`espelho.js` é o lado da apresentação na conversa (papel *sala* ou *miniatura*, pela URL);
`apresentador.html` é o centro: recebe o estado da sala por `postMessage` e o repassa às duas
miniaturas (`iframe` de `index.html?modo=miniatura`). A fala vem de `midia/notas.js`, gerado do
`roteiro.md` por `AI/SAM/notas_defesa.py`.

**Tech Stack:** HTML/CSS/JS sem biblioteca, `file://`; Python 3.13 (`AI/.venv`); playwright (já usado
por `videos_defesa.py`) com o Chrome instalado (`channel="chrome"`) para verificar.

**Spec:** `docs/superpowers/specs/2026-12-10-modo-apresentador-design.md`

## Global Constraints

- Abre com duplo clique, off-line, por `file://`: nada de servidor, `fetch` ou CDN.
- Sem apertar P, a apresentação se comporta exatamente como hoje.
- Nada do modo apresentador aparece na janela do projetor.
- A fala tem uma fonte só: `apresentações/defesa/roteiro.md`.
- Python sempre por `AI/.venv/Scripts/python.exe`; caminhos ancorados em `Path(__file__)`.
- Commit só quando o Henrique pedir (CLAUDE.md): os passos de commit deste plano ficam de fora.
- Teclas no apresentador: → Espaço PageDown Enter avançam; ← PageUp Backspace voltam; Home/End;
  A lista; Esc fecha a lista; + − letra da fala; I relógio (inicia, pausa, retoma); R zera; T tema.
- Meta de 25 minutos e blocos lidos do roteiro; fundo do apresentador sempre escuro.

## Review Focus

- **F5 no apresentador no meio da fala:** ele se reconecta à sala e o relógio continua de onde
  estava (estado do relógio em `localStorage`). Teste na Task 3 e na Task 4.
- **F5 na janela do projetor:** o apresentador volta a receber o estado sem ser reaberto. Task 3.
- **Foco dentro da miniatura:** depois de clicar na miniatura, as setas ainda conduzem o projetor (a
  miniatura repassa a tecla em vez de navegar sozinha). Task 2 e Task 3.
- **P apertado duas vezes:** não abre um segundo apresentador; foca o que existe. Task 3.
- **Roteiro fora de compasso com os slides** (slide cortado sem rodar o gerador): o apresentador
  mostra um aviso em vez de exibir a fala errada. Task 3.

---

### Task 1: gerador da fala (`notas_defesa.py` → `midia/notas.js`)

**Files:**
- Create: `AI/SAM/notas_defesa.py`
- Create: `AI/SAM/test_notas_defesa.py` (roda com `python test_notas_defesa.py`, sem pytest)
- Create (gerado): `apresentações/defesa/midia/notas.js`

**Interfaces:**
- Produces: `ler_roteiro(texto: str) -> dict` com `total_min: int`,
  `blocos: list[{nome: str, min: int, itens: list[int]}]` (posições dos itens, 0-based) e
  `itens: list[{n: int, titulo: str, texto: str, corte: bool}]`;
  `slides_principais(html: str) -> list[str]` (ids das `<section class="slide…">` sem `anexo`, em
  ordem); `montar(roteiro: dict, ids: list[str], gerado_em: str) -> dict` levanta `ValueError` se
  `len(itens) != len(ids)`.
- Produces: `window.NOTAS = {gerado_em, total_min, blocos: [{nome, min, ids}], falas: {<id>: {n,
  titulo, texto, corte}}}` em `midia/notas.js`.

- [ ] **Step 1: testes** em `test_notas_defesa.py`, sobre um roteiro de exemplo em texto:
  `**Tempo:** 25 minutos` → `total_min == 25`; dois blocos `## Abertura (≈ 4 min)` e
  `## Fim (≈ 3 min)` → `[("Abertura", 4), ("Fim", 3)]`; o bloco `## Anexos, para as perguntas` (sem
  ≈) encerra a leitura; item `**5. De onde o ARIA parte.** ✂ DeepStoneAI: o classificador` em duas
  linhas → `n == 5`, `titulo == "De onde o ARIA parte."`, `corte is True`, texto sem `✂`, sem `**`,
  linhas unidas por espaço; `slides_principais` de um HTML com `s1`, `s24b`, `anexo-x` →
  `["s1", "s24b"]`; `montar` com 2 itens e 3 ids → `ValueError`; e o roteiro real contra o
  `index.html` real dá 29 falas, `falas["s24b"]["n"] == 25`, `falas["s14"]["corte"] is True`.
- [ ] **Step 2:** rodar `AI/.venv/Scripts/python.exe AI/SAM/test_notas_defesa.py` → falha (módulo
  não existe).
- [ ] **Step 3: implementar** `notas_defesa.py`. `main()` lê `roteiro.md` e `index.html` de
  `RAIZ/"apresentações"/"defesa"`, grava `midia/notas.js` (`json.dumps(ensure_ascii=False)`,
  UTF-8), imprime `29 falas, 5 blocos (22 de 25 min)` e sai com código 1 e a contagem dos dois lados
  quando não bate. Avisa (sem parar) se os números do roteiro não forem 1..N.
- [ ] **Step 4:** rodar os testes → `ok`; rodar `notas_defesa.py` → gera `notas.js`.

### Task 2: ganchos no `index.html` e `espelho.js`

**Files:**
- Modify: `apresentações/defesa/index.html` (IIFE principal, ~linhas 806-876; uma linha `<script
  src="espelho.js">` depois do script principal)
- Create: `apresentações/defesa/espelho.js`
- Create: `AI/SAM/verificar_apresentador.py` (playwright, Chrome sem janela; imprime cada
  verificação e sai com 1 se alguma falhar)

**Interfaces:**
- Produces (`window.ARIA`, mantendo `mostrar(id)`): `avancar()`, `recuar()`, `irPara(id)`,
  `trocarTema()`, `estado() -> {id: string, passo: number, tema: "escuro"|"claro"}` (`passo` = quantos
  grupos `data-passo` estão visíveis) e `aplicar({id, passo, tema})` (mostra o slide sem mexer na
  pilha do "← voltar", revela os `passo` primeiros grupos, aplica o tema sem gravar).
- Produces: evento `document` `"estado"` com `detail = estado()`, disparado ao fim de `mostrar`, de
  cada passo revelado ou escondido e da troca de tema.
- Produces (mensagens, todas `{tipo, …}`, `targetOrigin "*"`):
  - sala → apresentador: `{tipo:"estado", estado}`, `{tipo:"clique", x, y}` (clique feito direto no
    projetor);
  - apresentador → sala: `{tipo:"ola"}`, `{tipo:"cmd", cmd:"avancar"|"recuar"|"tema"}`,
    `{tipo:"cmd", cmd:"ir", id}`, `{tipo:"clique", x, y}`;
  - miniatura → apresentador (`parent`): `{tipo:"estado", estado}`, `{tipo:"indice", slides:[{id,
    titulo, anexo}]}` (uma vez, ao carregar), `{tipo:"clique", x, y}`, `{tipo:"tecla", key}`;
  - apresentador → miniatura: `{tipo:"aplicar", estado, avancar: bool}`, `{tipo:"clique", x, y}`.
  - `x, y` em coordenadas do slide (1600 × 900), convertidas pelo retângulo do slide ativo.
- Papel pela URL: `?modo=miniatura` → miniatura; senão, sala. Na miniatura: `<html
  class="miniatura">`, `#ajuda` escondido, `HTMLMediaElement.prototype.play` não toca, cliques e
  teclas interceptados na captura e repassados ao `parent`. Clique repetido (`{tipo:"clique"}`) é
  despachado como `MouseEvent("click")` no `elementFromPoint` com `clientX/Y`, marcado para não ser
  interceptado nem reenviado.
- Na sala, P abre `apresentador.html#<id>` com `window.open(…, "aria-apresentador", "popup")`; se a
  referência existe e não está fechada, só dá `focus()`. A sala aprende o apresentador pelo
  `event.source` do `ola` (sobrevive a F5 dos dois lados).

- [ ] **Step 1:** instalar `playwright` no `AI/.venv` (`pip install playwright`); conferir
  `chromium.launch(channel="chrome")`.
- [ ] **Step 2: verificações** em `verificar_apresentador.py`: (a) sem P, ← → percorrem os 29
  slides e o 13 tem 4 passos, como antes; (b) `ARIA.estado()` no s13 depois de dois avanços →
  `{id:"s13", passo:2}`; `aplicar({id:"s21", passo:1})` mostra o s21 com o passo 1; (c) em
  `?modo=miniatura`, clicar não troca o slide e a tecla → não avança; o vídeo do s11 fica parado.
- [ ] **Step 3:** rodar → falha.
- [ ] **Step 4: implementar** os ganchos e o `espelho.js`.
- [ ] **Step 5:** rodar → passa; `verificar_fatos.py` continua 26/26.

### Task 3: `apresentador.html` (miniaturas, fala, lista, sincronia)

**Files:**
- Create: `apresentações/defesa/apresentador.html` (estilo e script próprios; carrega
  `fontes/fontes.css` e `midia/notas.js`)
- Modify: `AI/SAM/verificar_apresentador.py`

**Interfaces:**
- Consumes: mensagens e `window.ARIA` da Task 2; `window.NOTAS` da Task 1.
- Produces: funções puras no script da página, usadas pela Task 4: `fala(id) -> {n, titulo, texto,
  corte} | null`, `numero(id) -> number | null` (posição entre os principais, do `indice`).

Arranjo (spec): em cima, "AGORA · n de 29" com a miniatura do atual (clicável) e "PRÓXIMO · n ✂"
com a do próximo (`pointer-events:none`); no meio, a fala (título em negrito + texto; `+`/`−` mudam a
letra, guardada em `localStorage`); no rodapé, o relógio (Task 4) e a linha de atalhos; a lista (A)
cobre a tela: principais numerados e anexos; clicar manda `{cmd:"ir", id}`. "Próximo" = miniatura
recebe `{aplicar, estado, avancar:true}`; se o estado devolvido é igual ao atual, mostra "fim" (último
slide) ou "anexo: use ← voltar". Sem notícia da sala por 3 s, faixa "projetor desconectado"; `ola`
para `window.opener` a cada 1 s. Ids principais do `indice` diferentes das chaves de `NOTAS.falas` →
faixa "o roteiro não bate com os slides: rode notas_defesa.py" e a fala some.

- [ ] **Step 1: verificações:** P abre um popup e P de novo não abre outro; → no apresentador leva
  sala e miniatura juntas pelos 29 slides e pelos 4 passos do 13; o "próximo" no s12 é o s13 sem
  passos, e no s13 é o s13 com um passo a mais; vídeo do s19 tocando na sala e parado nas
  miniaturas; A → clicar "Uma chapa não é a amostra" leva a sala ao anexo, clicar a 3ª linha da
  tabela na miniatura muda a imagem da sala, e "← voltar" na miniatura volta; clicar na metade
  direita da galeria pela miniatura avança a galeria da sala; tecla → com o foco dentro da
  miniatura avança a sala; F5 na sala e F5 no apresentador → voltam a sincronizar; `notas.js` com um
  id a menos → aparece a faixa do roteiro.
- [ ] **Step 2:** rodar → falha.
- [ ] **Step 3: implementar** `apresentador.html`.
- [ ] **Step 4:** rodar → passa. Captura de tela do apresentador num slide com ✂ para o Henrique ver.

### Task 4: relógio e ritmo no rodapé

**Files:**
- Modify: `apresentações/defesa/apresentador.html`
- Modify: `AI/SAM/verificar_apresentador.py`

**Interfaces:**
- Consumes: `numero(id)`, `fala(id)`, `NOTAS.blocos`, `NOTAS.total_min`.
- Produces: `ritmo(decorrido_s: number, id: string) -> {plano_s: number, diff_s: number} | null`
  (null em anexo). `plano_s` = minutos dos blocos anteriores + `min` do bloco × (posição do slide no
  bloco ÷ tamanho do bloco), em segundos.

Rodapé: botão ▶/❚❚ (mesmo efeito da tecla I), tempo corrido `mm:ss`, "faltam mm:ss" (passou da meta:
"+mm:ss" em âmbar), "<bloco>: no ritmo | X min atrasado | X min adiantado" (|diff| < 60 s é "no
ritmo"; minutos arredondados para baixo) e a hora certa `hh:mm`. Parado até I. Estado
`{acumulado_s, inicio_ms|null}` em `localStorage` (`aria-relogio`). Atraso ≥ 60 s e próximo com ✂ →
o selo ✂ do "PRÓXIMO" fica âmbar.

- [ ] **Step 1: verificações:** `ritmo(0,"s1").plano_s == 0`; `ritmo(0,"s6").plano_s == 240`
  (começo do 2º bloco); no s11 (6º de 10 do bloco de 7 min) `plano_s == 240 + 420*5/10`; `ritmo(…,
  "anexo-33") === null`; o relógio fica em 00:00 sem I, anda depois de I, para com I, zera com R, e
  sobrevive a F5 do apresentador.
- [ ] **Step 2:** rodar → falha. **Step 3:** implementar. **Step 4:** rodar → passa.

### Task 5: documentação

**Files:**
- Modify: `docs/pendencias.md` (como abrir o modo apresentador; rodar `notas_defesa.py` depois de
  editar o roteiro; testar Win+P → Estender no dia)
- Modify: `CLAUDE.md` (seção Comandos: `notas_defesa.py` e `verificar_apresentador.py`)
- Modify: `apresentações/defesa/roteiro.md` (uma linha no topo: a fala do apresentador sai daqui)

- [ ] **Step 1:** editar os três. **Step 2:** rodar `test_notas_defesa.py`,
  `verificar_apresentador.py` e `verificar_fatos.py` uma última vez; resumo do que mudou para o
  Henrique.
