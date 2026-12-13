"""iut-chain.svg — 从 Corollary 3.12 到 abc 的推理链，标出争议所在的一环。

断言：IUT III Cor 3.12 → IUT IV Thm 1.10（Szpiro 型不等式）→ IUT IV Cor 2.3（有界次数的 Vojta 型高度不等式）→ abc。
      后三个箭头已在 Lean 中检查（abc_of_variant）；唯一有争议的是第一个方框本身，
      具体是它的证明里 Step (xi-e)→(xi-f) 那一步。
数据性质：示意（流程图）。
输出：/home/camus/work/quill/source/images/iut/iut-chain.svg
"""
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.patches import FancyBboxPatch

FP = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
RED = '#c0392b'
BLUE = '#2f6db5'
INK = '#33363b'
OUT = '/home/camus/work/quill/source/images/iut/iut-chain.svg'

boxes = [
    (u'IUT III\nCorollary 3.12', u'−|log Θ| ≥ −|log q|', RED),
    (u'IUT IV\nTheorem 1.10', u'(1/6)·log q ≲ (1+ε)·log f', BLUE),
    (u'IUT IV\nCorollary 2.3', u'高度 ≲ (1+ε)(分歧 + 导子)，有界次数', BLUE),
    (u'abc 猜想', u'log c ≤ (1+ε)·log rad(abc) + C', BLUE),
]
W, H, GAP = 2.55, 1.35, 0.55
fig, ax = plt.subplots(figsize=(13.0, 3.2))
ax.set_xlim(-0.1, len(boxes) * (W + GAP))
ax.set_ylim(-1.05, 1.75)
ax.axis('off')
for i, (t, f, col) in enumerate(boxes):
    x = i * (W + GAP)
    ax.add_patch(FancyBboxPatch((x, 0), W, H, boxstyle='round,pad=0.04,rounding_size=0.12',
                                fc='white', ec=col, lw=2.2 if col == RED else 1.4))
    ax.text(x + W / 2, H * 0.68, t, ha='center', va='center', fontsize=11, color=col,
            fontproperties=FP)
    ax.text(x + W / 2, H * 0.2, f, ha='center', va='center', fontsize=8.8, color=INK,
            fontproperties=FP)
    if i < len(boxes) - 1:
        ax.annotate('', xy=(x + W + GAP - 0.05, H / 2), xytext=(x + W + 0.05, H / 2),
                    arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=1.4, mutation_scale=14))
x0 = W + 0.05
x1 = 3 * (W + GAP) - 0.05
ax.annotate('', xy=(x1, -0.25), xytext=(x0, -0.25),
            arrowprops=dict(arrowstyle='<->', color=BLUE, lw=1.0))
ax.text((x0 + x1) / 2, -0.38, u'这三个箭头：Lean 已检查（abc_of_variant），没有争议',
        ha='center', va='top', fontsize=9.5, color=BLUE, fontproperties=FP)
ax.text(W / 2, -0.25, u'争议在这里：\n证明的 Step (xi)', ha='center', va='top', fontsize=9.5,
        color=RED, fontproperties=FP)
fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.12)
