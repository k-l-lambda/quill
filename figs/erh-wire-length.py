"""erh-wire-length.svg — 一个下标被几个地方共用，要花多少长度

断言：
  1. 一个 d 值下标只被两处共用时，成本是 log d（即单位矩阵的秩 d 的对数）。
  2. 被三处共用、三点共线时成本仍是 log d（复制到线段内部不涨价）。
  3. 被三处共用、三点成单位正三角形时成本是 (3/2)log d —— 多出半份。
  4. 一般规则：成本 = 半周长 × log d。右图给出第三点抬高时成本的连续曲线，
     h = 0 处为 1，h = √3/2 处恰为 3/2。
数据性质：全部精确（每点数值由半周长公式与高斯平均宽度公式双重核算）。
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
GREEN = '#3a9e6e'
RED = '#c8423b'
GREY, INK = '#9aa0a6', '#33363b'
OUT = '/home/camus/work/quill/source/images/erh/erh-wire-length.svg'


def convex_chain(P):
    """返回构成凸包边界的顶点序列（共线时退化为最远两点）。"""
    P = np.asarray(P, dtype=float)
    if len(P) < 3:
        return P
    det = (P[1, 0] - P[0, 0]) * (P[2, 1] - P[0, 1]) - (P[1, 1] - P[0, 1]) * (P[2, 0] - P[0, 0])
    if abs(det) < 1e-12:                      # 三点共线：瓶颈是最远两点
        return P[[np.argmin(P[:, 0]), np.argmax(P[:, 0])]]
    from scipy.spatial import ConvexHull
    return P[ConvexHull(P).vertices]


def half_perimeter(P):
    """凸包半周长。P 为 N×2 点集。"""
    v = convex_chain(P)
    if len(v) == 2:
        return float(np.linalg.norm(v[1] - v[0]))
    return float(np.sum(np.linalg.norm(np.roll(v, -1, axis=0) - v, axis=1)) / 2)


def mean_width(P, n=400000, seed=7):
    """高斯平均宽度 √(2π)·E[max_v G·v]。"""
    P = np.asarray(P, dtype=float)
    G = np.random.default_rng(seed).standard_normal((n, 2))
    return float(np.sqrt(2 * np.pi) * np.mean(np.max(P @ G.T, axis=0)))


SEG = np.array([[0.0, 0.0], [1.0, 0.0]])
COLL = np.array([[0.0, 0.0], [0.5, 0.0], [1.0, 0.0]])
TRI = np.array([[0.0, 0.0], [1.0, 0.0], [0.5, np.sqrt(3) / 2]])

# 两条公式必须一致（同一点集，半周长 vs 平均宽度）
for name, P, want in [('segment', SEG, 1.0), ('collinear', COLL, 1.0),
                      ('equilateral', TRI, 1.5)]:
    a, b = half_perimeter(P), mean_width(P)
    assert abs(a - want) < 1e-9, (name, a)
    assert abs(a - b) < 5e-3, (name, a, b)

fig, axes = plt.subplots(1, 4, figsize=(13.6, 3.9),
                         gridspec_kw={'width_ratios': [1, 1, 1, 1.35]})


def draw_points(ax, P, labels, color, cost, note, ys=(-0.52, -0.66)):
    ax.set_aspect('equal')
    v = convex_chain(P)
    if len(v) >= 3:
        w = np.vstack([v, v[:1]])
        ax.plot(w[:, 0], w[:, 1], color=color, lw=2.2, zorder=2)
        ax.fill(v[:, 0], v[:, 1], color=color, alpha=0.10, zorder=1)
    else:
        ax.plot(v[:, 0], v[:, 1], color=color, lw=2.6, zorder=2)
        if len(P) > 2:                        # 共线但中间还有一点：标出它
            ax.plot(P[:, 0], P[:, 1], color=color, lw=2.6, zorder=2)
    for (x, y), lab in zip(P, labels):
        ax.plot([x], [y], 'o', ms=9, color=color, zorder=3,
                markeredgecolor='white', markeredgewidth=1.4)
        ax.text(x, y + 0.10, lab, ha='center', va='bottom', fontsize=10,
                color=INK, fontproperties=FP)
    ax.set_xlim(-0.35, 1.35)
    ax.set_ylim(-0.90, 1.08)
    ax.axis('off')
    ax.text(0.5, ys[0], cost, ha='center', va='top', fontsize=12.5,
            color=color, fontweight='bold')
    ax.text(0.5, ys[1], note, ha='center', va='top', fontsize=9.2,
            color=GREY, fontproperties=FP)


draw_points(axes[0], SEG, ['A', 'B'], BLUE, '1 · log d',
            '一个 d 值下标只被两处共用：\n就是单位矩阵，成本是它的秩 d 的对数')
draw_points(axes[1], COLL, ['A', 'C', 'B'], GREEN, '1 · log d',
            '三点共线：复制到线段内部\n一个字节也不多花')
draw_points(axes[2], TRI, ['A', 'B', 'C'], ORANGE, '3/2 · log d',
            '三点成单位正三角形：\n同一个下标多花了半份')

# ── 右：第三点抬高时成本连续变化 ─────────────────────────────
ax = axes[3]
HS = np.linspace(0.0, 1.25, 400)
COST = 0.5 + np.sqrt(0.25 + HS ** 2)          # 底边 1、顶点抬高 h 的三角形半周长
ax.plot(HS, COST, color=ORANGE, lw=2.4, zorder=3)
ax.axhline(1.0, color=BLUE, lw=1.2, ls=(0, (5, 3)), zorder=2)
ax.axhline(1.5, color=RED, lw=1.2, ls=(0, (5, 3)), zorder=2)
H3 = np.sqrt(3) / 2
ax.plot([H3], [1.5], 'o', ms=8, color=RED, zorder=4,
        markeredgecolor='white', markeredgewidth=1.3)
ax.annotate('正三角形\nh = √3/2，成本 3/2', xy=(H3, 1.5), xytext=(H3 + 0.13, 1.34),
            fontproperties=FP, fontsize=9.2, color=RED,
            arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.1,
                            shrinkA=0, shrinkB=3))
ax.text(0.03, 1.035, '三点共线：成本 1', fontproperties=FP, fontsize=9.2, color=BLUE)
ax.set_xlabel('第三点离底边的高度 h（底边长度为 1）', fontproperties=FP, fontsize=9.6, color=INK)
ax.set_ylabel('半周长 ÷ log d', fontproperties=FP, fontsize=9.6, color=INK)
ax.set_title('成本随几何位置连续变化', fontproperties=FP, fontsize=10.5, color=INK, pad=6)
ax.set_xlim(0, 1.25)
ax.set_ylim(0.9, 1.72)
ax.tick_params(labelsize=9)
for sp in ('top', 'right'):
    ax.spines[sp].set_visible(False)
ax.grid(alpha=0.16, lw=0.7)

fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.14,
            metadata={'Date': None})
print('wrote', OUT)
for h in (0.0, 0.5, H3, 1.0):
    print('  h=%.4f half-perim=%.6f  gaussian=%.6f'
          % (h, 0.5 + np.sqrt(0.25 + h * h),
             mean_width(np.array([[0., 0.], [1., 0.], [0.5, h]]))))
