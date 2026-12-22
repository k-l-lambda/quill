---
title: 最后才升高的三音
tags:
  - shiguang
  - tymyd
  - music-analysis
subtitle: 《天涯明月刀 OL》插曲《时光》的曲式、和声与回归
categories:
  - 音乐
  - 音乐分析
date: 2026-12-22 22:30:00
---


最舍不得的是 3:51 前后那几秒。

前面一大段声音都还在：无词的人声拖着长音，弦乐一层层铺开，钢琴在中间来来去去。就在这些声音还没有散尽的时候，开头那架小小的钢琴又从近处探出来，接着把一句很轻的转音说完了。它说得那么自然，好像中间那三分多钟什么也没有发生。也正是在这一刻，我才觉得刚才那一大段真的过去了。[^listening]

第一遍听的时候，我以为它会一直这样轻轻地惆怅下去。中间却有一段相当快活，甚至有点顽皮。从那段再回来，开头同样的安静就换了意思：第一次听，安静像是还在等什么；听过中间那一段再回来，安静像是已经知道不会再有下文，只是想再多留一会儿。

本文想说明的是，这种“同一个开头，第二次听却不一样”的感觉，在这首《时光》里有很具体的写法。全曲 83 小节，4/4 拍，记谱调号是 A 小调，速度从 ♩=81 开始，m. 56 起变为 ♩=84。它从头到尾没有出现过 A 小调的导音 G♯；主要的收束靠 G 大三到 A 小三的 VII–i，以及 F–G–Am 的 VI–VII–i。中间最热闹的 29 小节没有转调，而是一直在一个 F–G–A 的循环里加厚织体、加快和声节奏。真正的“回归”也比字面上多走了一步：先在 m. 64 把引子的旋律交给无词人声，再把人声带回主题；最后，在 m. 83 的那个主和弦里，把三音从 C 升成 C♯——也就是一个皮卡第三度（Picardy third）。[^mixture]

那句“颜色比预想的温暖”，在这里可以叫出名字。

<!-- more -->

全曲谱面如下（83 小节；据本地录音与 `时光MIDI.mid` 整理，声部与配器属于听辨推断，详见文末“关于这份谱面”）：

{% lilylet "lilylet/tymyd-time.lyl" %}

## 一、曲式：引子、两次主段、一个循环的中段，再回来

先按 OMT 的段落功能把全曲分段。OMT 把段落分成核心段（core）与辅助段（auxiliary）：核心段又分主段（main）与对比段（contrasting）；辅助段分外部辅助（prefix 前缀、suffix 后缀）与连接性辅助（transition 连接、retransition 回归准备）。[^form]

| 曲式功能（OMT 术语） | 小节 | 内部组织 | 和声与材料 |
|---|---|---|---|
| 引子（large prefix，外部辅助） | 1–6 | 钢琴独奏；2 小节音型 + 4 小节乐句 | Am9 下行琶音；转音；D 大三（F♯）；省略三音的 A–E–G |
| A 主段（core main） | 7–18 | a（7–10）– b（11–14）– a′（15–18），三个四小节乐句 | a：F–G–Am–Am；b：Dm9–D13–D9–D(add4)；a′：F–G–Am–Am |
| 连接（connective） | 19–26 | 两个四小节单位：19–22、23–26 | Fmaj9、Am(add9)；低音 A–B–C 上行；停在 D7 |
| A′ 主段变奏重复（core main） | 27–34 | 8 小节：27–30 近 a；31–32 近 a′ 起句；33–34 改道上行 | F–G–Am；F–G–Am–Am；末尾 A–B–C–E 蓄势 |
| B 对比段（contrasting core） | 35–50 | 16 小节：35–42 十六分音符；43–50 和弦跳奏 | 始终 VI–VII–i（F–G–Am）；无新调 |
| 回归准备（connective retransition） | 51–63 | 51–55 笛声；56–63 ♩=84 与音阶跑句 | F–G/Am 循环；m. 54–55 出现 A7（C♯）；m. 63 上行音阶 |
| A″ 主段回归（core main） | 64–79 | 4+4+4+4：引子旋律 → a → 新中间句 → a′ | Am–D–Am–Am；F–G–Am–Am；F–F–D–D；F–G–Am–Am |
| 尾声（suffix，外部辅助） | 80–83 | 钢琴独奏；a′ 起句压缩成四小节 | F–G–Am–A 大三（C♯） |

从大处看，这是一个带引子和尾声的三部性布局 **A–B–A″**，但 A 主段在离开之前先陈述了两遍（m. 7–18 与 m. 27–34），而且第二遍不是原样重复：它省去了 b 句，把开头两句接在一起，末尾另写了一个上行的蓄势。B 段之后，A″ 回来的也不是一个干净的原样 A，而是一个被拉宽、被重新分配了音色的 A。[^ternary]

有几处判断需要说明：

- **A 主段本身是一个 a–b–a′ 的小型三部结构。** a 与 a′ 都是四小节，低音与和弦都是 F–G–Am–Am；b 也是四小节，低音改成 D，和弦变成 Dm9–D13–D9–D(add4)。按 OMT 的乐句术语，A 不是“乐句式（period）”，也不是“句子式（sentence）”，而是三个乐句组成的三段式；a′ 是 a 的变化重复。[^phrase]
- **A′（m. 27–34）是主段的变奏重复，不是新的对比段。** 它仍以 F 开始（m. 27），m. 28 到 G，m. 29 到 Am，m. 31 又回到 F，m. 32 到 G，m. 33–34 在 A 上蓄势。它和 A 的关系，是同一主段材料的压缩与改写。
- **B（m. 35–50）是对比段，但对比不在调性上。** OMT 讲三部曲式的 B 段时，把“调、调式、织体、节奏、音区、配器”都列为可以造成对比的方面；并不要求 B 一定转到新调。[^ternary] 这首的 B 段恰好把对比全部放在节奏、音区与织体上：低音仍然是熟悉的 F–G–A，和声没有离开 A 自然小调。
- **m. 51–63 是连接性的回归准备（retransition）。** 它位于 B 与 A″ 之间，作用是把 B 的动能逐步收拢并送回主段。通常回归准备会推向主调的属和弦；这首没有 E 大三，也没有 G♯，所以它用的是另一条路：继续循环 F–G–A，把节拍从十六分音符的律动推到 ♩=84，再用 m. 63 的 A 自然小调音阶跑句把人声的入口推出来。

## 二、引子（m. 1–6）：先放下两个细胞

```lyl.play
[title "m. 1-6"]
[staves "{pr-pl}"]
[instrument-pr-pl "Piano" "Pno."]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" \chords "Am9" ^\markup "i9：A–E–A–C + B–G–E–C" r4 b''8\p[ g8] g8[ e8] e8[ c8] \\ 
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "treble" a8\pp[ e'8] a8[ c8] e4 r4 | % 1

\staff "1" \chords "Am9" ^\markup "同型重复" r4 b''8[ g8\<] g8[ e8] e8[ c8\!] \\ 
\staff "2" a8[ e'8] a8[ c8] e4 r4 | % 2

\staff "1" \chords "Am" ^\markup "i：回音式转音" a'2 \grace { c32[ d32] } e2\mp \\ 
\staff "2" a8[ e'8] a4 r2 | % 3

\staff "1" \chords "D" ^\markup "IV（升高六音 F♯）" r4 d'8[ e8] fs8.\>[ g16] fs8[ d8\!] \\ 
\staff "2" r2 <d fs a>4 \arpeggio r4 | % 4

\staff "1" \chords "Am(add4)" ^\markup "i：C–D–E 上行" c'8[ d8] e2\p r4 \\ 
\staff "2" a8[ e'8] a4 r2 | % 5

\staff "1" \chords "Am7(no3)" ^\markup "省略三音，悬空" r2. g''4 \\ 
\staff "2" \clef "bass" \grace { a,,32 } <a' e'>2.\pp r4 | % 6
```

开头两小节只有钢琴。左手从 A 开始，走 A–E–A–C–E，是一个铺开的 A 小三和弦分解；右手从高处的 B 开始，走 B–G–G–E–E–C。把这个右手音型按骨架抽出来，是 B–G–E–C——一个下行的大七和弦琶音（C–E–G–B 的倒序，G 与 E 各重复一次）。两手合起来，实际听到的音是 A–C–E–G–B，也就是一个 **Am9**：主和弦在一开始就不是朴素的三和弦，而是五音的叠置。

第 2 小节把第 1 小节的音型原样再说一遍，右手末尾加了一点渐强。第 3 小节开始，右手改成 A 的长音，中间插进 C–D 的装饰音，再落到 E；这里第一次出现了后来主题里反复回来的“转音”——围绕 A 的邻音摆动。第 4 小节是一个很短的 D 大三和弦（D–F♯–A）：右手走 D–E–F♯–G–F♯–D，左手在最后两拍补上 D–F♯–A 的琶音。**F♯ 在这里是全曲第一次出现的升号音**，它把 A 小调里的下属和弦从 D 小（D–F–A）变成 D 大（D–F♯–A）；按 OMT 的调式交替（modal mixture）说法，这是从同名大调或多利亚调式借来的升高六音。[^mixture] 第 5 小节回到 A 上的 C–D–E（Am(add4)），第 6 小节只剩 A–E–G：三音 C 被省掉了，句尾悬在一个没有大小之分的空五度上。

引子因此做完了两件事：它给出了一个下行的琶音细胞（B–G–E–C）和一个转音细胞（A–C–D–E 与后来的 A–B–A–G–A）；它还把全曲的两个调式颜色都先亮了一下——第 4 小节的 F♯，以及第 3、5 小节里没有升号的 A 小调本色。它没有终止式，也没有落在主三和弦上；最后那个省略三音的 A–E–G，等于把“大小调的选择”一直留到了全曲的最后一个和弦。

## 三、A（m. 7–18）：三个四小节乐句，两遍都落在 VI–VII–i

### a（m. 7–10）：F–G–Am–Am

```lyl.play
[title "m. 7-10"]
[staves "{pr-pl},upper,lower"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" \chords "F" ^\markup "VI：主题起句（a）" \grace { e'32 } <c a'>4.\mp \tuplet 3/2 { b'16[ a16 g16] } a2 \\ 
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "treble" f,8[ c'8] f8[ a8] c4 r4 \\\ 
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" r2 <e a>2\pp \\\ 
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" r2 <f, a>2\pp | % 7

\staff "1" \chords "G" ^\markup "VII" r2 <d' g>4 d4 \\ 
\staff "2" g8[ d'8] g8[ b8] r2 \\\ 
<g' a>2\< <g d'>2\! \\\ 
<g, g'>2 <g b'>2 | % 8

\staff "1" \chords "Am" ^\markup "i" e'4. <b e>8~ <b e>4 r4 \\ 
\staff "2" a8[ e'8] a4 r2 \\\ 
<a' e'>2 <g b>2 \\\ 
<a, e'>2 <c e>4 d4 | % 9

\staff "1" \chords "Am" ^\markup "句尾停在五音 E" \grace { c'32[ b32] } c2 r4 g'8[ e8] \\ 
\staff "2" a8[ e'8] a4 r2 \\\ 
<a' b>2\mp <a c>4 g4 \\\ 
<a, e'>2. g'4 | % 10
```

第 7 小节，钢琴在高音上把转音说出来：A（下面垫着 C），接着是 B–A–G 的三连音，再回到 A；弦乐要到这一小节第三拍才轻声进入（上弦乐 A–E，下弦乐 F–A）。旋律的骨架是 A–C–B–A–G–A，低音是 F。第 8 小节低音走到 G，和弦是 G 大三（G–B–D），旋律是 D–G–D。第 9–10 小节低音落到 A，和弦回到 A 小三；第 10 小节旋律以 C–G–E 收束，停在 A 小三的五音 E 上。

这里要小心一个术语问题：按功能和声的严格分类，这一句结束并没有 V（E 大三，含 G♯）到 I 的进行，也没有导音；它用的是 **G 大三 → A 小三，即 VII–i**，属于调式和声的收束，不能叫作 PAC 或 IAC。[^phrase] 同样的四小节和声骨架（F–G–Am–Am）在 m. 15–18 会再来一次，在 m. 68–71 与 m. 76–79 还会由人声再唱两次；可以说，**VI–VII–i 是这首曲子的“终止式”**，而它每一次都绕开了导音。

### b（m. 11–14）：Dm9 → D13 → D9 → D(add4)

```lyl.play
[title "m. 11-14"]
[staves "{pr-pl},upper,lower"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" \chords "Dm9" ^\markup "iv9：中间句（b）" d'2 r4 r8 <e, c'>8 \\ 
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "treble" d,8[ a'8] d8[ e8] f4 r4 \\\ 
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <a' e'>2\< <f a>2\! \\\ 
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <d,, d'>2\mp <d f'>2 | % 11

\staff "1" \chords "D13" ^\markup "IV13：F♯ 与 C 同时出现" <e g b>4.\< <e c'>8 d'4\mf e8.\! \grace { a,32[ d32] } fs16 \\ 
\staff "2" d,8[ a'8] d2 r4 \\\ 
<a' e'>1\mf \\\ 
<d,, a''>1~ | % 12

\staff "1" \ottava #1 \chords "D9" ^\markup "高八度" r4 r8 <fs' fs'>8\>~ <fs fs'>8[ <a a'>8]~ <a a'>8[ <d d'>8\!] \\ 
\staff "2" a8[ d8] fs4 r2 \\\ 
<a' c>2\p <e c'>2 \\\ 
<d,, a''>2 <fs fs'>2 | % 13

\staff "1" \chords "D(add4)" ^\markup "G 为邻音，停在下属" <fs'' fs'>4\p r4 r4 g,4 \\ 
\staff "2" d,8[ <a' d fs>8] <d fs>8[ g8] <d g a>8[ a8] d8[ a8] \\\ 
<fs a>2\< <g a>4 <a d>4\! \\\ 
<a, d>2 <d a'>2 | % 14
```

第 11 小节低音从 A 跳到 D。和弦不是简单的 D 小三，而是 D–F–A–C–E 的 **Dm9**（下属九和弦）。第 12 小节，F 升成 F♯，同时 C、E、G、B 都叠在上面：D–F♯–A–C–E–G–B 是一个 **D13**；第 13 小节右手移高八度，和弦收成 D–F♯–A–C–E 的 **D9**。第 14 小节低音仍在 D，和弦是 D–F♯–G–A，可以读作带四度邻音的 D 大三（D(add4)）。

这一句的“亮”有很明确的来源：第 12–13 小节的七个音恰好是 **A 多利亚音阶**（A–B–C–D–E–F♯–G），而第 11 小节的 F 还原又把音阶拉回 A 自然小调。也就是说，b 句内部完成了一次从自然小调下属（iv9）到多利亚/大调下属（IV13）的滑动，再停在下属和弦上。它并没有真正转调：没有 A7 到 D 的属到主，也没有在 D 上形成自己的终止；D 只是被延长了四小节，成为一个明亮的色彩区。高八度的钢琴把 B–A–C–E 这些音拆成细小的亮点，听感笔记里说 m. 13–14 “突然远了，细小的亮点一颗比一颗轻”，对应的就是这里的高音区与和弦分解。

### a′（m. 15–18）：回到 F–G–Am–Am

```lyl.play
[title "m. 15-18"]
[staves "{pr-pl},upper,lower"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" \ottava #0 \chords "F" ^\markup "VI：a′ 再现" \grace { c'32[ e32] } a4.\mf \tuplet 3/2 { b16[ a16 g16] } a2 \\ 
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" f,,8[ c'8] f8[ a8] c8[ f8] r4 \\\ 
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <a' c>2 <f a>2 \\\ 
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <f,, f'>2\mf <f c''>2 | % 15

\staff "1" \chords "G" ^\markup "VII（C 为邻音）" r4 g''4 c4.\> g8\! \\ 
\staff "2" g,8[ d'8] g8[ b8] d8[ g8] r4 \\\ 
<g' b>2\mf <g d'>2 \\\ 
<g, g'>1 | % 16

\staff "1" \chords "Am" ^\markup "i：A 持续上的自然小调七声（含 F）" a''4 a,4 b4 d4 \\ 
\staff "2" a,8[ a'8] c8[ a8] d8[ a8] f'4 \\\ 
<g' a>2 <a b>4 <f a>4~ \\\ 
<a, e'>2\> <a a'>2\!~ | % 17

\staff "1" \chords "Am" ^\markup "开放收束（旋律停在 E）" c'4\> b4 g4 e4\!\p \\ 
\staff "2" e8[ a,8] d8[ a8] r8 a8 a4 \\\ 
<f a>2\> <g a>2\! \\\ 
<a, a'>1~ | % 18
```

第 15 小节，旋律回到 a 句的原型（A–C–B–A–G–A），低音也回到 F。第 16 小节是 G 大三（上面加了 C 作为邻音），第 17–18 小节落回 A。第 17 小节的 A 持续音上方同时有 A–B–C–D–E–F–G 七个音——整个 A 自然小调音阶都叠在主音上；第 18 小节旋律以 C–B–G–E 收束，仍然停在五音 E。整个 A 主段没有出现 G♯，也没有出现 V 级大三和弦；它的两个收束（m. 9–10 与 m. 17–18）都是 VII–i，且旋律都停在五音上，属于开放的、不完全的收束。

把三句连起来看：a 与 a′ 是同一个四小节和声句的两次陈述，b 是唯一离开 F–G–Am 的地方。A 主段因此既是全曲的主段，也是一个完整的小型三部结构：**a（VI–VII–i）– b（iv9 → IV13）– a′（VI–VII–i）**。

## 四、连接（m. 19–26）：把 D 推成属七，然后不解决

```lyl.play
[title "m. 19-26"]
[staves "{pr-pl}"]
[instrument-pr-pl "Piano" "Pno."]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" \chords "Am" ^\markup "连接：短问句" <e' b'>8\mp[ c'8] <e, b'>8[ g8] r8 <a, e'>8 r8 <d, g>8 \\ 
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" a,8[ e'8] a8[ e8] c'4 a4 | % 19

\staff "1" \chords "Am(add9)" r8 <a e'>4\< r8 <b d>4 <c e>4\! \\ 
\staff "2" e,4 e8[ a8] r8 e8 a8[ e8] | % 20

\staff "1" \chords "Fmaj9" ^\markup "VI" \grace { a32[ c32] } e4\mf r8 <a, c>8~ <a c>8[ <e' c'>8] r8 <e' c'>8 \\ 
\staff "2" f,,8[ c'8] f4 r4 c'4 | % 21

\staff "1" \chords "Fmaj9" <e' a>4\p r8 <g, c>8~ <g c>4 r4 \\ 
\staff "2" f,8[ c'8] e2 r4 | % 22

\staff "1" \chords "Am(add9)" <e' b'>16\mp\>[ c'16 b16 g16] e4\! r8 <b, e>4 <a c>8 \\ 
\staff "2" a,8[ e'8] a8[ e8] a4 e4 | % 23

\staff "1" \chords "Am" ^\markup "低音 A–B–C 上行" r4 r8 b4\< <a c>8 <b d>8[ <c e>8\!] \\ 
\staff "2" a,8[ e'8] a4 r8 <a,, a'>8 <b b'>8[ <c c'>8] | % 24

\staff "1" \chords "D7" ^\markup "D 属七色彩" <d fs>4 r8 <d fs d'>8~ <d fs d'>8 <d' d'>4\mf a'8~ \\ 
\staff "2" <d,, d'>8[ a'8] d4 a'4 a4 | % 25

\staff "1" \chords "D7(11)" ^\markup "不解决，转入 F" a''4 r4 r4 <c,, g'>4\p \\ 
\staff "2" d,2. r4 | % 26
```

m. 19–22 重新回到安静的钢琴独奏。第 19 小节右手是 A–B–C–G–A–D 几个短小的双音与单音，句子很短；第 20 小节接一个慢下来的回答（A–E–B–D–C）。第 21 小节低音 F，和弦是 F–A–C–E–G 的 Fmaj9；第 22 小节还是 F 上的 Fmaj9，但句尾只停在一个 G–C 的双音上。第 23–24 小节，低音从 A 开始，经 B 到 C 逐级上行（右手也在 m. 24 把 A–B–C 走了一遍）。第 25 小节低音到 D，和弦变成 D–F♯–A–C 的 **D7**；第 26 小节仍是 D–F♯–A–C，上面多了一个 G（D7 加十一度），然后直接转入 m. 27 的 F 大三。

这个连接的写法值得注意：它把 b 句里那个“亮”的 D 色彩推到了属七（D7），按常规下一步应该去 G；但 m. 27 没有去 G，而是回到了 F 大三（VI）。从 A 小调看，D7 是 V7/VII（指向 G），却落在 VI 上；从 G 的角度看，D7 这个属七也没有在 G 上解决。它就像一次没有走完的转调，把张力留在半空，然后让 F 大三把音乐重新接回主段材料。

## 五、A′（m. 27–34）：主段压缩后再走

```lyl.play
[title "m. 27-30"]
[staves "solo,{pr-pl},upper,lower"]
[instrument-solo "Flute" "Fl."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \clef "treble" \chords "F" ^\markup "A′：主题再次起句" r1 \\\ 
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" \grace { c32[ e32] } a4.\p \tuplet 3/2 { b16[ a16 g16] } a2 \\ 
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" f,,8[ c'8] f8 r8 c'8[ f8] c8[ f8] \\\ 
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" r1 \\\ 
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" r1 | % 27

\chords "G" r1 \\\ 
\staff "1" r2 <d g>8.[ c'16]~ c8[ c'8] \\ 
\staff "2" g,8[ d'8] g8[ d8] b'8[ d,8] g8[ d8] \\\ 
r1 \\\ 
r1 | % 28

\chords "Am" ^\markup "笛声在高处进入" r2 c''2\p \\\ 
\staff "1" e'4\< r8 <b, e>8~ <b e>8 <b' e>4 <b' f'>8\! \\ 
\staff "2" a,8[ e'8] a4 a4 e'4 \\\ 
r2 <b' e>2\pp \\\ 
r2 a2\pp~ | % 29

\chords "Am7(add11)" ^\markup "笛：B–F♯–G–C–D" b''2\mp\> fs8[ g8\!]~ g8[ c16 d16] \\\ 
\staff "1" r8 <a'' e'>8~ <a e'>4 r4 <c, g'>4 \\ 
\staff "2" a2. r4 \\\ 
<a' e'>2.\< <g c>4\! \\\ 
a2. g4 | % 30
```

第 27 小节又回到 F 大三。钢琴重新弹起 m. 7 的转音（A–C–B–A–G–A），但这一回弦乐先是休止的，只有钢琴；第 28 小节低音到 G，旋律改成 D–G–C–C（m. 8 是 D–G–D，这里末尾多了一个 C 邻音）。第 29 小节低音到 A，独奏笛声在这一小节第三拍进入，吹出一个很高的 C（谱上记为 C6）；弦乐也在同一拍以很轻的长音加入。第 30 小节笛声走 B–F♯–G–C–D，里面的 F♯ 是它自己的色彩音，下面的低音则在 A 与 G 之间摆动。

第 31 小节回到 F 大三，旋律与 m. 15 的 a′ 起句相同（A–C–B–A–G–A），弦乐在上面加了一个 E，成为 Fmaj7；第 32 小节是 G 大三，右手把 G–C–G 的旋律放在三度双音里；第 33 小节低音 A，和弦是 A–C–E–G–B–D 的 Am11；第 34 小节低音和弦乐下声部一起走 A–B–C–E 的上行，停在 A 小调的属音 E 上，直接推进 B 段。

A′ 的功能是把 A 主段压缩一遍：它保留了 a 与 a′ 的起句和 F–G–Am–Am 的和声，却**省掉了 b 句（m. 11–14 的 D 大调色彩）**，并在末尾另写了一个上行的蓄势。省掉的 D 大调亮度，在这里由笛声的高音区和 F♯ 暂时补上；到了后面的 A″，那个 b 的角色又会以新旋律的 b′（m. 72–75）回来。A′ 的 8 小节因此不是简单的重复，而是一次“先把主段收紧、再交给 B 段”的过渡。

## 六、B（m. 35–50）：最热闹的一段没有转调

### 十六分音符的八小节（m. 35–42）

```lyl.play
[title "m. 35-38"]
[staves "{pr-pl},upper,lower"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" \chords "Fmaj9(♯11)" ^\markup "B：十六分音符开始" b''16\mf[ a16 e16 c16] b'16[ a16 e8] <c c'>16[ b'8 e,16] <c c'>16[ b'16 <e, a>16 c16] \\ 
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" f,,8\mf[ c'8] f8[ c8.] f16[ c8.] f16[ c8] \\\ 
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <a' e'>2\f <f c'>2 \\\ 
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <f, a>2\f <f b>2 | % 35

\staff "1" \chords "G13" d''16[ c16 b16 f16] <c d'>16[ \arpeggio c'16 b16 a16] c,16[ d'16 c16 <c, b'>16] <d d'>16[ c'16 b16 d,16] \\ 
\staff "2" g,8[ d'8] g8[ d8.] g16[ d8] g8[ d8] \\\ 
<e c'>2\< <f g>4 <g d'>4\! \\\ 
<g, g' c>2 <g g' d'>2 | % 36

\staff "1" \chords "Am(add9,11)" e''16[ d16 a16 e16] e'16[ d16 a16 e16] e'16[ d16 a16 e16] e'16[ d16 a16 e16] \\ 
\staff "2" a,8[ e'8] a8[ e8] c'8[ e,8] a8[ e8] \\\ 
<a' e'>1\mf~ \\\ 
<a, a'>2 <e' b'>2 | % 37

\staff "1" \ottava #1 \chords "Am11" r16 b'''16[ c16\< b16] g16[ c,16 g'16 b16] g16[ c,16 a16 g16] a16[ b16\! a16 g16] \\ 
\staff "2" a,8[ e'8] a8[ e8] a8[ e8] a8[ e8] \\\ 
<a' e'>8[ <c e>8]~ <c e>4. <b d>8~ <b d>4 \\\ 
<e, a>8[ <e c'>8]~ <e c'>4. <e d'>8~ <e d'>4 | % 38
```

第 35 小节一下换了一副面孔：钢琴右手开始不停歇的十六分音符，左手是八分音符的分解八度，弦乐用长音垫在下面。低音的顺序是：

> m. 35–38：F – G – A – A  
> m. 39–42：F – G – A – A

两遍都是同一个四小节低音。和声却比 A 段厚得多：m. 35 是 F–A–C–E–G–B，即 **Fmaj9(♯11)**；m. 36 是 G–A–B–C–D–E–F，即 **G13**（G–B–D–F–A–C–E）；m. 37–38 是 A 上的 **Am(add9,11)** 与 **Am11**（A–C–E–B–D 与 A–B–C–D–E–G）。这些和弦不是从外面借来的：它们全部由 A 自然小调的七个音按三度叠成，只是把五、六个音同时铺在一小节里。说 B 段“亮”“密”，一半来自这个和弦厚度，另一半来自十六分音符和音区。

读谱时还要注意：**m. 35–42 完全没有出现 F♯ 或其他调外音**。整个第一半的 B 段都严格待在 A 自然小调里。它听起来那么活泼，靠的是织体（连续十六分音符）、音区（右手一直在高处）和低音型（VI–VII–i）的推动，而不是换了调。这正是 OMT 说的对比可以来自节奏、织体、音区，而不必来自新调。

### 断奏的八小节（m. 43–50）

```lyl.play
[title "m. 47-50"]
[staves "{pr-pl},upper,lower"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" \chords "F–G" ^\markup "半小节换和弦，断奏" <e c'>16\mf[ <e c'>16 <e g b>8] <e c'>16[ <e c'>16 <e g b>8] <e c'>8[ <e g b>16 <e c'>8] <e g b>8[ <e c'>16] \\ 
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" <f,, f'>16[ <f f'>16 <f f'>8] <f f'>16[ <f f'>16 <f f'>8] <g g'>8[ <g g'>16 <g g'>8] <g g'>8[ <g g'>16] \\\ 
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <a' e'>16\mf r8. <a e'>16 r8. <c f>16 r8. <c f>16 r8. \\\ 
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" f,16\mp r8. f16 r8. g16 r8. g16 r8. | % 47

\staff "1" \chords "Am11" ^\markup "留白" <e c'>8[ <e g b>8] <e c'>8[ <e g b>16 <e c'>16]~ <e c'>16[ <e g b>8 <e g c>16] <e g d'>8[ <e c'>8] \\ 
\staff "2" <a, a'>8[ <a a'>8] <a a'>8[ <a a'>16 <a a'>16]~ <a a'>16[ <a a'>8.] <a a'>8[ <a a'>8] \\\ 
<c' g'>16 r8. <c g'>16 r8. <c g'>16 r8. <c g'>16 r8. \\\ 
a16 r8. a16 r8. a16 r8. a16 r8. | % 48

\staff "1" \chords "F–G" <e c'>16\<[ <e c'>16 <e g b>8] <e c'>16[ <e c'>16 <e g b>8] <e c'>8[ <e g b>16 <e c'>8\!] <e g b>8[ <e c'>16] \\ 
\staff "2" <f,, f'>16[ <f f'>16 <f f'>8] <f f'>16[ <f f'>16 <f f'>8] <g g'>8[ <g g'>16 <g g'>8] <g g'>8[ <g g'>16] \\\ 
<c' a'>16 r8. <c a'>16 r8. <d b'>16 r8. <d b'>16 r8. \\\ 
f,16 r8. f16 r8. g16 r8. g16 r8. | % 49

\staff "1" \chords "Am11" <e c'>8[ <e g b>8] <e c'>8[ <e g b>16 <e c'>16]~ <e c'>16[ <e g b>8\f <e c'>16] <e c'>8[ <e d'>8] \\ 
\staff "2" <a, a'>8[ <a a'>8] <a a'>8[ <a a'>16 <a a'>16]~ <a a'>16[ <a a'>8 <a a'>16] <a a'>8[ <a a'>8] \\\ 
<c' c'>16 r8. <c c'>16 r8. <c c'>16 r8. <c c'>16\f r8. \\\ 
a16 r8. a16 r8. a16 r8. a16 r8. | % 50
```

m. 43–50 低音仍是同一个循环，但和声节奏快了一倍：每一小节的前半小节是 F（或 F 上的叠置），后半小节是 G，下一小节落到 A。具体地说，m. 43、45、47、49 都是“F → G”，m. 44、46、48、50 是 A。m. 43–46 右手改为十六分音符的双音与三音组，m. 47–50 则把同样的音拆成短促的断奏，并在中间留出很明显的空隙：右手弹 C–E、G–B 一类双音，钢琴左手用切分的八度重复 F–G，下弦乐则只在少数拍点拨出短音。听感笔记说 m. 47–50 是“全曲最俏皮的几秒”，低处一蹬、上面短促一应、中间故意漏空，对应的正是这里从连续十六分音符变为“发声—留白”的节奏。

B 段的 16 小节因此可以看作**一个巨大的 VI–VII–i 延长**：它在 m. 35–42 用四小节一句说两遍 F–G–A–A，在 m. 43–50 把这个循环压成两小节一轮，再用断奏和空白把最后八小节变得更有棱角。A 段句尾的那个调式收束，在这里被放大成了整整 16 小节的对比段；调性没有离开 A 小调，离开的只是 A 段的安静与四小节的呼吸。

## 七、回归准备（m. 51–63）：把循环收紧，再交给音阶

### 笛声与 A7（m. 51–55）

```lyl.play
[title "m. 51-55"]
[staves "solo,{pr-pl},upper,lower"]
[instrument-solo "Flute" "Fl."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \clef "treble" \chords "F–G" ^\markup "笛：下行长线" a''8.\mp\>[ g16]~ g8.[ e16\!]~ e4~ e16[ d8.] \\\ 
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" \ottava #1 <a'' c e a>2\p \arpeggio <b d e b'>2 \arpeggio \\ 
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "treble" <f c' e>2 \arpeggio <g d' f>2 \arpeggio \\\ 
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <f a c>2\p <g b c>2 \\\ 
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <f,, f'>2\p <g g' d'>2 | % 51

\chords "Am" g''2~ g16[ e8.] g4 \\\ 
\staff "1" <c'' e a>2 \arpeggio r2 \\ 
\staff "2" <a' e' g>2 \arpeggio r2 \\\ 
<g' a b>2 <e a>2 \\\ 
<a, a'>1 | % 52

\chords "F–G" a''2\p\< g2\! \\\ 
\staff "1" <a'' c e a>2\pp \arpeggio <b d a'>2 \arpeggio \\ 
\staff "2" <f c' e>2 \arpeggio <g d' f>2 \arpeggio \\\ 
<a' c>2\< <g b c>2\! \\\ 
<f,, f'>2 <g g'>2 | % 53

\chords "A7" ^\markup "C♯ 第一次出现" a''1~ \\\ 
\staff "1" <a'' cs e g>2\p \arpeggio r2 \\ 
\staff "2" <a' e' g>2 \arpeggio r2 \\\ 
<g' a b cs>2 <a b cs e>2~ \\\ 
<a, a' e'>2\< <a e' cs'>2\!~ | % 54

\chords "A7" ^\markup "停在 A7，下一小节到 F" a''2.\mf r4 \\\ 
\staff "1" \ottava #0 r1 \\ 
\staff "2" \clef "bass" r1 \\\ 
<a' b cs e>4.\< <a cs e g>8\ff~ <a cs e g>4\! r4 \\\ 
<a, e' cs'>2.\ff r4 | % 55
```

第 51 小节，十六分音符的律动突然消失。钢琴改为慢速的琶音和弦，弦乐拉长音，上面浮出一条带气息的独奏线（转写谱记为 Flute；听感笔记里说它“气息很清楚、拐弯时微微发虚”）。这条线从 A 开始，经 G、E、D 一路下行，中间带几个小回转：m. 51 是 A–G–G–E–E–D，m. 52 是 G–G–E–G，m. 53 是 A–G，m. 54–55 停在 A 上。

和声仍然是那个循环：m. 51 低音 F 到 G，m. 52 落到 A，m. 53 又是 F 到 G；但 m. 54–55 的 A 变成了 **A7：A–C♯–E–G**。这是全曲 C♯ 的第一次出现。A7 在 A 小调里是“主音上的属七”（也等于 V7/iv），它把耳朵引向 D；可是 m. 56 并没有去 D 小调，而是直接回到 F 大三（F–A–C）。C♯ 这个音在 m. 54–55 扮演的是属七的三音，它想解决的方向是 D，最后却被 F 大三接住；这也是为什么这几秒听起来既紧绷又突然松开。

### ♩=84 与 m. 63 的音阶（m. 56–63）

```lyl.play
[title "m. 56-59"]
[staves "{pr-pl},upper,lower"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 84 \staff "1" \clef "treble" \chords "F–G" ^\markup "♩=84，律动回来" <f a c>16\f[ <f a c>16 <g b>8] <a c>8[ <g b>16 <a c>16]~ <a c>16[ <a c>16 <g b>8] <g c>8[ <g b>8] \\ 
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" <f,, f'>16[ <f f'>16 <f f'>8] <f f'>8[ <f f'>16 <g g'>16]~ <g g'>16[ <g g'>16 <g g'>8] <g g'>8[ <g g'>8] \\\ 
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <c' a'>4\f <b fs'>4 <g d'>2 \\\ 
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <f, c'>4\f <f b>4 g4 <g d'>4 | % 56

\staff "1" \chords "Am" <g' c>16[ <g c>16 <g b>8] <g c>8[ <g b>16 <g c>16]~ <g c>16[ <g b>8 <g c>16] <g d'>8[ e'16 g,16] \\ 
\staff "2" <a, a'>16[ <a a'>16 <a a'>8] <a a'>8[ <a a'>16 <a a'>16]~ <a a'>16[ <a a'>8 <a a'>16] <a a'>8[ <a a'>8] \\\ 
<e e'>2 <a e'>4 <e e'>8[ <e' g>8] \\\ 
<a, e' a>1 | % 57

\staff "1" \chords "F–G" <a' c>16[ <a c>16 <g b>8] <a c>8[ <g b>16 <a c>16]~ <a c>16[ <g b>8 <g b>16] <g c>8[ <g b>8] \\ 
\staff "2" <f,, f'>16[ <f f'>16 <f f'>8] <f f'>8[ <f f'>16 <g g'>16]~ <g g'>16[ <g g'>8 <g g'>16] <g g'>8[ <g g'>8] \\\ 
<c' e>4 <b e>4 <g d'>2 \\\ 
<f, c'>4 <f b>4 <g d'>2 | % 58

\staff "1" \chords "Am" <a' c>16[ <a c>16 <g b>8] <a c>8[ <g b>16 <a c>16]~ <a c>16[ <g b>8 <g b>16] c16[ a16 <b d>8] \\ 
\staff "2" <a, a'>16[ <a a'>16 <a a'>8] <a a'>8[ <a a'>16 <a a'>16]~ <a a'>16[ <a a'>8 <a a'>8] <a a'>8[ <a a'>16] \\\ 
<b' g'>2 <g g'>4. <e e'>8 \\\ 
<a, b'>2 <a g'>4. <a e'>8 | % 59
```

m. 56 速度从 ♩=81 提到 ♩=84，钢琴的十六分音符重新出现，弦乐也回到 F–G–Am 的长音。从 m. 56 到 m. 63，低音是四轮“F–G → A”：m. 56–57、m. 58–59、m. 60–61、m. 62–63。与 B 段相比，这里的和声循环更短（两小节一轮），钢琴的音型更密，弦乐的节奏也更整齐，像把 B 段的动能压缩了一遍再推回来。

m. 63 是全曲唯一一次不用柱式和弦或分解音型、而是用一条连续音阶来推进的地方：右手从 A 开始，以三十二分音符逐级上行三个八度到高音 A，再折返下行，最后落在 F 上；左手在 A 的持续音上依次按出 A 八度、A–E–A、A–C–E、E–G–B 四组和弦。整条跑句只用了 A 自然小调的七个音（A–B–C–D–E–F–G），没有 F♯，也没有 C♯。它没有靠属和弦的张力回到主音，而是靠音区、密度和音阶本身的方向把人声推出来。通常意义上的 retransition 会“站到属和弦上”（standing on the dominant）；这里站的是主音 A 本身，只是把它铺满了三个八度。

## 八、A″（m. 64–79）：先回来的不是主题

### m. 64–67：人声唱的是引子的旋律

```lyl.play
[title "m. 64-67"]
[staves "vocal,{pr-pl},upper,lower"]
[instrument-vocal "Voice" "Vox."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 84 \clef "treble" \chords "Am" ^\markup "人声：引子 m3–6 的旋律" a'2\mf( \grace { c32[ d32] } e2)~ \\\ 
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" \ottava #1 <a'' e' a>8\mf[ <a e'>8] <a e'>8[ <e a>8] <e a>8[ <c e>8] <c e>8[ <e, a>8] \\ 
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" <a,, a'>4 <a' e' a>4 <e' a>4 <c a'>4 \\\ 
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" a'2\mp e2 \\\ 
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <a, a'>2\mf <a e'>4 <a c'>4 | % 64

\chords "D" ^\markup "F♯：引子 m4 的回声" e'4 d8\<([ e8] fs8.[ g16] fs8\![ d8]) \\\ 
\staff "1" <a'' e' a>8[ <a e'>8] <a e'>8[ <e a>8] <e a>8[ <c e>8] <c e>8[ <a c>8] \\ 
\staff "2" <a,, a'>4 e''4 r4 <d fs>4 \\\ 
e4 d8[ e8] fs4 fs8[ d8] \\\ 
<a, a'>2 <d d'>2 | % 65

\chords "Am" c'8([ d8] e2\f) r4 \\\ 
\staff "1" <a'' e' a>8[ <a e'>8] <a e'>8[ <e a>8] <e a>8[ <c e>8] <c e>8[ <e, a>8] \\ 
\staff "2" <a,, a'>4 <e'' a>4 <a, a'>4 <e' a>4 \\\ 
c8[ d8] e2 <e a>4~ \\\ 
<a, c'>4 <a a'>2.~ | % 66

\chords "Am7" ^\markup "G 停在句尾" r2. g''4 \\\ 
\staff "1" <a'' e' a>8\<[ <a e'>8] <a e'>8[ <e a>8] <e a>8[ <c e>8] <a c>8\![ <a c>8] \\ 
\staff "2" <a,, a'>4 <e'' a>4 <e c'>4 <e a>4 \\\ 
<e a>4 <e e'>4 <b' e>4 <g c>4 \\\ 
<a, a'>4 <e' c'>2 <g, g'>4 | % 67
```

第 64 小节，无词人声进入。它唱的第一句是：

> A（长音）— 装饰音 C–D — E（长音）｜E–D–E–F♯–G–F♯–D｜C–D–E｜G

把它和引子 m. 3–6 的钢琴旋律并排放：

> m. 3：A（长音）— 装饰音 C–D — E（长音）  
> m. 4：D–E–F♯–G–F♯–D  
> m. 5：C–D–E  
> m. 6：G

四小节的骨架完全一致，只是 m. 65 把 m. 4 开头第一拍的空休止填成了一个 E。和声也对应：m. 64 是 Am，m. 65 在 A 之后转到 D 大三（F♯ 又回来了），m. 66 是 Am，m. 67 是 Am7。钢琴这时不再弹主题，而是退回伴奏，用八分音符的分解和弦托住人声；弦乐以长音铺底。

这意味着“回归”的第一个四小节并不是主题的回归，而是**引子的回归**。听感笔记里说，最初“最先抓住我的是近处一片清亮的琴声”，等后面的无词人声唱出熟悉的转折，才意识到“原来开头那几句已经回来了”——在人声这里，最先认出的不是 A 段的主题 a，而是引子 m. 3–6 的那条旋律。引子里 m. 1–2 的下行琶音音型没有原样回来；回来的是后面那四小节，而且换成了人的声音。

### m. 68–71：主题 a 的扩展

```lyl.play
[title "m. 68-71"]
[staves "vocal,{pr-pl}"]
[instrument-vocal "Voice" "Vox."]
[instrument-pr-pl "Piano" "Pno."]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 84 \clef "treble" \chords "F" ^\markup "主题 a（m7–10）的扩展" a''4.\f( \tuplet 3/2 { b16[ a16 g16] } a2)~ \\\ 
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" \ottava #1 <a'' e' a>8\f[ <a c>8] <a c>8[ <e a>8] <e a>8[ <c e f>8] <c e>8[ <a c>8] \\ 
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" <f,,, f'>4 <f'' a>4 <f c'>4 <f a>4 | % 68

\chords "G" a''4. g8~ g8[ d8] d4 \\\ 
\staff "1" <a'' e' a>8[ <a e'>8] <a e'>8[ <a d>8] <a d>8[ <g b>8] <g b>8[ <d g>8] \\ 
\staff "2" <g,, g'>4 <d'' g>4 <g b>4 <d g>4 | % 69

\chords "Am" e'2\>~ e4\! r4 \\\ 
\staff "1" <a'' e' a>8\f[ <a e'>8] <a e'>8[ <e a>8] <e a>8[ <c e>8] <c e>8[ <a c>8] \\ 
\staff "2" <a,, a'>4 <a' e'>4 <e' c'>4 <e a>4 | % 70

\chords "Am" \grace { c'32[ b32] } c2 r4 g'8\mp[ e8] \\\ 
\staff "1" <a'' e' a>8[ <a e'>8\>] <a e'>8[ <e a>8] <e a>8[ <c e>8] <c e>8[ <e, a>8\!] \\ 
\staff "2" <a,, a'>4 <e'' a>4 <e c'>4 <e a>4 | % 71
```

第 68 小节，人声唱出 A–B–A–G–A 的转音，这正是 m. 7 主题起句的骨架。低音也回到 F–G–A–A（m. 68–71），和弦是 F–G–Am–Am，与 A 段的 a 句完全相同。变化在于节奏：m. 68 的转音被拉长成「A–B–A–G–A」的宽句，m. 69 改成 A–G–D–D，m. 70 把 E 保持住，m. 71 以 C–G–E 收束。可以把它看作 a 句（m. 7–10）的扩大变奏：和声与起句都认得出来，中间的旋律被重新写宽了。

### m. 72–75：一个新的中间句

```lyl.play
[title "m. 72-75"]
[staves "vocal,{pr-pl}"]
[instrument-vocal "Voice" "Vox."]
[instrument-pr-pl "Piano" "Pno."]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 84 \clef "treble" \chords "Fmaj9" ^\markup "新的中间句" d'2.\mf c4 \\\ 
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" \ottava #0 b''16\mf[ c16 b16 e,16] b'16[ c16 b16 e,16] b'16[ c16 b16 e,16] b'16[ c16 b16 e,16] \\ 
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" f,8[ c'8] f8[ c8] f8[ c8] f8[ c8] | % 72

\chords "Fmaj9(♯11)" ^\markup "人声唱到 F♯" b'4.\<( c8 d4 e8.[ fs16\!])~ \\\ 
\staff "1" b''16\>[ c16 b16 d,16] b'16[ c16 b16 d,16] b'16[ c16 b16 d,16] b'16[ c16 b16\! d,16] \\ 
\staff "2" f,8[ c'8] f8[ c8] f8[ c8] f8[ c8] | % 73

\chords "D" ^\markup "回到 D 大三色彩" fs'4 a2.\f~ \\\ 
\staff "1" a''16[ b16 a16 d,16] a'16[ b16 a16 d,16] a'16[ b16 a16 d,16] a'16[ b16 a16 d,16] \\ 
\staff "2" d,8[ a'8] d8[ a8] d8[ a8] d8[ a8] | % 74

\chords "D(add4)" a''2.\< g4\! \\\ 
\staff "1" a''16\>[ b16 a16 d,16] a'16[ b16 a16 d,16] a'16[ b16 a16 d,16] a'16\mp[ b16 a16\! d,16] \\ 
\staff "2" d,8[ a'8] d8[ a8] d8[ a8] d8[ a8] | % 75
```

第 72 小节，人声从 D 开始，唱 D–C；m. 73 是 B–C–D–E–F♯；m. 74 是 F♯–A；m. 75 是 A–G。低音 m. 72–73 在 F，m. 74 到 D，m. 75 后半低音走 A–B–C 上行。和声是 m. 72–73 的 F 大调叠置（Fmaj9，m. 73 上方出现 F♯），m. 74–75 的 D 大三（D–F♯–A）。

这一句是 A″ 里唯一没有直接对应 A 段原型的地方。它把 b 句的 D 大调色彩（m. 11–14）拿了回来，但旋律是新的，和声节奏也改成“F–F–D–D”，不再像 b 句那样在 D 上停四小节。它在 A″ 里承担的是 b 的角色：在 a 与 a′ 之间插入一个离开主和弦的四小节，只是这一次离开得更短，也更早回到 D 的亮度上。

### m. 76–79：主题 a′ 的扩展

```lyl.play
[title "m. 76-79"]
[staves "vocal,{pr-pl}"]
[instrument-vocal "Voice" "Vox."]
[instrument-pr-pl "Piano" "Pno."]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 84 \clef "treble" \chords "F" ^\markup "主题 a′（m15–18）的扩展" a''4.( \tuplet 3/2 { b16[ a16 g16] } a2)~ \\\ 
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" <f c'>8\f\<[ <e a>8] <e a>8.[ <a, e'>16] <a e'>8.[ <a g'>16] <a g'>8.\![ <a d>16] \\ 
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" <f,,, f'>8[ c''8] f8[ c8] f8[ c8] f,8[ c'8] | % 76

\chords "G" a''8\ff[ g8]~ g2. \\\ 
\staff "1" <a d>8.[ <g b>16] <g b>8.[ <a c>16] <a c>4\ff <b d>4 \\ 
\staff "2" g,,8[ g'16 f'16] d8[ g8] d8[ g8] d8[ g,8] | % 77

\chords "Am" a''1~ \\\ 
\staff "1" e4 g4\> a4 b4\! \\ 
\staff "2" a,,8[ a'8] c8[ e8] a8[ c8] e8[ c8] | % 78

\chords "Am" ^\markup "长音 A" a''2\>~ a4\! r4 \\\ 
\staff "1" c'4\mp\> d4 e4 g4\! \\ 
\staff "2" \clef "treble" a8[ c8] e8[ a8] r8 e8 a,4 | % 79
```

第 76 小节，人声又唱出 A–B–A–G–A 的转音，与 m. 15 的 a′ 起句相同；低音是 F–G–A–A，和弦是 F–G–Am–Am，也与 m. 15–18 相同。不同的是后半句：m. 77 只唱 A–G，m. 78 与 m. 79 把 A 拖成长音。A 段的 a′（m. 15–18）最后旋律停在五音 E 上，是一个开放的收束；A″ 的 a′ 则把旋律停在主音 A 上，形成全曲人声最明确的一次主音到达。

把 m. 64–79 连起来，A″ 的内部是：

> 引子旋律（64–67）→ a（68–71）→ b′（72–75）→ a′（76–79）

也就是 4+4+4+4。它保留了 A 主段的 a–b–a′ 骨架，却在前面加了引子的四小节，并把每一句都拉宽。听感笔记里说，开头第一次听时“句子里到处是犹豫”，到了这里“每个停留都有人托住”——在谱面上，这个“托住”就是人声的长音、弦乐的持续音，以及被拉长到整小节的 A。

## 九、尾声（m. 80–83）：第三音升高

```lyl.play
[title "m. 80-83"]
[staves "{pr-pl}"]
[instrument-pr-pl "Piano" "Pno."]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 84 \staff "1" \clef "treble" \chords "F" ^\markup "尾声：a′ 起句回到钢琴" \grace { c'32[ e32] } a4. \tuplet 3/2 { b16[ a16 g16] } a2 \\ 
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "treble" f,8[ c'8] f8[ a8] c8[ a8] c8[ a8] | % 80

\staff "1" \chords "G" r4 g''4\p c4. g8 \\ 
\staff "2" g8[ d'8] g8[ b8] d4 r4 | % 81

\staff "1" \chords "Am" a''4\> d,4 <c e>4 g'4\! \\ 
\staff "2" a8[ e'8] a4 a8[ e8] r4 | % 82

\staff "1" \chords "A" ^\markup "皮卡第三度：C→C♯" r8. <e' a cs e>16\pp \arpeggio~ <e a cs e>2. \\ 
\staff "2" r8 <a e' a>8 \arpeggio~ <a e' a>2. | % 83
```

第 80 小节，人声与弦乐退去，只剩钢琴。右手又回到 A–C–B–A–G–A 的转音，左手是 F 上的分解和弦（F–C–F–A–C…）；m. 81 低音 G，右手 G–C–G；m. 82 低音 A，右手是 A–D–C–E–G 的 A 小和弦叠置（Am7(add11)）。这四小节相当于把 A 段 a′（m. 15–18）的 F–G–Am 压缩成“F–G–Am–A”。

第 83 小节，最后落下的和弦是 **A–C♯–E**：A 大三。A 小调的主三和弦本来是 A–C–E；这里只把三音 C 升成 C♯，五音 E 与根音 A 不动。按 OMT 的术语，这是小调作品在结尾借用同名大调主和弦的 **皮卡第三度（Picardy third）**，属于调式交替（modal mixture）的一种常见用法。[^mixture]

把 C♯ 放在全曲的升号音里看，会更清楚：

- **G♯ 一次也没有出现。** A 小调的导音从未出现过，所以全曲没有 E 大三的属和弦，也没有 V–i 的完全正格终止。
- **C♯ 只在 m. 54–55 与 m. 83 出现。** 第一次是 A7 的三音（属七，指向 D，却解决到 F），第二次才是主和弦自己的三音。
- **F♯ 出现得最早、也最多。** 它从 m. 4 的 D 大三开始，在 m. 12–14、m. 25–26、m. 30 的笛声、m. 65、m. 73–75 反复回来，是把下属和弦“点亮”的音。

这首曲子的调式色彩因此可以排成一条线：它始终没有升高七音（G♯），而是先升高六音（F♯）来给下属和弦加亮，最后才升高三音（C♯）来给主和弦加暖。最后那个 A 大三并没有把前面的 A 小调抹掉；它只是在最后一下，把主和弦自己的颜色从暗换成暖。听感笔记里说的“顶上亮了一下，颜色比预想的温暖”，以及“它没有把前面的惆怅抹掉”，在谱面上就是这一个 C → C♯ 的动作。

尾声的旋律也值得再看一眼：它不是引子 m. 3–6 的旋律（那已经在 m. 64–67 由人声唱过了），而是 A 段 a′ 的起句（m. 15 的 A–C–B–A–G–A）。所以最后留在钢琴手里的，是全曲主题自己的转音；引子的旋律则已经交给了人声。两条开头就出现的线条，最后各归其位。

## 十、关于这份谱面、版本与听感笔记

**谱面来源。** 本文所用的 `source/lilylet/tymyd-time.lyl` 是根据本地录音（4:08.8）与 `时光MIDI.mid` 整理的转写草稿，速度与节拍按录音校正，并不是官方总谱。钢琴部分主要来自 MIDI；人声（m. 64–79 的无词吟唱）、独奏笛声（m. 29–30 与 m. 51–55）、上下弦乐的分部以及打击乐声部，都是按混音听辨分配的，不能当作原曲配器来引用。m. 64、m. 71 的装饰音与 m. 68、m. 76 的转音带有编辑成分；m. 63 的自由三十二分音符跑句与 m. 83 按录音余响延长的最后和弦，也是为对照录音而写。[^listening]

**听感笔记。** `design.local/tymyd-time/时光-乐句与听觉印象.md` 按录音的呼吸把全曲分成 26 个乐句，并标注了时间与小节号。那些时间点与意象属于主观听感，本文只在定位与描述音色、音量、空间感时引用，不把它们当作曲式或调性判断的依据。笔记中 m. 51–55 的“带气息的高声”，在转写谱里记在独奏 Flute 声部；它听起来像笛或梆笛，具体是哪种乐器，仅凭这份录音无法确定。

**作品背景与署名。** 公开资料里，17173 在 2013 年 8 月 6 日的《开发者爆料之〈天涯明月刀〉民乐音律篇》把《时光》列为“Track 4：时光钢琴曲”，说它最初用于九华新手村剧情中孟家庭院的场景，后来由作曲家把片段延伸为完整乐曲，成为首次技术测试（2013 年 4 月 29 日至 5 月 5 日）时期的官网主题音乐，也是宣传视频意境篇《时光》的主题曲。[^17173a] 2015 年 17173 的音乐点评则把“时光（风之誓言）”描述为钢琴主奏、配以弦乐、梆笛与忽隐忽现的女高音，并提到游戏中的《水榭藏锋（九华白昼）》与《重归九华》是《时光》的变奏。[^17173b]

署名有不同说法。本地转写谱把作曲署为赵鸿飞；笛手屠化冰在 2020 年 B 站视频（BV1p54y1B7FS）的简介里说，这段旋律是 2012 年团队为天刀创作的第一批游戏音乐，“直到腾讯的赵鸿飞老师把这段旋律改编成了一个钢琴曲，取名《时光》”，并署“作曲：田汨”。[^bili] 2014 年的原声碟《天涯明月》在 Bangumi 的条目列了 12 首，第 12 首是《时光》，整张署名包含赵鸿飞；豆瓣的同名条目只列了 11 首，没有《时光》。[^album] 这些说法本文不逐一裁断；可以确定的是，它是一首与《天涯明月刀 OL》早期宣传和九华剧情相关的钢琴曲，而不是 2017 年由 Thomas Parisch 作曲、迪玛希演唱的歌曲《时光·沧海》。[^canghai]

## 参考资料

- 17173：《开发者爆料之〈天涯明月刀〉民乐音律篇》，2013-08-06（存档：`design.local/tymyd-time/sources/17173-2013-08-06-news.html`）。
- 17173：《水墨国风音画一体 〈天涯明月刀〉音乐点评赏析》，2015-07-19（存档：`design.local/tymyd-time/sources/17173-2015-07-19-news.html`）。
- 17173：《〈天涯明月刀〉第一次技术测试告玩家书》，2013-04-18（存档：`design.local/tymyd-time/sources/17173-wuxia-2013-04-18-test.html`）。
- 屠化冰：B 站视频 BV1p54y1B7FS 及简介，2020（<https://www.bilibili.com/video/BV1p54y1B7FS>；存档：`design.local/tymyd-time/sources/bilibili-BV1p54y1B7FS-api.json`）。
- Bangumi：〈天涯明月〉专辑页（<https://bangumi.tv/subject/320470>；存档：`design.local/tymyd-time/sources/bangumi-320470.html`）。
- 豆瓣音乐：〈天涯明月〉专辑页（<https://music.douban.com/subject/26660467/>；存档：`design.local/tymyd-time/sources/douban-26660467.html`）。
- 17173：《天刀最美声音——月吟诗专访》，2014-12-09（存档：`design.local/tymyd-time/sources/sina-2014-12-09.html`）。
- 新浪游戏：《〈天涯明月刀〉原声音乐碟》，2014-10-16（存档：`design.local/tymyd-time/sources/sina-2014-10-16-ost.html`）。
- 新浪娱乐：《〈时光·沧海〉获好莱坞音乐传媒奖最佳游戏原创歌曲》，2017-11-22（存档：`design.local/tymyd-time/sources/sina-ent-2017-11-22.html`）。
- 曲谱网站：〈时光天涯明月刀 OL 钢琴版〉（屠化冰、冯舜贤）（<https://www.qinpu123.com/qiyue/gangqin/590049.html>）。
- 本地资料：`design.local/tymyd-time/README.md`；`design.local/tymyd-time/时光-乐句与听觉印象.md`。

[^listening]: `design.local/tymyd-time/时光-乐句与听觉印象.md`（2026-12-22），按录音分为 26 个听感乐句；文中时间点、小节号与“3:51 前后”等说法均出自该笔记。
[^form]: Brian Jarvis, [Formal Sections in General](https://viva.pressbooks.pub/openmusictheory/chapter/formal-sections-in-general/), *Open Music Theory*, 2nd ed.，核心段（core）、对比段（contrasting）、前缀（prefix）、后缀（suffix）、连接（transition）与回归准备（retransition）的区分。
[^phrase]: John Peterson, [Foundational Concepts for Phrase-Level Forms](https://viva.pressbooks.pub/openmusictheory/chapter/foundational-concepts/) 与 [The Phrase, Archetypes, and Unique Forms](https://viva.pressbooks.pub/openmusictheory/chapter/phrase-archetypes-unique-forms/)，*Open Music Theory*, 2nd ed.；本文的动机、乐句与终止判断以这份转写谱为对象。
[^ternary]: Brian Jarvis, [Ternary Form](https://viva.pressbooks.pub/openmusictheory/chapter/ternary-form/), *Open Music Theory*, 2nd ed.；A 段可以立即重复（written-out 或在反复记号内），B 段的对比可以来自调、调式、织体、节奏、音区、配器等。
[^mixture]: [Modal Mixture](https://viva.pressbooks.pub/openmusictheory/chapter/modal-mixture/), *Open Music Theory*, 2nd ed.，其中 “Picardy Third” 一节把“小调作品以大三主和弦结束”列为调式交替的常见用法。
[^17173a]: 17173 2013-08-06，见参考资料。
[^17173b]: 17173 2015-07-19，见参考资料。
[^bili]: B 站 BV1p54y1B7FS 视频简介，见参考资料。
[^album]: Bangumi 与豆瓣的《天涯明月》条目，见参考资料。
[^canghai]: 新浪娱乐 2017-11-22 与本地 README 的说明；《时光·沧海》与本曲同名但与这首 2013 年前后的钢琴曲不是同一首录音。
