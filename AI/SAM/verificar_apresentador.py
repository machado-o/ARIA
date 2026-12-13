"""Confere a apresentação da defesa e o modo apresentador num Chrome sem janela (playwright).

Abre os arquivos por file://, como no dia. Imprime cada verificação e sai com código 1 se alguma
falhar. A versao-09-12.html serve de referência: sem apertar P, a apresentação tem de navegar
igual a ela.

Uso, a partir de AI/SAM:  ..\\.venv\\Scripts\\python.exe verificar_apresentador.py
"""
import shutil
import sys
import tempfile
import time
from pathlib import Path

from playwright.sync_api import Page, sync_playwright

PASTA = Path(__file__).resolve().parents[2] / "apresentações" / "defesa"
INDEX = (PASTA / "index.html").as_uri()
VIEW = {"width": 1600, "height": 900}
falhas: list[str] = []


def checar(nome: str, ok: bool, detalhe: object = "") -> None:
    print(("ok      " if ok else "FALHOU  ") + nome + ("" if ok else f"  ->  {detalhe}"))
    if not ok:
        falhas.append(nome)


def abrir(nav, url: str) -> Page:
    pg = nav.new_page()
    pg.on("pageerror", lambda e: falhas.append(f"erro de JS em {url}: {e}") or print("FALHOU  erro de JS:", e))
    pg.goto(url)
    pg.wait_for_timeout(500)
    return pg


VISTO = """() => { const s = document.querySelector('.slide.ativo');
  return [s.id, s.querySelectorAll('[data-passo]:not(.oculto)').length]; }"""


def percorrer(pg: Page, teclas: int = 40) -> list:
    """Aperta → várias vezes e anota (slide, elementos de passo visíveis) a cada tecla."""
    vistos = [pg.evaluate(VISTO)]
    for _ in range(teclas):
        pg.keyboard.press("ArrowRight")
        vistos.append(pg.evaluate(VISTO))
    return vistos


# ------------------------------------------------------------------ Task 2: a apresentação sozinha

def apresentacao_sozinha(nav) -> None:
    ref = abrir(nav, (PASTA / "versao-09-12.html").as_uri())
    nova = abrir(nav, INDEX)
    a, b = percorrer(ref), percorrer(nova)
    checar("sem P, as setas percorrem os slides e passos como na versão de 09/12", a == b,
           next(((i, x, y) for i, (x, y) in enumerate(zip(a, b)) if x != y), None))
    checar("o slide 13 monta em 4 passos", sum(1 for s, _ in b if s == "s13") == 5)
    ref.close()

    nova.evaluate("ARIA.mostrar('s13'); ARIA.avancar(); ARIA.avancar()")
    est = nova.evaluate("ARIA.estado()")
    checar("estado() no 13 depois de dois avanços", est == {"id": "s13", "passo": 2, "tema": "escuro"}, est)
    eventos = nova.evaluate("""() => { const v = []; document.addEventListener('estado', e => v.push(e.detail));
        ARIA.avancar(); ARIA.recuar(); ARIA.trocarTema(); ARIA.trocarTema(); return v; }""")
    checar("cada passo e cada troca de tema avisam o estado",
           [(e["passo"], e["tema"]) for e in eventos] == [(3, "escuro"), (2, "escuro"), (2, "claro"), (2, "escuro")],
           eventos)
    nova.evaluate("ARIA.aplicar({id: 's21', passo: 1, tema: 'claro'})")
    checar("aplicar() mostra o 21 com um passo e o tema pedido",
           nova.evaluate(VISTO) == ["s21", 1] and nova.evaluate("document.documentElement.dataset.tema") == "claro",
           nova.evaluate(VISTO))
    nova.evaluate("ARIA.irPara('anexo-33'); ARIA.aplicar({id: 's5', passo: 0, tema: 'escuro'}); ARIA.recuar()")
    checar("aplicar() não mexe no caminho do ← voltar", nova.evaluate(VISTO)[0] == "s4", nova.evaluate(VISTO))
    nova.close()

    direto = abrir(nav, INDEX + "#s13")
    checar("aberto direto no 13 (ou F5 nele), o gráfico começa sem passos", direto.evaluate(VISTO) == ["s13", 0],
           direto.evaluate(VISTO))
    direto.close()


HOSPEDEIRA ="""<!DOCTYPE html><meta charset="utf-8"><body style="margin:0">
<script>window.__msgs = []; addEventListener("message", e => __msgs.push(e.data));</script>
<iframe src="{url}" style="border:0;width:1600px;height:900px;display:block"></iframe>"""


def miniatura(nav, tmp: Path) -> None:
    """A miniatura roda dentro de um iframe, como no apresentador; a página de fora faz o papel dele."""
    (tmp / "hospedeira.html").write_text(HOSPEDEIRA.format(url=INDEX + "?modo=miniatura#s10"), encoding="utf-8")
    pg = abrir(nav, (tmp / "hospedeira.html").as_uri())
    mini = pg.frames[1]
    pg.mouse.click(1400, 450)
    pg.keyboard.press("ArrowRight")
    pg.wait_for_timeout(200)
    checar("miniatura: clique e tecla não trocam o slide", mini.evaluate(VISTO)[0] == "s10", mini.evaluate(VISTO))
    msgs = pg.evaluate("__msgs")
    clique = next((m for m in msgs if m.get("tipo") == "clique"), None)
    checar("miniatura: o clique vai para o apresentador em coordenadas do slide",
           clique is not None and abs(clique["x"] - 1400) < 2 and abs(clique["y"] - 450) < 2, msgs)
    checar("miniatura: a tecla vai para o apresentador", {"tipo": "tecla", "key": "ArrowRight"} in msgs, msgs)
    indice = next((m["slides"] for m in msgs if m.get("tipo") == "indice"), [])
    checar("miniatura: avisa o índice dos slides (29 principais e 16 anexos)",
           len(indice) == 45 and sum(not s["anexo"] for s in indice) == 29 and indice[13]["id"] == "s14"
           and next(s["titulo"] for s in indice if s["id"] == "anexo-chapas") == "Uma chapa não é a amostra",
           [(s["id"], s["titulo"]) for s in indice][-16:])
    mini.evaluate("ARIA.aplicar({id: 's11', passo: 0, tema: 'escuro'})")
    pg.wait_for_timeout(600)
    checar("miniatura: o vídeo do 11 fica parado", mini.evaluate("document.querySelector('#s11 video').paused"))
    checar("miniatura: sem a linha de ajuda", not mini.evaluate("document.getElementById('ajuda').checkVisibility()"))
    pg.evaluate("document.querySelector('iframe').contentWindow.postMessage({tipo: 'clique', x: 1400, y: 450}, '*')")
    pg.wait_for_timeout(200)
    checar("miniatura: clique repetido pelo apresentador age na página", mini.evaluate(VISTO)[0] == "s12",
           mini.evaluate(VISTO))
    pg.close()


# ------------------------------------------------------------------ Task 3: o apresentador

def esperar(cond, ms: int = 3000) -> bool:
    fim = time.monotonic() + ms / 1000
    while time.monotonic() < fim:
        if cond():
            return True
        time.sleep(.05)
    return cond()


def abrir_apresentador(ctx, url: str = INDEX + "#s1"):
    """Sala + apresentador (aberto pela tecla P) + as duas miniaturas, já sincronizados."""
    sala = abrir(ctx, url)
    with sala.expect_popup() as info:
        sala.keyboard.press("p")
    ap = info.value
    ap.wait_for_load_state("load")
    atual = ap.wait_for_selector("#mini-atual").content_frame()
    prox = ap.wait_for_selector("#mini-prox").content_frame()
    esperar(lambda: atual.evaluate("window.ARIA && ARIA.estado().id") == sala.evaluate("ARIA.estado().id"))
    return sala, ap, atual, prox


def texto(pg: Page, sel: str) -> str:
    return " ".join((pg.text_content(sel) or "").split())


def sincronia(ctx) -> None:
    sozinha = abrir(ctx, INDEX)
    esperado = percorrer(sozinha)
    sozinha.close()
    antes = len(ctx.pages)
    sala, ap, atual, prox = abrir_apresentador(ctx)
    sala.keyboard.press("p")
    sala.wait_for_timeout(300)
    checar("P de novo não abre outro apresentador", len(ctx.pages) == antes + 2, len(ctx.pages) - antes)

    vs, vm = [sala.evaluate(VISTO)], [atual.evaluate(VISTO)]
    for _ in range(40):
        ap.keyboard.press("ArrowRight")
        ap.wait_for_timeout(120)
        vs.append(sala.evaluate(VISTO))
        vm.append(atual.evaluate(VISTO))
    checar("→ no apresentador conduz a sala como as setas na própria sala", vs == esperado,
           next(((i, x, y) for i, (x, y) in enumerate(zip(vs, esperado)) if x != y), None))
    checar("a miniatura do atual acompanha a sala em slide e passo", vm == vs,
           next(((i, x, y) for i, (x, y) in enumerate(zip(vm, vs)) if x != y), None))

    sala.evaluate("ARIA.mostrar('s12')")
    checar("próximo no 12 é o 13 sem passos", esperar(lambda: prox.evaluate(VISTO) == ["s13", 0]), prox.evaluate(VISTO))
    sala.evaluate("ARIA.mostrar('s13')")
    checar("próximo no 13 é o 13 com um passo a mais", esperar(lambda: prox.evaluate(VISTO) == ["s13", 1]),
           prox.evaluate(VISTO))
    checar("rótulos e fala do 13", esperar(lambda: texto(ap, "#rot-atual") == "13 de 29")
           and texto(ap, "#fala-tit").startswith("13. A regra do joelho.")
           and "(quatro cliques)" in texto(ap, "#fala-txt"),
           (texto(ap, "#rot-atual"), texto(ap, "#fala-tit")))
    caixas = ap.evaluate("""() => ['#mini-atual', '#mini-prox'].map(s => {
        const r = document.querySelector(s).getBoundingClientRect(); return [r.width, r.height]; })""")
    (wa, ha), (wp, hp) = caixas
    checar("miniaturas em 16:9 (sem faixa preta) e o próximo bem menor que o atual",
           abs(wa / ha - 16 / 9) < 0.02 and abs(wp / hp - 16 / 9) < 0.02 and wp < 0.6 * wa, caixas)
    checar("a indicação de cena da fala tem cor própria",
           texto(ap, "#fala-txt .cena") == "(quatro cliques)", texto(ap, "#fala-txt .cena"))
    checar("o roteiro marca a parte do slide atual",
           esperar(lambda: "Como o sistema funciona" in texto(ap, "#roteiro .on")), texto(ap, "#roteiro .on"))
    sala.evaluate("ARIA.mostrar('s14')")
    checar("o próximo do 14 é o 15, marcado com ✂", esperar(lambda: texto(ap, "#rot-prox") == "15 ✂ dá para cortar"),
           texto(ap, "#rot-prox"))
    sala.evaluate("ARIA.mostrar('s28')")
    checar("no último slide o próximo é o fim", esperar(lambda: "fim" in texto(ap, "#rot-prox")), texto(ap, "#rot-prox"))

    sala.evaluate("ARIA.mostrar('s19')")
    sala.wait_for_timeout(900)
    tocando = "!document.querySelector('#s19 video').paused"
    checar("vídeo do 19 toca na sala e na miniatura do atual (sem som); a do próximo fica parada",
           esperar(lambda: sala.evaluate(tocando) and atual.evaluate(tocando)) and not prox.evaluate(tocando)
           and atual.evaluate("document.querySelector('#s19 video').muted"),
           (sala.evaluate(tocando), atual.evaluate(tocando), prox.evaluate(tocando)))

    ap.keyboard.press("a")
    ap.click("#lista [data-id='anexo-chapas']")
    checar("a lista leva a sala ao anexo", esperar(lambda: sala.evaluate(VISTO)[0] == "anexo-chapas"), sala.evaluate(VISTO))
    checar("anexo: o próximo aponta o ← voltar", esperar(lambda: "voltar" in texto(ap, "#rot-prox")), texto(ap, "#rot-prox"))
    img = "document.getElementById('ch-img').getAttribute('src')"
    antes_img = sala.evaluate(img)
    atual.locator("#tab-contraste tr[data-k='2']").click()
    checar("clicar na linha da tabela pela miniatura troca a chapa na sala",
           esperar(lambda: sala.evaluate(img) != antes_img) and sala.evaluate(img) == atual.evaluate(img),
           (antes_img, sala.evaluate(img), atual.evaluate(img)))
    atual.locator("#anexo-chapas .voltar").click()
    checar("← voltar pela miniatura volta a sala", esperar(lambda: sala.evaluate(VISTO)[0] == "s19"), sala.evaluate(VISTO))

    ap.keyboard.press("a")
    ap.click("#lista [data-id='anexo-galeria']")
    esperar(lambda: atual.evaluate(VISTO)[0] == "anexo-galeria")
    leg = "document.getElementById('gal-leg').textContent"
    caixa = atual.locator("#gal-img").bounding_box()
    atual.locator("#gal-img").click(position={"x": caixa["width"] * .75, "y": caixa["height"] / 2})
    checar("clicar à direita na galeria pela miniatura avança a galeria da sala",
           esperar(lambda: "2 de" in sala.evaluate(leg)) and sala.evaluate(leg) == atual.evaluate(leg),
           (sala.evaluate(leg), atual.evaluate(leg)))

    ap.keyboard.press("a")
    ap.click("#lista [data-id='s5']")
    esperar(lambda: atual.evaluate(VISTO)[0] == "s5")
    atual.locator("#s5 h2").click()                      # foco dentro da miniatura; o título fica à esquerda: volta
    checar("clique na metade esquerda da miniatura volta a sala",
           esperar(lambda: sala.evaluate(VISTO)[0] == "s4"), sala.evaluate(VISTO))
    ap.keyboard.press("ArrowRight")
    checar("com o foco na miniatura, → ainda conduz a sala",
           esperar(lambda: sala.evaluate(VISTO)[0] == "s5"), sala.evaluate(VISTO))

    sala.reload()
    sala.wait_for_timeout(1500)
    onde = sala.evaluate(VISTO)[0]
    ap.keyboard.press("ArrowRight")
    checar("depois de F5 na sala, o apresentador continua conduzindo",
           esperar(lambda: sala.evaluate(VISTO)[0] != onde), sala.evaluate(VISTO))
    ap.reload()
    ap.wait_for_load_state("load")
    checar("depois de F5 no apresentador, ele se reencontra com a sala",
           esperar(lambda: texto(ap, "#rot-atual") == f"{int(sala.evaluate(VISTO)[0][1:])} de 29"),
           (texto(ap, "#rot-atual"), sala.evaluate(VISTO)))
    onde = sala.evaluate(VISTO)[0]
    ap.keyboard.press("ArrowRight")
    checar("e volta a conduzir", esperar(lambda: sala.evaluate(VISTO)[0] != onde), sala.evaluate(VISTO))

    checar("sem aviso de desconexão enquanto a sala responde", not ap.is_visible("#aviso-sala"))
    sala.close()
    checar("sala fechada: aviso de projetor desconectado", esperar(lambda: ap.is_visible("#aviso-sala"), 5000))
    ap.close()


def roteiro_fora_de_compasso(ctx, tmp: Path) -> None:
    """Cópia leve da pasta (sem imagens) com uma fala a menos no notas.js."""
    copia = tmp / "defesa"
    shutil.copytree(PASTA / "fontes", copia / "fontes")
    (copia / "midia").mkdir()
    for js in (PASTA / "midia").glob("*.js"):
        shutil.copy(js, copia / "midia" / js.name)
    for arq in ("index.html", "apresentador.html", "espelho.js"):
        shutil.copy(PASTA / arq, copia / arq)
    notas = (copia / "midia" / "notas.js").read_text(encoding="utf-8")
    ini = notas.index('"s14": {')
    fim = notas.index('"s15": {')
    (copia / "midia" / "notas.js").write_text(notas[:ini] + notas[fim:], encoding="utf-8")
    sala, ap, _, _ = abrir_apresentador(ctx, (copia / "index.html").as_uri() + "#s14")
    checar("roteiro fora de compasso: aparece o aviso e a fala some",
           esperar(lambda: ap.is_visible("#aviso-roteiro")) and not ap.is_visible("#fala-txt"),
           (ap.is_visible("#aviso-roteiro"), ap.is_visible("#fala-txt")))
    ap.close()
    sala.close()


# ------------------------------------------------------------------ Task 4: relógio e ritmo

def relogio(ctx) -> None:
    sala, ap, _, _ = abrir_apresentador(ctx)

    def recarregar(relogio_js: str | None = None) -> None:
        ap.evaluate("localStorage.removeItem('aria-relogio')" if relogio_js is None
                    else f"localStorage.setItem('aria-relogio', JSON.stringify({relogio_js}))")
        ap.reload()
        ap.wait_for_load_state("load")
        esperar(lambda: texto(ap, "#rot-atual") != "")

    def no(slide: str, passo: int = 0) -> None:
        sala.evaluate(f"ARIA.aplicar({{id: '{slide}', passo: {passo}, tema: 'escuro'}})")
        ap.wait_for_timeout(500)

    recarregar()
    ap.wait_for_timeout(1200)
    checar("relógio parado em 00:00 até apertar I", texto(ap, "#decorrido") == "00:00", texto(ap, "#decorrido"))
    ap.keyboard.press("i")
    checar("I inicia o relógio", esperar(lambda: texto(ap, "#decorrido") == "00:01", 2500), texto(ap, "#decorrido"))
    ap.keyboard.press("i")
    parado = texto(ap, "#decorrido")
    ap.wait_for_timeout(1300)
    checar("I de novo pausa", texto(ap, "#decorrido") == parado, (parado, texto(ap, "#decorrido")))
    ap.click("#relogio-botao")
    checar("o botão do rodapé retoma", esperar(lambda: texto(ap, "#decorrido") != parado, 2500), texto(ap, "#decorrido"))
    ap.keyboard.press("r")
    ap.wait_for_timeout(1300)
    checar("R zera e deixa parado", texto(ap, "#decorrido") == "00:00", texto(ap, "#decorrido"))
    ap.keyboard.press("i")
    ap.wait_for_timeout(2200)
    ap.reload()
    ap.wait_for_load_state("load")
    checar("o relógio sobrevive a F5 no apresentador",
           esperar(lambda: texto(ap, "#decorrido") >= "00:03", 2500), texto(ap, "#decorrido"))
    recarregar("{acumulado_s: 500, inicio_ms: null, salvo_em: Date.now() - 4 * 3600 * 1000}")
    checar("relógio guardado há mais de 3 h (de um ensaio) começa do zero",
           texto(ap, "#decorrido") == "00:00", texto(ap, "#decorrido"))

    casos = [("s1", 0, 0, "Abertura e problema: no ritmo"),
             ("s6", 0, 240, "Como o sistema funciona: no ritmo"),
             ("s6", 0, 400, "Como o sistema funciona: 2 min atrasado"),
             ("s11", 0, 450, "Como o sistema funciona: no ritmo"),
             ("s11", 0, 300, "Como o sistema funciona: 2 min adiantado"),
             ("anexo-33", 0, 300, "anexo")]
    for slide, passo, seg, esperado in casos:
        recarregar(f"{{acumulado_s: {seg}, inicio_ms: null, salvo_em: Date.now()}}")
        no(slide, passo)
        checar(f"ritmo no {slide} com {seg} s: {esperado}", esperar(lambda: texto(ap, "#ritmo") == esperado),
               texto(ap, "#ritmo"))
    recarregar("{acumulado_s: 600, inicio_ms: null, salvo_em: Date.now()}")
    checar("faltam 15:00 com 10 min corridos", texto(ap, "#faltam") == "faltam 15:00", texto(ap, "#faltam"))
    recarregar("{acumulado_s: 1600, inicio_ms: null, salvo_em: Date.now()}")
    checar("passou da meta: +01:40 em destaque",
           texto(ap, "#faltam") == "+01:40" and "estouro" in ap.get_attribute("#faltam", "class"), texto(ap, "#faltam"))

    alerta = "!!document.querySelector('#rot-prox .corte.alerta')"
    recarregar("{acumulado_s: 534, inicio_ms: null, salvo_em: Date.now()}")
    no("s13", 4)
    checar("no ritmo, o ✂ do próximo fica discreto",
           esperar(lambda: texto(ap, "#rot-prox") == "14 ✂ dá para cortar") and not ap.evaluate(alerta), texto(ap, "#rot-prox"))
    recarregar("{acumulado_s: 700, inicio_ms: null, salvo_em: Date.now()}")
    no("s13", 4)
    checar("atrasado, o ✂ do próximo acende", esperar(lambda: ap.evaluate(alerta)), texto(ap, "#ritmo"))
    ap.evaluate("localStorage.removeItem('aria-relogio')")
    ap.close()
    sala.close()


def rodar(bloco, *args) -> None:
    """Um bloco que quebra no meio vira falha e os outros continuam."""
    try:
        bloco(*args)
    except Exception as e:  # noqa: BLE001 — qualquer erro do navegador é uma verificação que falhou
        checar(f"{bloco.__name__} rodou até o fim", False, str(e).splitlines()[0])


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    with tempfile.TemporaryDirectory() as t, sync_playwright() as pw:
        nav = pw.chromium.launch(channel="chrome")
        ctx = nav.new_context(viewport=VIEW)
        rodar(apresentacao_sozinha, ctx)
        rodar(miniatura, ctx, Path(t))
        rodar(sincronia, ctx)
        rodar(roteiro_fora_de_compasso, ctx, Path(t))
        rodar(relogio, ctx)
        nav.close()
    print(f"\n{len(falhas)} falha(s)" if falhas else "\ntudo ok")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
