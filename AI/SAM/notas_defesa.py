"""Gera a fala do modo apresentador (apresentações/defesa/midia/notas.js) a partir do roteiro.md.

O item n do roteiro é o slide principal n do index.html (os anexos não contam). Uma fala pode ter
vários parágrafos: os que vêm depois de **N. Título.** (até o próximo item ou bloco) são dela, e
chegam ao apresentador separados por linha em branco. O roteiro é a única fonte da fala: rodar este script sempre que ele mudar. Se o número de falas não bater com o número
de slides, nada é gravado e o script sai com código 1.

Uso, a partir de AI/SAM:  ..\\.venv\\Scripts\\python.exe notas_defesa.py
"""
import json
import re
import sys
from datetime import datetime
from pathlib import Path

PASTA = Path(__file__).resolve().parents[2] / "apresentações" / "defesa"

BLOCO = re.compile(r"^## (.+?) \(≈ (\d+) min\)\s*$")
ITEM = re.compile(r"^\*\*(\d+)\.\s+(.+?)\*\*\s*(.*)$", re.S)
SECAO = re.compile(r'<section class="([^"]*)" id="([^"]+)"')


def _limpar(texto: str) -> str:
    texto = texto.replace("✂", "").replace("**", "").replace("`", "")
    return re.sub(r"\s+", " ", texto).strip()


def ler_roteiro(texto: str) -> dict:
    """Tempo total, blocos (com as posições dos itens) e itens do roteiro, até o primeiro ## sem ≈.

    O texto de um item junta os parágrafos dele com uma linha em branco ("\n\n")."""
    tempo = re.search(r"\*\*Tempo:\*\*\s*(\d+)\s*minutos", texto)
    if not tempo:
        raise ValueError("o roteiro não diz o tempo total (linha **Tempo:** N minutos)")
    blocos, itens = [], []
    aberto = False                                      # o parágrafo solto pertence ao último item?
    for par in re.split(r"\n\s*\n", texto):
        par = par.strip()
        if par.startswith("## ") or par.startswith("---"):
            aberto = False
        if par.startswith("## "):
            b = BLOCO.match(par.splitlines()[0])
            if not b:
                break                                   # "## Anexos…": acabou a fala
            blocos.append({"nome": b.group(1), "min": int(b.group(2)), "itens": []})
            continue
        m = ITEM.match(par)
        if not m:
            if aberto and par and not par.startswith("---"):
                itens[-1]["texto"] += "\n\n" + _limpar(par)
                itens[-1]["corte"] = itens[-1]["corte"] or "✂" in par
            continue
        aberto = True
        if blocos:
            blocos[-1]["itens"].append(len(itens))
        itens.append({"n": int(m.group(1)), "titulo": _limpar(m.group(2)),
                      "texto": _limpar(m.group(3)), "corte": "✂" in par})
    return {"total_min": int(tempo.group(1)), "blocos": blocos, "itens": itens}


def slides_principais(html: str) -> list[str]:
    """Ids das <section class="slide …"> que não são anexo, na ordem do arquivo."""
    return [i for cls, i in SECAO.findall(html) if "slide" in cls.split() and "anexo" not in cls.split()]


def montar(roteiro: dict, ids: list[str], gerado_em: str) -> dict:
    itens = roteiro["itens"]
    if len(itens) != len(ids):
        raise ValueError(f"o roteiro tem {len(itens)} falas e o index.html tem {len(ids)} slides principais")
    return {
        "gerado_em": gerado_em,
        "total_min": roteiro["total_min"],
        "blocos": [{"nome": b["nome"], "min": b["min"], "ids": [ids[k] for k in b["itens"]]}
                   for b in roteiro["blocos"]],
        "falas": {ids[k]: it for k, it in enumerate(itens)},
    }


def main() -> int:
    roteiro = ler_roteiro((PASTA / "roteiro.md").read_text(encoding="utf-8"))
    ids = slides_principais((PASTA / "index.html").read_text(encoding="utf-8"))
    try:
        notas = montar(roteiro, ids, datetime.now().strftime("%d/%m/%Y %H:%M"))
    except ValueError as e:
        print(f"ERRO: {e}. Nada foi gravado: acerte o roteiro.md (um parágrafo **N. Título.** por slide).")
        return 1
    numeros = [it["n"] for it in roteiro["itens"]]
    if numeros != list(range(1, len(numeros) + 1)):
        print(f"aviso: os números do roteiro não seguem 1..{len(numeros)}; a fala vai pela ordem, não pelo número")
    destino = PASTA / "midia" / "notas.js"
    destino.write_text("// gerado por AI/SAM/notas_defesa.py a partir do roteiro.md; não editar à mão\n"
                       f"window.NOTAS = {json.dumps(notas, ensure_ascii=False, indent=1)};\n", encoding="utf-8")
    soma = sum(b["min"] for b in roteiro["blocos"])
    print(f"{len(ids)} falas, {len(roteiro['blocos'])} blocos ({soma} de {roteiro['total_min']} min) -> {destino.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
