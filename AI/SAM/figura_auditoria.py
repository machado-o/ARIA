r"""figura_auditoria — captura da tela do aplicativo da auditoria, para a Seção 3.9.

Monta um pacote de DEMONSTRAÇÃO com uma chapa do `train/` (imagem de calibração) e
abre o próprio `auditoria_app.html` num navegador sem janela. Não lê nem escreve nada
em `auditoria/`: nenhuma chapa do `test/` aparece (D7), e o sorteio não é tocado.

    ..\.venv\Scripts\python.exe figura_auditoria.py
"""

from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
from pathlib import Path

import numpy as np

import sam_cache

SAM_DIR = Path(__file__).parent.resolve()
SAIDA = (SAM_DIR / ".." / ".." / "apresentações" / "Overleaf" / "TCC" / "figuras").resolve()
ROCHA, VAGA, SONDA = "siena_white", "limiar_forte", "vein"
NAVEGADORES = (r"C:\Program Files\Google\Chrome\Application\chrome.exe",
               r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
               r"C:\Program Files\Microsoft\Edge\Application\msedge.exe")

# Preenche o nome e começa, como faria o avaliador.
CLIQUE = ("<script>window.addEventListener('load',function(){"
          "document.getElementById('nome').value='demonstracao';"
          "document.getElementById('comecar').click();});</script></body>")


def main() -> None:
    pasta = SAM_DIR / "selectRocks" / ROCHA
    limiar = json.loads((pasta / "calibracao.json").read_text(encoding="utf-8"))["sondas"][SONDA][
        "limiar_trabalho"]
    scores, polys = sam_cache.carregar(sam_cache.caminho_cache(pasta, VAGA, SONDA))
    validos = [i for i in sam_cache.indices_validos(polys) if scores[i] > limiar]
    def montar(n: int, i: int) -> dict:
        pts = np.concatenate([np.asarray(p) for p in polys[i]])
        return {"id": f"m{n:03d}", "img": "imgs/c01.jpg",
                "caixa": [float(v) for v in (*pts.min(axis=0), *pts.max(axis=0))],
                "pecas": [[[float(x), float(y)] for x, y in p] for p in polys[i]]}

    # A primeira é a menor: com ela o quadro de contexto aparece dentro da chapa inteira.
    itens = [montar(n, i) for n, i in enumerate(validos, 1)]
    itens.sort(key=lambda it: max(it["caixa"][2] - it["caixa"][0], it["caixa"][3] - it["caixa"][1]))
    navegador = next((n for n in NAVEGADORES if Path(n).exists()), None)
    if navegador is None:
        raise SystemExit("Chrome ou Edge não encontrado")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        t = Path(tmp)
        (t / "imgs").mkdir()
        shutil.copyfile(next(pasta.glob(f"{VAGA}.*")), t / "imgs" / "c01.jpg")
        (t / "itens.js").write_text("window.PACOTE = " + json.dumps(
            {"id": "demonstracao", "itens": itens}) + ";", encoding="utf-8")
        html = (SAM_DIR / "auditoria_app.html").read_text(encoding="utf-8")
        (t / "index.html").write_text(html.replace("</body>", CLIQUE), encoding="utf-8")
        subprocess.run([navegador, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        f"--user-data-dir={t / 'perfil'}", "--force-device-scale-factor=2",
                        "--window-size=1060,920", "--virtual-time-budget=4000",
                        f"--screenshot={t / 'tela.png'}", (t / "index.html").as_uri()],
                       check=True, capture_output=True, timeout=90)
        shutil.copyfile(t / "tela.png", SAIDA / "auditoria_app.png")
    print(f"auditoria_app.png  ({ROCHA}, {VAGA}, do train/)")


if __name__ == "__main__":
    main()
