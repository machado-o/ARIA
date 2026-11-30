"""O que muda na calibração se o Professor receber 1.008 pixels em vez de 644.

Roda o SAM (GPU, ~2 min) sobre as 33 imagens de limiar (partição de treinamento) nas
duas resoluções e recalcula o limiar da regra nos 45 pares. Não grava cache nem
calibração e não toca a auditoria. Confere antes que 644 reproduz o registrado.

Uso, a partir de AI/SAM:  ..\\.venv\\Scripts\\python.exe comparar_resolucao.py
"""
import json
from pathlib import Path

import numpy as np

import sam_cache
from calibrator import OVERRIDES            # o import aplica o monkey-patch do CLIP
from ultralytics.models.sam import SAM3SemanticPredictor

SELECT_ROCKS = Path(__file__).parent / "selectRocks"
VAGAS_LIMIAR = ("limiar_sutil", "limiar_tipica", "limiar_forte")


def medir(tamanho: int) -> list[tuple[float, float, float, int, int]]:
    """Por par: limiar da regra aqui, registrado, do autor, marcações no do autor e no da regra."""
    predictor = SAM3SemanticPredictor(overrides=dict(OVERRIDES, imgsz=tamanho, conf=0.001,
                                                     verbose=False))
    saida = []
    for arq in sorted(SELECT_ROCKS.glob("*/calibracao.json")):
        sondas = json.loads(arq.read_text(encoding="utf-8"))["sondas"]
        listas: dict[str, list[np.ndarray]] = {s: [] for s in sondas}
        for vaga in VAGAS_LIMIAR:
            img = next(arq.parent.glob(f"{vaga}.*"))
            predictor.set_image(str(img))
            for s in sondas:
                scores, polys = sam_cache.capturar(predictor, img, s)
                listas[s].append(scores[sam_cache.indices_validos(polys)])
        for s, d in sondas.items():
            todos = np.concatenate(listas[s])
            grade = sam_cache.limiares_sugeridos(todos, n=80)
            j = sam_cache.joelho([(float(t), int((todos > t).sum())) for t in grade])
            saida.append((j, d["limiar_regra"], d["limiar_trabalho"],
                          int((todos > d["limiar_trabalho"]).sum()), int((todos > j).sum())))
    return saida


if __name__ == "__main__":
    base, novo = np.array(medir(644)), np.array(medir(1008))
    if np.abs(base[:, 0] - base[:, 1]).max() > 1e-3:
        raise SystemExit("644 não reproduziu os limiares registrados")
    q = novo[:, 0] / base[:, 0]
    print(f"{len(q)} pares; 644 reproduz o registrado")
    print(f"regra 1008/644: mediana {np.median(q):.2f}; mudam mais de 10%: {(abs(q - 1) > .1).sum()}")
    print(f"autor/regra: mediana {np.median(base[:, 2] / base[:, 0]):.2f} -> "
          f"{np.median(novo[:, 2] / novo[:, 0]):.2f}; autor abaixo da regra em 1008: "
          f"{(novo[:, 2] < novo[:, 0]).sum()}")
    print(f"marcações no limiar do autor: {base[:, 3].sum():.0f} -> {novo[:, 3].sum():.0f}")
