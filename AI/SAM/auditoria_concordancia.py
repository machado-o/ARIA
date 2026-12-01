"""Análises da auditoria que exigem os dois avaliadores (emenda de 25/11/2026 da D4).

Kappa no geral, nas movimentadas e nas demais; "não sei" por grupo; onde caem as
discordâncias (zona entre o limiar da regra e o do autor); ordem dos braços; e o braço
Ajustado segundo cada um. A amostra é estratificada de propósito: o kappa simples descreve
os 420 itens, e o ponderado (N_h / itens do estrato) descreve o conjunto reunido. Intervalos
de 95% por bootstrap dentro dos estratos. Exploratório: nada aqui decide a H1.

Uso, a partir de AI/SAM:  ..\\.venv\\Scripts\\python.exe auditoria_concordancia.py
"""
import json
import sys
from collections import Counter

import numpy as np

import auditoria_analisar as aa

sys.stdout.reconfigure(encoding="utf-8")
meta = json.loads((aa.AUD / "itens.json").read_text(encoding="utf-8"))
itens, tam, bracos = meta["itens"], meta["tamanho_estrato"], meta["bracos"]
resp = aa.ler_respostas(aa.AUD / "respostas", meta["pacote"])
AUTOR, AVAL = "Henrique", "Marcelli"
a, m = resp[AUTOR], resp[AVAL]


def kappa_p(x, y, w):
    w = w / w.sum()
    po = (w * (x == y)).sum()
    px, py = (w * x).sum(), (w * y).sum()
    pe = px * py + (1 - px) * (1 - py)
    return po, (po - pe) / (1 - pe)


def grupo(nome, filtro):
    sel = [it for it in itens if filtro(it)]
    ns = sum(m[it["id"]] == "nao_sei" for it in sel)
    com = [it for it in sel if a[it["id"]] != "nao_sei" and m[it["id"]] != "nao_sei"]
    x = np.array([a[it["id"]] == "sim" for it in com])
    y = np.array([m[it["id"]] == "sim" for it in com])
    h = np.array([it["estrato"] for it in com])
    n_h = Counter(h)
    w = np.array([tam[k] / n_h[k] for k in h])
    rng = np.random.default_rng(2026)
    idx = [np.flatnonzero(h == k) for k in n_h]
    ks, kw = [], []
    for _ in range(5000):
        k = np.concatenate([rng.choice(i, len(i)) for i in idx])
        ks.append(kappa_p(x[k], y[k], np.ones(len(k)))[1])
        kw.append(kappa_p(x[k], y[k], w[k])[1])
    po, kp = kappa_p(x, y, np.ones(len(x)))
    pow_, kpw = kappa_p(x, y, w)
    ic = lambda v: "[%.2f, %.2f]" % tuple(np.nanpercentile(v, [2.5, 97.5]))
    print(f"{nome:28s} n={len(sel)} não sei {ns} ({100*ns/len(sel):.1f}%) | comuns {len(com)}: "
          f"iguais {100*po:.1f}%, kappa {kp:.2f} {ic(ks)} | ponderado {100*pow_:.1f}%, {kpw:.2f} {ic(kw)}")
    print(f"{'':28s} ambos sim {(x & y).sum()}, só autor {(x & ~y).sum()}, "
          f"só avaliadora {(~x & y).sum()}, ambos não {(~x & ~y).sum()} | sim autor {x.sum()} avaliadora {y.sum()}")


i_ra, i_au = bracos.index("regra_autor"), bracos.index("autor")
zona = lambda it: it["estrato"][i_ra] == "1" and it["estrato"][i_au] == "0"
print("respostas:", {n: dict(Counter(r.values())) for n, r in resp.items()})
grupo("todas", lambda it: True)
grupo("movimentadas", lambda it: it["rocha"] in aa.MOVIMENTADAS)
grupo("demais", lambda it: it["rocha"] not in aa.MOVIMENTADAS)
grupo("zona regra-autor", zona)
grupo("acima do limiar do autor", lambda it: it["estrato"][i_au] == "1")
grupo("fora das sondas admitidas/regra", lambda it: it["estrato"][i_ra] == "0")
print("\npor estrato", bracos)
for k in sorted(tam):
    sel = [it["id"] for it in itens if it["estrato"] == k]
    if not sel:
        continue
    c = [i for i in sel if a[i] != "nao_sei" and m[i] != "nao_sei"]
    print(f"   {k} N={tam[k]:5d}  sim autor {sum(a[i]=='sim' for i in sel)}/{len(sel)}  "
          f"avaliadora {sum(m[i]=='sim' for i in sel)}/{sum(m[i]!='nao_sei' for i in sel)}  "
          f"discordam {sum(a[i]!=m[i] for i in c)}/{len(c)}")
print("\nordem dos braços")
for nome, r in ((AUTOR, a), (AVAL, m)):
    por_h, _ = aa.julgados_por_estrato(itens, r)
    e = aa.estimar({h: float(np.mean(v)) for h, v in por_h.items()}, tam, bracos)
    for med in ("precisao", "recall_relativo"):
        print(f"   {nome:9s} {med:16s}", " > ".join(f"{b} {100*e[b][med]:.1f}" for b in sorted(bracos, key=lambda b: -e[b][med])))
