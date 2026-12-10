# Modo apresentador da defesa — desenho

Data: 10/12/2026. Defesa: **14/12/2026, às 13h** (adiada de 09/12). Tempo: 25 minutos.
Apresentação: `apresentações/defesa/index.html` (desenho original em
`2026-12-08-apresentacao-defesa-design.md`).

## Intenção

O Henrique viu um colega apresentar com um "modo apresentador": a banca vê só o slide no projetor e
quem apresenta vê, no monitor da mesa, o slide atual, o próximo e o texto da fala. Ele quer o mesmo
na defesa. Não tinha uma lista do que queria na tela; a lista abaixo foi proposta pelo Claude e
aceita sem mudanças.

O PC da sala tem **monitor na mesa e projetor**: as duas telas existem. O Henrique não tem
notebook; a apresentação roda nesse PC, aberta de um pendrive.

## Objetivos, não objetivos e o que seria fracasso

- **Objetivos:** na tela do apresentador, (1) o slide atual e o próximo, desenhados como a banca vê;
  (2) a fala do slide, tirada do `roteiro.md`; (3) relógio com ritmo: tempo corrido, quanto falta
  dos 25 minutos e se está atrasado em relação aos blocos do roteiro, com os slides ✂ sinalizados;
  (4) uma lista dos slides e dos anexos para pular direto, principalmente nas perguntas. Serve
  também para ensaiar em casa, com as duas janelas lado a lado.
- **Não objetivos:** reescrever ou mudar os slides; posicionar a janela no projetor sozinho (o
  Henrique arrasta e aperta F); controle pelo celular; relatório de tempo por slide do ensaio
  (ideia para depois, se sobrar tempo).
- **Fracasso, mesmo funcionando:** a apresentação deixar de funcionar sozinha, como hoje; a banca
  ver algo do modo apresentador; a janela do projetor e a do apresentador mostrarem slides ou
  passos diferentes; o `index.html` ficar cheio de código do modo apresentador; a fala mostrada ser
  a de outro slide sem ninguém perceber.

## Restrições

- **Off-line e de duplo clique**, como a apresentação (`file://`, sem servidor). No `file://` o Chrome
  bloqueia o acesso de uma janela ao conteúdo da outra e a leitura de arquivo por `fetch`: a
  conversa entre as janelas é por `postMessage`, e a fala chega num `.js` gerado.
- **Navegador do PC da sala desconhecido** (Chrome ou Edge, provavelmente). Testar no dia, junto com
  o Win+P → Estender.
- **A apresentação continua dona da navegação:** passos (`data-passo`), anexos com "← voltar",
  vídeos, tema (T) e os anexos interativos (tabela das chapas, galeria) seguem com o código que já
  existe. O modo apresentador manda comandos, não reimplementa a lógica.
- **Uma fonte só para a fala:** o `roteiro.md`. Não copiar o texto para o HTML.

## Abordagens consideradas

1. **O mesmo `index.html` nos dois papéis, mais uma janela de apresentador (escolhida).** A tecla P
   abre a janela do apresentador; as miniaturas são a própria apresentação dentro de `iframe`s, então
   ficam idênticas ao projetor. Custa carregar a apresentação três vezes (45 MB de mídia, do disco).
2. **Apresentador só com texto** (títulos do atual e do próximo, fala, relógio). Mais simples e leve,
   mas não mostra o próximo slide desenhado, que é o que ajuda a fazer a ponte na fala.
3. **Migrar para o reveal.js**, que tem modo apresentador pronto. Descartada: reescrever 29 slides e
   14 anexos, os passos e o tema a 4 dias da defesa.

O Henrique escolheu a 1. Ele pensou em reescrever a apresentação do zero com os slides de que mais
gostou; ficou decidido partir da atual (a versão de 09/12 está guardada em `versao-09-12.html`) e
fazer as mudanças de conteúdo uma por vez.

## Como funciona

### No dia

1. Abrir o `index.html` no monitor da mesa. Apertar **P**: abre a janela do apresentador.
2. Arrastar a janela da apresentação para o projetor e apertar **F** (tela cheia).
3. Clicar na janela do apresentador e conduzir dali.

Se algo falhar, fecha-se a janela do apresentador e a apresentação segue como hoje.

### A tela do apresentador

```
┌─ AGORA · 13 de 29 ──────────────────────┬─ PRÓXIMO · 14 ✂ ────────┐
│                                          │                          │
│   [miniatura do slide atual]             │  [miniatura do próximo]  │
│   clicar nela = clicar no projetor       │                          │
│                                          │                          │
├──────────────────────────────────────────┴──────────────────────────┤
│ 13. A regra do joelho. (quatro cliques) Contar quantas detecções    │
│ passam em cada limiar; normalizar os eixos, o limiar em log; ...    │
├──────────────────────────────────────────────────────────────────────┤
│ [▶ I] ⏱ 12:10 · faltam 12:50 · Como funciona: 2 min atrasado · 13:42│
└──────────────────────────────────────────────────────────────────────┘
  → ← avançar/voltar · A anexos e slides · + − letra · I relógio · R zera · T tema
```

- **Agora:** a miniatura do que a banca vê, no mesmo passo. Ela é clicável: o clique é repetido no
  projetor (para a tabela das chapas, a galeria e os links dos anexos nas perguntas).
- **Próximo:** o estado depois de um "avançar": o próximo passo, se o slide monta por partes, ou o
  próximo slide. Num anexo, mostra que o caminho é o "← voltar"; no último slide, "fim".
- **Fala:** título em negrito e o parágrafo do roteiro, em letra grande (+ e − ajustam). Anexos não
  têm fala; mostram o título.
- **Relógio, no rodapé da tela do apresentador** (a banca não o vê): fica parado até o Henrique
  apertar a tecla **I** ou clicar no botão do rodapé; o mesmo atalho pausa e retoma, e **R** zera
  (decisão do Henrique, 10/12: ele escolhe quando começa). Mostra o tempo corrido, quanto falta dos 25 minutos,
  a hora certa e o ritmo: o tempo planejado até o slide atual sai dos blocos do roteiro
  ("Abertura ≈ 4 min" etc.), repartido entre os slides do bloco, e a diferença aparece como
  "no ritmo", "X min atrasado" ou "adiantado". Slide ✂ no "próximo" ganha destaque quando há atraso.
- **Lista (A):** os slides principais e os anexos; clicar pula para lá. Pular para anexo guarda o
  caminho de volta, como o clique nos links de hoje.

### Peças

- **`index.html`:** muda pouco. Uma linha carrega `espelho.js`; o objeto `window.ARIA`, que já existe,
  passa a expor avançar, voltar, ir para um slide e o estado atual, e a apresentação avisa quando o
  estado muda (hoje ela já avisa a troca de slide; falta avisar a troca de passo).
- **`espelho.js` (novo):** o lado da apresentação. A tecla P abre o apresentador; responde aos
  comandos dele e manda o estado (slide, passo, tema) a cada mudança. Quando a página roda como
  miniatura (`?modo=miniatura`), não toca vídeo e repassa os cliques ao apresentador em vez de agir.
- **`apresentador.html` (novo):** a tela acima, com o próprio estilo e o código do relógio, da fala e
  da lista. É o centro da conversa: recebe o estado do projetor e repassa às miniaturas.
- **`midia/notas.js` (gerado):** fala, títulos, ✂, blocos e tempo total, gerado do `roteiro.md` por
  `AI/SAM/notas_defesa.py` (junto dos outros geradores da defesa). Rodar depois de editar o roteiro.
  O script para com erro se o número de falas não bater com o de slides principais do `index.html`,
  e grava a hora em que gerou, que o apresentador mostra discretamente.

## Decisões do Claude (o Henrique pode mudar)

- Tecla **P** para abrir o apresentador; a janela da apresentação continua sendo a principal.
- Tecla **I** para o relógio (iniciar, pausar, retomar) e **R** para zerar.
- Meta de 25 minutos; ritmo pelos blocos do roteiro (somam 22 min, ficam 3 de folga).
- Fala por ordem: o item *n* do roteiro é o slide principal *n*. Os números do roteiro são rótulos.
- O fundo da tela do apresentador (fala, relógio, lista) é sempre escuro, para o monitor da mesa
  não clarear o rosto de quem apresenta numa sala escura. As miniaturas seguem o tema do projetor:
  o T troca o tema do projetor e elas acompanham.

## Fica para quem construir

O formato exato das mensagens, a ressincronização quando uma janela é recarregada (F5), o tamanho e
o arranjo da tela conforme o monitor, e evitar que as miniaturas carreguem vídeo à toa.

## Como verificar

- Abrir pelo duplo clique, apertar P e conduzir os 29 slides pelo apresentador: projetor e
  miniatura sempre no mesmo slide e passo (o 13 tem quatro passos), vídeos tocando só no projetor.
- Ir a um anexo pela lista, mexer na tabela das chapas e na galeria pela miniatura, e voltar.
- Recarregar cada janela no meio e ver as duas se reencontrarem.
- Mudar o roteiro e rodar o gerador; tirar um slide e ver o gerador recusar.
- A apresentação sozinha, sem apertar P, igual à de hoje.
