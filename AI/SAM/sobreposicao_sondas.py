"""Quantas marcações têm outra, de OUTRA sonda, sobre a mesma região (IoU >= 0,5).

A supressão de não-máximos age dentro de cada sonda: sondas diferentes podem marcar a
mesma região, e cada uma conta como uma marcação. Só lê calibracao.json e o _cache/ das
33 imagens de limiar (partição de treinamento). Sem GPU; não toca a auditoria.

Uso, a partir de AI/SAM:  ..\\.venv\\Scripts\\python.exe sobreposicao_sondas.py
"""
import json
from pathlib import Path

import cv2
import numpy as np

import sam_cache

SELECT_ROCKS = Path(__file__).parent / "selectRocks"
VAGAS_LIMIAR = ("limiar_sutil", "limiar_tipica", "limiar_forte")
LARGURA, ALTURA = 1360, 830      # o tamanho mediano das imagens
IOU = 0.5


def mascara(pecas: list) -> np.ndarray:
    m = np.zeros((ALTURA, LARGURA), np.uint8)
    for p in pecas:
        cv2.fillPoly(m, [np.round(np.asarray(p) * [LARGURA, ALTURA]).astype(np.int32)], 1)
    return m.astype(bool)


def iou(a: np.ndarray, b: np.ndarray) -> float:
    uniao = int((a | b).sum())
    return int((a & b).sum()) / uniao if uniao else 0.0


for campo in ("limiar_regra", "limiar_trabalho"):
    total = repetidas = 0
    for arq in sorted(SELECT_ROCKS.glob("*/calibracao.json")):
        sondas = json.loads(arq.read_text(encoding="utf-8"))["sondas"]
        for vaga in VAGAS_LIMIAR:
            marcas = []
            for sonda, d in sondas.items():
                scores, polys = sam_cache.carregar(sam_cache.caminho_cache(arq.parent, vaga, sonda))
                marcas += [(sonda, mascara(polys[i])) for i in sam_cache.indices_validos(polys)
                           if scores[i] > d[campo]]
            total += len(marcas)
            repetidas += sum(any(t != s and iou(m, k) >= IOU for t, k in marcas)
                             for s, m in marcas)
    print(f"{campo}: {repetidas} de {total} marcações ({100 * repetidas / total:.1f}%)")
