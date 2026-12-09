"""af3-tree-spectrum.svg — 图：Ramanujan 猜想是一棵树的谱半径

断言：
  1. (p+1)-正则树（p=2，3-正则）第 r 层有 (p+1)p^{r-1} 个顶点；根的 3 个邻居
     就是"指标 p 的 p+1 个子格"。
  2. 径向递推 (Af)_r = f_{r-1} + p·f_{r+1}（1 条边通向根、p 条通向子），
     代 f_r = p^{-r/2}e^{iθr} 得 λ = 2√p·cos θ，扫出 [-2√p, 2√p]；
     除以 √p 归一化即 [-2, 2]。
  3. 真实 α_p = τ(p)/p^{11/2} 全部落在 [-2,2] 内，对应 θ_p = arccos(α_p/2)。
数据性质：1、2 精确（代数事实）；3 精确（τ 由 (1-q^n)^24 精确展开）。
"""
import numpy as np
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['axes.unicode_minus'] = False
matplotlib.rcParams['mathtext.fontset'] = 'stix'
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Ellipse
from matplotlib.font_manager import FontProperties

FP = FontProperties(fname='/tmp/af-fonts/NotoSansSC-Regular.otf')
BLUE = '#2f6db5'
ORANGE = '#e08a1e'
GREEN = '#3a9e6e'
RED = '#c8423b'
GREY, INK = '#9aa0a6', '#33363b'

OUT = '/home/camus/work/quill/source/images/automorphic/af3-tree-spectrum.svg'

P = 2                 # 树：每个顶点 p 个孩子
DEPTH = 4             # 画到第 4 层


# ── τ(n) ────────────────────────────────────────────────────────────
def compute_tau(max_n):
    """Δ = q∏(1-q^n)^24，返回 [τ(1), …, τ(max_n)]（精确整数）。"""
    N = max_n + 1
    c = [0] * (N + 1)
    c[0] = 1
    for k in range(1, max_n + 1):
        for _ in range(24):
            for i in range(N, k - 1, -1):
                c[i] -= c[i - k]
    return [c[n - 1] for n in range(1, max_n + 1)]


MAXN = 50
TAU = compute_tau(MAXN)
PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
ALPHA = [TAU[p - 1] / p ** 5.5 for p in PRIMES]
THETA = [np.arccos(max(-1.0, min(1.0, a / 2))) for a in ALPHA]

for p, a, th in zip(PRIMES, ALPHA, THETA):
    print(f'p={p:2d}  tau={TAU[p-1]:>14d}  alpha={a:+.6f}  theta={np.rad2deg(th):6.1f}')
print(f'alpha range [{min(ALPHA):.4f}, {max(ALPHA):.4f}]')


# ── 树的坐标：径向排布 ──────────────────────────────────────────────
STEP = 1.0
pos, edges, depth_of = {}, [], {}
counter = [0]


def node(depth, angle):
    counter[0] += 1
    nid = counter[0]
    r = depth * STEP
    pos[nid] = (r * np.cos(angle), r * np.sin(angle))
    depth_of[nid] = depth
    return nid


def grow(nid, angle, width, depth):
    if depth >= DEPTH:
        return
    if depth == 0:
        # 根：3 个孩子，各占 120°
        for i in range(P + 1):
            a = angle + np.deg2rad(90 + 120 * i)
            ch = node(depth + 1, a)
            edges.append((nid, ch))
            grow(ch, a, 2 * np.pi / (P + 1), depth + 1)
    else:
        # 深度 ≥1 的顶点：1 条边通向根，p 条通向孩子
        for s in (-1, 1):
            a = angle + s * width / 4
            ch = node(depth + 1, a)
            edges.append((nid, ch))
            grow(ch, a, width / 2, depth + 1)


ROOT = node(0, 0.0)
grow(ROOT, 0.0, 0.0, 0)

layer_sizes = {}
for nid, d in depth_of.items():
    layer_sizes[d] = layer_sizes.get(d, 0) + 1
print('layer sizes:', dict(sorted(layer_sizes.items())))
assert all(layer_sizes[d] == (P + 1) * P ** (d - 1) for d in range(1, DEPTH + 1))

deg = {nid: 0 for nid in pos}
for u, v in edges:
    deg[u] += 1
    deg[v] += 1
# 内部顶点（含根）连 p+1 条边；最外层是叶子，只剩通向根的那一条
for n in pos:
    want = P + 1 if depth_of[n] < DEPTH else 1
    assert deg[n] == want, (n, depth_of[n], deg[n], want)
print('degrees ok: inner', P + 1, ', leaves 1')


# ── 画图 ────────────────────────────────────────────────────────────
fig = plt.figure(figsize=(13.8, 7.2))

# ══ 左：树 ══════════════════════════════════════════════════════════
axT = fig.add_axes([0.005, 0.05, 0.47, 0.83])
axT.set_aspect('equal')
axT.set_xlim(-4.6, 4.6)
axT.set_ylim(-4.9, 5.6)
axT.axis('off')

for u, v in edges:
    x0, y0 = pos[u]
    x1, y1 = pos[v]
    axT.plot([x0, x1], [y0, y1], color='#c6ccd4', lw=1.15, zorder=1,
             solid_capstyle='round')

for nid, (x, y) in pos.items():
    d = depth_of[nid]
    if d == 0:
        axT.plot([x], [y], 'o', ms=9, color=INK, zorder=4)
    elif d == 1:
        axT.plot([x], [y], 'o', ms=7.5, color=ORANGE, zorder=4,
                 markeredgecolor='white', markeredgewidth=0.8)
    else:
        axT.plot([x], [y], 'o', ms=5.6, color=BLUE, zorder=4,
                 markeredgecolor='white', markeredgewidth=0.6)

axT.text(0.22, -0.10, u'根', fontsize=10, color=INK, ha='left',
         va='center', fontproperties=FP)
n1 = [n for n in pos if depth_of[n] == 1][0]
p1x, p1y = pos[n1]
# 三个橙色邻居一起圈起来：单独指一个会让人以为只有一个
axT.add_patch(Ellipse((0, 0), 2 * 1.32, 2 * 1.32, fill=False,
                      ec=ORANGE, lw=1.2, ls=(0, (3, 3)), alpha=0.75,
                      zorder=3))
axT.annotate(u'根的 3 个邻居 = 指标 p 的 3 个子格',
             xy=(p1x * 1.28, p1y * 1.28),
             xytext=(-1.15, -2.35), fontsize=9.5, color=ORANGE,
             ha='center', va='top', fontproperties=FP,
             arrowprops=dict(arrowstyle='-', color=ORANGE, lw=1.0,
                             shrinkA=2, shrinkB=2))

axT.text(0, 5.30, u'(p+1)-正则树：每个顶点连 p+1 = 3 条边',
         fontsize=11.5, color=INK, ha='center', fontproperties=FP)
axT.text(0, 4.62,
         u'层 0: 1   ·   层 1: 3   ·   层 2: 6   ·   层 3: 12   ·   层 4: 24'
         u'（每往下一层 ×p = 2）',
         fontsize=9.2, color='#6b7280', ha='center', fontproperties=FP)

# ══ 右上：径向递推与谱区间 ══════════════════════════════════════════
axB = fig.add_axes([0.515, 0.555, 0.475, 0.315])
axB.set_xlim(0, 10)
axB.set_ylim(0, 4.3)
axB.axis('off')

axB.add_patch(FancyBboxPatch((0.10, 2.55), 9.8, 1.55,
                             boxstyle='round,pad=0.06',
                             facecolor='#f7f9fc', edgecolor='#d5dde7', lw=1.0))
axB.text(0.42, 3.72, u'径向递推：只依赖半径的函数 $f_r$',
         fontsize=10, color=INK, fontproperties=FP)
axB.text(0.42, 3.02, r'$(Af)_r = f_{r-1} + p\,f_{r+1}$',
         fontsize=14, color=INK)
axB.text(0.42, 2.68, u'每层顶点：1 条边通向根（$r-1$），p 条通向子（$r+1$）',
         fontsize=9, color='#6b7280', fontproperties=FP)

axB.text(0.42, 2.16, u'代入', fontsize=9.5, color='#6b7280',
         ha='left', va='center', fontproperties=FP)
axB.text(1.30, 2.16, r'$f_r = p^{-r/2}e^{i\theta r}$', fontsize=13,
         color=BLUE, ha='left', va='center')
axB.text(4.55, 2.16, r'$\Rightarrow\;\lambda = 2\sqrt{p}\cos\theta$',
         fontsize=13.5, color=BLUE, ha='left', va='center')


def ruler(y, lo, hi, label, sub, color):
    x0, x1 = 1.75, 8.35
    axB.annotate('', xy=(x0, y), xytext=(x1, y),
                 arrowprops=dict(arrowstyle='<|-|>', color=color,
                                 lw=2.0, mutation_scale=11))
    axB.text(x0, y + 0.14, lo, fontsize=11, color=color,
             ha='center', va='bottom')
    axB.text(x1, y + 0.14, hi, fontsize=11, color=color,
             ha='center', va='bottom')
    # 这两条是中文混数学：必须留着中文字体，否则整串变成方块
    axB.text(5.05, y - 0.10, label, fontsize=9.2, color=color,
             ha='center', va='top', fontproperties=FP)
    axB.text(0.12, y, sub, fontsize=8.8, color='#6b7280',
             ha='left', va='center', fontproperties=FP)


ruler(1.42, u'$-2\\sqrt{p}$', u'$+2\\sqrt{p}$',
      u'树谱（邻接算子 A，未归一化）', u'A', '#7f8c9b')
ruler(0.42, u'$-2$', u'$+2$',
      u'归一化后 $p^{-1/2}A$ —— 与 $\\alpha_p$ 同一区间', u'÷√p', BLUE)

# ══ 右下：2cosθ 曲线与真实 α_p ═════════════════════════════════════
axC = fig.add_axes([0.565, 0.085, 0.395, 0.345])
th = np.linspace(0, np.pi, 400)
axC.plot(th, 2 * np.cos(th), color=BLUE, lw=1.8, zorder=2)
axC.axhspan(-2, 2, color=BLUE, alpha=0.06, zorder=0)
axC.axhline(2, color=BLUE, lw=0.9, ls='--', alpha=0.55, zorder=1)
axC.axhline(-2, color=BLUE, lw=0.9, ls='--', alpha=0.55, zorder=1)
axC.axhline(0, color=GREY, lw=0.7, alpha=0.6, zorder=0)

axC.scatter(THETA, ALPHA, s=40, color=ORANGE, zorder=4,
            edgecolors='white', linewidths=0.7)

# 只标 5 个彼此离得开的素数；其余 10 个同样落在曲线上，
# 但 θ 相差不到 0.02 rad，标出来只会叠成一团。
LABELED = {2: (0.02, -0.52), 11: (0.00, 0.22), 17: (0.14, -0.26),
           29: (-0.16, -0.20), 47: (0.10, 0.20)}
for p, (dx, dy) in LABELED.items():
    i = PRIMES.index(p)
    axC.annotate(f'{p}', xy=(THETA[i], ALPHA[i]),
                 xytext=(THETA[i] + dx, ALPHA[i] + dy),
                 fontsize=8.6, color='#b06a10',
                 ha='center', va='center',
                 arrowprops=dict(arrowstyle='-', color='#d8b48a', lw=0.8,
                                 shrinkA=1, shrinkB=3))

axC.set_xlim(-0.06, np.pi + 0.06)
axC.set_ylim(-2.62, 2.62)
axC.set_xticks([0, np.pi / 4, np.pi / 2, 3 * np.pi / 4, np.pi])
axC.set_xticklabels(['0', 'π/4', 'π/2', '3π/4', 'π'], fontsize=9)
axC.set_yticks([-2, -1, 0, 1, 2])
axC.tick_params(colors='#6b7280', labelsize=9)
for s in ('top', 'right'):
    axC.spines[s].set_visible(False)
for s in ('left', 'bottom'):
    axC.spines[s].set_color(GREY)
axC.set_xlabel(u'θ', fontsize=10.5, color=INK, fontproperties=FP)
axC.set_ylabel(r'$\alpha_p = 2\cos\theta_p$', fontsize=10, color=INK)

axC.text(np.pi / 2, 2.42, u'θ 从 0 扫到 π，正好扫完 [-2, 2]',
         fontsize=9, color=BLUE, ha='center', va='top', fontproperties=FP)
axC.text(0.02, 0.03,
         u'橙点：全部 15 个素数（p ≤ 47）的 τ(p)/p^(11/2)，只标出 5 个',
         transform=axC.transAxes, fontsize=8.2, color='#b06a10',
         ha='left', va='bottom', fontproperties=FP)

# ══ 标题与脚注 ═══════════════════════════════════════════════════════
fig.text(0.5, 0.972,
         u'Ramanujan 猜想 = 一棵树的谱半径',
         ha='center', fontsize=15, color=INK, fontproperties=FP)
fig.text(0.5, 0.938,
         u'归一化 Hecke 算子的特征值 α_p 落在 [-2,2]，正是 (p+1)-正则树归一化谱',
         ha='center', fontsize=10.2, color='#7a828c', fontproperties=FP)
fig.text(0.5, 0.012,
         u'数据：精确。树的结构与递推是代数事实；α_p 由 Δ = q∏(1−q^n)^24 精确展开得到（p ≤ 47）。',
         ha='center', fontsize=8.6, color=GREY, fontproperties=FP)

fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.14,
            metadata={'Date': None})
print(f'wrote {OUT}')

import cairosvg
cairosvg.svg2png(url=OUT, write_to='/tmp/af3-tree-spectrum.png',
                 output_width=1700, background_color='white')
print('png -> /tmp/af3-tree-spectrum.png')
