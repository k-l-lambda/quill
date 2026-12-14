"""erh-cut-ranks.svg — 切秩看得见的，和看不见的

断言：
  1. 单位正三角形上的 d 值标签 Y，任何一条切（把三点分成两堆）的展平秩都是 d。
  2. 小 Coppersmith–Winograd 张量 U 在每一条切上的秩同样是 d。
  3. 但几何值把它们分开：w(Y) = (3/2)log2 d，而 P(U) ≤ log2(d−1) + (3/2)log2 3。
  4. 差额 (3/2)log2 d − log2(d−1) − (3/2)log2 3 随 d 发散，增长速率为 (1/2)log2 d。
     所以任何只由切秩拼出来的界都不可能证明 ATG 的定理 1.1。
数据性质：精确（log2 直接计算）；d < 25 时该上界是空的，图中以灰区标明
          （精确交界：d=24 时差额 −0.0236，d=25 时 +0.0034）。
"""
import numpy as np
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['axes.unicode_minus'] = False
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties

FP = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
BLUE = '#2f6db5'
ORANGE = '#e08a1e'
RED = '#c8423b'
GREY, INK = '#9aa0a6', '#33363b'
OUT = '/home/camus/work/quill/source/images/erh/erh-cut-ranks.svg'

fig = plt.figure(figsize=(12.8, 4.4))
gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.20], wspace=0.22)


# ── 左：三角形的三条切 ──────────────────────────────────────
ax = fig.add_subplot(gs[0, 0])
ax.set_aspect('equal')
ax.axis('off')
P = {'A': np.array([0.0, 0.0]), 'B': np.array([1.0, 0.0]),
     'C': np.array([0.5, np.sqrt(3) / 2])}
tri = np.array([P['A'], P['B'], P['C']])
ax.fill(tri[:, 0], tri[:, 1], color=BLUE, alpha=0.07, zorder=1)
ax.plot(np.append(tri[:, 0], tri[0, 0]), np.append(tri[:, 1], tri[0, 1]),
        color=BLUE, lw=2.0, zorder=2)

# 每条切：单独拎出来的那个顶点 → 标签，放在三角形外侧
LAB = {'A': (np.array([-0.42, 0.02]), 'right'),
       'B': (np.array([1.42, 0.02]), 'left'),
       'C': (np.array([0.5, 1.16]), 'center')}
for one in ('A', 'B', 'C'):
    rest = [n for n in ('A', 'B', 'C') if n != one]
    q, ha = LAB[one]
    ax.plot([P[one][0], q[0]], [P[one][1], q[1]],
            color=ORANGE, lw=1.0, ls=(0, (2.6, 2.2)), zorder=3, alpha=0.95)
    ax.text(q[0], q[1], '切 {%s} | {%s,%s}：秩 $d$' % (one, rest[0], rest[1]),
            ha=ha, va='center', fontsize=8.8, color=ORANGE,
            fontproperties=FP)

for name, p in P.items():
    ax.plot([p[0]], [p[1]], 'o', ms=10.5, color=BLUE, zorder=5,
            markeredgecolor='white', markeredgewidth=1.5)
    t = p + np.array([0.0, 0.075])
    ax.text(t[0], t[1], name, ha='center', va='bottom', fontsize=11,
            color=INK, fontproperties=FP, fontweight='bold')

ax.set_xlim(-1.02, 1.98)
ax.set_ylim(-0.20, 1.30)
ax.set_title('单位正三角形上的三条切，秩都是 $d$', fontproperties=FP,
             fontsize=11, color=INK, pad=2)


# ── 右：两条曲线分开 ────────────────────────────────────────
ax = fig.add_subplot(gs[0, 1])
LOGD = np.linspace(np.log2(3), 20, 600)
D = 2.0 ** LOGD
WY = 1.5 * LOGD
PU = np.log2(D - 1) + 1.5 * np.log2(3)
GAP = WY - PU

ax.fill_between(LOGD, PU, WY, where=(GAP > 0), color=RED, alpha=0.12, zorder=2)
ax.fill_between(LOGD, PU, WY, where=(GAP <= 0), color=GREY, alpha=0.14, zorder=2)
ax.plot(LOGD, WY, color=BLUE, lw=2.4, zorder=4,
        label='$w(Y)$：几何值 $=\\frac{3}{2}\\log_2 d$')
ax.plot(LOGD, PU, color=ORANGE, lw=2.4, zorder=4,
        label='$P(U)$ 的上界 $=\\log_2(d-1)+\\frac{3}{2}\\log_2 3$')

# 差额箭头：指向带内，文字放在右下空白处
XR = 13.0
ax.annotate('差额 $\\to\\infty$\n增长速率 $\\frac{1}{2}\\log_2 d$',
            xy=(XR, 0.5 * (1.5 * XR + np.log2(2 ** XR - 1) + 1.5 * np.log2(3))),
            xytext=(15.4, 4.6), fontproperties=FP, fontsize=9.6, color=RED,
            ha='center', va='bottom', linespacing=1.6,
            arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.1,
                            shrinkA=8, shrinkB=4,
                            connectionstyle='arc3,rad=0.22'))

ax.text(2.05, 0.15, '$d<25$ 时上界是空的：\n两条曲线分不开',
        fontproperties=FP, fontsize=8.6, color=GREY, va='bottom',
        linespacing=1.6)

ax.set_xlabel('$\\log_2 d$（标签取值个数的以 2 为底对数）',
              fontproperties=FP, fontsize=9.8, color=INK)
ax.set_ylabel('以 $\\log_2$ 为单位的信息量', fontproperties=FP,
              fontsize=9.8, color=INK)
ax.set_title('切秩一样，答案不一样', fontproperties=FP, fontsize=11,
             color=INK, pad=6)
ax.legend(loc='upper left', prop=FP, frameon=False, fontsize=9.0)
ax.set_xlim(1.5, 20.3)
ax.set_ylim(0, 31.5)
ax.tick_params(labelsize=9)
for sp in ('top', 'right'):
    ax.spines[sp].set_visible(False)
ax.grid(alpha=0.15, lw=0.7)

fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.14,
            metadata={'Date': None})

# 断言核对：差额 = (1/2)log2 d − (3/2)log2 3 + log2(d/(d−1))，
# 末项随 d 单调减到 0，k=6 时约 0.023。差额在 d = 25 处由负转正。
for k in (6, 10, 14, 20):
    d = 2 ** k
    wy = 1.5 * k
    pu = np.log2(d - 1) + 1.5 * np.log2(3)
    main = 0.5 * k - 1.5 * np.log2(3)
    assert abs((wy - pu) - main - np.log2(d / (d - 1))) < 1e-12, k
    assert (wy - pu) > main, k          # 末项恒正，差额略大于主项

_g = lambda d: 1.5 * np.log2(d) - np.log2(d - 1) - 1.5 * np.log2(3)
assert _g(24) < 0 < _g(25), (_g(24), _g(25))
print('wrote', OUT)
