"""mobius-section.svg — 翻面带子上的连续截面必须穿零。

断言：在翻面的带子上，连续的"截面"要么恒为零，要么绕行一圈必然穿过中线。
数据性质：模型示意（纸带模型，不是模曲面上的真实纤维束）。
"""
import numpy as np
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['axes.unicode_minus'] = False
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from matplotlib.font_manager import FontProperties

FP = FontProperties(fname='/tmp/af-fonts/NotoSansSC-Regular.otf')

BLUE = '#2f6db5'
LIGHT = '#dbe6f3'
EDGE = '#1f4f86'
INK = '#33363b'
GREY = '#9aa0a6'
RED = '#c8423b'
ORANGE = '#e08a1e'

R = 1.0
W = 0.24
TILT = np.radians(52)
K = 1


def surf(u, v):
    phi = K * u / 2.0
    x = (R + v * np.cos(phi)) * np.cos(u)
    y = (R + v * np.cos(phi)) * np.sin(u)
    z = v * np.sin(phi)
    return x, y, z


def project(x, y, z):
    return x, y * np.sin(TILT) + z * np.cos(TILT)


def draw_band(ax):
    u = np.linspace(0, 2 * np.pi, 200)
    v = np.linspace(-W, W, 8)
    U, V = np.meshgrid(u, v, indexing='ij')
    X, Y, Z = surf(U, V)
    Xs, Ys = project(X, Y, Z)
    D = -Y * np.cos(TILT) + Z * np.sin(TILT)

    verts, cols, deps = [], [], []
    for i in range(X.shape[0] - 1):
        for j in range(X.shape[1] - 1):
            verts.append([(Xs[i, j], Ys[i, j]), (Xs[i + 1, j], Ys[i + 1, j]),
                          (Xs[i + 1, j + 1], Ys[i + 1, j + 1]), (Xs[i, j + 1], Ys[i, j + 1])])
            cols.append(BLUE if V[i:i + 2, j:j + 2].mean() > 0 else LIGHT)
            deps.append(D[i:i + 2, j:j + 2].mean())
    order = np.argsort(deps)
    ax.add_collection(PolyCollection([verts[i] for i in order],
                                     facecolors=[cols[i] for i in order],
                                     edgecolors=[cols[i] for i in order],
                                     linewidths=0.35, antialiaseds=False))
    for j in (0, -1):
        ax.plot(Xs[:, j], Ys[:, j], color=EDGE, lw=1.0, zorder=10)

    # 截面：v(u) = 0.7W cos(u/2 + pi/4)，绕一圈变号
    us = np.linspace(0, 2 * np.pi, 500)
    vs = 0.72 * W * np.cos(us / 2 + np.pi / 4)
    cx, cy, cz = surf(us, vs)
    cxp, cyp = project(cx, cy, cz)
    ax.plot(cxp, cyp, color=ORANGE, lw=2.2, zorder=12, solid_capstyle='round')

    # 起点：实心；终点：空心（落在另一面）
    ax.plot([cxp[0]], [cyp[0]], 'o', ms=6, color=ORANGE, mec='white', mew=1.1, zorder=13)
    ax.plot([cxp[-1]], [cyp[-1]], 'o', ms=7, mfc='white', mec=ORANGE, mew=1.7, zorder=13)

    # 零点：v = 0 处
    uz = np.pi / 2
    zx, zy, zz = surf(np.array([uz]), np.array([0.0]))
    zxp, zyp = project(zx, zy, zz)
    ax.plot(zxp, zyp, 'o', ms=8, color=RED, mec='white', mew=1.4, zorder=14)
    ax.annotate('零点', xy=(zxp[0], zyp[0]), xytext=(zxp[0] - 0.55, zyp[0] + 0.28),
                fontsize=11, color=RED, fontproperties=FP,
                arrowprops=dict(arrowstyle='-', color=RED, lw=0.9))

    ax.set_xlim(-1.5, 1.5)
    ax.set_ylim(-1.4, 1.4)
    ax.set_aspect('equal')
    ax.axis('off')


fig = plt.figure(figsize=(9.2, 3.6))
fig.patch.set_facecolor('white')
gs = fig.add_gridspec(1, 2, width_ratios=[1.35, 1.0], wspace=0.05)
ax1 = fig.add_subplot(gs[0])
ax2 = fig.add_subplot(gs[1])

draw_band(ax1)

us = np.linspace(0, 2 * np.pi, 400)
val = np.cos(us / 2 + np.pi / 4)
ax2.axhline(0, color=GREY, lw=0.9, ls=(0, (3, 3)))
ax2.plot(us, val, color=ORANGE, lw=2.4)
ax2.fill_between(us, 0, val, color=ORANGE, alpha=0.10)
uz = np.pi / 2
ax2.plot([uz], [0], 'o', ms=8, color=RED, mec='white', mew=1.4, zorder=5)
ax2.annotate('零点', xy=(uz, 0), xytext=(uz + 0.35, 0.42), fontsize=11, color=RED,
             fontproperties=FP, arrowprops=dict(arrowstyle='-', color=RED, lw=0.9))
ax2.set_xlim(0, 2 * np.pi)
ax2.set_ylim(-1.15, 1.15)
ax2.set_xticks([0, np.pi, 2 * np.pi])
ax2.set_xticklabels(['起点', '绕到一半', '回到起点'], fontsize=10, fontproperties=FP)
ax2.set_yticks([])
ax2.set_ylabel('截面高度', fontsize=10.5, fontproperties=FP, color=INK)
ax2.plot([2 * np.pi], [val[-1]], 'o', ms=7, mfc='white', mec=ORANGE, mew=1.7,
         clip_on=False, zorder=6)
ax2.annotate('同一处，落在另一面', xy=(2 * np.pi, val[-1]),
             xytext=(2 * np.pi - 0.15, val[-1] + 0.55), ha='right', fontsize=9.5,
             color=GREY, fontproperties=FP,
             arrowprops=dict(arrowstyle='-', color=GREY, lw=0.8))
for s in ('top', 'right'):
    ax2.spines[s].set_visible(False)
for s in ('left', 'bottom'):
    ax2.spines[s].set_color(GREY)

fig.text(0.012, 0.955, '翻面的带子上，连续截面必须穿零',
         fontsize=13, color=INK, fontproperties=FP)
fig.text(0.012, 0.895, '橙色曲线是带面上的"函数值"：绕一圈回来必须变号，于是中途必然穿过中线',
         fontsize=9.5, color=GREY, fontproperties=FP)
fig.text(0.012, 0.015, '模型示意', ha='left', va='bottom', fontsize=9,
         color=GREY, fontproperties=FP)

fig.tight_layout(rect=(0, 0.01, 1, 0.87))
out = '/home/camus/work/quill/source/images/automorphic/mobius-section.svg'
fig.savefig(out, format='svg', facecolor='white', bbox_inches='tight', pad_inches=0.04)
print('wrote', out)
