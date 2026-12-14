"""wealth-peak-portrait.svg — 竖屏版：同一条财富排名曲线，给手机看

数据与 wealth-peak.py 完全一致（读同一份 figs/wealth-peak-data.json），差别只在版式：
  · 画布 9:16，字号整体放大，图例移到标题下；
  · 去掉左下角"最穷 30%"的 symlog 放大图（竖屏放不下，改由 $1 那一处注记说明）；
  · 人物留 12 位富豪 + 2 位申报政要（均为在世者），标签短化为"名字 + 金额"，名次交给横轴读；
  · 分位标志只留 前 1%、中位数、最穷 10% 上沿三处；
  · 横轴只标隔代的主刻度（十年一格会挤在一起），细分刻度保留刻度线。
"""
import json

import numpy as np
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['axes.unicode_minus'] = False
matplotlib.rcParams['text.parse_math'] = False
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.lines import Line2D
from matplotlib.ticker import FixedLocator, NullLocator, NullFormatter, LogLocator, FuncFormatter

FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
FP = FontProperties(fname=FONT)
FPB = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc')
BLUE = '#2f6db5'
NAVY = '#1f3f73'
ORANGE = '#e08a1e'
GREEN = '#3a9e6e'
RED = '#c8423b'
PURPLE = '#7a4fb3'
GREY, INK, FAINT = '#9aa0a6', '#33363b', '#e9ebee'
DATA = '/home/camus/work/quill/figs/wealth-peak-data.json'
OUT = '/home/camus/work/quill/source/images/wealth-peak/wealth-peak-portrait.svg'

D = json.load(open(DATA))
FX = D['usdcny']['rate']
N = D['wid']['adults']
WYEAR = D['wid']['year']

forbes = [(name, w * 1e6) for name, w in D['forbes']]
bill = [(i + 1, name, w) for i, (name, w) in enumerate(forbes) if w >= 1e9]
NB = len(bill)
f_rank = np.array([r for r, _, _ in bill], float)
f_w = np.array([w for _, _, w in bill])
BY_NAME = {name: (i + 1, w) for i, (name, w) in enumerate(forbes)}

thr = sorted((float(p), v) for p, v in D['wid']['threshold_usd'].items())
P = np.array([p for p, _ in thr])
T = np.array([v for _, v in thr])
i7, i8 = np.searchsorted(P, 7), np.searchsorted(P, 8)
P_ONE = 7 + (1 - T[i7]) / (T[i8] - T[i7])
R_ONE = (1 - P_ONE / 100) * N
pos = P >= 8
w_rank = np.concatenate([[R_ONE], (1 - P[pos] / 100) * N])
w_w = np.concatenate([[1.0], T[pos]])
w_rank, w_w = w_rank[::-1], w_w[::-1]

all_r = np.concatenate([f_rank, w_rank])
all_w = np.concatenate([f_w, w_w])


def thr_at(p):
    return float(np.interp(p, P, T))


def rank_of(w):
    return 10 ** float(np.interp(-np.log10(w), -np.log10(all_w), np.log10(all_r)))


def usd(w):
    for unit, name in ((1e12, '万亿'), (1e8, '亿'), (1e4, '万')):
        if w >= unit:
            v = w / unit
            s = f'{v:,.0f}' if v >= 100 else (f'{v:.1f}' if v >= 10 else f'{v:.2f}')
            return f'${(s.rstrip("0").rstrip(".") if "." in s else s)} {name}'
    return f'${w:,.0f}'


def cn_count(n):
    if n >= 1e8:
        return f'{n / 1e8:.1f} 亿'
    if n >= 1e4:
        return f'{n / 1e4:,.0f} 万'
    return f'{n:,.0f}'


# 9 位：7 位 Forbes 富豪 + 2 位公开申报的政要（均为在世者）
FORBES_PEOPLE = [
    ('Elon Musk', '马斯克'), ('Jeff Bezos', '贝索斯'), ('Mark Zuckerberg', '扎克伯格'),
    ('Bill Gates', '盖茨'), ('Jensen Huang', '黄仁勋'), ('Zhang Yiming', '张一鸣'),
    ('Ma Huateng', '马化腾'), ('Jack Ma', '马云'), ('Lei Jun', '雷军'), ('Donald Trump', '特朗普'),
    ('Sam Altman', '奥特曼'), ('Cristiano Ronaldo', 'C 罗'),
]
INR_2024 = 83.4
OTHERS = [('拜登', 10e6, '估计'), ('莫迪', 3.02e7 / INR_2024, '申报')]

fig = plt.figure(figsize=(7.4, 12.8))
ax = fig.add_axes([0.155, 0.155, 0.70, 0.665])
ax.set_xscale('log')
ax.set_yscale('log')
XMIN, XMAX = 0.7, 1.6e10
YMIN, YMAX = 0.35, 1.2e13
ax.set_xlim(XMIN, XMAX)
ax.set_ylim(YMIN, YMAX)
for s in ax.spines.values():
    s.set_color(GREY)
ax.tick_params(colors=INK, which='both')

for k in range(0, 11):
    ax.axvline(10 ** k, color='#dcdfe4', lw=0.9, zorder=0)
for k in range(0, 14):
    ax.axhline(10 ** k, color='#dcdfe4', lw=0.9, zorder=0)

# 中产区间（瑞信 2015，财富口径）
CN_LO, US_LO = 28000, 50000
ax.axhspan(CN_LO, CN_LO * 10, color=GREEN, alpha=0.11, lw=0, zorder=1)
ax.axhspan(US_LO, US_LO * 10, facecolor='none', edgecolor=BLUE, alpha=0.55, lw=1.0, ls=(0, (4, 3)), zorder=1)
ax.text(1.05, US_LO * 10 * 1.45, '美国中产\n$5 万–50 万', fontproperties=FP, fontsize=12, color=BLUE,
        va='bottom', ha='left', zorder=6, linespacing=1.35)
ax.text(1.05, CN_LO / 3.0, '中国中产\n¥{:.1f} 万–{:.0f} 万'.format(CN_LO * FX / 1e4, CN_LO * 10 * FX / 1e4),
        fontproperties=FP, fontsize=12, color=GREEN,
        va='top', ha='left', zorder=6, linespacing=1.35)

# 国际贫困线
POV = 3.00 * 365
ax.axhline(POV, color=RED, lw=1.3, ls=(0, (6, 3)), zorder=2)
ax.text(1.05, POV / 1.3, '国际贫困线 $3/日\n→ 年收入 ${:,.0f}\n2026 年 8.11 亿人低于此线'.format(POV),
        fontproperties=FP, fontsize=11, color=RED, va='top', ha='left', zorder=6, linespacing=1.4)
ax.text(1.05, POV / 40, '（收入线，非财富线）', fontproperties=FP, fontsize=9.5, color=RED, alpha=0.85,
        va='top', ha='left', zorder=6)

ax.axhline(1, color=INK, lw=0.9, alpha=0.5, zorder=2)

# 曲线
ax.step(f_rank, f_w, where='post', color=NAVY, lw=2.2, zorder=4,
        label=f'Forbes 富豪榜：净资产 ≥ $10 亿的 {NB:,} 人')
ax.plot([f_rank[-1], w_rank[0]], [f_w[-1], w_w[0]], color=GREY, lw=1.6, ls=(0, (3, 2)), zorder=3,
        label='中间无逐人数据：对数插值')
ax.plot(w_rank, w_w, color=BLUE, lw=2.6, zorder=4,
        label=f'WID 成年人分位门槛（{N / 1e8:.1f} 亿人，{WYEAR}）')
ax.axvline(N, color=GREY, lw=1.0, ls=(0, (2, 2)), zorder=2)

# 分位标志（三处）
for p, name, side in ((99, '前 1%', 'left'), (50, '中位数', 'left'), (10, '最穷 10% 上沿', 'left')):
    r, w = (1 - p / 100) * N, thr_at(p)
    ax.plot(r, w, 'o', ms=9, mfc='white', mec=BLUE, mew=2.2, zorder=5)
    ax.annotate(f'{name} ≥ {usd(w)}\n第 {cn_count(r)} 名', (r, w),
                xytext=(12, 0) if side == 'right' else (-12, 0), textcoords='offset points',
                ha='left' if side == 'right' else 'right', va='center', fontproperties=FP, fontsize=12,
                color=BLUE, zorder=6, linespacing=1.35)

# $1 点与"更穷的人"
ax.plot(R_ONE, 1, 'o', ms=11, color=INK, zorder=6)
ax.annotate(f'净财富 = $1\n第 {R_ONE / 1e8:.1f} 亿名', (R_ONE, 1), xytext=(-14, 4), textcoords='offset points',
            ha='right', va='bottom', fontproperties=FPB, fontsize=13, color=INK, zorder=6, linespacing=1.35)
ax.annotate('', xy=(R_ONE * 1.03, YMIN * 1.06), xytext=(R_ONE * 1.03, 0.9),
            arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.6), zorder=6)
ax.text(R_ONE / 22.0, 0.62, f'再往右还有 {(N - R_ONE) / 1e8:.1f} 亿人\n净财富 ≤ $1，多数是负债',
        fontproperties=FP, fontsize=11.5, color=INK, ha='right', va='center', zorder=6, linespacing=1.4)

# Forbes 人物：点右侧排标签，引线连接
pts = []
for en, cn in FORBES_PEOPLE:
    r, w = BY_NAME[en]
    pts.append((r, w, f'{cn}  {usd(w)}  ·  第 {r:,} 名'))
lab = np.log10([w for _, w, _ in pts])
COL_X = 6.5e3                                        # 人名统一放在这一列，整列在曲线右侧
GAP = 0.30
for _ in range(500):
    moved = False
    for i in range(1, len(lab)):
        if lab[i - 1] - lab[i] < GAP:
            d = (GAP - (lab[i - 1] - lab[i])) / 2
            lab[i - 1] += d
            lab[i] -= d
            moved = True
    if not moved:
        break
for (r, w, text), y in zip(pts, lab):
    ax.plot(r, w, 'o', ms=8, color=ORANGE, mec='white', mew=1.0, zorder=7)
    ax.annotate(text, (r, w), xytext=(COL_X, 10 ** y), textcoords='data', ha='left', va='center',
                fontproperties=FP, fontsize=13, color=INK, zorder=7,
                arrowprops=dict(arrowstyle='-', color=ORANGE, lw=0.8, alpha=0.75, shrinkA=0, shrinkB=4))

# 申报人物：点左侧排标签
others = [(rank_of(w), w, f'{cn}  {usd(w)}（{b}）') for cn, w, b in OTHERS]
olab = np.log10([w for _, w, _ in others])
for _ in range(500):
    moved = False
    for i in range(1, len(olab)):
        if olab[i - 1] - olab[i] < 0.26:
            d = (0.26 - (olab[i - 1] - olab[i])) / 2
            olab[i - 1] += d
            olab[i] -= d
            moved = True
    if not moved:
        break
for (r, w, text), y in zip(others, olab):
    ax.plot(r, w, 'D', ms=8, color=PURPLE, mec='white', mew=1.0, zorder=7)
    ax.annotate(text, (r, w), xytext=(r / 10 ** 0.35, 10 ** y), textcoords='data', ha='right', va='center',
                fontproperties=FP, fontsize=12.5, color=INK, zorder=7,
                arrowprops=dict(arrowstyle='-', color=PURPLE, lw=0.8, alpha=0.75, shrinkA=0, shrinkB=4))

# 刻度：横轴隔代标字（十年一格会挤）
xt = [10 ** k for k in range(0, 11)]
xl = ['1', '10', '100', '1千', '1万', '10万', '100万', '1000万', '1亿', '10亿', '100亿']
ax.xaxis.set_major_locator(FixedLocator(xt))
ax.set_xticklabels([s if k % 2 == 0 else '' for k, s in enumerate(xl)], fontproperties=FP, fontsize=12.5)
ax.set_xlabel('财富名次（对数；1 = 最富）', fontproperties=FP, fontsize=13, color=INK, labelpad=10)

yt = [10 ** k for k in range(0, 14)]
ax.yaxis.set_major_locator(FixedLocator(yt))
ax.set_yticklabels(['$1', '$10', '$100', '$1千', '$1万', '$10万', '$100万', '$1000万', '$1亿', '$10亿',
                    '$100亿', '$1000亿', '$1万亿', '$10万亿'], fontproperties=FP, fontsize=12)
ax.set_ylabel('成年人净财富（美元，对数）', fontproperties=FP, fontsize=12.5, color=INK, labelpad=4)

SUBS_ALL = np.arange(2, 10)


def mantissa(v, pos):
    m = round(v / 10 ** np.floor(np.log10(v)))
    return f'{m}' if m in (2, 3) else ''


ax.yaxis.set_minor_locator(LogLocator(base=10, subs=SUBS_ALL, numticks=400))
ax.yaxis.set_minor_formatter(FuncFormatter(mantissa))
ax.xaxis.set_minor_locator(LogLocator(base=10, subs=[2, 3], numticks=400))
ax.xaxis.set_minor_formatter(NullFormatter())
ax.tick_params(which='minor', length=3, width=0.6, colors=GREY, labelsize=9, pad=1.5)
for t in ax.get_xticklabels(minor=True):
    t.set_fontproperties(FP)
for t in ax.get_yticklabels(minor=True):
    t.set_fontproperties(FP)
ax.grid(which='minor', color=FAINT, lw=0.35, alpha=0.6, zorder=0)

# 人民币轴
right = ax.secondary_yaxis('right', functions=(lambda u: u * FX, lambda c: c / FX))
right.set_yscale('log')
right.yaxis.set_major_locator(FixedLocator(yt))
right.yaxis.set_minor_locator(LogLocator(base=10, subs=SUBS_ALL, numticks=400))
right.yaxis.set_minor_formatter(NullFormatter())
right.set_yticklabels(['¥1', '¥10', '¥100', '¥1千', '¥1万', '¥10万', '¥100万', '¥1000万', '¥1亿', '¥10亿',
                       '¥100亿', '¥1000亿', '¥1万亿', '¥10万亿'], fontproperties=FP, fontsize=12)
right.set_ylabel(f'人民币（对数；$1 = ¥{FX:.4g}）', fontproperties=FP, fontsize=11.5, color=INK, labelpad=9)

# 标题
fig.text(0.05, 0.972, '从马斯克到不名一文的人', fontproperties=FPB, fontsize=26, color=INK, va='top',
         linespacing=1.3)
fig.text(0.05, 0.935, '全球成年人财富排名（双对数）', fontproperties=FP, fontsize=17, color=INK, va='top')
fig.text(0.05, 0.906, '横轴是名次，纵轴是净财富（资产 − 负债）。',
         fontproperties=FP, fontsize=11.5, color=INK, va='top')

# 图例放到标题下，横排
h = [Line2D([], [], color=NAVY, lw=2.4), Line2D([], [], color=GREY, lw=1.6, ls=(0, (3, 2))),
     Line2D([], [], color=BLUE, lw=2.6), Line2D([], [], marker='o', ls='', color=ORANGE, mec='white', ms=8),
     Line2D([], [], marker='D', ls='', color=PURPLE, mec='white', ms=7)]
l = [f'Forbes 富豪榜：$10 亿以上 {NB:,} 人', '中间：对数插值', f'WID 分位门槛（{WYEAR}）',
     '人物（Forbes）', '人物（申报）']
leg = fig.legend(h, l, loc='upper left', bbox_to_anchor=(0.045, 0.884), ncol=3, prop=FP, frameon=False,
                 handlelength=1.8, columnspacing=1.4, labelspacing=0.7)
for t in leg.get_texts():
    t.set_fontproperties(FP)
    t.set_fontsize(10.5)
    t.set_color(INK)

fig.text(0.05, 0.017,
         '数据：Forbes Real-Time Billionaires（{f}，净资产 ≥ $10 亿者 {nb:,} 人）；\n'
         'WID 世界库 WID_data_WO-MER thweal992j（{y} 年，20 岁以上成年人，夫妻均分）；\n'
         '贫困线：世界银行 2025 年 6 月更新（$3.00/日，2021 PPP），人数取 PPP 报告 2026；\n'
         '中产：瑞信 Global Wealth Report 2015（财富口径，2015 年价格）；\n'
         '拜登：Forbes 2024-06 估计；莫迪：2024 年竞选宣誓书（1 美元 = {inr} 卢比）。\n'
         '人物均为在世者；Forbes 段与 WID 段年份不同，衔接处为虚线。'.format(
             f=D['fetched'], nb=NB, y=WYEAR, inr=INR_2024),
         fontproperties=FP, fontsize=8.2, color=GREY, va='bottom', linespacing=1.55)

fig.savefig(OUT, facecolor='white')
print(OUT, 'labels:', [t for _, _, t in pts] + [t for _, _, t in others])
