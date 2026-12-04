"""af3-ramanujan-scatter.svg  —  图03：(p+1)-正则树谱 [-2,2] 与 τ(p)/p^{11/2} 散点
断言：Ramanujan 猜想 |α_p| ≤ 2，散点全部落在 [-2,2] 内。
数据性质：精确（τ(p) 用 sympy 精确计算，前 20 个素数）。
"""
import numpy as np
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['axes.unicode_minus'] = False
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
from matplotlib.font_manager import FontProperties
from sympy import isprime, factorint
import sympy

FP = FontProperties(fname='/tmp/af-fonts/NotoSansSC-Regular.otf')
BLUE   = '#2f6db5'
ORANGE = '#e08a1e'
GREY   = '#9aa0a6'
INK    = '#33363b'
GREEN  = '#3a9e6e'

OUT = '/home/camus/work/quill/source/images/automorphic/af3-ramanujan-scatter.svg'

# ── 计算 τ(n)：Δ = q ∏_{n≥1}(1-q^n)^24 ──────────────────────────────
# 用整数多项式乘法，避免 sympy 级数展开的慢速路径
def compute_tau(max_n):
    """返回 [τ(1), τ(2), ..., τ(max_n)]（精确整数，从下标0开始对应 n=1）"""
    N = max_n + 2          # 保留到 q^{max_n+1}（+1 因为前面有 q 因子）
    coeffs = np.zeros(N, dtype=object)   # 用 Python int 避免溢出
    coeffs[0] = 1
    for k in range(1, max_n + 1):
        # 乘以 (1 - q^k)^24：先对多项式做 24 次 (1-q^k) 的卷积
        for _ in range(24):
            for i in range(N - 1, k - 1, -1):
                coeffs[i] -= coeffs[i - k]
    # Δ = q * result，所以 τ(n) = coeffs[n-1]（result 下标从 0 对应 q^0）
    tau = [int(coeffs[n - 1]) for n in range(1, max_n + 1)]
    return tau

MAX_N = 50
print("Computing τ(n) for n ≤", MAX_N, "...")
tau = compute_tau(MAX_N)

# 取前 20 个素数
primes = [p for p in range(2, MAX_N + 1) if isprime(p)]
print(f"Primes ≤ {MAX_N}: {primes}")

alpha = []
for p in primes:
    tp = tau[p - 1]          # τ(p)
    p_half = p ** 5.5        # p^{11/2} = p^{(k-1)/2} with k=12
    alpha.append(tp / p_half)
    print(f"  p={p:3d}  τ(p)={tp:>12d}  α_p={tp/p_half:+.6f}")

# ── 画图 ──────────────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(10, 4.0))
ax.set_xlim(0, len(primes) + 1)
ax.set_ylim(-2.5, 2.5)
ax.set_aspect('auto')
ax.spines[['top', 'right']].set_visible(False)
ax.spines['left'].set_color(GREY)
ax.spines['bottom'].set_color(GREY)
ax.tick_params(colors=GREY)

# 谱区间 [-2,2] 阴影
ax.axhspan(-2, 2, color=BLUE, alpha=0.08, zorder=0)
ax.axhline(2,  color=BLUE, lw=1.2, ls='--', zorder=1)
ax.axhline(-2, color=BLUE, lw=1.2, ls='--', zorder=1)
ax.axhline(0,  color=GREY, lw=0.7, zorder=0)

# 散点
xs = np.arange(1, len(primes) + 1)
ax.scatter(xs, alpha, color=ORANGE, s=55, zorder=4, edgecolors=ORANGE)

# 标 p 值
for i, (p, a) in enumerate(zip(primes, alpha)):
    ax.text(i + 1, -2.35, str(p), fontsize=7.5, color=INK,
            ha='center', va='top')

ax.set_xticks([])
ax.set_yticks([-2, -1, 0, 1, 2])
ax.set_yticklabels(['-2', '-1', '0', '1', '2'], fontsize=9, color=INK)

# 标注
ax.text(len(primes) + 0.6, 2.05, r'$+2$', fontsize=10, color=BLUE, va='bottom')
ax.text(len(primes) + 0.6, -2.05, r'$-2$', fontsize=10, color=BLUE, va='top')
ax.text(len(primes) / 2 + 0.5, 2.18,
        u'归一化特征值 α_p = τ(p)/p^{11/2}，全部落在 [-2,2] 内',
        fontsize=9.5, color=INK, ha='center', fontproperties=FP)
ax.text(len(primes) / 2 + 0.5, -2.42,
        u'素数 p（从左到右）',
        fontsize=8.5, color=GREY, ha='center', fontproperties=FP)

ax.text(0.01, 0.98,
        u'(p+1)-正则树的归一化邻接算子谱 [-2,2]（蓝色阴影）',
        fontsize=8.5, color=BLUE, transform=ax.transAxes,
        va='top', fontproperties=FP)
ax.text(0.01, 0.88,
        u'Ramanujan 猜想（Deligne 1974 证明）：|α_p| ≤ 2',
        fontsize=8.5, color=ORANGE, transform=ax.transAxes,
        va='top', fontproperties=FP)

fig.text(0.5, 0.01, u'数据：精确（τ(p) 用 Δ=q∏(1-q^n)^{24} 展开精确计算）',
         ha='center', fontsize=8.5, color=GREY, fontproperties=FP)

plt.tight_layout(rect=[0, 0.04, 1, 0.98])
fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.12,
            metadata={'Date': None})
print(f'\nwrote {OUT}')
print(f'α_p range: [{min(alpha):.4f}, {max(alpha):.4f}]')
print(f'All |α_p| ≤ 2: {all(abs(a) <= 2 for a in alpha)}')

try:
    import cairosvg
    cairosvg.svg2png(url=OUT, write_to='/tmp/af3-ramanujan-scatter.png',
                     output_width=1500, background_color='white')
    print('PNG verification written to /tmp/af3-ramanujan-scatter.png')
except ImportError:
    pass
