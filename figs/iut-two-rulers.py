"""iut-two-rulers.svg — 同一组数据，用两把"尺子"读，Step (xi) 要求的归属一成立一不成立。

断言：取形式化仓库的反例数值 ℓ = 7（s = 14/3）、α = |log q̲| = 1、V = 1。
  - 上：保持 log-volume 的尺子（monoIso）。可能输出的体积是 (−∞, V − s·α] = (−∞, −11/3]，
    输入 −α = −1 不在里面；归属成立 ⇔ (s−1)α ≤ V，这里 11/3 > 1，不成立。
  - 下：把 Θ-pilot 对齐到 q-pilot 的尺子（thetaIso，只把输出一侧乘 1/s，输入在 q 一侧不动）。区间变成 (−∞, V/s − α] = (−∞, −11/14]，
    −1 在里面；这种读法下归属 ⇔ 0 ≤ V，对任何数据都成立，因而推不出任何东西。
数据性质：数值精确；两条数轴的排版是示意。
输出：/home/camus/work/quill/source/images/iut/iut-two-rulers.svg
"""
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['axes.unicode_minus'] = False
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties

FP = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
BLUE = '#2f6db5'
ORANGE = '#e08a1e'
RED = '#c0392b'
GREEN = '#2e8b57'
INK = '#33363b'
OUT = '/home/camus/work/quill/source/images/iut/iut-two-rulers.svg'

ELL = 7
s = ELL * (ELL + 1) / 12
a, V = 1.0, 1.0
XMIN, XMAX = -6.0, 1.6

fig, ax = plt.subplots(figsize=(10.0, 4.4))
ax.set_xlim(XMIN - 0.2, XMAX + 0.2)
ax.set_ylim(-2.95, 2.25)
ax.axis('off')


def line(y, end, title, verdict, ok):
    ax.annotate('', xy=(XMAX, y), xytext=(XMIN, y),
                arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, mutation_scale=12))
    for t in range(-6, 2):
        ax.plot([t, t], [y - 0.05, y + 0.05], color=INK, lw=0.9)
        ax.text(t, y - 0.13, str(t), ha='center', va='top', fontsize=8.5, color=INK)
    ax.plot([XMIN, end], [y + 0.22, y + 0.22], color=ORANGE, lw=6, solid_capstyle='butt', alpha=0.85)
    ax.plot([end], [y + 0.22], marker='|', ms=16, mew=2.2, color=ORANGE)
    ax.text(end, y + 0.42, u'输出上端 %.3f' % end, ha='center', va='bottom', fontsize=9,
            color=ORANGE, fontproperties=FP)
    ax.plot([-a], [y], 'o', ms=9, color=BLUE, zorder=5)
    ax.text(-a, y - 0.42, u'输入 −α = −1', ha='center', va='top', fontsize=9, color=BLUE,
            fontproperties=FP)
    ax.text(XMIN, y + 0.75, title, ha='left', va='bottom', fontsize=10.5, color=INK,
            fontproperties=FP)
    ax.text(XMAX + 0.15, y - 0.80, verdict, ha='right', va='top', fontsize=10,
            color=GREEN if ok else RED, fontproperties=FP)


top_end = V - s * a          # -11/3
bot_end = V / s - a          # -11/14
line(0.95, top_end, u'尺子一：保持算术次数（推出 abc 需要的读法）',
     u'−1 不在橙色区间里：不成立', False)
line(-1.35, bot_end, u'尺子二：沿 Θ-link 把 Θ-pilot 对齐到 q-pilot（输出一侧乘 1/s，输入不动）',
     u'−1 在区间里：成立（但对任何数据都成立）', True)
ax.text(XMIN, -2.9, u'ℓ = 7，s = 14/3，α = 1，V = 1（形式化仓库给出的反例数值）',
        fontsize=9, color=INK, fontproperties=FP, ha='left', va='bottom', alpha=0.8)
fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.12)
