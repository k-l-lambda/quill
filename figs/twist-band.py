"""twist-band.svg — 纸带绕一圈扭 k 次，奇数 k 只剩一个面。

断言：k 为奇数时带子不可定向（一个面），k 为偶数时仍是两个面。
数据性质：模型示意（纸带不是模曲面上的真实纤维束）。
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

R = 1.0
W = 0.17
TILT = np.radians(50)
N_U, N_V = 150, 7


def band(k, n_u=N_U, n_v=N_V, r=R, w=W):
    u = np.linspace(0, 2 * np.pi, n_u)
    v = np.linspace(-w, w, n_v)
    U, V = np.meshgrid(u, v, indexing='ij')
    phi = k * U / 2.0
    X = (r + V * np.cos(phi)) * np.cos(U)
    Y = (r + V * np.cos(phi)) * np.sin(U)
    Z = V * np.sin(phi)
    return X, Y, Z, U, V


def project(X, Y, Z):
    return X, Y * np.sin(TILT) + Z * np.cos(TILT)


def depth(Y, Z):
    return -Y * np.cos(TILT) + Z * np.sin(TILT)


def draw_band(ax, k):
    X, Y, Z, U, V = band(k)
    Xs, Ys = project(X, Y, Z)
    D = depth(Y, Z)

    verts, cols, deps = [], [], []
    for i in range(X.shape[0] - 1):
        for j in range(X.shape[1] - 1):
            verts.append([(Xs[i, j], Ys[i, j]), (Xs[i + 1, j], Ys[i + 1, j]),
                          (Xs[i + 1, j + 1], Ys[i + 1, j + 1]), (Xs[i, j + 1], Ys[i, j + 1])])
            vmid = V[i:i + 2, j:j + 2].mean()
            cols.append(BLUE if vmid > 0 else LIGHT)
            deps.append(D[i:i + 2, j:j + 2].mean())

    order = np.argsort(deps)          # 远的先画
    verts = [verts[i] for i in order]
    cols = [cols[i] for i in order]

    ax.add_collection(PolyCollection(verts, facecolors=cols, edgecolors=cols,
                                     linewidths=0.35, antialiaseds=False))

    for j in (0, -1):
        ax.plot(Xs[:, j], Ys[:, j], color=EDGE, lw=1.0, zorder=10,
                solid_capstyle='round')

    # 画在带面上的长条：绕行一圈后它落在哪一面，就是可定向性的证据
    v0 = 0.62 * W
    us = np.linspace(0, 2 * np.pi, 400)
    ph = k * us / 2.0
    sx = (R + v0 * np.cos(ph)) * np.cos(us)
    sy = (R + v0 * np.cos(ph)) * np.sin(us)
    sz = v0 * np.sin(ph)
    sxp, syp = project(sx, sy, sz)
    ax.plot(sxp, syp, color='#e08a1e', lw=2.4, zorder=12, solid_capstyle='round')
    ax.plot([sxp[0]], [syp[0]], marker='o', ms=6, color='#e08a1e',
            markeredgecolor='white', markeredgewidth=1.0, zorder=13)
    # 终点：绕行一圈后落点。k 为偶数时与起点重合，奇数时换到另一侧
    ax.plot([sxp[-1]], [syp[-1]], marker='o', ms=7, mfc='white', mec='#e08a1e',
            mew=1.6, zorder=13)

    # 接缝：u = 0 处的横截面
    ax.plot([Xs[0, 0], Xs[0, -1]], [Ys[0, 0], Ys[0, -1]],
            color=RED, lw=1.2, ls=(0, (2, 2)), zorder=11)

    ax.set_xlim(-1.32, 1.32)
    ax.set_ylim(-1.42, 1.02)
    ax.set_aspect('equal')
    ax.axis('off')


fig, axes = plt.subplots(1, 3, figsize=(9.0, 3.4))
fig.patch.set_facecolor('white')

for ax, k in zip(axes, (1, 2, 3)):
    draw_band(ax, k)
    ax.text(0.0, -1.06, f'k = {k}', ha='center', va='top', fontsize=12.5,
            color=INK, fontproperties=FP)
    ax.text(0.0, -1.25, '一个面（不可定向）' if k % 2 else '两个面（可定向）',
            ha='center', va='top', fontsize=10.5,
            color=BLUE if k % 2 else GREY, fontproperties=FP)

fig.text(0.012, 0.965, '纸带绕一圈扭 k 次：奇数 k 只剩一个面',
         fontsize=13, color=INK, fontproperties=FP)
fig.text(0.012, 0.905,
         '橙线画在带面上，实心点是起点、空心点是绕行一圈后的落点；k 为奇数时两点分处两侧（翻面），偶数为同一点',
         fontsize=9.5, color=GREY, fontproperties=FP)
fig.text(0.988, 0.02, '模型示意', ha='right', va='bottom', fontsize=9,
         color=GREY, fontproperties=FP)

fig.tight_layout(rect=(0, 0.01, 1, 0.88))
out = '/home/camus/work/quill/source/images/automorphic/twist-band.svg'
fig.savefig(out, format='svg', facecolor='white', bbox_inches='tight', pad_inches=0.04)
print('wrote', out)
