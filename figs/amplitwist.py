"""amplitwist.svg — 同一小段 dz 被 gamma(z) = -1/z 搬走时的缩放与旋转。

断言：长度乘 |cz+d|^{-2}，方向转过 arg(cz+d)^{-2}。
数据性质：精确（三组数字都由公式算出，画出的箭头按算出的长度与角度）。
"""
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['mathtext.fontset'] = 'stix'

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties

CJK = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
BLUE, ORANGE, RED, GREY, INK = '#2f6db5', '#e08a1e', '#c8423b', '#9aa0a6', '#33363b'

EPS = 0.42
DZ = EPS * np.exp(1j * np.deg2rad(60))      # 每段 dz 的欧氏长度都一样
ZS = [0.5 + 0.9j, 1.2 + 1.6j, 0.35 + 2.2j]

fig, axes = plt.subplots(1, 3, figsize=(11.6, 4.6))
for ax, z in zip(axes, ZS):
    sder = 1.0 / z**2                        # S'(z) = 1/z^2
    img = sder * DZ
    scale, ang = abs(sder), np.rad2deg(np.angle(sder))

    R = 0.60
    ax.set_xlim(z.real - R, z.real + R)
    ax.set_ylim(z.imag - R, z.imag + R)
    ax.set_aspect('equal')
    ax.axis('off')

    ax.axhline(z.imag, color=GREY, lw=0.7, ls=(0, (5, 5)), alpha=0.8)
    ax.plot([z.real], [z.imag], 'o', color=INK, ms=4.5, zorder=5)

    ax.annotate('', xy=(z.real + DZ.real, z.imag + DZ.imag), xytext=(z.real, z.imag),
                arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=2.4,
                                shrinkA=0, shrinkB=0, mutation_scale=16))
    ax.annotate('', xy=(z.real + img.real, z.imag + img.imag), xytext=(z.real, z.imag),
                arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=2.4,
                                shrinkA=0, shrinkB=0, mutation_scale=16))

    ax.text(z.real, z.imag - R * 0.86,
            f'z = {z.real:.2f} + {z.imag:.2f}i', ha='center', va='bottom',
            fontproperties=CJK, fontsize=11, color=INK)
    ax.text(z.real, z.imag - R * 0.99,
            f'|cz+d|² = {abs(z)**2:.2f}', ha='center', va='top',
            fontproperties=CJK, fontsize=10, color=INK)
    ax.text(z.real, z.imag + R * 0.80,
            f'×{scale:.2f}，转 {ang:.1f}°', ha='center', va='top',
            fontproperties=CJK, fontsize=10.5, color=ORANGE)

# 图例与解释
fig.text(0.5, 0.955,
         '同一小段 dz 被 $\\gamma(z)=-1/z$ 搬走：'
         '长度乘 $|cz+d|^{-2}$，方向转 $\\arg(cz+d)^{-2}$',
         ha='center', fontproperties=CJK, fontsize=12.5, color=INK)
fig.text(0.5, 0.905,
         '蓝：原来的 dz（三个面板里长度都是 0.42）'
         '　　橙：被 γ 搬走之后',
         ha='center', fontproperties=CJK, fontsize=10.5, color=GREY)
fig.text(0.5, 0.028,
         '三个面板同一尺度（窗口宽度相同）；'
         '橙色段的长度差，就是缩放比',
         ha='center', fontproperties=CJK, fontsize=9.5, color=GREY)

fig.subplots_adjust(left=0.02, right=0.98, bottom=0.12, top=0.84, wspace=0.06)
fig.savefig('/home/camus/work/quill/source/images/automorphic/amplitwist.svg',
            format='svg', facecolor='white', bbox_inches='tight', pad_inches=0.15)
print('scale factors:', [round(1/abs(z)**2, 4) for z in ZS])
print('rotations    :', [round(np.rad2deg(np.angle(1/z**2)), 2) for z in ZS])
