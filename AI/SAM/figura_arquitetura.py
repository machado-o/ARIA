"""figura_arquitetura — desenha a Figura 1 da monografia (fluxo do pipeline ARIA).

Grava em apresentações/Overleaf/TCC/figuras/arquitetura_aria.png. Não usa GPU, cache nem
imagem do dataset: é só o diagrama. Os termos seguem o texto (litotipo, ferramenta de seleção,
ferramenta de calibração, SAM 3, um Aluno por litotipo, D6).

Uso, a partir de AI/SAM/:  ..\\.venv\\Scripts\\python.exe figura_arquitetura.py
"""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

SAIDA = Path(__file__).resolve().parents[2] / "apresentações" / "Overleaf" / "TCC" / "figuras" / "arquitetura_aria.png"

plt.rcParams.update({"font.family": "DejaVu Sans"})

AZUL_BORDA = "#2f3f6b"
AZUL_FUNDO = "#eaf0f8"
CINZA = "#6b7280"
TEXTO = "#1f2937"

L, A = 2.7, 1.5          # largura e altura de cada caixa
PASSO = 3.15               # distância entre os centros
Y_CIMA, Y_BAIXO = 4.1, 0.95


def caixa(ax, x, y, titulo, corpo):
    ax.add_patch(FancyBboxPatch((x - L / 2, y - A / 2), L, A, boxstyle="round,pad=0.02,rounding_size=0.12",
                                linewidth=1.6, edgecolor=AZUL_BORDA, facecolor=AZUL_FUNDO))
    ax.text(x, y + 0.42, titulo, ha="center", va="center", fontsize=11, fontweight="bold", color=TEXTO)
    ax.text(x, y - 0.14, corpo, ha="center", va="center", fontsize=9, color=TEXTO, linespacing=1.35)


def seta(ax, x0, x1, y, rotulo=None):
    ax.annotate("", xy=(x1, y), xytext=(x0, y),
                arrowprops=dict(arrowstyle="-|>", color=TEXTO, lw=1.4, mutation_scale=14))
    if rotulo:
        ax.text((x0 + x1) / 2, y + 0.16, rotulo, ha="center", va="bottom", fontsize=9.5, color=CINZA)


fig, ax = plt.subplots(figsize=(16, 5.8))
ax.set_xlim(-0.2, 5 * PASSO + L + 0.2)
ax.set_ylim(-0.2, 5.4)
ax.axis("off")

ax.text(-0.1, 5.15, "FORA DA LINHA DE PRODUÇÃO — uma vez, gera o conjunto de treino",
        fontsize=11, fontweight="bold", color=CINZA, va="center")
cima = [
    ("Dataset público", "34.630 imagens\n45 litotipos"),
    ("Seleção", "4 imagens por litotipo,\nsó do train\n(ferramenta de seleção)"),
    ("Calibração", "sondas e limiar\npor litotipo\n(ferramenta de calibração)"),
    ("Professor SAM 3", "sondas calibradas,\ntodo o dataset, em lote"),
    ("Rótulos", "polígonos de anomalia,\numa classe só"),
    ("Treino dos Alunos", "YOLO11-seg,\num por litotipo"),
]
xs = [L / 2 + i * PASSO for i in range(6)]
for x, (t, c) in zip(xs, cima):
    caixa(ax, x, Y_CIMA, t, c)
for x0, x1 in zip(xs[:-1], xs[1:]):
    seta(ax, x0 + L / 2 + 0.05, x1 - L / 2 - 0.05, Y_CIMA)

ax.plot([-0.1, xs[-1] + L / 2 + 0.1], [2.75, 2.75], color="#d1d5db", lw=1)

ax.text(-0.1, 2.35, "EM PRODUÇÃO — por chapa", fontsize=11, fontweight="bold", color=CINZA, va="center")
caixa(ax, xs[0], Y_BAIXO, "Chapa", "imagem da linha\nde produção")
caixa(ax, xs[2], Y_BAIXO, "Classificador", "Xception:\nidentifica o litotipo")
caixa(ax, xs[5], Y_BAIXO, "Aluno do litotipo", "YOLO11-seg,\ninferência rápida")
seta(ax, xs[0] + L / 2 + 0.05, xs[2] - L / 2 - 0.05, Y_BAIXO)
seta(ax, xs[2] + L / 2 + 0.05, xs[5] - L / 2 - 0.05, Y_BAIXO, "litotipo → escolhe o Aluno")
ax.text(xs[5], Y_BAIXO - A / 2 - 0.25, "→ polígonos de anomalia", ha="center", va="center",
        fontsize=11, fontweight="bold", color=TEXTO)

ax.annotate("", xy=(xs[5], Y_BAIXO + A / 2 + 0.05), xytext=(xs[5], Y_CIMA - A / 2 - 0.05),
            arrowprops=dict(arrowstyle="-|>", color=TEXTO, lw=1.4, ls=(0, (5, 4)), mutation_scale=14))
ax.text(xs[5] + 0.12, 2.95, "pesos", fontsize=9.5, color=CINZA, va="center")

fig.savefig(SAIDA, dpi=200, bbox_inches="tight", facecolor="white")
print("gravado:", SAIDA)
