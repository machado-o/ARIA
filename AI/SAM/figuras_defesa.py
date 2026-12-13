"""Figuras da apresentação da defesa (apresentações/defesa/midia/).

Sem GPU. Lê as figuras da monografia, o cache das calibrações e o dataset (só leitura).
Cada função gera uma figura; main() gera todas.

Uso, a partir de AI/SAM:  ..\\.venv\\Scripts\\python.exe figuras_defesa.py [nome ...]
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
FIG_TCC = RAIZ / "apresentações" / "Overleaf" / "TCC" / "figuras"
MIDIA = RAIZ / "apresentações" / "defesa" / "midia"


def abrir(caminho: Path) -> np.ndarray:
    """cv2.imread não abre caminho com acento no Windows."""
    img = cv2.imdecode(np.fromfile(str(caminho), dtype=np.uint8), cv2.IMREAD_COLOR)
    if img is None:
        raise FileNotFoundError(caminho)
    return img


def gravar(caminho: Path, img: np.ndarray, qualidade: int = 90) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    ok, buf = cv2.imencode(caminho.suffix, img, [cv2.IMWRITE_JPEG_QUALITY, qualidade])
    assert ok
    buf.tofile(str(caminho))


def _corridas(mascara: np.ndarray, minimo: int) -> list[tuple[int, int]]:
    """Trechos contíguos [ini, fim) em que mascara é True, com pelo menos `minimo` de comprimento."""
    saida, ini = [], None
    for i, v in enumerate(list(mascara) + [False]):
        if v and ini is None:
            ini = i
        elif not v and ini is not None:
            if i - ini >= minimo:
                saida.append((ini, i))
            ini = None
    return saida


def paineis_de_foto(img: np.ndarray, limite_branco: int = 235) -> list[np.ndarray]:
    """Recorta as fotos de uma figura de fundo branco, descartando títulos, margens e legendas.

    Uma linha (ou coluna) é de foto quando menos da metade dos seus pixels é quase branca.
    Primeiro separa os painéis pelas colunas brancas, depois recorta as linhas de cada um.
    """
    branco = (img.min(axis=2) >= limite_branco)
    linhas_foto = branco.mean(axis=1) < 0.5
    ini, fim = max(_corridas(linhas_foto, 20), key=lambda c: c[1] - c[0])
    colunas_foto = branco[ini:fim].mean(axis=0) < 0.5
    paineis = []
    for c0, c1 in _corridas(colunas_foto, 40):
        p = img[:, c0:c1]
        r = _corridas(branco[:, c0:c1].mean(axis=1) < 0.5, 20)
        r0, r1 = max(r, key=lambda c: c[1] - c[0])
        paineis.append(p[r0:r1])
    return paineis


def recortes() -> None:
    """Fotos sem as faixas brancas: mesma_feicao (2 painéis), vagas (4) e os exemplos (faixa inteira)."""
    for nome, esperado in (("mesma_feicao.jpg", 2), ("vagas_siena_white.jpg", 4)):
        ps = paineis_de_foto(abrir(FIG_TCC / nome))
        assert len(ps) == esperado, f"{nome}: {len(ps)} painéis, esperado {esperado}"
        for k, p in enumerate(ps):
            gravar(MIDIA / "paineis" / f"{Path(nome).stem}_{k}.jpg", p)
    for f in sorted(FIG_TCC.glob("exemplo_*.jpg")):
        ps = paineis_de_foto(abrir(f))
        faixa = ps[0] if len(ps) == 1 else np.hstack([p[: min(q.shape[0] for q in ps)] for p in ps])
        gravar(MIDIA / "exemplos" / f.name, faixa)
    print("recortes: ok")


SELECT = Path(__file__).parent / "selectRocks"
DATASET = Path(__file__).parent.parent / "dataset"
VAGAS_LIMIAR = ("limiar_sutil", "limiar_tipica", "limiar_forte")


def _validos(rocha: str, vaga: str, sonda: str):
    import sam_cache
    s, p = sam_cache.carregar(sam_cache.caminho_cache(SELECT / rocha, vaga, sonda))
    ok = sam_cache.indices_validos(p)
    return s[ok], [p[i] for i in ok]


def _js(nome: str, var: str, dados) -> None:
    (MIDIA / nome).write_text(f"window.{var} = {json.dumps(dados, ensure_ascii=False)};\n", encoding="utf-8")


def joelho(rocha: str = "siena_white", sonda: str = "vein") -> None:
    """Dados da curva real para o slide 13 (desenhada em SVG no próprio slide). Para se o joelho
    recalculado não bater com o calibracao.json, como o figuras_tcc.curva_joelho."""
    import sam_cache
    calib = json.loads((SELECT / rocha / "calibracao.json").read_text(encoding="utf-8"))["sondas"][sonda]
    dados = [_validos(rocha, v, sonda)[0] for v in VAGAS_LIMIAR]
    grade = sam_cache.limiares_sugeridos(np.concatenate(dados), n=80)
    n = np.array([sum(int((d > t).sum()) for d in dados) for t in grade])
    t_regra = sam_cache.joelho(list(zip(grade, n)))
    assert abs(t_regra - calib["limiar_regra"]) <= 1e-3, (t_regra, calib["limiar_regra"])
    x = np.log(grade)
    xn = (x - x.min()) / (x.max() - x.min())
    yn = (n - n.min()) / (n.max() - n.min())
    i = int(np.argmax(np.abs(xn + yn - 1) / np.sqrt(2)))
    assert abs(grade[i] - t_regra) < 1e-9
    _js("joelho.js", "JOELHO", {"rocha": rocha, "sonda": sonda, "t": [round(float(v), 5) for v in grade],
        "n": n.tolist(), "xn": [round(float(v), 4) for v in xn], "yn": [round(float(v), 4) for v in yn],
        "i": i, "t_regra": calib["limiar_regra"], "t_autor": calib["limiar_trabalho"]})
    print(f"joelho: {rocha}/{sonda} regra {t_regra:.4f} = registrado {calib['limiar_regra']}, autor {calib['limiar_trabalho']}")


def bracos() -> None:
    """Contagens e sobreposições dos braços nas 33 chapas, para o diagrama do slide 18."""
    from auditoria_preparar import AUD, BRACOS, SONDAS, cache_chapa, ler_validos, pertencimento
    lim = json.loads((AUD / "limiares.json").read_text(encoding="utf-8"))
    amostra = json.loads((AUD / "amostra.json").read_text(encoding="utf-8"))
    tot = {b: 0 for b in BRACOS}
    u_e_rt = 0
    for rocha, arqs in amostra["chapas"].items():
        for a in arqs:
            for s in SONDAS:
                scores, _ = ler_validos(cache_chapa(rocha, a, s))
                for x in scores:
                    b = pertencimento(lim, rocha, s, float(x))
                    for k in BRACOS:
                        tot[k] += b[k]
                    u_e_rt += b["unico"] and b["regra_todas"]
    assert tot == {"unico": 11964, "regra_todas": 7289, "regra_autor": 3086, "autor": 474}, tot
    _js("bracos.js", "BRACOS", {**tot, "unico_e_regra_todas": u_e_rt})
    print("braços:", tot, "único ∩ regra-todas:", u_e_rt)


def piso_x_limiar(rocha: str = "siena_white", vaga: str = "descoberta") -> None:
    """A mesma chapa com todas as detecções no piso e só as que passam no limiar do autor."""
    from figuras_regra_autor import desenhar
    from sondas import cor
    calib = json.loads((SELECT / rocha / "calibracao.json").read_text(encoding="utf-8"))["sondas"]
    base = abrir(next((SELECT / rocha).glob(f"{vaga}.*")))
    base = cv2.resize(base, (1100, round(base.shape[0] * 1100 / base.shape[1])), interpolation=cv2.INTER_AREA)
    piso, alto, n_piso, n_alto = [], [], 0, 0
    for sonda, d in calib.items():
        s, p = _validos(rocha, vaga, sonda)
        piso.append((p, cor(sonda)))
        n_piso += len(p)
        q = [pp for x, pp in zip(s, p) if x > d["limiar_trabalho"]]
        alto.append((q, cor(sonda)))
        n_alto += len(q)
    gravar(MIDIA / "piso.jpg", desenhar(base, piso))
    gravar(MIDIA / "limiar_autor.jpg", desenhar(base, alto))
    _js("piso.js", "PISO", {"rocha": rocha, "vaga": vaga, "sondas": list(calib), "n_piso": n_piso, "n_autor": n_alto})
    print(f"piso × limiar: {n_piso} detecções no piso, {n_alto} no limiar do autor ({list(calib)})")


def white_superiore() -> None:
    """Três chapas do treino, três da validação e três do teste, uma imagem por chapa.

    Separadas, e não num mosaico: o slide monta a grade e o vão entre elas é o fundo do slide, que
    acompanha o tema. A proporção de cada foto é mantida; o recorte uniforme fica com o CSS."""
    for part in ("train", "val", "test"):
        arqs = sorted((DATASET / part / "white_superiore").glob("*.JPG"), key=lambda f: int(f.stem))
        escolha = [arqs[round(k * (len(arqs) - 1) / 2)] for k in range(3)]
        for k, f in enumerate(escolha):
            img = abrir(f)
            larg = 640
            alt = round(img.shape[0] * larg / img.shape[1])
            gravar(MIDIA / "white_superiore" / f"{part}_{k}.jpg", cv2.resize(img, (larg, alt), interpolation=cv2.INTER_AREA))
        print(f"white_superiore {part}: {[f.name for f in escolha]}")


def contornos(rocha: str = "siena_white", vaga: str = "descoberta", sonda: str = "crack", conf: float = 0.08) -> None:
    """A detecção com mais pedaços: à esquerda, os pedaços ligados na ordem por retas (como a
    poligonal fundida); à direita, um polígono por pedaço."""
    s, p = _validos(rocha, vaga, sonda)
    cand = [(len(pp), k) for k, (x, pp) in enumerate(zip(s, p)) if x > conf]
    npecas, k = max(cand)
    pecas = [np.asarray(q, np.float32) for q in p[k] if len(q) > 2]
    img = abrir(next((SELECT / rocha).glob(f"{vaga}.*")))
    h, w = img.shape[:2]
    pts = np.concatenate(pecas) * (w, h)
    (x0, y0), (x1, y1) = pts.min(0), pts.max(0)
    m = 0.15 * max(x1 - x0, y1 - y0)
    a0, b0 = int(max(0, x0 - m)), int(max(0, y0 - m))
    a1, b1 = int(min(w, x1 + m)), int(min(h, y1 + m))
    rec = img[b0:b1, a0:a1]
    e = 760 / max(rec.shape[:2])
    rec = cv2.resize(rec, (round(rec.shape[1] * e), round(rec.shape[0] * e)), interpolation=cv2.INTER_CUBIC)
    conv = lambda q: np.round((q * (w, h) - (a0, b0)) * e).astype(np.int32)
    esq, dir_ = rec.copy(), rec.copy()
    fundida = np.concatenate([np.vstack([conv(q), conv(q)[:1]]) for q in pecas])
    cv2.polylines(esq, [fundida], True, (40, 70, 255), 3, cv2.LINE_AA)
    sobre = dir_.copy()
    for q in pecas:
        cv2.fillPoly(sobre, [conv(q)], (40, 70, 255))
        cv2.polylines(dir_, [conv(q)], True, (40, 70, 255), 2, cv2.LINE_AA)
    dir_ = cv2.addWeighted(sobre, 0.45, dir_, 0.55, 0)
    gravar(MIDIA / "contornos_antes.jpg", esq)
    gravar(MIDIA / "contornos_depois.jpg", dir_)
    _js("contornos.js", "CONTORNOS", {"pedacos": len(pecas), "conf": float(s[k])})
    print(f"contornos: detecção {k} com {len(pecas)} pedaços (conf {s[k]:.3f})")


def bracos_vaga(rocha: str = "siena_white", vaga: str = "descoberta") -> None:
    """A chapa do slide do SAM3 (piso × limiar) sob os quatro braços, para o anexo.

    Usa o cache das vagas da outra máquina (auditoria/_vagas_maquina2/), de onde saiu o
    limiares.json: assim cada braço marca exatamente com os limiares da auditoria. O "limiar do
    autor" do slide vem do cache desta máquina, por isso o braço Ajustado pode diferir por pouco.
    """
    import sam_cache
    from auditoria_preparar import AUD, BRACOS, SONDAS, pertencimento
    from figuras_regra_autor import desenhar
    from sondas import cor
    lim = json.loads((AUD / "limiares.json").read_text(encoding="utf-8"))
    base = abrir(next((SELECT / rocha).glob(f"{vaga}.*")))
    base = cv2.resize(base, (1100, round(base.shape[0] * 1100 / base.shape[1])), interpolation=cv2.INTER_AREA)
    gravar(MIDIA / f"bracos_vaga_{rocha}_original.jpg", base)
    dets = {}
    for sonda in SONDAS:
        arq = sam_cache.caminho_cache(AUD / "_vagas_maquina2" / rocha, vaga, sonda)
        if arq.exists():
            s, p = sam_cache.carregar(arq)
            ok = sam_cache.indices_validos(p)
            dets[sonda] = (s[ok], [p[i] for i in ok])
    contagem = {}
    for braco in BRACOS:
        camadas, n = [], 0
        for sonda, (s, p) in dets.items():
            vis = [pp for x, pp in zip(s, p) if pertencimento(lim, rocha, sonda, float(x))[braco]]
            camadas.append((vis, cor(sonda)))
            n += len(vis)
        contagem[braco] = n
        gravar(MIDIA / f"bracos_vaga_{rocha}_{braco}.jpg", desenhar(base, camadas))
    _js("bracos_vaga.js", "BRACOS_VAGA", {"rocha": rocha, "vaga": vaga, "sondas": list(dets), **contagem})
    print(f"braços na vaga {rocha}/{vaga}: {contagem} (sondas no cache: {list(dets)})")


FIGURAS = {"recortes": recortes, "joelho": joelho, "bracos": bracos, "piso_x_limiar": piso_x_limiar,
           "white_superiore": white_superiore, "contornos": contornos, "bracos_vaga": bracos_vaga}


def main(nomes: list[str]) -> None:
    for n in nomes or FIGURAS:
        FIGURAS[n]()


if __name__ == "__main__":
    main(sys.argv[1:])
