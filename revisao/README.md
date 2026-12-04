# Revisão do TCC: como trabalhamos (instruções para o Claude)

Este arquivo é para você, Claude. Leia antes de qualquer sessão de revisão do texto. Ele está no
git porque o Henrique alterna entre dois PCs e a sua memória local não vai junto.

O estado de cada sessão (feita, pendente, o que mudou) mora em `docs/pendencias.md`, em
*Texto do TCC → Revisão em sessões*. Aqui fica só o **como**.

---

## 1. O ciclo de uma sessão

Cada sessão olha **uma coisa só**: estrutura, fatos (números), fatos (citações), consistência,
escrita, leitura de banca. Não misturar. Um achado de outra sessão vira item em `pendencias.md`,
não marca.

1. **Compilar o PDF do commit atual** (ver §4). As posições das marcas valem para esse PDF.
   Antes, conferir `git status` e `git fetch`: o PDF tem que ser do texto que está no GitHub
   (é o que o Overleaf recebe no pull).
2. **Você lê e marca.** Escrever os achados num `.json` e gerar as marcas com o `marcar.py`
   (§4). Cada nota começa com `[Claude · <sessão>]` e diz o problema, por que importa e, quando
   houver, as opções.
3. **O Henrique lê no `revisao_pdf.html`.** Ele importa o PDF e as marcas, e **responde cada
   anotação somando à nota** (`[Henrique] ...`, logo abaixo da sua). Depois cola o resultado
   pelo botão "Copiar para o Claude" (ou manda o `.json` exportado).
4. **Você dá o parecer, sem editar ainda** (§2).
5. **Só depois do OK dele, editar.** Cada edição vem com resumo do que mudou.
6. **Fechar a sessão:** atualizar `docs/pendencias.md` (o que mudou, o que ficou em aberto, o
   "Por onde retomar"). Commit e push só quando ele pedir.

### O outro sentido: o Henrique marca

O caminho inverso continua existindo: o Henrique grifa o PDF no `revisao_pdf.html`, escreve as
notas dele e cola o resultado (ou manda o `.json`). Aí é você quem responde a cada marca, e o
`mapear.py` diz em que `arquivo.tex:linha` cada uma cai. Esse modo deve vir **no fim**, depois das
sessões pontuais (fatos, citações, consistência), como uma leitura livre dele. Vale o mesmo §2:
parecer primeiro, edição só depois do OK.

## 2. O parecer (antes de qualquer edição)

O Henrique **sempre** quer um parecer antes das edições, mesmo quando ele concordou com a marca.
O parecer responde, para cada anotação que pedir:

- **Pergunta dele:** responder. Ele costuma perguntar "o que é isso?" sobre partes técnicas.
  Explicar em linguagem simples, com analogia e o número que importa, sem jargão.
- **Resposta que você não entendeu:** perguntar, em vez de adivinhar.
- **Decisão incongruente ou pouco natural:** apontar, com o motivo. Exemplos: ela contradiz
  `docs/decisoes.md`, desfaz algo de outra marca ou deixa o texto estranho para a banca. Discordar
  com argumento é parte do trabalho. O norte é ser um bom artigo científico, não concordar com
  ele.
- **Concordância simples ("concordo", "pode tirar"):** não precisa comentar; basta listar no
  plano de edição.
- **Nota que é só lembrete, sem decisão dele** (ex.: mover um `% TODO`): se ele disser "faça",
  faça e explique o porquê.

Feche o parecer com a **lista numerada das edições que você vai fazer** e pergunte se pode
aplicar. Se houver decisão nova de método (não de texto), ela vai para `docs/decisoes.md`, com
data, depois de perguntada com alternativas prontas.

## 3. Hábitos do Henrique a respeitar

- Perguntas de decisão vão em **questionário com alternativas prontas**, não em relatório longo.
- LaTeX com **um parágrafo por linha** (sem quebra manual). Estilo e regras: `docs/diretrizes-escrita.md`.
- Fato se confere em `docs/`, nunca em `apresentações/` (D13).
- **Humanizer sempre** (pedido de 29/11/2026): todo texto novo ou reescrito do TCC passa pela
  skill `humanizer`, só a parte que tira vícios de texto de IA (terceira pessoa e tom acadêmico
  ficam). Com muitas marcas, ele pode pedir que você decida as claras pela sua recomendação; aí
  edite direto e liste o que fez.
- **Auditoria cega:** nenhuma figura, trecho ou exemplo com chapa do `test/` vai para ele antes
  de ele julgar, e o conteúdo de `itens.json` e `limiares.json` não se expõe.

## 4. Ferramentas

| Arquivo | Para quê |
|---|---|
| `revisao_pdf.html` | O Henrique abre no navegador, carrega o PDF, grifa por cor e escreve notas. Em tela estreita vira versão de celular (gavetas, grifo por toque). Para o celular: link privado do Claude (artifact "Revisão do PDF", slug `efd50db3-f4aa-4e66-ae17-c5f4e34e7cfb`); mudou o arquivo, republicar. Lá o download não funciona: o export copia o .json |
| `marcar.py` | Você: achados (`.json` com trecho + nota) → marcas com posição no PDF |
| `mapear.py` | Marca → `arquivo.tex:linha`, mesmo que o texto tenha mudado depois |
| `marcas/` | As marcas de cada sessão, nomeadas `claude_<sessão>_<data>.json`. Apagada em 01/12/2026 (as antigas estão no commit `452d538`): criar a pasta antes de rodar o `marcar.py` |

Cores da legenda: **Sair** (vermelho, remover), **Mudar** (amarelo, reescrever), **Acrescentar**
(laranja, falta algo), **Mover** (rosa, o `marcar.py` acrescenta).

**Compilar** (TinyTeX, pdfLaTeX + BibTeX). O BibTeX não abre caminho com acento: copiar
`apresentações/Overleaf/TCC/` inteira para o scratchpad e compilar lá
(`pdflatex` → `bibtex` → `pdflatex` → `pdflatex`). Conferir no `main.log` se não há `!` nem
`undefined`. O PDF pode ir para `revisao/` como `TCC_<sessão>_<commit>.pdf` (ex.:
`TCC_estrutura2_f55ec40.pdf`), mas **não se commita**: ele apaga depois.

**`marcar.py`** precisa do PyMuPDF, que não está no venv:
`pip install --target <pasta no scratchpad> pymupdf` e `PYTHONPATH` apontando para ela.

```bash
# a partir da raiz
PYTHONPATH=<pasta do pymupdf> AI/.venv/Scripts/python.exe revisao/marcar.py achados.json main.pdf revisao/marcas/claude_<sessão>_<data>.json "[Claude · <sessão>] "
AI\.venv\Scripts\python.exe revisao\mapear.py marcas.json   # ou o .txt colado
```

`achados.json`: `[{"cat": "mudar", "busca": "trecho exato do PDF", "nota": "...", "ocorrencia": 0, "pagina_min": 1}]`
(os dois últimos campos são opcionais). O trecho de busca tem que existir no PDF como está, sem
hifenização de quebra de linha.

## 5. Sessões planejadas (ordem)

1. Estrutura (feita, em quatro passadas; a 4ª só de ideias repetidas)
2. Fatos: números
3. Fatos: citações
4. Consistência
5. Escrita
6. Leitura de banca

Em algum ponto depois da 4, provavelmente no fim: a leitura livre em que o Henrique marca (§1).

O que cada uma confere está em `docs/pendencias.md`.
