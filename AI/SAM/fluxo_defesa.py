"""Miniaturas para a animação do fluxo (slide 7 da defesa): por litotipo, chapas sem e com marcação.

Sem GPU. Para cada litotipo da lista, junta as 4 vagas de calibração (selectRocks/, no limiar do autor,
do calibracao.json) e as 3 chapas do teste da auditoria (no braço Ajustado, do limiares.json).
Grava em apresentações/defesa/midia/fluxo/ (<rocha>_<n>_o.jpg e _m.jpg) e midia/fluxo.js
(quantas chapas e as sondas calibradas de cada litotipo, com a cor das máscaras).

    ..\\.venv\\Scripts\\python.exe fluxo_defesa.py
"""
from __future__ import annotations

import json
from pathlib import Path

import cv2

from auditoria_preparar import AUD, SONDAS, cache_chapa, ler_validos, pertencimento
from figuras_defesa_qualitativas import abrir, chapa
from figuras_regra_autor import SELECT_ROCKS, camadas_no_limiar, desenhar
from sondas import cor

ROCHAS = ["siena_white", "nevada_black", "shadow_white", "ubatuba_green", "san_francisco_green"]
VAGAS = ["descoberta", "limiar_sutil", "limiar_tipica", "limiar_forte"]
LARGURA = 300
DEST = Path(__file__).resolve().parents[2] / "apresentações" / "defesa" / "midia" / "fluxo"


def miniatura(img):
    h, w = img.shape[:2]
    return cv2.resize(img, (LARGURA, round(h * LARGURA / w)), interpolation=cv2.INTER_AREA)


def gravar(nome: str, img) -> None:
    ok, buf = cv2.imencode(".jpg", miniatura(img), [cv2.IMWRITE_JPEG_QUALITY, 82])
    assert ok
    buf.tofile(str(DEST / nome))


def main() -> None:
    DEST.mkdir(parents=True, exist_ok=True)
    lim = json.loads((AUD / "limiares.json").read_text(encoding="utf-8"))
    amostra = json.loads((AUD / "amostra.json").read_text(encoding="utf-8"))["chapas"]
    total = {}
    for rocha in ROCHAS:
        n = 0
        pasta = SELECT_ROCKS / rocha
        calib = json.loads((pasta / "calibracao.json").read_text(encoding="utf-8"))
        meta = json.loads((pasta / "meta.json").read_text(encoding="utf-8"))
        for vaga in VAGAS:                                  # calibração: limiar do autor
            base = abrir(pasta / meta["slots"][vaga]["arquivo"])
            camadas, _ = camadas_no_limiar(pasta, vaga, calib["sondas"], "limiar_trabalho")
            gravar(f"{rocha}_{n}_o.jpg", base); gravar(f"{rocha}_{n}_m.jpg", desenhar(base, camadas)); n += 1
        for arquivo in amostra[rocha]:                      # teste: braço Ajustado
            base = chapa(rocha, arquivo)
            camadas = []
            for sonda in SONDAS:
                scores, polys = ler_validos(cache_chapa(rocha, arquivo, sonda))
                camadas.append(([p for x, p in zip(scores, polys) if pertencimento(lim, rocha, sonda, float(x))["autor"]], cor(sonda)))
            gravar(f"{rocha}_{n}_o.jpg", base); gravar(f"{rocha}_{n}_m.jpg", desenhar(base, camadas)); n += 1
        hexa = lambda bgr: "#%02x%02x%02x" % tuple(int(c) for c in bgr[::-1])
        total[rocha] = {"n": n, "sondas": [{"nome": s, "cor": hexa(cor(s))} for s in calib["sondas"]]}
    (DEST.parent / "fluxo.js").write_text("window.FLUXO = " + json.dumps(total) + ";\n", encoding="utf-8")
    print("fluxo:", total)


if __name__ == "__main__":
    main()
