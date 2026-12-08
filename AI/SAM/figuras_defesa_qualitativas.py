"""Candidatas às imagens qualitativas da defesa (slide 22), sobre as chapas da auditoria.

Sem GPU: lê o cache das 33 chapas (auditoria/<rocha>/_cache/), os limiares do sorteio
(auditoria/limiares.json), os itens (auditoria/itens.json) e os julgamentos
(auditoria/respostas/). Grava em apresentações/defesa/rascunhos/qualitativas/ e monta
apresentações/defesa/rascunhos/qualitativas.html para o Henrique escolher.

Famílias:
  bracos_<rocha>_<chapa>_<braço>.jpg   uma chapa, os quatro braços (todas as 33 chapas)
  julgadas_<rocha>_<chapa>.jpg          os itens julgados, com o sim/não da avaliadora
  discord_<id>.jpg                      recorte de um item em que avaliadora e autor discordaram
  plagio_<id>.jpg                       recorte das manchas claras da nevada_black (todas recusadas)

Uso, a partir de AI/SAM:  ..\\.venv\\Scripts\\python.exe figuras_defesa_qualitativas.py
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np

from auditoria_preparar import AUD, BRACOS, DATASET_DIR, SONDAS, cache_chapa, ler_validos, pertencimento
from figuras_regra_autor import desenhar
from sondas import cor

RAIZ = Path(__file__).resolve().parents[2]
RASCUNHOS = RAIZ / "apresentações" / "defesa" / "rascunhos"
SAIDA = RASCUNHOS / "qualitativas"
NOMES = {"unico": "Único", "regra_todas": "Regra-todas", "regra_autor": "Regra-autor", "autor": "Ajustado"}
MOV = {"golden_storm", "san_francisco_green", "shadow_white", "white_mirage"}
SIM, NAO = (127, 207, 111), (90, 90, 255)          # BGR: verde para sim, vermelho para não
LARGURA = 1100


def abrir(caminho: Path) -> np.ndarray:
    img = cv2.imdecode(np.fromfile(str(caminho), dtype=np.uint8), cv2.IMREAD_COLOR)
    if img is None:
        raise FileNotFoundError(caminho)
    return img


def gravar(nome: str, img: np.ndarray) -> None:
    SAIDA.mkdir(parents=True, exist_ok=True)
    ok, buf = cv2.imencode(".jpg", img, [cv2.IMWRITE_JPEG_QUALITY, 88])
    assert ok
    buf.tofile(str(SAIDA / nome))


def reduzir(img: np.ndarray, largura: int = LARGURA) -> np.ndarray:
    h, w = img.shape[:2]
    return cv2.resize(img, (largura, round(h * largura / w)), interpolation=cv2.INTER_AREA)


def chapa(rocha: str, arquivo: str) -> np.ndarray:
    return abrir(DATASET_DIR / "test" / rocha / arquivo)


def deteccoes(rocha: str, arquivo: str) -> dict[str, tuple[np.ndarray, list]]:
    return {s: ler_validos(cache_chapa(rocha, arquivo, s)) for s in SONDAS}


def quatro_bracos(lim: dict, amostra: dict) -> list[dict]:
    """Um painel por braço em cada chapa; devolve as contagens para conferência."""
    linhas = []
    for rocha, arquivos in amostra["chapas"].items():
        for arquivo in arquivos:
            base = reduzir(chapa(rocha, arquivo))
            dets = deteccoes(rocha, arquivo)
            contagem = {}
            for braco in BRACOS:
                camadas, n = [], 0
                for sonda, (scores, polys) in dets.items():
                    vis = [p for x, p in zip(scores, polys) if pertencimento(lim, rocha, sonda, float(x))[braco]]
                    camadas.append((vis, cor(sonda)))
                    n += len(vis)
                contagem[braco] = n
                gravar(f"bracos_{rocha}_{Path(arquivo).stem}_{braco}.jpg", desenhar(base, camadas))
            linhas.append({"rocha": rocha, "arquivo": arquivo, **contagem})
    return linhas


def contorno_do_item(it: dict) -> list:
    _, polys = ler_validos(cache_chapa(it["rocha"], it["arquivo"], it["sonda"]))
    return polys[it["indice"]]


def desenhar_contorno(img: np.ndarray, pecas: list, cor_bgr, espessura: int = 3) -> None:
    h, w = img.shape[:2]
    for p in pecas:
        if len(p) > 2:
            c = np.round(np.asarray(p, dtype=np.float32) * (w, h)).astype(np.int32)
            cv2.polylines(img, [c], True, cor_bgr, espessura, cv2.LINE_AA)


def julgadas(itens: list[dict], marc: dict) -> list[dict]:
    """Cada chapa com os itens julgados pela avaliadora: verde = sim, vermelho = não."""
    por_chapa: dict[tuple, list] = {}
    for it in itens:
        if marc.get(it["id"]) in ("sim", "nao"):
            por_chapa.setdefault((it["rocha"], it["arquivo"]), []).append(it)
    linhas = []
    for (rocha, arquivo), its in por_chapa.items():
        img = reduzir(chapa(rocha, arquivo))
        sobre = img.copy()
        for it in its:
            pecas = contorno_do_item(it)
            corb = SIM if marc[it["id"]] == "sim" else NAO
            h, w = img.shape[:2]
            for p in pecas:
                if len(p) > 2:
                    cv2.fillPoly(sobre, [np.round(np.asarray(p, np.float32) * (w, h)).astype(np.int32)], corb)
            desenhar_contorno(img, pecas, corb, 2)
        img = cv2.addWeighted(sobre, 0.35, img, 0.65, 0)
        gravar(f"julgadas_{rocha}_{Path(arquivo).stem}.jpg", img)
        sims = sum(marc[i["id"]] == "sim" for i in its)
        linhas.append({"rocha": rocha, "arquivo": arquivo, "sim": sims, "nao": len(its) - sims})
    return linhas


def recorte_do_item(it: dict, margem: float = 0.6, lado: int = 520, contorno: bool = True) -> np.ndarray:
    """A região do item ampliada, com o contorno desenhado e um pouco de contexto."""
    img = chapa(it["rocha"], it["arquivo"])
    h, w = img.shape[:2]
    pecas = contorno_do_item(it)
    pts = np.concatenate([np.asarray(p, np.float32) for p in pecas]) * (w, h)
    x0, y0 = pts.min(0)
    x1, y1 = pts.max(0)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    meia = max(x1 - x0, y1 - y0, 0.12 * max(w, h)) * (0.5 + margem)
    a0, a1 = int(max(0, cx - meia)), int(min(w, cx + meia))
    b0, b1 = int(max(0, cy - meia)), int(min(h, cy + meia))
    if contorno:
        desenhar_contorno(img, pecas, (255, 255, 255), max(2, round(w / 500)))
    rec = img[b0:b1, a0:a1]
    e = lado / max(rec.shape[:2])
    return cv2.resize(rec, (round(rec.shape[1] * e), round(rec.shape[0] * e)), interpolation=cv2.INTER_AREA)


def discordancias(itens: list[dict], marc: dict, autor: dict) -> list[dict]:
    linhas = []
    for it in itens:
        a, b = marc.get(it["id"]), autor.get(it["id"])
        if {a, b} == {"sim", "nao"}:
            gravar(f"discord_{it['id']}.jpg", recorte_do_item(it))
            linhas.append({"id": it["id"], "rocha": it["rocha"], "sonda": it["sonda"], "score": it["score"],
                           "avaliadora": a, "autor": b,
                           "bracos": [NOMES[k] for k, v in it["bracos"].items() if v]})
    return linhas


def plagioclasio(itens: list[dict], marc: dict, autor: dict) -> list[dict]:
    linhas = []
    for it in itens:
        if it["rocha"] == "nevada_black" and it["sonda"] in ("light spot", "white stain") and it["id"] in marc:
            gravar(f"plagio_{it['id']}.jpg", recorte_do_item(it))
            linhas.append({"id": it["id"], "sonda": it["sonda"], "avaliadora": marc[it["id"]],
                           "autor": autor.get(it["id"])})
    return linhas


def respostas(nome: str) -> dict[str, str]:
    arq = next((AUD / "respostas").glob(f"respostas_{nome}_*.json"))
    return {k: v["r"] for k, v in json.loads(arq.read_text(encoding="utf-8"))["respostas"].items()}


CSS = """body{background:#15181C;color:#ECECE7;font-family:'Public Sans',system-ui,sans-serif;margin:0;padding:36px 48px}
h1{font-family:Georgia,serif;font-size:34px;margin:0 0 8px}h2{font-family:Georgia,serif;font-size:28px;margin:56px 0 6px}
p{color:#A7ADB3;max-width:980px;line-height:1.55;font-size:16px}.cod{color:#34D6C8;font-weight:600}
.linha{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:22px 0 4px}.linha img{width:100%;display:block}
.cap{font-size:14px;color:#A7ADB3;margin-top:4px}.cap b{color:#ECECE7}
.grade{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px;margin-top:16px}
.grade img{width:100%;display:block}.sim{color:#6FCF7F}.nao{color:#FF6A6A}
.dupla{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:16px}.dupla img{width:100%}
nav a{color:#34D6C8;margin-right:18px}"""


def pagina(res: dict) -> None:
    """Página de escolha: cada família com o argumento que ela sustenta, cada imagem com um código."""
    q = "qualitativas/"
    h = [f"<!DOCTYPE html><html lang='pt-BR'><meta charset='utf-8'><title>Imagens qualitativas</title>"
         f"<link rel='stylesheet' href='../fontes/fontes.css'><style>{CSS}</style><body>",
         "<h1>Imagens qualitativas para o slide 22</h1><p>Quatro famílias, cada uma com o argumento que sustenta. "
         "Cada imagem tem um código em verde: diga no terminal quais quer (ex.: <span class='cod'>B-ipanema_beige-213</span>).</p>",
         "<nav><a href='#b'>1. Quatro braços</a><a href='#j'>2. Sim e não da avaliadora</a>"
         "<a href='#d'>3. Discordâncias</a><a href='#p'>4. Plagioclásio</a></nav>"]
    h.append("<h2 id='b'>1. Uma chapa, os quatro braços</h2><p><b>Argumento:</b> o Único entulha a chapa e o Ajustado fica "
             "enxuto; o Regra-todas fica no meio. Mostra o que é \"vencer por volume\" (slide 21). Nas movimentadas, mostra "
             "a sonda confundindo desenho com defeito. Ordem: Único, Regra-todas, Regra-autor, Ajustado.</p>")
    for l in sorted(res["bracos"], key=lambda l: (l["rocha"] not in MOV, l["rocha"], l["arquivo"])):
        st = Path(l["arquivo"]).stem
        h.append(f"<div class='cap'><span class='cod'>B-{l['rocha']}-{st}</span> · {l['rocha']}"
                 f"{' (movimentado)' if l['rocha'] in MOV else ''} · test/{l['arquivo']}</div><div class='linha'>")
        for b in BRACOS:
            h.append(f"<div><img loading='lazy' src='{q}bracos_{l['rocha']}_{st}_{b}.jpg'>"
                     f"<div class='cap'><b>{NOMES[b]}</b>: {l[b]} marcações</div></div>")
        h.append("</div>")
    h.append("<h2 id='j'>2. O que a avaliadora aceitou e recusou</h2><p><b>Argumento:</b> a precisão em imagem. "
             "<span class='sim'>Verde = sim</span>, <span class='nao'>vermelho = não</span>, só nos itens sorteados da chapa. "
             "Mostra concretamente o que é \"28% de precisão\": a maior parte do que o SAM marca não é defeito para ela.</p><div class='dupla'>")
    for l in sorted(res["julgadas"], key=lambda l: -(l["sim"] + l["nao"])):
        st = Path(l["arquivo"]).stem
        h.append(f"<div><img loading='lazy' src='{q}julgadas_{l['rocha']}_{st}.jpg'><div class='cap'><span class='cod'>J-{l['rocha']}-{st}</span>"
                 f" · <span class='sim'>{l['sim']} sim</span> · <span class='nao'>{l['nao']} não</span></div></div>")
    h.append("</div><h2 id='d'>3. A mesma região, duas respostas</h2><p><b>Argumento:</b> o kappa de 0,32 em imagem. "
             "Cada recorte é uma marcação em que a avaliadora e o autor discordaram, sem saber o braço. Sustenta \"o critério humano varia\" (slide 23).</p><div class='grade'>")
    for l in sorted(res["discordancias"], key=lambda l: (l["avaliadora"], l["rocha"])):
        h.append(f"<div><img loading='lazy' src='{q}discord_{l['id']}.jpg'><div class='cap'><span class='cod'>D-{l['id']}</span> · {l['rocha']} · {l['sonda']}<br>"
                 f"avaliadora: <span class='{l['avaliadora']}'>{l['avaliadora'].replace('nao', 'não')}</span> · autor: "
                 f"<span class='{l['autor']}'>{l['autor'].replace('nao', 'não')}</span> · {', '.join(l['bracos'])}</div></div>")
    h.append("</div><h2 id='p'>4. Nevada_black: o que o autor marcou e a avaliadora recusou</h2><p><b>Argumento:</b> "
             "\"quem calibrou não é geólogo\" (slide 23) e \"o erro tem endereço\" (slide 24). As 16 marcações das sondas de mancha clara "
             "foram todas recusadas por ela: são cristais de plagioclásio, parte do valor da rocha. O autor aceitou 6.</p><div class='grade'>")
    for l in res["plagioclasio"]:
        h.append(f"<div><img loading='lazy' src='{q}plagio_{l['id']}.jpg'><div class='cap'><span class='cod'>P-{l['id']}</span> · {l['sonda']} · "
                 f"avaliadora: <span class='nao'>não</span> · autor: <span class='{l['autor']}'>{(l['autor'] or '—').replace('nao', 'não')}</span></div></div>")
    h.append("</div></body></html>")
    (RASCUNHOS / "qualitativas.html").write_text("\n".join(h), encoding="utf-8")


ESCOLHA = {   # candidatas escolhidas pelo Henrique em 08/12, para comparar com a original
    "B": [("siena_white", "677"), ("siena_white", "414"), ("san_francisco_green", "205"),
          ("shadow_white", "252"), ("shadow_white", "68")],
    "J": [("shadow_white", "68"), ("siena_white", "414")],
    "D": ["m282"],
    "P": ["m179"],
}
TEXTO = {
    "B": ("Slide 22, \"os quatro braços sobre a mesma chapa\"", "O Único marca muito mais e o Ajustado quase nada. "
          "Mostra o que é vencer por volume (slide 21): o recall maior do Único vem de cobrir a chapa, com a mesma precisão."),
    "J": ("Slide 22 ou 21, \"o que a avaliadora aceitou\"", "A precisão em imagem: verde é o que ela marcaria como defeito, "
          "vermelho o que não marcaria. Na amostra toda, foram 121 sim e 292 não (29%)."),
    "D": ("Slide 23, \"o critério humano varia\"", "A mesma marcação, sem saber o braço: a avaliadora disse não e o autor disse sim. "
          "É o kappa de 0,32 em uma imagem."),
    "P": ("Slides 23 e 24, \"quem calibrou não é geólogo\" e \"o erro tem endereço\"", "Uma mancha clara da nevada_black que o autor "
          "marcaria e a avaliadora recusou: é cristal de plagioclásio, parte do valor da rocha."),
}


def comparar() -> None:
    """Página com cada escolhida ao lado da chapa original, e o que ela sustenta no slide."""
    res = json.loads((SAIDA / "dados.json").read_text(encoding="utf-8"))
    itens = {i["id"]: i for i in json.loads((AUD / "itens.json").read_text(encoding="utf-8"))["itens"]}
    arq = lambda rocha, st: next(a for a in json.loads((AUD / "amostra.json").read_text(encoding="utf-8"))["chapas"][rocha] if Path(a).stem == st)
    q = "qualitativas/"
    h = [f"<!DOCTYPE html><html lang='pt-BR'><meta charset='utf-8'><title>Escolhidas ao lado da original</title>"
         f"<link rel='stylesheet' href='../fontes/fontes.css'><style>{CSS}.par2{{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:12px}}"
         f".par2 img{{width:100%;display:block}}.bloco{{margin-top:44px;padding-top:20px;border-top:1px solid #333}}</style><body>",
         "<h1>As escolhidas, ao lado da original</h1><p>Cada uma com o slide em que entraria e o que ela sustenta. "
         "A original vem sempre primeiro, sem máscara.</p>"]
    for rocha, st in ESCOLHA["B"]:
        a = arq(rocha, st)
        gravar(f"orig_{rocha}_{st}.jpg", reduzir(chapa(rocha, a)))
        l = next(l for l in res["bracos"] if l["rocha"] == rocha and Path(l["arquivo"]).stem == st)
        h.append(f"<div class='bloco'><div class='cod'>B-{rocha}-{st}</div><h2 style='margin-top:6px'>{rocha}{' (movimentado)' if rocha in MOV else ''}, test/{a}</h2>"
                 f"<p><b>{TEXTO['B'][0]}.</b> {TEXTO['B'][1]}</p><div class='par2' style='grid-template-columns:repeat(3,1fr)'><div><img src='{q}orig_{rocha}_{st}.jpg'><div class='cap'><b>original</b></div></div>")
        for k, b in enumerate(BRACOS):
            h.append(f"<div><img src='{q}bracos_{rocha}_{st}_{b}.jpg'><div class='cap'><b>{NOMES[b]}</b>: {l[b]} marcações</div></div>")
        h.append("</div></div>")
    for rocha, st in ESCOLHA["J"]:
        a = arq(rocha, st)
        gravar(f"orig_{rocha}_{st}.jpg", reduzir(chapa(rocha, a)))
        l = next(l for l in res["julgadas"] if l["rocha"] == rocha and Path(l["arquivo"]).stem == st)
        h.append(f"<div class='bloco'><div class='cod'>J-{rocha}-{st}</div><h2 style='margin-top:6px'>{rocha}, test/{a}: "
                 f"<span class='sim'>{l['sim']} sim</span>, <span class='nao'>{l['nao']} não</span></h2><p><b>{TEXTO['J'][0]}.</b> {TEXTO['J'][1]}</p>"
                 f"<div class='par2'><div><img src='{q}orig_{rocha}_{st}.jpg'><div class='cap'><b>original</b></div></div>"
                 f"<div><img src='{q}julgadas_{rocha}_{st}.jpg'><div class='cap'>julgadas pela avaliadora</div></div></div></div>")
    for fam in ("D", "P"):
        for i in ESCOLHA[fam]:
            it = itens[i]
            gravar(f"limpo_{i}.jpg", recorte_do_item(it, contorno=False))
            prefixo = "discord" if fam == "D" else "plagio"
            h.append(f"<div class='bloco'><div class='cod'>{fam}-{i}</div><h2 style='margin-top:6px'>{it['rocha']}, test/{it['arquivo']}, sonda {it['sonda']}</h2>"
                     f"<p><b>{TEXTO[fam][0]}.</b> {TEXTO[fam][1]}</p><div class='par2' style='max-width:1100px'>"
                     f"<div><img src='{q}limpo_{i}.jpg'><div class='cap'><b>original</b> (mesmo recorte)</div></div>"
                     f"<div><img src='{q}{prefixo}_{i}.jpg'><div class='cap'>a marcação julgada</div></div></div></div>")
    h.append("</body></html>")
    (RASCUNHOS / "escolhidas.html").write_text("\n".join(h), encoding="utf-8")


CONTRASTE = [   # (rocha, stem, o que a chapa mostra) — anexo "uma chapa não é a amostra"
    ("shadow_white", "68", "A chapa típica: aceitas 8 de 29 (28%), perto da média. O Único marca 1,5 vez o Regra-todas."),
    ("siena_white", "414", "A melhor: aceitas 17 de 19."),
    ("shadow_white", "252", "A pior com muitos itens: aceitas 3 de 44."),
    ("nevada_black", "10", "Nenhuma aceita em 20."),
    ("golden_storm", "149", "O Único marca 37 vezes o Regra-todas (330 contra 9)."),
    ("san_francisco_green", "205", "Único e Regra-todas quase empatam (325 contra 299)."),
    ("ipanema_beige", "213", "Ao contrário: o Regra-todas marca mais que o Único (172 contra 97)."),
    ("ubatuba_green", "372", "Aceitas 4 de 4, mas só pontinhos caíram no sorteio; as manchas que cobrem a chapa "
                             "no Único e nos dois braços de regra ficaram de fora. O Ajustado é o único limpo."),
]


def deck() -> None:
    """Copia para midia/chapas/ as imagens das chapas usadas na apresentação e grava midia/chapas.js
    com as contagens das 33 chapas (braços e julgamentos da avaliadora)."""
    import shutil
    res = json.loads((SAIDA / "dados.json").read_text(encoding="utf-8"))
    amostra = json.loads((AUD / "amostra.json").read_text(encoding="utf-8"))["chapas"]
    dest = RASCUNHOS.parent / "midia" / "chapas"
    dest.mkdir(exist_ok=True)
    jul = {(l["rocha"], Path(l["arquivo"]).stem): l for l in res["julgadas"]}
    linhas = []
    for l in res["bracos"]:
        st = Path(l["arquivo"]).stem
        j = jul.get((l["rocha"], st), {"sim": 0, "nao": 0})
        linhas.append({"rocha": l["rocha"], "stem": st, "mov": l["rocha"] in MOV, **{b: l[b] for b in BRACOS},
                       "sim": j["sim"], "nao": j["nao"]})
    for rocha, st, _ in CONTRASTE:
        a = next(a for a in amostra[rocha] if Path(a).stem == st)
        img = reduzir(chapa(rocha, a))
        cv2.imencode(".jpg", img, [cv2.IMWRITE_JPEG_QUALITY, 88])[1].tofile(str(dest / f"{rocha}_{st}_original.jpg"))
        for b in BRACOS:
            shutil.copy(SAIDA / f"bracos_{rocha}_{st}_{b}.jpg", dest / f"{rocha}_{st}_{b}.jpg")
        shutil.copy(SAIDA / f"julgadas_{rocha}_{st}.jpg", dest / f"{rocha}_{st}_julgadas.jpg")
    assert sum(l["sim"] for l in linhas) == 121 and sum(l["nao"] for l in linhas) == 292
    dados = {"linhas": linhas, "contraste": [{"rocha": r, "stem": st, "nota": n} for r, st, n in CONTRASTE]}
    (dest.parent / "chapas.js").write_text("window.CHAPAS = " + json.dumps(dados, ensure_ascii=False) + ";\n", encoding="utf-8")
    print(f"deck: {len(CONTRASTE)} chapas copiadas, {len(linhas)} linhas")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    if "--deck" in sys.argv:
        deck()
        return
    if "--comparar" in sys.argv:
        comparar()
        return
    if "--so-pagina" in sys.argv:
        pagina(json.loads((SAIDA / "dados.json").read_text(encoding="utf-8")))
        return
    lim = json.loads((AUD / "limiares.json").read_text(encoding="utf-8"))
    amostra = json.loads((AUD / "amostra.json").read_text(encoding="utf-8"))
    itens = json.loads((AUD / "itens.json").read_text(encoding="utf-8"))["itens"]
    marc, autor = respostas("Marcelli"), respostas("Henrique")
    res = {
        "bracos": quatro_bracos(lim, amostra),
        "julgadas": julgadas(itens, marc),
        "discordancias": discordancias(itens, marc, autor),
        "plagioclasio": plagioclasio(itens, marc, autor),
    }
    (SAIDA / "dados.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    pagina(res)
    tot = {b: sum(l[b] for l in res["bracos"]) for b in BRACOS}
    print("marcações por braço nas 33 chapas:", tot)
    print("discordâncias:", len(res["discordancias"]), "· plagioclásio:",
          [(l["avaliadora"], l["autor"]) for l in res["plagioclasio"]])


if __name__ == "__main__":
    main()
