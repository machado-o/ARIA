"""Análises secundárias (exploratórias) da auditoria que um só avaliador permite.

Declaradas antes dos julgamentos na emenda de 25/11/2026 da D4: se a confiança do
Professor prevê o "sim", a precisão por sonda e a de limiares intermediários entre o da
regra e o do autor. Mais duas checagens da qualidade dos julgamentos (ritmo e deriva).
Tudo ponderado pelo tamanho do estrato (N_h / julgados_h). Não decidem a H1.

Uso, a partir de AI/SAM:  ..\\.venv\\Scripts\\python.exe auditoria_secundarias.py [arquivo.json]
"""
import json
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

import numpy as np

import auditoria_analisar as aa

SAM_DIR = Path(__file__).parent.resolve()
sys.stdout.reconfigure(encoding="utf-8")

arq = Path(sys.argv[1]) if len(sys.argv) > 1 else next((aa.AUD / "respostas").glob("*.json"))
bruto = json.loads(arq.read_text(encoding="utf-8"))["respostas"]
meta = json.loads((aa.AUD / "itens.json").read_text(encoding="utf-8"))
itens, tam, bracos = meta["itens"], meta["tamanho_estrato"], meta["bracos"]
resp = {k: v["r"] for k, v in bruto.items()}

julg = [it for it in itens if resp.get(it["id"]) in ("sim", "nao")]
n_h = Counter(it["estrato"] for it in julg)
peso = np.array([tam[it["estrato"]] / n_h[it["estrato"]] for it in julg])
sim = np.array([resp[it["id"]] == "sim" for it in julg])
score = np.array([it["score"] for it in julg])

print("sim por estrato:", {h: f"{sum(s for s, it in zip(sim, julg) if it['estrato'] == h)}/{n}"
                           for h, n in sorted(n_h.items())}, "| tamanhos:", tam)


def auc(v: np.ndarray, p: np.ndarray, y: np.ndarray) -> float:
    """Chance (ponderada) de uma marcação "sim" ter valor maior que uma "não"."""
    a, b = v[y][:, None], v[~y][None, :]
    w = p[y][:, None] * p[~y][None, :]
    return float((w * ((a > b) + 0.5 * (a == b))).sum() / w.sum())


# ── 1. a confiança prevê o "sim"? ──
rng = np.random.default_rng(2026)
idx_h = {h: np.array([i for i, it in enumerate(julg) if it["estrato"] == h]) for h in n_h}
ream = []
for _ in range(2000):
    k = np.concatenate([rng.choice(v, len(v)) for v in idx_h.values()])
    ream.append(auc(score[k], peso[k], sim[k]))
print(f"\n1. confiança x sim: AUC {auc(score, peso, sim):.2f} "
      f"[{np.percentile(ream, 2.5):.2f}, {np.percentile(ream, 97.5):.2f}]")

# ── 5. precisão por sonda ──
print("\n5. precisão por sonda")
for s in sorted({it["sonda"] for it in julg}):
    k = np.array([it["sonda"] == s for it in julg])
    print(f"   {s:13s} julgadas {k.sum():3d}  sim {sim[k].sum():3d}  precisão {100 * (peso[k] * sim[k]).sum() / peso[k].sum():.1f}%")

# ── 6. limiares entre o da regra e o do autor, nas sondas admitidas ──
rega = np.array([it["estrato"][bracos.index("regra_autor")] == "1" for it in julg])
alvo = np.array([it["estrato"][bracos.index("autor")] == "1" for it in julg])
calib = {p.parent.name: json.loads(p.read_text(encoding="utf-8"))["sondas"]
         for p in (SAM_DIR / "selectRocks").glob("*/calibracao.json")}
print("\n6. t = regra^(1-a) * autor^a")
total = (peso * sim).sum()
for a in (0, .25, .5, .75, 1):
    k = np.zeros(len(julg), bool)
    for i, it in enumerate(julg):
        d = calib[it["rocha"]].get(it["sonda"])
        if d and rega[i]:
            t = d["limiar_regra"] ** (1 - a) * d["limiar_trabalho"] ** a
            # nas pontas vale o pertencimento registrado na preparação
            k[i] = rega[i] if a == 0 else alvo[i] if a == 1 else it["score"] > t
    print(f"   a={a:.2f}  n={k.sum():3d}  precisão {100 * (peso[k] * sim[k]).sum() / peso[k].sum():.1f}%"
          f"  recall rel. {100 * (peso[k] * sim[k]).sum() / total:.1f}%")

# ── qualidade dos julgamentos ──
print("\nritmo e deriva")
ordem = sorted(bruto, key=lambda k: bruto[k]["t"])
t = [datetime.fromisoformat(bruto[k]["t"].replace("Z", "+00:00")) for k in ordem]
gap = np.array([(y - x).total_seconds() for x, y in zip(t, t[1:])])
rapidos = {k for k, g in zip(ordem[1:], gap) if g < 1}
print(f"   {(t[-1] - t[0]).total_seconds() / 60:.0f} min, mediana {np.median(gap):.1f} s; <1 s: {len(rapidos)}"
      f" (sim: {sum(resp[k] == 'sim' for k in rapidos)})")
terco = len(itens) // 3
print("   sim por terço:", [sum(resp.get(it["id"]) == "sim" for it in itens[i:i + terco])
                            for i in range(0, len(itens), terco)])


def h1(nome: str, r: dict) -> None:
    por_h, _ = aa.julgados_por_estrato(itens, r)
    c = aa.analisar(por_h, tam, bracos, 20000, 2026)["comparacoes"]["regra_todas-unico"]
    print(f"   H1 {nome} (n={len(r)}): precisão {100 * c['precisao']:+.1f} "
          f"[{100 * c['precisao_ic95'][0]:.1f}, {100 * c['precisao_ic95'][1]:.1f}]  recall "
          f"{100 * c['recall_relativo']:+.1f} [{100 * c['recall_relativo_ic95'][0]:.1f}, "
          f"{100 * c['recall_relativo_ic95'][1]:.1f}]")


h1("todos", resp)
h1("sem <1 s", {k: v for k, v in resp.items() if k not in rapidos})
for i, nome in enumerate(("1o terço", "2o terço", "3o terço")):
    ids = {it["id"] for it in itens[i * terco:(i + 1) * terco]}
    h1(nome, {k: v for k, v in resp.items() if k in ids})
