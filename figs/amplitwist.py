"""amplitwist.svg — 同一小段 dz 被 gamma(z) = -1/z 搬走时的缩放与旋转。

断言：
  1. dz 是 z 处的一小段（三个面板里长度都是 0.42）。
  2. 它的像 dγ(z) = dz/(cz+d)² 的长度是 |cz+d|^{-2} 倍，方向转 arg(cz+d)^{-2}。
  3. 为了比较，橙色那支被平移到 z 处画；它的真实位置在 γ(z)。
数据性质：精确（长度与角度都由公式算出）。
"""
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['mathtext.fontset'] = 'stix'

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties

CJK = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
BLUE, ORANGE, GREY, INK = '#2f6db5', '#e08a1e', '#9aa0a6', '#33363b'

EPS = 0.42
DZ = EPS * np.exp(1j * np.deg2rad(60))
ZS = [0.5 + 0.9j, 1.2 + 1.6j, 0.35 + 2.2j]

BOX = dict(boxstyle='round,pad=0.22', fc='white', ec='none', alpha=0.88)

fig, axes = plt.subplots(1, 3, figsize=(11.6, 5.0))

for ax, z in zip(axes, ZS):
    sder = 1.0 / z ** 2
    img = sder * DZ
    scale, ang = abs(sder), np.rad2deg(np.angle(sder))

    R = 0.66
    ax.set_xlim(z.real - R, z.real + R)
    ax.set_ylim(z.imag - R, z.imag + R)
    ax.set_aspect('equal')
    ax.axis('off')

    ax.axhline(z.imag, color=GREY, lw=0.7, ls=(0, (5, 5)), alpha=0.7)
    ax.plot([z.real], [z.imag], 'o', color=INK, ms=4.5, zorder=6)

    # 蓝：dz
    ax.annotate('', xy=(z.real + DZ.real, z.imag + DZ.imag),
                xytext=(z.real, z.imag),
                arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=2.6,
                                shrinkA=0, shrinkB=0, mutation_scale=16),
                zorder=5)
    # 橙：像（平移到 z 处画）
    ax.annotate('', xy=(z.real + img.real, z.imag + img.imag),
                xytext=(z.real, z.imag),
                arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=2.6,
                                shrinkA=0, shrinkB=0, mutation_scale=16),
                zorder=5)

    # 箭头尖端标签
    lb = z + DZ * 1.20
    ax.text(lb.real, lb.imag, '$dz$', color=BLUE, fontsize=14,
            ha='center', va='center', bbox=BOX,
            fontproperties=CJK, zorder=7)

    # 橙色标签：沿箭头垂线偏到上方，避开底部的 z 读数
    if abs(img) > 1e-9:
        n = np.array([-img.imag, img.real]) / abs(img)
    else:
        n = np.array([0.0, 1.0])
    if n[1] < 0:
        n = -n
    li = z + img * 0.55 + (n[0] + 1j * n[1]) * 0.17
    ax.text(li.real, li.imag, "$d\\gamma(z)$", color=ORANGE, fontsize=13.5,
            ha='center', va='center', bbox=BOX,
            fontproperties=CJK, zorder=7)

    # 点位与读数
    ax.text(z.real, z.imag - R * 0.80,
            f'z = {z.real:.2f} + {z.imag:.2f}i', ha='center', va='bottom',
            fontproperties=CJK, fontsize=11, color=INK)
    ax.text(z.real, z.imag - R * 0.94,
            f'|cz+d|² = {abs(z) ** 2:.2f}', ha='center', va='top',
            fontproperties=CJK, fontsize=10, color=INK)
    ax.text(z.real, z.imag + R * 0.84,
            f'长 ×{scale:.2f}，方向转 {ang:.1f}°', ha='center', va='top',
            fontproperties=CJK, fontsize=10.5, color=ORANGE)

# ── 标题与图例 ───────────────────────────────────────────────────────
fig.text(0.5, 0.965,
         '同一小段 $dz$ 被 $\\gamma(z)=-1/z$ 搬走：'
         '长度乘 $|cz+d|^{-2}$，方向转 $\\arg(cz+d)^{-2}$',
         ha='center', fontproperties=CJK, fontsize=12.5, color=INK)

fig.text(0.5, 0.915, '蓝：$z$ 处的 $dz$（三个面板里长度都是 0.42）',
         ha='center', fontproperties=CJK, fontsize=10.5, color=BLUE)
fig.text(0.5, 0.875,
         '橙：它的像 $d\\gamma(z)=dz/(cz+d)^{2}$——'
         '平移到 $z$ 处画，方便比长度和方向；真实位置在 $\\gamma(z)$',
         ha='center', fontproperties=CJK, fontsize=10.5, color=ORANGE)

fig.text(0.5, 0.020,
         '三个面板同一尺度（窗口宽度相同）；橙色段的长度差，就是缩放比',
         ha='center', fontproperties=CJK, fontsize=9.5, color=GREY)

fig.subplots_adjust(left=0.02, right=0.98, bottom=0.10, top=0.79, wspace=0.06)
fig.savefig('/home/camus/work/quill/source/images/automorphic/amplitwist.svg',
            format='svg', facecolor='white', bbox_inches='tight',
            pad_inches=0.15, metadata={'Date': None})

print('scale factors:', [round(1 / abs(z) ** 2, 4) for z in ZS])
print('rotations    :', [round(np.rad2deg(np.angle(1 / z ** 2)), 2) for z in ZS])

import cairosvg
cairosvg.svg2png(url='/home/camus/work/quill/source/images/automorphic/amplitwist.svg',
                 write_to='/tmp/amplitwist2.png', output_width=1500,
                 background_color='white')
