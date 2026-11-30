"""Quanto o limiar da regra muda com as duas constantes da grade (número de pontos e início).

A regra do joelho (D17) usa uma grade de 80 limiares que começa em 0,9 vez a menor confiança.
Este script recalcula o joelho dos pares calibrados com outras grades e compara com o registrado.
Só lê: calibracao.json e o _cache/ das vagas de limiar (partição de treinamento). Sem GPU.

Uso, a partir de AI/SAM:  ..\\.venv\\Scripts\\python.exe sensibilidade_regra.py
"""
import json
from pathlib import Path

import numpy as np

import sam_cache

SELECT_ROCKS = Path(__file__).parent / "selectRocks"
VAGAS_LIMIAR = ("limiar_sutil", "limiar_tipica", "limiar_forte")
GRADES = ([(n, 0.9) for n in (40, 160, 320, 1000)]
          + [(80, f) for f in (1.0, 0.95, 0.85, 0.8, 0.7, 0.6, 0.5)])


def joelho(listas: list[np.ndarray], n: int, inicio: float) -> float:
    todos = np.concatenate(listas)
    grade = np.geomspace(max(float(todos.min()) * inicio, 1e-4), float(todos.max()), n)
    return sam_cache.joelho([(float(t), sum(int((s > t).sum()) for s in listas)) for t in grade])


pares = []  # (regra registrada, limiar do autor, confianças por vaga)
for arq in sorted(SELECT_ROCKS.glob("*/calibracao.json")):
    for sonda, d in json.loads(arq.read_text(encoding="utf-8"))["sondas"].items():
        listas = []
        for v in VAGAS_LIMIAR:
            scores, polys = sam_cache.carregar(sam_cache.caminho_cache(arq.parent, v, sonda))
            listas.append(scores[sam_cache.indices_validos(polys)])
        pares.append((d["limiar_regra"], d["limiar_trabalho"], listas))
        if abs(joelho(listas, 80, 0.9) - d["limiar_regra"]) > 1e-3:
            raise SystemExit(f"{arq.parent.name}/{sonda}: o cache não é o da calibração")

print(f"{len(pares)} pares; a grade registrada (80 pontos, início 0,9) reproduz todos\n")
print("pontos  início | nova/registrada: mín  mediana  máx | mudam >10% | autor/regra: mediana | autor abaixo")
for n, f in GRADES:
    novos = np.array([joelho(l, n, f) for _, _, l in pares])
    q = novos / np.array([r for r, _, _ in pares])
    a = np.array([t for _, t, _ in pares]) / novos
    print(f"{n:6d}  {f:6.2f} | {q.min():20.2f} {np.median(q):8.2f} {q.max():5.2f} | "
          f"{int((abs(q - 1) > 0.1).sum()):10d} | {np.median(a):20.2f} | {int((a < 1).sum()):12d}")
