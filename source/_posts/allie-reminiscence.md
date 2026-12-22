---
title: 停在属和弦上的追忆
tags:
  - hisaishi
  - allie-reminiscence
  - music-analysis
subtitle: 久石让《アリー〜追憶〜》的和声、配器与记忆
categories:
  - 音乐
  - 音乐分析
date: 2026-12-10 11:28:16
---


```lyl
[staves ""]
[instrument-1 "harp" "Harp"]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4=80 \clef "treble" \stemUp e,8 b'8 g'8 e'8 d8 fs,8 e8 c'8 | %1

\stemUp b'8 d,8 c8 a'8 g8 b,8 a8 fs'8 | %2
```

《アリー〜追憶〜》收在久石让为 NDS 游戏《二ノ国 漆黒の魔導士》写的原声带里，是第 5 轨，全长 2 分 10 秒。它紧接在第 4 轨「事件発生」之后：奥利弗的母亲阿莉在事故中去世，这首曲子替她说完了后面的话。

这张原声 2011 年 2 月 9 日由 Frame 发行（PKCF-1036），东京爱乐在横滨港未来音乐厅录制，专辑只收久石让的曲目；游戏内另一部分 BGM 由近藤岭负责。2013 年 Wayô 重发双 CD 版时，这首改题为 *In Loving Memory of Allie*；2019 年电影版又把第 5 轨与第 20 轨「奇跡〜再会〜」串成第 30 轨「守る覚悟」，但在曲中提前收束。

乐评里它常被单挑出来。SquareEnixMusic 给整张 10/10，称竖琴之后是“an absolutely sublime melody on the piano”，同时认为它不如久石让其他钢琴曲发展充分；VGMO 给了 4.5/5，说它“seals the soundtrack as being one of Hisaishi’s best”，并把它与《千与千寻》的「第六个车站」相比。两种评价的分歧，恰好落在本文要说的“发展”上：它几乎没有发展，却靠和声的悬置站住了。

久石让在 liner notes 里说，这次先把 21 首全部写成钢琴小样（旋律加伴奏），再统一配器，21 首用了 7 天。这首的钢琴写法因此不是“配器后的缩谱”，而是配器的出发点——这一点对理解后面的音色变化很重要。

在转写谱里，全曲 41 小节，E 小调，4/4 拍。它只离开过一次主调，没有主题的变形展开，也没有一个响亮的结尾。它做的事情只有一件：把一条下行的旋律放在不同的乐器上，让它一次比一次高，再一次比一次低，最后停在一个不解决的属和弦上。

本文想说明的是：这首曲子的“追忆”不是靠旋律的抒情写出来的，而是靠和声的悬置。它从 E 小调出发，绕到 G 大调，再回到 E；每一次回来都少一点落地，直到最后一个和弦——B7 叠在 E 持续音上——既不回到主和弦，也不肯离开。

<!-- more -->

全曲谱面如下（41 小节；由音频自动转写后人工校订，详见文末说明）：

{% lilylet "lilylet/allie-reminiscence.lyl" %}

## 一、曲式：引子、两次陈述、G 大调中段与尾声

| 段落 | 小节 | 材料 |
|---|---|---|
| 引子 | 1–4 | 竖琴的下行音型；E 中心；末尾 B7 |
| A | 5–12 | 钢琴；旋律在右手的和弦顶部；E 小调 |
| A′ | 13–20 | 同一旋律移到颤音琴，竖琴奏对位；末尾 A7–D7 转向 G |
| B | 21–34 | G 大调；I–vi–IV–V–I 及其扩展；A9–D7sus 的属延长 |
| 尾声 | 35–41 | 开头的音型回归；E 持续音；B7/E 不解决 |

从调性上看，全曲是一条“E 小调—G 大调—E 小调”的弧线。A 与 A′ 的材料相同，但 A′ 不是原样重复：它的前半段仍是 E 小调的下行，后半段用 A7–D7 把 G 大调推出来，于是 B 段的 G 大调不是突然转调，而是被 A′ 的最后两小节接过去的。尾声回到开头的音型，却没有回到开头的和声。

本文用功能和声的术语：主功能 T、属功能 D、下属功能 S；正格终止（PAC/IAC）、半终止（HC）；延长（prolongation）；调式交替（mixture）；副属和弦与临时主音化（tonicization）；平行乐句与扩展。配器部分依 Open Music Theory 第二版的“配器”三章（核心原则、细微的音色变化、从钢琴改编）[^omt]。

## 二、引子（m. 1–4）：先给出下行的线

```lyl.play
[title "m. 1-4"]
[staves "harp,strings"]
[instrument-harp "Harp" "Harp"]
[instrument-strings "Strings" "Str."]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4=80 \clef "treble" \stemUp e,8 \chords "Em" ^\markup "Introduction — E-centered linear descent" b'8 g'8 e'8 d8 fs,8 e8 c'8 \\\
\key e \minor \numericTimeSignature \time 4/4 \clef "treble" r1 | % 1

\stemUp b'8 \chords "Bm7" d,8 c8 a'8 g8 b,8 a8 fs'8 \\\
r1 | % 2

\clef "bass" \stemUp e8 g,8 fs8 d'8 c8 e,8 ds8 b'8 \\
\stemDown e,,1 \\\
\stemUp r2 r4 r8 <a'' fs'>8~ | % 3

\clef "treble" \chords "B7" b8 fs'8 b8 fs'8~ fs2 \\\
\stemUp <a'' fs'>1 | % 4
```

第 1 小节只有竖琴，右手是 E–B–G–E 四个音，左手接 D–F♯–E–C。它不是一条旋律，而是一条从 E 出发、绕开主音又回到 E 的线。第 2 小节换成 Bm7（B–D–F♯–A），第 3 小节是一串半音与经过音（E–G–F♯–D–C–E–D♯–B），第 4 小节落到 B7（B–D♯–F♯–A）。四个小节只做了一件事：把 E 说清楚，然后用地属和弦把门推开。

配器上，引子只有竖琴；竖琴的低音 E 在第 3 小节持续整小节，弦乐则到第 3 小节最后一个八分音符才进来，把 F♯–A 一直保持到第 4 小节。这是最节省的开头：先给音型，再给和声的底。第 4 小节的 B7 由竖琴的 B–F♯、颤音琴的 D♯ 与弦乐的 F♯–A 一起构成；这是全曲第一次、也是唯一一次干净的属到主解决——第 5 小节回到 Em，后面的属和弦都不再落地。

## 三、A（m. 5–12）：钢琴上的下行小三度对

```lyl.play
[title "m. 5-8"]
[staves "{pr-pl}"]
[instrument-pr-pl "Piano" "Pno."]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4=80 \staff "1" \clef "treble" <g'' b>2 \chords "Em" ^\markup "A — descending minor-pair sequence" a4 g4 \\
\staff "2" \clef "treble" <e b'>1 | % 5

\staff "1" \key e \minor \numericTimeSignature \time 4/4 <a' d fs>2. \chords "Bm7" r8 fs'16 g16 \\
\staff "2" b1 | % 6

\staff "1" \key e \minor \numericTimeSignature \time 4/4 <d' f a>2 \chords "Dm" g4 f4 \\
\staff "2" <d a'>1 | % 7

\staff "1" \key e \minor \numericTimeSignature \time 4/4 <e a c e>2. \chords "Am" r8 e'16 fs16 \\
\staff "2" \clef "bass" a1 | % 8
```

第 5 小节钢琴进来，右手是 G–B 的双音（Em 的三音与五音），根音 E 与五度 B 由左手保持整小节；顶音 B–A–G 就是主题。第 6 小节 Bm7，第 7 小节 Dm，第 8 小节 Am。四个和弦的根音是 E–B–D–A：先是 E 与它的五度 B，再是 D 与它的五度 A。两对之间整体下移一个大二度，听起来像同一个细胞被挪低了一格。

```lyl.play
[title "m. 9-12"]
[staves "{pr-pl}"]
[instrument-pr-pl "Piano" "Pno."]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4=80 \staff "1" \clef "treble" <g' ef' g>2~ \chords "Cm" <g ef' g>8 f'4 ef8 \\
\staff "2" \clef "bass" \stemDown <c, g' c>1 | % 9

\staff "1" \key e \minor \numericTimeSignature \time 4/4 <g' d' g>2~ \chords "Gm/Bb" <g d' g>8 ef'8 ef8 f8 \\
\staff "2" \stemDown <bf, g'>1 | % 10

\staff "1" \key e \minor \numericTimeSignature \time 4/4 \stemUp <g' c g'>2~ \chords "Am7" <g c g'>8 f'8 f8 c8 \\
\staff "2" \stemDown <a, g'>1 | % 11

\staff "1" \key e \minor \numericTimeSignature \time 4/4 \stemUp <d g a d>2 \chords "Dsus4" fs2 \\
\staff "2" \stemDown <d, a'>1 | % 12
```

第 9–12 小节把同一过程重复一次：Cm（C–E♭–G）与 Gm/Bb（G–B♭–D），再是 Am7 与 Dsus4。根音 C–G–A–D。若把八个和弦连起来看：

> Em – Bm7 ｜ Dm – Am ｜ Cm – Gm/Bb ｜ Am7 – Dsus4

前六个和弦可以读成三对“小三度＋纯五度”的组合，每一对整体下行一个大二度：E–B → D–A → C–G。这不是严格的模进：和弦性质、转位、七音与九音都在变，低音也不是每小节都跳进。它更像一条被拆成两半的下行线，每一半换一次颜色。按 OMT 的术语，这是一条自由变化的五度关系序列（descending-fifths sequence）的变体：每对的根音相距五度，对与对之间靠大二度下移接起来。

A 段没有终止。第 12 小节的 Dsus4 停在属准备上，既没有解决到 E，也没有解决到 G；它把 A 段和 A′ 段缝在一起。属功能在这里不是“到达”，而是“悬着”。

## 四、A′（m. 13–20）：同一条旋律换一种颜色

```lyl.play
[title "m. 13-16"]
[staves "vib,harp"]
[instrument-vib "Vibraphone" "Vib."]
[instrument-harp "Harp" "Harp"]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4=80 \clef "treble" b''2 \chords "Em" ^\markup "A′ — recomposed return" a4 g4 \\\
\key e \minor \numericTimeSignature \time 4/4 \clef "treble" \stemUp e'4 e4 e4 e8 b8 \\
\stemDown e,8 b'8 fs'8 g8 e8 b4. | % 13

fs'2. \chords "Bm7" r8 fs16 g16 \\\
\stemUp d'4 d4 d4 d4 \\
\stemDown b,8 a'8 e'8 fs8 d8 a4. | % 14

a''2 \chords "Dm" g4 f4 \\\
\stemUp d'4 d4 d4 d8 a8 \\
\stemDown d,8 a'8 e'8 f8 d8 a4. | % 15

e'2. \chords "Am" r8 e16 fs16 \\\
\stemUp c'8 a8 c8 a8 c8 a8 c4 \\
\stemDown a,8 e'8 b'8 c8 a8 e4. | % 16
```

第 13 小节，旋律原样回来，但换成了颤音琴：B–A–G，与第 5 小节钢琴顶音的 B–A–G 是同一串。钢琴退场，竖琴接手伴奏：上层是反复的伴奏音，下层走一条 E–B–F♯–G–E–B 的对位。和声仍是 Em–Bm7–Dm–Am，与 A 段前四小节一一对应。

这是全曲第一次真正的音色变化：同一段材料，从“钢琴的和弦”变成“颤音琴的旋律＋竖琴的分解”。按 OMT 的说法，这不是配器的加厚，而是把旋律从和弦里抽出来、交给另一件乐器（transcription from piano 一章所说的“把钢琴效果翻译成乐器效果”）；它同时也是一次“音色终止”（timbral cadence）——A 段在 Dsus4 上悬着，A′ 段用新的音色把它接住，段落的边界因此不是靠终止式，而是靠音色划出来的。

```lyl.play
[title "m. 17-20"]
[staves "vib,harp"]
[instrument-vib "Vibraphone" "Vib."]
[instrument-harp "Harp" "Harp"]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4=80 \clef "treble" g''2~ \chords "Cm" g8 f4 ef8 \\\
\key e \minor \numericTimeSignature \time 4/4 \clef "treble" \stemUp c'4 c4 c4 c4 \\
\stemDown c,8 g'8 f'8 g8 ef8 c4. | % 17

g''2~ \chords "Cm7/Bb" g8 ef4 f8 \\\
\stemUp c'4 c4 c4 c4 \\
\stemDown bf,8 g'8 f'8 g8 ef8 c4. | % 18

g''2~ \chords "A7" g8 g8 g8 fs8 \\\
\stemUp cs'1 \\
\stemDown a,8 g'8 e'8 g8 cs,8 a4. | % 19

a''1 \chords "D7" \\\
d,8 c'8 fs8 a8 d,2 | % 20
```

第 17–18 小节是 Cm 与 Cm7/Bb：和声离开了 E 小调的自然音阶，E♭ 与 B♭ 一起出现，把 C 小调的色彩带进来。第 19 小节的 A7（A–C♯–E–G）是第一次出现 C♯；第 20 小节的 D7（D–F♯–A–C）把它推进一步。A7–D7–G 是一条副属和弦链：A7 是 V7/V，D7 是 V7，目标不是 E，而是 G。A′ 段因此不是“回到开头”，而是“从开头出发，拐向另一个调”。

这条链的配器也变了：第 19–20 小节竖琴的低音走到 A 与 D，颤音琴的旋律停在 A 上，弦乐在第 20 小节补一个 C。属功能在这里第一次有了重量，但它指向的 G 还没有出现。

## 五、B（m. 21–34）：G 大调的平行乐句

```lyl.play
[title "m. 21-24"]
[staves "{pr-pl}"]
[instrument-pr-pl "Piano" "Pno."]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4=80 \staff "1" \clef "treble" <b' g' b>2~ \chords "G" ^\markup "B — G-major I–vi–IV–V–I" <b g' b>8 <b b'>8 <b d b'>8 <a a'>8 \\
\staff "2" \clef "bass" g,8 d'8 g8 a8 b4 d8 b8 | % 21

\staff "1" \key e \minor \numericTimeSignature \time 4/4 <c' e c'>4 \chords "Em" <b b'>4~ <b b'>8 <b b'>8 <b b'>8 <a a'>8 \\
\staff "2" e,,8 b'8 e8 g8 b8 g8 e'8 b8 | % 22

\staff "1" \key e \minor \numericTimeSignature \time 4/4 <g' c c'>4 \chords "C" <b b'>2 <a a'>8 <g g'>8 \\
\staff "2" c,,8 g'8 c8 <e e'>8 g8 <e e'>8 c'8 g8 | % 23

\staff "1" \key e \minor \numericTimeSignature \time 4/4 <d a' d>4 \chords "D7" c'8 g8 <fs d'>4 a8 <d fs>8 \\
\staff "2" <d,, d'>8 <a' a'>8 d8 g8 d8 fs8 a8 d8 | % 24
```

第 21 小节落到 G 大三，B 段开始。和声是熟悉的 I–vi–IV–V–I：G（21）–Em（22）–C（23）–D7（24）–G（25）。旋律不再下行，而是在 G–B–D 之间绕着走；左手从 G 的低八度开始，用八分音符的分解音型铺满每小节。这是全曲第一次出现完整的、不依赖 E 的调性。

```lyl.play
[title "m. 25-28"]
[staves "{pr-pl}"]
[instrument-pr-pl "Piano" "Pno."]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4=80 \staff "1" \clef "treble" <b' d g b>2~ \chords "G" <b d g b>8 <b b'>8 <b b'>8 <a a'>8 \\
\staff "2" \clef "bass" <g, g'>8 d'8 g8 b8 d8 b8 g'8 d8 | % 25

\staff "1" \key e \minor \numericTimeSignature \time 4/4 <c' e c'>4 \chords "Em" <b b'>2 <a a'>8 <g g'>8 \\
\staff "2" <e,, e'>8 b'8 e8 g8 <e b'>8 g8 e'8 b8 | % 26

\staff "1" \key e \minor \numericTimeSignature \time 4/4 <d' fs a d>2 \chords "Bm7" ^\markup "B expansion — iii prolongation" b8 cs,4. \\
\staff "2" b,,8 b'8 <d b'>8 fs8 b8 fs8 d8 b'8 | % 27

\staff "1" \key e \minor \numericTimeSignature \time 4/4 <d' fs>4 \chords "Bm7" b4 r8 <fs' fs'>8 <fs fs'>8 <g g'>8 \\
\staff "2" b8 b,8 d8 fs8 <b, b'>8 fs'8 d8 fs8 | % 28
```

第 25–30 小节是 B 段的第二乐句，也是全曲最长的一次扩展。它从 G 重新开始（25），经过 Em（26）、Bm7（27–28）、C（29）、G（30），然后把 A9（31）与 D7sus4（32）插进来，再回到 G（33–34）。第一乐句是五小节的 I–vi–IV–V–I；第二乐句把这五个功能拉长成十小节，中间用 Bm7 的持续（iii）把属功能的到来推迟。

```lyl.play
[title "m. 29-34"]
[staves "{pr-pl}"]
[instrument-pr-pl "Piano" "Pno."]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4=80 \staff "1" \clef "treble" <fs' fs'>8 \chords "C" <e e'>8 <e e'>4~ <e e'>8 e'8 <e, e'>8 <fs fs'>8 \\
\staff "2" \clef "bass" c,,8 g'8 c8 e8 g8 c,8 c'8 g8 | % 29

\staff "1" \key e \minor \numericTimeSignature \time 4/4 <e' e'>8 \chords "G" <d d'>8 <g, g'>8 d8 d'4 <g b>8 <a, a'>8 \\
\staff "2" g,8 d'8 <g b>8 b8 d8 b8 g'4 | % 30

\staff "1" \key e \minor \numericTimeSignature \time 4/4 <cs' g' b>8 \chords "A9" <e, fs'>8 a8 e'8 e,4 e'8 g8 \\
\staff "2" a,8 g'8 b8 cs8~ cs2 | % 31

\staff "1" \key e \minor \numericTimeSignature \time 4/4 <g' b c b'>8 \chords "D7sus4" d'8 c4 <a c a'>4. g'8 \\
\staff "2" <a c e>8 g4. <d c' e>2 | % 32

\staff "1" \key e \minor \numericTimeSignature \time 4/4 <g' b d g>4 \chords "G" d'4 <g, b g'>4 <b d g>4 \\
\staff "2" <g, g'>8 d'8 <g b>8 b8 g8 b8 <g d'>4 | % 33

\staff "1" \key e \minor \numericTimeSignature \time 4/4 <d' g b d>4 \chords "G" <b g' b>8 b'8 <g, b g'>8 e''8 d,4 \\
\staff "2" <g, g'>8 d'8 b'8 b8 g8 b8 d4 | % 34
```

第 31 小节的 A9（A–C♯–E–G–B）是 V9/V，明确地把 D 临时主音化；第 32 小节的 D7sus4（D–G–A–C）是属七挂四，把解决再推迟一小节。第 33–34 小节回到 G，但右手仍在 G 的和弦上反复，第 34 小节又加进 E，弦乐则在低音 G 上叠出 A，主和弦没有收干净。这里的织体也最厚：钢琴的左手从低音 G 铺到高八度的 G，右手在几个和弦之间来回，弦乐在低音上持续 G。转写谱中，这是全曲音响最满的两小节。

## 六、尾声（m. 35–41）：开头的线回来，属和弦不走

```lyl.play
[title "m. 35-36"]
[staves "harp,{pr-pl}"]
[instrument-harp "Harp" "Harp"]
[instrument-pr-pl "Piano" "Pno."]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4=80 \clef "treble" \stemUp e,8 b'8 g'8 e'8 d8 fs,8 e8 c'8 \\\
\key e \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" b''4. \chords "Em" ^\markup "Coda — opening figure returns" r8 r2 \\
\staff "2" \clef "bass" r1 | % 35

\stemUp b'8 \chords "Bm7" d,8 c8 a'8 g8 b,8 a8 fs'8 \\\
\staff "1" \key e \minor \numericTimeSignature \time 4/4 r1 \\
\staff "2" r1 | % 36
```

第 35 小节，引子的音型原样回来，仍由竖琴奏出；钢琴在高音上留下一个长长的 B（附点四分音符），像一声没有说完的话。第 36 小节仍是 Bm7，弦乐在低音补一个 B–E–B。到这里，音乐已经回到了开头的材料，但没有回到开头的和声：第 37 小节起，E 持续音出现，上方是开头的音型；到第 39 小节之后，B7 的碎片才叠上来。

```lyl.play
[title "m. 37-41"]
[staves "{pr-pl},str"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-str "Strings" "Str."]

\staff "1" \key e \minor \numericTimeSignature \time 4/4 \tempo 4=80 \clef "treble" \stemUp e16 \chords "Em" ^\markup "E pedal — unresolved B7/E" b'16 g'16 e'16 d16 fs,16 e16 c'16 b16 d,16 c16 a'16 g16 b,16 a16 fs'16 \\
\staff "2" \clef "bass" \stemDown e,,1~ \\\
\clef "bass" \stemUp e,,,1~ | % 37

\staff "1" \key e \minor \numericTimeSignature \time 4/4 \stemUp e'16 \chords "Em" g,16 fs16 d'16 c16 e,16 d16 b'16 a16 c,16 b16 g'16 fs16 a,16 g16 e'16 \\
\staff "2" e,,1 \\\
\stemUp e,,,1 | % 38

\staff "1" \key e \minor \numericTimeSignature \time 4/4 ds2~ ds8 ds4 ds8 \\
\staff "2" \stemDown <e,, e' fs a>2~ <e e' fs a>8 <e' fs>4 a8 \\\
\stemUp e,,2~ e8 <e b' a'>4 <e b' e fs>8 | % 39

\staff "1" \key e \minor \numericTimeSignature \time 4/4 ds2 <fs a ds>16 <fs a ds>16 <fs a ds>16 <fs a ds>16~ <fs a ds>4 \\
\staff "2" \stemDown <e, fs>2 r2 \\\
\stemUp <e,, b' a'>2 <e b' e>16 <e b' e>16 <e b' e>16 <e b' e>16~ <e b' e>4 | % 40

\staff "1" \key e \minor \numericTimeSignature \time 4/4 <a' ds fs>16 \chords "B7/E" <a ds fs>16 <a ds fs>16 <a ds fs>16~ <a ds fs>2. \\
\staff "2" r1 \\\
\stemUp <a'' ds>16 <a ds>16 <a ds>16 <a ds>16~ <a ds>4 r2 \\
\stemDown <e,,, e' b' e>16 <e' b' e>16 <e b' e>16 <e, e' b' e>16~ <e e' b' e>4 <e e' b' e>16 <e e' e'>16 e'4. | % 41
```

第 37–41 小节是全曲最后一次、也是最长的属功能延长。第 37–38 小节，钢琴用十六分音符重复开头的下行音型，低音 E 一直踩着；第 39–41 小节转为持续和弦，弦乐在 E 上持续，颤音琴在第 39–40 小节从高音区加进 F♯ 与 C。最后一个和弦（第 41 小节）是 E–B–D♯–F♯–A：B7 叠在 E 上。它既不是 E 小调的主和弦（没有 G），也不是 E 大调（没有 G♯）；它只是一个属和弦，停在一个不肯离开的主音上。

## 七、配器：把一条线交给不同的乐器

按 OMT 的配器原则，这首曲子的写法可以分成三层来看。

**第一层是“旋律与伴奏”的分工。** A 段把旋律放在钢琴和弦的顶音上，伴奏与旋律在同一件乐器里，靠音区与节奏分开；A′ 段把旋律抽出来交给颤音琴，伴奏交给竖琴，两者在音色与音区上都拉开了距离。这正是 OMT 所说的“把钢琴效果翻译成乐器效果”：不是把和弦分配给更多乐器，而是先问“这段音乐的核心是什么”，再决定由谁来说。

**第二层是“音色终止”与结构边界。** A 段结束在 Dsus4，没有终止式；A′ 段用颤音琴的新音色把它接住，段落的边界由音色而不是由和声划出。B 段开始时，弦乐第一次承担完整的低音持续，钢琴接手完整织体；这也是 OMT 所说的“用配器标记结构边界”（finesse a structural boundary）：和声上 G 已经到达，配器上则用弦乐的进入把“到达”说出来。

**第三层是“先攻击、后持续”（attack-sustain）。** 引子里竖琴的琶音是“攻击”，弦乐的长音是“持续”；B 段里钢琴的分解和弦是“攻击”，弦乐的低音持续是“持续”；尾声里钢琴的十六分音符是“攻击”，E 持续音是“持续”。三处用的是同一个办法：让一件乐器发出声音，让另一件乐器把声音留住。它不需要加厚和声，只需要把同一批音分配给不同的起音方式。

还有一个细节：全曲的音色是“由少到多、再由多到少”的。引子只有竖琴，A 段只有钢琴，A′ 段是颤音琴加竖琴，B 段加入弦乐，尾声又把竖琴放回最前面。OMT 讲“为效果保留音色”（holding a timbre back）时举的是打击乐与短笛；这首曲子保留的是弦乐的分量——它早在引子就以一个持续音出现过，但直到 B 段才成为真正的低声部，而一旦进入就不再退出，直到最后的 E 持续音。

## 八、听感与演奏

转写谱按 ♩=80 记谱；录音里的实际速度略有浮动，几处句尾自然放慢——第 3 小节最后一个八分音符就拖了一下才进第 4 小节——B 段后半略向前推。力度上，转写谱只保留了少数记号，录音本身是渐进的：B 段第 33–34 小节织体最厚，尾声第 37 小节之后反而收住，最后只剩一个和弦的余响。钢琴与竖琴的琶音都靠踏板把音留住，换和弦之前让前一个和声多响一会儿，所以听起来没有生硬的重音，只有一层一层叠上去的和声。

最值得听的是第 19–20 小节与第 41 小节。前者是 A7–D7 的副属链，全曲唯一一次明确地“要去别处”；后者是 B7/E，全曲唯一一次明确地“不回来”。久石让把两次“属功能”放在首尾，一次指向 G，一次停在 E 上——追忆的结构就是这样：你可以离开，但最后仍要回到那个不肯解决的和弦上。

## 关于这份谱面

这份 Lilylet 谱面由 dettato 从录音自动转写（`arii.mid`），再经人工校订：小节起点对照录音核对，声部按钢琴、竖琴、弦乐、颤音琴、打击乐分成五部分，节奏量化到八分音符栅格，和声标记按音级统计逐小节核对后重写。它不是原谱，不能当作久石让的配器总谱引用；转写中的打击乐声部只有少量低音击点，可能是自动识别把低音弦乐或踏板噪声误判为打击乐，阅读时可以忽略。

## 参考资料

- 久石让《二ノ国 漆黒の魔導士 オリジナル・サウンドトラック》，Frame，PKCF-1036，2011-02-09，第 5 轨「アリー〜追憶〜」，2:10。
- 久石让粉丝站「響きはじめの部屋」专辑页（liner notes、制作说明、逐曲短评）：<https://hibikihajime.com/disc/1258/>
- 同站 2019 电影原声页（第 30 轨「守る覚悟」与第 5、20 轨的对照）：<https://hibikihajime.com/disc/31294/>
- Joe Hammond, “Ni no Kuni -The Sorcerer of Darkness- Original Soundtrack”, SquareEnixMusic（10/10）：<https://www.squareenixmusic.com/reviews/joehammond/ninokuni.shtml>
- “Ni no Kuni -Wrath of the White Witch- Original Soundtrack”, VGMO（4.5/5）：<https://vgmonline.net/ninokuni/>
- Patrick Gann, “Ni no Kuni: Shikkoku no Madoushi Original Soundtrack”, RPGFan, 2011-03-27：<https://www.rpgfan.com/music-review/ni-no-kuni-shikkoku-no-madoushi-original-soundtrack/>
- Robert Steinman, “Ni no Kuni: Wrath of the White Witch – The Original Soundtrack”, RPGFan, 2013-06-07：<https://www.rpgfan.com/music-review/ni-no-kuni-wrath-of-the-white-witch-the-original-soundtrack/>
- Sean Wilson, “Joe Hisaishi – Ni No Kuni Shikkoku No Madoush”, mfiles：<https://www.mfiles.co.uk/reviews/joe-hisaishi-ni-no-kuni.htm>
- “Why Ni no Kuni’s Soundtrack Is Absolutely Magical 10 Years Later”, GameGrooves, 2021：<https://gamegrooves.com/gazette/ni-no-kuni-10>
- 乐评与资料存档：`design.local/allie-reminiscence/`；谱面：`source/lilylet/allie-reminiscence.lyl`。

[^omt]: Open Music Theory, 2nd ed., “Orchestration” 章（Core Principles of Orchestration; Subtle Color Changes; Transcription from Piano）。<https://viva.pressbooks.pub/openmusictheory/>
