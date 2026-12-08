"""Confere os números da apresentação da defesa contra as fontes.

Os números da auditoria são recalculados do auditoria/resultados.json (arredondados a uma casa,
como na monografia); os demais são os da monografia, fixados aqui com a seção de origem. Cada
número precisa aparecer escrito no index.html do jeito brasileiro (vírgula decimal, ponto de
milhar). Termina com código 1 se faltar algum.

Uso, a partir de AI/SAM:  ..\\.venv\\Scripts\\python.exe verificar_fatos.py
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
INDEX = RAIZ / "apresentações" / "defesa" / "index.html"
RESULTADOS = Path(__file__).parent / "auditoria" / "resultados.json"

BRACOS = ("unico", "regra_todas", "regra_autor", "ajustado")


def br(x: float, casas: int = 1) -> str:
    return f"{x:.{casas}f}".replace(".", ",")


def esperados() -> list[tuple[str, str]]:
    """(texto que deve estar no HTML, de onde vem)."""
    r = json.loads(RESULTADOS.read_text(encoding="utf-8"))
    av = r["avaliadores"]["Marcelli"]["todas"]
    saida = []
    for b in BRACOS:
        chave = "autor" if b == "ajustado" else b
        d = av["bracos"][chave]
        saida.append((br(100 * d["precisao"]) + "%", f"precisão {b}, avaliadora (resultados.json)"))
        saida.append((br(100 * d["recall_relativo"]) + "%", f"recall {b}, avaliadora (resultados.json)"))
        saida.append((f"{d['marcacoes']:,}".replace(",", "."), f"marcações {b} (resultados.json)"))
    h1 = av["comparacoes"]["regra_todas-unico"]
    saida.append(("+" + br(100 * h1["precisao"]), "diferença de precisão da H1 (resultados.json)"))
    saida.append((br(-100 * h1["recall_relativo"]), "diferença de recall da H1 (resultados.json)"))
    saida.append((br(r["concordancia"]["kappa"], 2), "kappa (resultados.json)"))
    fixos = [
        ("96,72%", "Xception, partições originais (4.1)"),
        ("99,92%", "Xception, sorteio por imagem (4.1)"),
        ("99,21%", "DeepStoneAI original (4.1)"),
        ("34.630", "imagens do conjunto (3.2)"),
        ("24.128", "imagens da faixa A (3.2)"),
        ("45 de 45", "pares com o autor acima da regra (4.3)"),
        ("3,15", "razão autor/regra nas movimentadas (4.3.2)"),
        ("3,58", "razão autor/regra nas demais (4.3.2)"),
        ("0,71", "correlação dos limiares em log (5.1)"),
        ("420", "marcações julgadas (4.4)"),
        ("33 chapas", "amostra da auditoria (4.4)"),
    ]
    return saida + fixos


def faltantes(html: str) -> list[tuple[str, str]]:
    texto = re.sub(r"<[^>]+>", " ", html)
    texto = re.sub(r"&nbsp;|\s+", " ", texto)
    return [(t, f) for t, f in esperados() if t not in texto]


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    if not INDEX.exists():
        print(f"não existe: {INDEX}")
        return 1
    falta = faltantes(INDEX.read_text(encoding="utf-8"))
    for t, f in falta:
        print(f"FALTA  {t:>10s}   {f}")
    print(f"{len(esperados()) - len(falta)}/{len(esperados())} números presentes")
    return 1 if falta else 0


if __name__ == "__main__":
    sys.exit(main())
