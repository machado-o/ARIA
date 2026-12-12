"""Vídeos de demonstração da apresentação da defesa, gravados com a interface real das ferramentas.

Grava pelo screencast do Chromium (quadros JPEG com o instante de cada um) e monta o .mp4 com o
ffmpeg do imageio-ffmpeg, mantendo o tempo real. Sem som. Saída em apresentações/defesa/midia/.

    ..\\.venv\\Scripts\\python.exe videos_defesa.py rock_viewer
"""
from __future__ import annotations

import base64
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import imageio_ffmpeg
from playwright.sync_api import Page, sync_playwright

AQUI = Path(__file__).parent
MIDIA = AQUI.parent.parent / "apresentações" / "defesa" / "midia"
W, H = 1600, 900          # vídeo
VW, VH = 1200, 675        # janela gravada: menor que o vídeo, para a interface sair ampliada

# Cursor visível: o screencast não desenha o ponteiro do sistema.
CURSOR = """
(() => {
  if (document.getElementById('__cur')) return;
  const c = document.createElement('div'); c.id = '__cur';
  c.style.cssText = 'position:fixed;left:-50px;top:-50px;width:22px;height:22px;margin:-11px 0 0 -11px;border-radius:50%;'
    + 'background:rgba(255,255,255,.85);box-shadow:0 0 0 2px rgba(0,0,0,.55),0 2px 10px rgba(0,0,0,.5);'
    + 'pointer-events:none;z-index:2147483647;transition:transform .12s';
  document.documentElement.appendChild(c);
  addEventListener('mousemove', e => { c.style.left = e.clientX + 'px'; c.style.top = e.clientY + 'px'; }, true);
  addEventListener('mousedown', () => c.style.transform = 'scale(.7)', true);
  addEventListener('mouseup', () => c.style.transform = '', true);
})();
"""


class Gravador:
    """Guarda os quadros do screencast com o instante de cada um."""

    def __init__(self, page: Page):
        self.page, self.quadros = page, []
        self.cdp = page.context.new_cdp_session(page)
        self.cdp.on("Page.screencastFrame", self._quadro)

    def _quadro(self, ev):
        self.quadros.append((ev["metadata"]["timestamp"], base64.b64decode(ev["data"])))
        self.cdp.send("Page.screencastFrameAck", {"sessionId": ev["sessionId"]})

    def iniciar(self):
        self.cdp.send("Page.startScreencast", {"format": "jpeg", "quality": 92, "maxWidth": VW, "maxHeight": VH})

    def parar(self):
        self.page.wait_for_timeout(300)
        self.cdp.send("Page.stopScreencast")

    def esperar(self, ms: int):
        """Espera repintando a página, para o screencast mandar quadros mesmo sem mudança."""
        self.page.wait_for_timeout(ms)

    def mp4(self, destino: Path, fps: int = 30):
        assert len(self.quadros) > 2, "screencast sem quadros"
        tmp = Path(tempfile.mkdtemp())
        linhas = []
        for k, (t, jpg) in enumerate(self.quadros):
            (tmp / f"{k:05d}.jpg").write_bytes(jpg)
            fim = self.quadros[k + 1][0] if k + 1 < len(self.quadros) else t + 1.0
            linhas += [f"file '{k:05d}.jpg'", f"duration {max(fim - t, 0.001):.4f}"]
        linhas.append(f"file '{len(self.quadros) - 1:05d}.jpg'")
        (tmp / "lista.txt").write_text("\n".join(linhas), encoding="utf-8")
        subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
                        "-i", "lista.txt", "-vf", f"fps={fps},scale={W}:{H}:flags=lanczos,format=yuv420p",
                        "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-movflags", "+faststart", "-an",
                        str(destino.resolve())], cwd=tmp, check=True)
        shutil.rmtree(tmp)
        dur = self.quadros[-1][0] - self.quadros[0][0]
        print(f"{destino.name}: {len(self.quadros)} quadros, {dur:.1f} s")


def mover(page: Page, x: float, y: float, passos: int = 40):
    page.mouse.move(x, y, steps=passos)


def rolar_ate(page: Page, seletor_js: str, ms: int = 1800):
    """Rolagem suave (easing) até centralizar o elemento."""
    page.evaluate("""([sel, ms]) => new Promise(ok => {
      const el = eval(sel), y0 = scrollY;
      const y1 = y0 + el.getBoundingClientRect().top - innerHeight / 2 + el.offsetHeight / 2;
      const t0 = performance.now(), ease = t => t < .5 ? 4*t*t*t : 1 - Math.pow(-2*t + 2, 3) / 2;
      const passo = now => { const t = Math.min(1, (now - t0) / ms); scrollTo(0, y0 + (y1 - y0) * ease(t));
        t < 1 ? requestAnimationFrame(passo) : ok(); };
      requestAnimationFrame(passo);
    })""", [seletor_js, ms])


def centro(page: Page, seletor: str) -> tuple[float, float]:
    b = page.locator(seletor).bounding_box()
    return b["x"] + b["width"] / 2, b["y"] + b["height"] / 2


def rock_viewer(rocha: str = "siena_white", cols: int = 5):
    """As quatro vagas da siena_white, com as escolhas reais do meta.json, uma depois da outra."""
    import json
    import rock_viewer as rv
    meta = json.loads((rv.rock_slot_dir(rocha) / "meta.json").read_text(encoding="utf-8"))["slots"]
    imagens = rv.collect_images(rocha)
    nomes = [f"{s}/{p.name}" for s, p in imagens]
    tmp = Path(tempfile.mkdtemp())
    paginas = []
    for k, papel in enumerate(rv.PAPEL_CHAVES):
        antes = {p: rv.slot_path(rocha, p) for p in rv.PAPEL_CHAVES[:k]}
        alvo = nomes.index(meta[papel]["origem"])
        (tmp / f"{k}.html").write_text(rv.build_html(rocha, imagens, cols, papel, antes, False), encoding="utf-8")
        paginas.append((tmp / f"{k}.html", alvo))
    todos = {p: rv.slot_path(rocha, p) for p in rv.PAPEL_CHAVES}
    (tmp / "rev.html").write_text(rv.build_html(rocha, imagens, cols, None, todos, False), encoding="utf-8")

    with sync_playwright() as pw:
        nav = pw.chromium.launch()
        page = nav.new_page(viewport={"width": VW, "height": VH})
        page.add_init_script(CURSOR)
        g = Gravador(page)
        mx, my = VW * .62, VH * .55
        for k, (arq, alvo) in enumerate(paginas):
            page.goto(arq.as_uri())
            page.wait_for_load_state("load")
            page.wait_for_timeout(400)
            if k == 0:
                g.iniciar()
            page.mouse.move(mx, my)
            g.esperar(1400)                                    # a vaga em destaque no topo
            card = f"document.querySelectorAll('.card')[{alvo}]"
            rolar_ate(page, card, 1600 if alvo < 400 else 2600)
            g.esperar(700)
            x, y = centro(page, f".card >> nth={alvo}")
            mover(page, x, y, 45)
            g.esperar(500)
            page.mouse.click(x, y)                             # abre a imagem grande
            g.esperar(1500)
            if k == 0:                                         # na primeira, folheia uma e volta
                bx, by = centro(page, "#lb .nav button >> nth=2")
                mover(page, bx, by, 30); page.mouse.click(bx, by); g.esperar(900)
                bx, by = centro(page, "#lb .nav button >> nth=0")
                mover(page, bx, by, 30); page.mouse.click(bx, by); g.esperar(900)
            bx, by = centro(page, "#lb .nav button.go")
            mover(page, bx, by, 35)
            g.esperar(400)
            page.mouse.click(bx, by)                           # marcar esta
            g.esperar(1500)
            mx, my = bx, by
        page.goto((tmp / "rev.html").as_uri())
        page.wait_for_load_state("load")
        page.mouse.move(mx, my)
        g.esperar(2500)                                        # as quatro vagas preenchidas
        g.parar()
        nav.close()
    g.mp4(MIDIA / "rock_viewer.mp4")
    shutil.rmtree(tmp)


def rolar_em(page: Page, seletor_css: str, alvo, ms: int = 1600):
    """Rolagem suave dentro de um contêiner (barra lateral ou área principal do Streamlit).
    alvo: número (scrollTop), 'fim', ou um seletor CSS cujo elemento deve ficar perto do topo."""
    page.evaluate("""([sel, alvo, ms]) => new Promise(ok => {
      const sc = document.querySelector(sel), y0 = sc.scrollTop;
      let y1 = alvo === 'fim' ? sc.scrollHeight - sc.clientHeight
             : typeof alvo === 'number' ? alvo
             : y0 + document.querySelector(alvo).getBoundingClientRect().top - sc.getBoundingClientRect().top - 40;
      const t0 = performance.now(), ease = t => t < .5 ? 4*t*t*t : 1 - Math.pow(-2*t + 2, 3) / 2;
      const f = now => { const t = Math.min(1, (now - t0) / ms); sc.scrollTop = y0 + (y1 - y0) * ease(t);
        t < 1 ? requestAnimationFrame(f) : ok(); };
      requestAnimationFrame(f); })""", [seletor_css, alvo, ms])


def calibrador(url: str = "http://localhost:8599", rocha: str = "siena_white"):
    """O calibrador na siena_white: barra lateral (sondas em exame e sonda exploratória), aba
    Descoberta (as sondas sobre a chapa mais rica), aba Limiar (sonda vein: regra, limiar baixo,
    limiar do autor) e aba Fechar (tabela e critério escrito).
    Precisa do calibrador rodando (`-m streamlit run calibrator.py --server.port 8599`). Só clica
    em rocha, abas, sliders, campos e na lista da biblioteca: nunca em Capturar, Adicionar nem
    Salvar. O texto digitado na sonda exploratória é apagado antes de sair dela."""
    import json
    calib = json.loads((AQUI / "selectRocks" / rocha / "calibracao.json").read_text(encoding="utf-8"))["sondas"]["vein"]
    regra, autor = calib["limiar_regra"], calib["limiar_trabalho"]
    SB, MAIN = "[data-testid=stSidebarContent]", "[data-testid=stMain]"
    with sync_playwright() as pw:
        nav = pw.chromium.launch()
        page = nav.new_page(viewport={"width": VW, "height": VH})
        page.add_init_script(CURSOR)
        page.goto(url)
        page.get_by_role("button", name=rocha).first.wait_for(timeout=60000)
        page.add_style_tag(content="[data-testid=stHeader]{display:none}")
        page.wait_for_timeout(2500)
        g = Gravador(page)
        g.iniciar()
        page.mouse.move(VW * .6, VH * .5)
        g.esperar(1200)
        x, y = centro(page, f"button:has-text('{rocha}') >> nth=0")
        mover(page, x, y, 40); g.esperar(300); page.mouse.click(x, y); g.esperar(2200)

        # barra lateral: sondas em exame, cache e a sonda exploratória
        page.mouse.move(VW * .12, VH * .5, steps=25)
        rolar_em(page, SB, "fim", 1800); g.esperar(1500)
        x, y = centro(page, "summary:has-text('sonda exploratória')")
        mover(page, x, y, 30); g.esperar(300); page.mouse.click(x, y); g.esperar(900)
        rolar_em(page, SB, "fim", 1000); g.esperar(1200)
        x, y = centro(page, f"{SB} [data-baseweb=select] >> nth=0")
        mover(page, x, y, 30); g.esperar(300); page.mouse.click(x, y); g.esperar(1800)   # a biblioteca
        page.mouse.move(x, y + 90, steps=20); g.esperar(900)
        page.keyboard.press("Escape"); g.esperar(700)
        campo = page.locator(f"{SB} input[placeholder^='ex:']").first
        x, y = centro(page, f"{SB} input[placeholder^='ex:']")
        mover(page, x, y, 25); g.esperar(250); campo.click()
        page.keyboard.type("quartz vein", delay=120); g.esperar(1500)
        page.keyboard.press("Control+A"); page.keyboard.press("Backspace"); g.esperar(400)
        page.mouse.move(VW * .6, VH * .5, steps=30); g.esperar(400)

        # aba Descoberta: limiar de exploração e as sondas sobre a chapa mais rica
        sl = page.locator("[role=slider]:visible").first
        caixa = sl.locator("xpath=ancestor::div[@data-baseweb='slider']").first.bounding_box()
        def explorar(v: float, ms: int = 1800):          # slider linear de 0,005 a 0,60
            f = (v - 0.005) / (0.60 - 0.005)
            xx, yy = caixa["x"] + f * caixa["width"], centro(page, "[role=slider] >> visible=true")[1]
            mover(page, xx, yy, 35); g.esperar(200); page.mouse.click(xx, yy); g.esperar(ms)
        explorar(0.30)
        rolar_em(page, MAIN, 640, 2200); g.esperar(2200)               # vein, crack, stain
        rolar_em(page, MAIN, 1000, 1800); g.esperar(1800)              # dark patches, light spot, scratch
        rolar_em(page, MAIN, 0, 1600); g.esperar(500)
        explorar(0.08, 1200)                                           # volta ao valor inicial

        x, y = centro(page, "[role=tab]:has-text('Limiar')")
        mover(page, x, y, 40); g.esperar(300); page.mouse.click(x, y); g.esperar(2000)
        rolar_em(page, SB, 0, 1000); g.esperar(200)                  # o botão de recolher fica no topo
        page.mouse.move(VW * .12, VH * .3, steps=25)                # recolhe a barra lateral
        bt = page.locator("[data-testid=stSidebarCollapseButton] button, [data-testid=stSidebarCollapseButton]").first
        x, y = centro(page, "[data-testid=stSidebarCollapseButton] >> nth=0")
        mover(page, x, y, 30); g.esperar(300); bt.click(); g.esperar(1500)
        sl = page.locator("[role=slider]:visible").first
        page.evaluate("""() => new Promise(ok => {                     // rolagem suave até o slider
          const el = [...document.querySelectorAll('[role=slider]')].find(e => e.offsetParent);
          const sc = el.closest('[data-testid=stMain]') || document.scrollingElement;
          const y0 = sc.scrollTop, y1 = y0 + el.getBoundingClientRect().top - 90, t0 = performance.now();
          const ease = t => t < .5 ? 4*t*t*t : 1 - Math.pow(-2*t + 2, 3) / 2;
          const f = now => { const t = Math.min(1, (now - t0) / 1600); sc.scrollTop = y0 + (y1 - y0) * ease(t);
            t < 1 ? requestAnimationFrame(f) : ok(); };
          requestAnimationFrame(f); })""")
        g.esperar(1500)

        def valor_exato(v: float):
            campo = page.get_by_label("valor exato").locator("visible=true").first
            x, y = centro(page, "input[aria-label='valor exato'] >> visible=true")
            mover(page, x, y, 35); g.esperar(250)
            campo.click(click_count=3)
            page.keyboard.type(f"{v:.4f}", delay=140)
            page.keyboard.press("Enter")
            g.esperar(2600)

        def trilho(v: float, ms: int = 2400):
            """Clica no ponto do trilho que corresponde a v (as opções do slider seguem a escala log)."""
            import math
            caixa = sl.locator("xpath=ancestor::div[@data-baseweb='slider']").first.bounding_box()
            lo, hi = sorted(float(t) for t in page.locator("[data-testid=stSliderTickBar] div").all_text_contents()[:2])
            f = math.log(v / lo) / math.log(hi / lo)
            x, y = caixa["x"] + f * caixa["width"], centro(page, "[role=slider] >> visible=true")[1]
            mover(page, x, y, 45); g.esperar(250); page.mouse.click(x, y); g.esperar(ms)

        valor_exato(regra)           # o slider parte do limiar da regra
        trilho(0.02, 3200)           # limiar baixo: a chapa alaga
        valor_exato(autor)           # o autor sobe até o que considera defeito
        g.esperar(800)

        # aba Fechar: regra × trabalho, contagens e o critério escrito (sem salvar)
        rolar_em(page, MAIN, 0, 1400); g.esperar(300)
        x, y = centro(page, "[role=tab]:has-text('Fechar')")
        mover(page, x, y, 35); g.esperar(300); page.mouse.click(x, y); g.esperar(2600)
        rolar_em(page, MAIN, "textarea", 2000); g.esperar(2200)
        x, y = centro(page, "button:has-text('Salvar calibração')")
        mover(page, x, y, 35); g.esperar(1500)
        g.parar()
        nav.close()
    g.mp4(MIDIA / "calibrador.mp4")


def auditoria(n: int = 5):
    """O aplicativo da auditoria (o mesmo do pacote enviado), num navegador temporário: as primeiras
    marcações respondidas como a avaliadora respondeu. Nada é exportado; o progresso morre com o
    navegador."""
    import json
    pacote = AQUI / "auditoria" / "pacote" / "index.html"
    resp = next((AQUI / "auditoria" / "respostas").glob("respostas_Marcelli_*.json"))
    respostas = json.loads(resp.read_text(encoding="utf-8"))["respostas"]
    with sync_playwright() as pw:
        nav = pw.chromium.launch()
        page = nav.new_page(viewport={"width": VW, "height": VH})
        page.add_init_script(CURSOR)
        page.goto(pacote.as_uri())
        page.add_style_tag(content="html{zoom:.88}")          # cabe a fila de respostas na janela
        page.wait_for_timeout(800)
        g = Gravador(page)
        g.iniciar()
        page.mouse.move(VW * .7, VH * .7)
        g.esperar(1500)
        x, y = centro(page, "#nome")
        mover(page, x, y, 40); page.mouse.click(x, y); g.esperar(300)
        page.keyboard.type("Demonstração", delay=110); g.esperar(500)
        x, y = centro(page, "#comecar")
        mover(page, x, y, 30); g.esperar(250); page.mouse.click(x, y); g.esperar(2200)
        ids = [i for i in sorted(respostas)][:n]
        for k, i in enumerate(ids):
            assert page.evaluate("ITENS[estado.pos].id") == i if page.evaluate("typeof ITENS !== 'undefined' && typeof estado !== 'undefined'") else True
            if k == 0:                                       # contorno e zoom, só na primeira
                for sel in ("#contorno", "#contorno", "#afastar", "#afastar", "#aproximar", "#aproximar"):
                    x, y = centro(page, sel)
                    mover(page, x, y, 30); g.esperar(200); page.mouse.click(x, y); g.esperar(1300)
            else:
                g.esperar(1700)
            x, y = centro(page, f".respostas button[data-r='{respostas[i]['r']}']")
            mover(page, x, y, 35); g.esperar(350); page.mouse.click(x, y); g.esperar(700)
        g.esperar(1200)
        g.parar()
        nav.close()
    g.mp4(MIDIA / "auditoria.mp4")


VIDEOS = {"rock_viewer": rock_viewer, "calibrador": calibrador, "auditoria": auditoria}

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:] or VIDEOS:
        VIDEOS[nome]()
