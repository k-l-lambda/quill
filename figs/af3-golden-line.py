"""af3-golden-line.svg — 图01：不变地形 Φ(z)=y^{k/2}|Δ(z)| 与黄金采样线 y=k/(4πn)
断言：估计 a_n 时,积分路径 y 扫描,因子 y^{-k/2} 与 e^{2πny} 相互制衡,
最优点在 y ≈ k/(4πn);热力图显示 Φ 在高处衰减、在 y≈1/n 附近读数最优。
数据性质:数值(Δ 用 eta 函数计算,k=12)。
"""
import numpy as np
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['axes.unicode_minus'] = False
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties

FP = FontProperties(fname='/tmp/af-fonts/NotoSansSC-Regular.otf')
BLUE = '#2f6db5'
ORANGE = '#e08a1e'
GREY, INK = '#9aa0a6', '#33363b'

OUT = '/home/camus/work/quill/source/images/automorphic/af3-golden-line.svg'

# ── 计算 Φ(z) = y^6 |Δ(z)|（k=12, k/2=6）────────────────────────────
# Δ(z) = q ∏(1-q^n)^24 = e^{2πiz} ∏(1-e^{2πinz})^24
def delta(z, nterms=400):
    x, y = z.real, z.imag
    q = np.exp(2j * np.pi * (x + 1j * y))
    prod = np.ones_like(q, dtype=complex) if np.ndim(q) else 1.0 + 0j
    qn = q.copy()
    for n in range(1, nterms + 1):
        # (1 - q^n)^24，但 y 小时 q^n 模长接近 1，乘积收敛慢 —— 热力图限制 y≥0.05
        prod *= (1 - qn) ** 24
        qn = qn * q
    return q * prod

# 热力图：x∈[-0.5,0.5]（基本域宽度），y∈[0.05,1.2]
ny, nx = 220, 120
xs = np.linspace(-0.5, 0.5, nx)
ys = np.linspace(0.05, 1.2, ny)
X, Y = np.meshgrid(xs, ys)
Z = X + 1j * Y
D = np.abs(delta(Z))
Phi = Y ** 6 * D

fig, ax = plt.subplots(figsize=(8.8, 5.6))
im = ax.pcolormesh(X, Y, np.log10(Phi + 1e-30), cmap='viridis',
                   shading='auto', rasterized=True)
cb = fig.colorbar(im, ax=ax, pad=0.015)
cb.set_label(u'log10 Phi(z)', fontsize=9, color=INK)

# 黄金采样线：k=12, n=3 → y = 12/(4π·3) ≈ 0.318；n=6 → 0.159
for n, yy in [(3, 12 / (4 * np.pi * 3)), (6, 12 / (4 * np.pi * 6))]:
    ax.axhline(yy, color=ORANGE, lw=2.0, ls='--', zorder=5)
    ax.text(0.51, yy, u'y = k/(4πn)\nn = %d' % n, fontsize=8.5,
            color=ORANGE, va='center', ha='left', fontproperties=FP,
            clip_on=False)

ax.set_xlabel(u'x（基本域横向，宽度 1）', fontsize=9.5, fontproperties=FP, color=INK)
ax.set_ylabel(u'y（高度）', fontsize=9.5, fontproperties=FP, color=INK)
ax.set_title(u'不变地形 Φ(z) = y⁶|Δ(z)|（k=12）：高处衰减，采样线 y ≈ k/(4πn)',
             fontsize=11, fontproperties=FP, color=INK, pad=10)

# 底边标注实轴
ax.text(-0.48, 0.055, u'实轴附近 Φ 爆炸（y⁻⁶ 发散）', fontsize=8, color=ORANGE,
        fontproperties=FP, va='bottom')

fig.text(0.5, 0.012, u'数据：数值（Δ 用 400 项 eta 乘积，y ≥ 0.05 保证收敛）',
         ha='center', fontsize=8.5, color=GREY, fontproperties=FP)

plt.tight_layout(rect=[0, 0.035, 1, 1])
fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.12,
            metadata={'Date': None})

import cairosvg
cairosvg.svg2png(url=OUT, write_to='/tmp/af3-golden-line.png',
                 output_width=1400, background_color='white')
# 验证：Φ 在采样线高度处的量级
for n in (3, 6):
    yy = 12 / (4 * np.pi * n)
    vals = np.abs(delta(xs + 1j * yy))
    print(f'n={n}: y*={yy:.3f}  |Δ| range [{vals.min():.2e},{vals.max():.2e}]'
          f'  Φ=y^6|Δ| max {(yy**6*vals).max():.2e}')
print(f'wrote {OUT}')
