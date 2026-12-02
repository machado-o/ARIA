"""auditoria_bootstrap_chapas — intervalos da auditoria sorteando CHAPAS, não marcações.

Análise de robustez, exploratória (feita em 02/12/2026, depois dos julgamentos;
não decide a H1). O `auditoria_analisar.py` reamostra marcações dentro de cada
estrato: os intervalos descrevem as marcações das 33 chapas sorteadas, sem a
variação que outras chapas trariam. Aqui a unidade da reamostragem é a chapa.

Em cada reamostra, sorteiam-se com reposição n - 1 = 2 chapas dentro de cada
litologia (o desenho tem 3 por litologia). É o bootstrap reescalado de Rao e Wu
(1988): sortear as n chapas subestimaria a variância pelo fator (n - 1)/n = 2/3,
que com n = 3 não é desprezível. O peso n/(n - 1) da correção é o mesmo em
todas as litologias e se cancela nas razões, por isso não aparece na conta.
Cada chapa entra com o seu tamanho de estrato (quantas marcações ela tem em cada
padrão de braços) e com os itens dela que foram julgados; o estimador é o mesmo
do `auditoria_analisar.estimar`. Reamostra em que um estrato com marcações fica
sem nenhum item julgado é descartada e contada.

Dois modos, os dois gravados no .json:
  chapas         só as chapas são reamostradas (variação entre chapas)
  dois_estagios  dentro de cada chapa sorteada, os itens julgados também são
                 reamostrados: soma o ruído de ter julgado só parte das
                 marcações. É o mais conservador.

O tamanho de estrato por chapa não está no `itens.json` (só por litologia). Ele
é recontado das capturas em `auditoria/<rocha>/_cache/` com o `limiares.json`,
pela mesma regra de pertencimento do `auditoria_preparar.py`, e o script para se
a soma por litologia não bater com o `itens.json`. Nada é capturado, e só o
`auditoria/bootstrap_chapas.json` é gravado.

Uso, a partir de AI/SAM/:

    ..\\.venv\\Scripts\\python.exe auditoria_bootstrap_chapas.py [--detalhe]
"""

import argparse
import json
import sys
from pathlib import Path

import numpy as np

import auditoria_analisar as an
import auditoria_preparar as prep

AUD = an.AUD
MODOS = (("chapas", False), ("dois_estagios", True))


def tamanhos_por_chapa(lim: dict, amostra: dict) -> dict[tuple[str, str], dict[str, int]]:
    """{(rocha, arquivo): {estrato: n}} recontado das capturas."""
    saida: dict[tuple[str, str], dict[str, int]] = {}
    for rocha, arquivos in amostra["chapas"].items():
        for a in arquivos:
            saida[(rocha, a)] = {}
    for item in prep.reunir(amostra, lim):
        t = saida[(item["rocha"], item["arquivo"])]
        h = prep.estrato(item["bracos"])
        t[h] = t.get(h, 0) + 1
    return saida


def conferir(por_chapa: dict, meta: dict) -> None:
    soma: dict[str, dict[str, int]] = {}
    for (rocha, _), t in por_chapa.items():
        s = soma.setdefault(rocha, {})
        for h, n in t.items():
            s[h] = s.get(h, 0) + n
    esperado = {r: {h: n for h, n in t.items() if n}
                for r, t in meta["tamanho_estrato_por_litologia"].items()}
    obtido = {r: {h: n for h, n in t.items() if n} for r, t in soma.items()}
    if esperado != obtido:
        for r in sorted(set(esperado) | set(obtido)):
            if esperado.get(r) != obtido.get(r):
                print(f"  {r}: itens.json {esperado.get(r)}  recontado {obtido.get(r)}")
        sys.exit("A recontagem das capturas não bate com o itens.json: nada foi calculado.")
    print("tamanhos de estrato recontados das capturas: batem com o itens.json")


def bootstrap(itens: list[dict], resp: dict[str, str], por_chapa: dict, amostra: dict,
              bracos: list[str], rochas: set[str], reamostras: int, semente: int,
              dois_estagios: bool) -> dict:
    # julgamentos (sim = 1, não = 0) por chapa e estrato
    julg: dict[tuple[str, str], dict[str, list[int]]] = {}
    for it in itens:
        r = resp.get(it["id"])
        if r is None or r == "nao_sei" or it["rocha"] not in rochas:
            continue
        julg.setdefault((it["rocha"], it["arquivo"]), {}).setdefault(
            it["estrato"], []).append(1 if r == "sim" else 0)
    rng = np.random.default_rng(semente)

    def estimativa(chapas: list[tuple[str, str]], reamostrar_itens: bool):
        tam: dict[str, int] = {}
        soma: dict[str, list[int]] = {}
        for c in chapas:
            for h, n in por_chapa[c].items():
                tam[h] = tam.get(h, 0) + n
            for h, v in julg.get(c, {}).items():
                if reamostrar_itens:
                    v = list(rng.choice(v, size=len(v), replace=True))
                soma.setdefault(h, []).extend(v)
        p = {h: float(np.mean(v)) for h, v in soma.items() if v}
        return an.estimar(p, tam, bracos)

    ponto = estimativa([(r, a) for r in sorted(rochas) for a in amostra["chapas"][r]], False)
    amostras = {b: {"precisao": [], "recall_relativo": []} for b in bracos}
    difs = {f"{a}-{c}": {"precisao": [], "recall_relativo": []} for a, c, _ in an.COMPARACOES}
    descartadas = 0
    for _ in range(reamostras):
        sorteio = []
        for r in sorted(rochas):
            arqs = amostra["chapas"][r]
            sorteio += [(r, arqs[i]) for i in rng.integers(0, len(arqs), len(arqs) - 1)]
        e = estimativa(sorteio, dois_estagios)
        if any(e[b] is None or e[b]["recall_relativo"] is None for b in bracos):
            descartadas += 1
            continue
        for b in bracos:
            for m in ("precisao", "recall_relativo"):
                amostras[b][m].append(e[b][m])
        for a, c, _ in an.COMPARACOES:
            for m in ("precisao", "recall_relativo"):
                difs[f"{a}-{c}"][m].append(e[a][m] - e[c][m])

    def ic(v):
        return [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))] if v else None

    for b in bracos:
        for m in ("precisao", "recall_relativo"):
            ponto[b][f"{m}_ic95"] = ic(amostras[b][m])
    comparacoes = {}
    for a, c, rotulo in an.COMPARACOES:
        k = f"{a}-{c}"
        comparacoes[k] = {"mede": rotulo}
        for m in ("precisao", "recall_relativo"):
            comparacoes[k][m] = ponto[a][m] - ponto[c][m]
            comparacoes[k][f"{m}_ic95"] = ic(difs[k][m])
            # parcela das reamostras em que o primeiro braço fica acima do segundo
            comparacoes[k][f"{m}_p_maior"] = (
                float(np.mean(np.array(difs[k][m]) > 0)) if difs[k][m] else None)
    return {"bracos": ponto, "comparacoes": comparacoes,
            "reamostras": reamostras, "descartadas": descartadas}


def imprimir(titulo: str, res: dict) -> None:
    validas = res["reamostras"] - res["descartadas"]
    print(f"\n── {titulo} ── reamostras válidas: {validas}/{res['reamostras']}")
    for b, e in res["bracos"].items():
        icp, icr = e["precisao_ic95"], e["recall_relativo_ic95"]
        print(f"  {b:12s} precisão {an.pct(e['precisao'])} [{an.pct(icp[0])}, {an.pct(icp[1])}]"
              f"   recall {an.pct(e['recall_relativo'])} [{an.pct(icr[0])}, {an.pct(icr[1])}]")
    for k, c in res["comparacoes"].items():
        icp, icr = c["precisao_ic95"], c["recall_relativo_ic95"]
        print(f"  {k:24s} precisão {an.pct(c['precisao'])} [{an.pct(icp[0])}, {an.pct(icp[1])}]"
              f" P(>0)={c['precisao_p_maior']:.2f}   recall {an.pct(c['recall_relativo'])}"
              f" [{an.pct(icr[0])}, {an.pct(icr[1])}] P(>0)={c['recall_relativo_p_maior']:.2f}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--respostas", type=Path, default=AUD / "respostas")
    ap.add_argument("--reamostras", type=int, default=5000)
    ap.add_argument("--saida", type=Path, default=AUD / "bootstrap_chapas.json")
    ap.add_argument("--detalhe", action="store_true",
                    help="imprime também os grupos movimentadas e demais")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    meta = json.loads((AUD / "itens.json").read_text(encoding="utf-8"))
    lim = json.loads((AUD / "limiares.json").read_text(encoding="utf-8"))
    amostra = json.loads((AUD / "amostra.json").read_text(encoding="utf-8"))
    itens, bracos = meta["itens"], meta["bracos"]

    por_chapa = tamanhos_por_chapa(lim, amostra)
    conferir(por_chapa, meta)

    respostas = an.ler_respostas(args.respostas, meta["pacote"])
    todas = set(amostra["chapas"])
    grupos = {"todas": todas, "movimentadas": todas & an.MOVIMENTADAS,
              "demais": todas - an.MOVIMENTADAS}
    saida = {"pacote": meta["pacote"], "exploratoria": True,
             "unidade": "chapa; Rao-Wu: 2 de 3 por litologia, com reposição"}
    for modo, dois in MODOS:
        saida[modo] = {}
        for n, (nome, resp) in enumerate(respostas.items()):
            saida[modo][nome] = {}
            for g, rochas in grupos.items():
                res = bootstrap(itens, resp, por_chapa, amostra, bracos, rochas,
                                args.reamostras, 2026 + n, dois)
                saida[modo][nome][g] = res
                if g == "todas" or args.detalhe:
                    imprimir(f"[{modo}] {nome} · {g}", res)

    args.saida.write_text(json.dumps(saida, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"\n-> {args.saida}")


if __name__ == "__main__":
    main()
