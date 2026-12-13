"""Testes do notas_defesa.py. Sem pytest: rodar com ..\\.venv\\Scripts\\python.exe test_notas_defesa.py"""
from pathlib import Path

import notas_defesa as nd

EXEMPLO = """# Roteiro

**Tempo:** 25 minutos para 3 slides.

---

## Abertura (≈ 4 min)

**1. Capa.** Boa tarde.

**2. Segundo slide.** Uma frase
que continua na linha de baixo.

## Fim (≈ 3 min)

**3. De onde o ARIA parte.** ✂ DeepStoneAI: o `classificador`
de **litotipo**.

Segundo parágrafo
do mesmo slide.

(se perguntarem: uma resposta.)

---

## Anexos, para as perguntas

- **Perguntas prováveis:** respostas prontas.
"""

HTML = """<section class="slide capa" id="s1"></section>
<section class="slide" id="s24b">
<section class="slide anexo" id="anexo-x">"""


def test_tempo_total():
    assert nd.ler_roteiro(EXEMPLO)["total_min"] == 25


def test_blocos_e_anexos_encerram():
    r = nd.ler_roteiro(EXEMPLO)
    assert [(b["nome"], b["min"]) for b in r["blocos"]] == [("Abertura", 4), ("Fim", 3)]
    assert [b["itens"] for b in r["blocos"]] == [[0, 1], [2]]
    assert len(r["itens"]) == 3


def test_item_com_corte_e_quebra_de_linha():
    it = nd.ler_roteiro(EXEMPLO)["itens"][2]
    assert it["n"] == 3
    assert it["titulo"] == "De onde o ARIA parte."
    assert it["corte"] is True
    assert it["texto"].split("\n\n")[0] == "DeepStoneAI: o classificador de litotipo."
    assert nd.ler_roteiro(EXEMPLO)["itens"][1]["texto"] == "Uma frase que continua na linha de baixo."
    assert nd.ler_roteiro(EXEMPLO)["itens"][0]["corte"] is False


def test_paragrafos_seguintes_ficam_no_mesmo_item():
    r = nd.ler_roteiro(EXEMPLO)
    assert len(r["itens"]) == 3
    assert r["itens"][2]["texto"] == ("DeepStoneAI: o classificador de litotipo.\n\n"
                                      "Segundo parágrafo do mesmo slide.\n\n(se perguntarem: uma resposta.)")
    assert "\n" not in r["itens"][1]["texto"]       # o --- e o cabeçalho não entram em fala nenhuma


def test_slides_principais():
    assert nd.slides_principais(HTML) == ["s1", "s24b"]


def test_montar_recusa_contagem_diferente():
    r = nd.ler_roteiro(EXEMPLO)
    try:
        nd.montar(r, ["s1", "s2"], "agora")
    except ValueError:
        return
    raise AssertionError("montar aceitou 3 falas para 2 slides")


def test_montar_por_id():
    n = nd.montar(nd.ler_roteiro(EXEMPLO), ["s1", "s2", "s3"], "agora")
    assert n["gerado_em"] == "agora" and n["total_min"] == 25
    assert n["blocos"][1] == {"nome": "Fim", "min": 3, "ids": ["s3"]}
    assert n["falas"]["s3"]["titulo"] == "De onde o ARIA parte."


def test_roteiro_real_contra_index_real():
    pasta = Path(__file__).resolve().parents[2] / "apresentações" / "defesa"
    ids = nd.slides_principais((pasta / "index.html").read_text(encoding="utf-8"))
    n = nd.montar(nd.ler_roteiro((pasta / "roteiro.md").read_text(encoding="utf-8")), ids, "agora")
    assert len(n["falas"]) == 31
    assert n["falas"]["s24b"]["n"] == 27
    assert n["falas"]["s14"]["corte"] is True and n["falas"]["s13"]["corte"] is False
    assert sum(b["min"] for b in n["blocos"]) == 25 and n["total_min"] == 25


if __name__ == "__main__":
    testes = [(k, f) for k, f in sorted(globals().items()) if k.startswith("test_")]
    for nome, f in testes:
        f()
        print("ok", nome)
    print(f"{len(testes)} testes ok")
