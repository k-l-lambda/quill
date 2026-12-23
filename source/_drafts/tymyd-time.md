---
title: 落在 A 上以后
tags:
  - shiguang
  - tymyd
  - music-analysis
subtitle: 《天涯明月刀 OL》插曲《时光》的钢琴写法与和声
categories:
  - 音乐
  - 音乐分析
date: 2026-12-22 22:30:00
---


在《天涯明月刀 OL》里，第一次听见《时光》的琴声，是在九华。来时一路晴好，过了水榭，天渐渐阴了。等赶到孟家，大雨里满院都是血迹，惨案已经发生了。[^jiuhua]

这段旋律是田汨在 2012 年为《天涯明月刀》写的第一批配乐之一，起初连曲名也没有。后来赵鸿飞把它改编成钢琴曲，取名《时光》。[^tu] 孟家庭院那一小段配乐在开发团队里很受欢迎，扩写成完整的乐曲以后，成了 2013 年首次技术测试时官网的主题音乐，也用在同名宣传片里。游戏中再回九华，还能在《水榭藏锋》的开头和《重归九华》里听见这支曲调的变奏。[^variation]

只听开头，我很容易把那一点清凉的琴声同院子里的雨联系起来。可这首四分多钟的曲子，弹到一半，竟有好长一段快活得很。尤其是两分一刻以后，低处一蹬，上面短短地应一声，接连几下，颇有些得意。很难想象，过不了十几秒钟，就会寂寞到连笛声拐弯时漏出去的一点气都听得清。

把这两段挨在一起弹，原来钢琴换和弦的速度一点也没变：两拍 F，两拍 G，下一小节到 A。刚才低音走到哪儿该蹬一下，这会儿正好在那里轻轻滚开一把琶音。

还有一处更巧。笛声临走，在一个高音 A 上停了七拍。过了一分多钟，无词的吟唱也在同一个 A 上停了七拍。头一次听得我屏住了气，恨不得下一拍赶快到来。第二次却巴不得它再多唱一会儿。

<!-- more -->

下面是我按录音和 MIDI 整理的对照谱。全曲 83 小节，A 小调，4/4 拍。点击 ▶ 可以听全曲，下文的时间按 4 分 09 秒的录音标出。[^score]

{% lilylet "lilylet/tymyd-time.lyl" %}

全曲大致是个三部曲式。去听钢琴，最容易听出各段的分界：先是它独自唱，后来它忙着弹节奏，等开头的旋律再回来，唱的已经另有其人了。

| 段落 | 小节 | 录音起点 | 钢琴与旋律 |
|---|---|---|---|
| 引子 | 1–6 | 0:00 | 钢琴独奏，两个相同的分解和弦引出四小节旋律 |
| 主段 | 7–18 | 0:18 | 三个四小节乐句，首尾两句从同一个转音起唱 |
| 连接与主段变奏 | 19–34 | 0:53 | 八小节连接过后，主段省去中间一句 |
| 中段 | 35–50 | 1:41 | 四小节的低音循环缩成两小节，钢琴从跑句转为和弦跳奏 |
| 回归准备 | 51–63 | 2:28 | 笛声浮出，钢琴重新加入节奏，最后冲上高音区 |
| 再现 | 64–79 | 3:06 | 人声从引子唱起，接着唱主段的三个乐句 |
| 尾声 | 80–83 | 3:52 | 钢琴接过主段的末句 |

## 一、钢琴的尾音

```lyl.play
[title "m. 1-6"]
[staves "{pr-pl}"]
[instrument-pr-pl "Piano" "Pno."]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" ^\markup "两手相向" r4 \chords "Am9" b''8\p[ g8] g8[ e8] e8[ c8] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "treble" a8\pp[ e'8] a8[ c8] e4 r4 | % 1

\staff "1" r4 b''8[ g8\<] g8[ e8] e8[ c8\!] \\
\staff "2" a8[ e'8] a8[ c8] e4 r4 | % 2

\staff "1" ^\markup "旋律从这里开始" a'2 \chords "Am" \grace { c32[ d32] } e2\mp \\
\staff "2" a8[ e'8] a4 r2 | % 3

\staff "1" r4 \chords "D" d'8[ e8] fs8.\>[ g16] fs8[ d8\!] \\
\staff "2" r2 <d fs a>4 \arpeggio r4 | % 4

\staff "1" c'8[ \chords "Am" d8] e2\p r4 \\
\staff "2" a8[ e'8] a4 r2 | % 5

\staff "1" ^\markup "低音先落下" r2. \chords "A5" g''4 \\
\staff "2" \clef "bass" \grace { a,,32 } <a' e'>2.\pp r4 | % 6
```

开头几声，低处很软，高处有一点硬亮的边。我总觉得高处落下来一滴，下面就漾开一圈。分手弹才发觉，左手比右手早动了一拍，等右手从高音 B 落下来，左手已经迎上去了。到第三拍，左手弹到这趟上行的顶点 E，半拍之后，右手就在同一个琴键上接了过去。合起来是一个 Am9，听来却有这样清楚的远近。第二遍弹完，再等那一滴，等来的是一个绵长的 A。才轻巧地带过两个装饰音，旋律就停下来，等下一句。到 0:15，低音忽然沉下去，上面几乎空了三拍。

```lyl.play
[title "m. 7-10"]
[staves "{pr-pl},upper,lower"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" ^\markup "弦乐等到第三拍" \grace { e'32 } <c a'>4.\mp \chords "F" \tuplet 3/2 { b'16[ a16 g16] } a2 \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "treble" f,8[ c'8] f8[ a8] c4 r4 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" r2 <e a>2\pp \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" r2 <f, a>2\pp | % 7

\staff "1" r2 \chords "G" <d' g>4 d4 \\
\staff "2" g8[ d'8] g8[ b8] r2 \\\
<g' a>2\< <g d'>2\! \\\
<g, g'>2 <g b'>2 | % 8

\staff "1" e'4. \chords "Am" <b e>8~ <b e>4 r4 \\
\staff "2" a8[ e'8] a4 r2 \\\
<a' e'>2 <g b>2 \\\
<a, e'>2 <c e>4 d4 | % 9

\staff "1" \grace { c'32[ b32] } c2 r4 g'8[ e8] \\
\staff "2" a8[ e'8] a4 r2 \\\
<a' b>2\mp <a c>4 g4 \\\
<a, e'>2. g'4 | % 10
```

约 0:18，琴声里第一次有了点笑意。高音 A 往上一挑，绕到下面又回到原处。等它绕回来，声音似乎比出发时还饱满了。钢琴做不到让一个已经按下的音再长大，弦乐却可以。弦乐选在第三拍，正好和转了一圈回来的 A 一起起音，藏在琴槌的那一下里。等听出尾音里有一点颤动，钢琴右手早就歇下来了。

这四小节很容易记住。低音从 F 经 G 走到 A，用两小节走完，余下两小节都留给 A 小和弦。旋律有工夫在 E 上歇一歇，再轻轻补一句。**F–G–Am**，在流行音乐里常用来收尾，叫自然小调终止（Aeolian cadence，♭VI–♭VII–i）。[^aeolian] 单听这一句，到了 A，我也就等着琴声慢慢消下去。后来这首曲子最出人意料的几处，都发生在这两小节的余地里。

```lyl.play
[title "m. 11-14"]
[staves "{pr-pl},upper,lower"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" ^\markup "F" d'2 \chords "Dm" r4 r8 <e, c'>8 \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "treble" d,8[ a'8] d8[ e8] f4 r4 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <a' e'>2\< <f a>2\! \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <d,, d'>2\mp <d f'>2 | % 11

\staff "1" ^\markup "句末才有 F♯" <e g b>4.\< <e c'>8 d'4\mf e8.\! \grace { a,32[ d32] } fs16 \\
\staff "2" d,8[ a'8] d2 r4 \\\
<a' e'>1\mf \\\
<d,, a''>1~ | % 12

\staff "1" \ottava #1 r4 \chords "D7" r8 <fs' fs'>8\>~ <fs fs'>8[ <a a'>8]~ <a a'>8[ <d d'>8\!] \\
\staff "2" a8[ d8] fs4 r2 \\\
<a' c>2\p <e c'>2 \\\
<d,, a''>2 <fs fs'>2 | % 13

\staff "1" <fs'' fs'>4\p \chords "D" r4 r4 g,4 \\
\staff "2" d,8[ <a' d fs>8] <d fs>8[ g8] <d g a>8[ a8] d8[ a8] \\\
<fs a>2\< <g a>4 <a d>4\! \\\
<a, d>2 <d a'>2 | % 14
```

约 0:34，钢琴越弹越响，中间的和弦也越来越满，刚听出一点委屈，声音忽然远了，剩下几颗玻璃似的高音。这里低音在 D 上停了很久，先听到的是 D 小和弦。下一小节绕开了决定大小调的三音，右手从 E–G–B 这个和弦往上唱，拖到最后一个十六分音符，才把先前的 F 换成 F♯。偏偏选中这个刚露面的音，停了将近两拍，再移到极高的音区，轻轻弹出一对八度。底下弦乐的 C 还在，和 F♯ 隔着一个三全音；刚才那股酸劲还没过去，最扎耳朵的音，换了个音区，竟这样好听。

```lyl.play
[title "m. 15-18"]
[staves "{pr-pl},upper,lower"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" ^\markup "低八度起步" \grace { c'32[ e32] } a4.\mf \chords "F" \tuplet 3/2 { b16[ a16 g16] } a2 \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" f,,8[ c'8] f8[ a8] c8[ f8] r4 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <a' c>2 <f a>2 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <f,, f'>2\mf <f c''>2 | % 15

\staff "1" r4 \chords "G" g''4 c4.\> g8\! \\
\staff "2" g,8[ d'8] g8[ b8] d8[ g8] r4 \\\
<g' b>2\mf <g d'>2 \\\
<g, g'>1 | % 16

\staff "1" ^\markup "低音停住" a''4 \chords "Am" a,4 b4 d4 \\
\staff "2" a,8[ a'8] c8[ a8] d8[ a8] f'4 \\\
<g' a>2 <a b>4 <f a>4~ \\\
<a, e'>2\> <a a'>2\!~ | % 17

\staff "1" ^\markup "旋律继续下行" c'4\> b4 g4 e4\!\p \\
\staff "2" e8[ a,8] d8[ a8] r8 a8 a4 \\\
<f a>2\> <g a>2\! \\\
<a, a'>1 | % 18
```

再听那个小转弯，下面暖和得多。钢琴左手把起点放低了一个八度，弦乐这回一开头就在。可我觉得这一句里笑意退得也快。右手好容易攀到高音 A，下一拍就掉了整整一个八度。低音已经到家了，上面还要折回来，从 D 一路落到 E。最后这几拍，把弦乐的 F 留在钢琴的 E 上面听一听，再把它拿掉，便知道那一点疲倦从哪里来。

## 二、第二遍，句尾往上走了

```lyl.play
[title "m. 19-26"]
[staves "{pr-pl},upper,lower"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" ^\markup "两拍" <e' b'>8\mp[ \chords "Am" c'8] <e, b'>8[ g8] r8 <a, e'>8 r8 <d, g>8 \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" a,8[ e'8] a8[ e8] c'4 a4 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" a'2\pp r2 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <a, a'>2\pp r2 | % 19

\staff "1" r8 <a e'>4\< r8 <b d>4 <c e>4\! \\
\staff "2" e,4 e8[ a8] r8 e8 a8[ e8] \\\
r2. <a' e'>4\pp~ \\\
r2. a4\pp | % 20

\staff "1" \grace { a32[ c32] } e4\mf \chords "Fmaj7" r8 <a, c>8~ <a c>8[ <e' c'>8] r8 <e' c'>8 \\
\staff "2" f,,8[ c'8] f4 r4 c'4 \\\
<a' e'>4\< <g a>2.\! \\\
<f, a>1~ | % 21

\staff "1" <e' a>4\p r8 <g, c>8~ <g c>4 r4 \\
\staff "2" f,8[ c'8] e2 r4 \\\
<g' c>2.\mp r4 \\\
<f, a>2. r4 | % 22

\staff "1" ^\markup "一拍" <e' b'>16\mp\>[ \chords "Am" c'16 b16 g16] e4\! r8 <b, e>4 <a c>8 \\
\staff "2" a,8[ e'8] a8[ e8] a4 e4 \\\
r1 \\\
r1 | % 23

\staff "1" ^\markup "低音上行" r4 r8 b4\< <a c>8 <b d>8[ <c e>8\!] \\
\staff "2" a,8[ e'8] a4 r8 <a,, a'>8 <b b'>8[ <c c'>8] \\\
r2 <a' e'>4\p\< <c g'>4\! \\\
r4 a,4\mp b4 c4 | % 24

\staff "1" <d fs>4 \chords "D" r8 <d fs d'>8~ <d fs d'>8 <d' d'>4\mf a'8~ \\
\staff "2" <d,, d'>8[ a'8] d4 a'4 a4 \\\
<fs d' a'>2\mf <a d a'>2 \\\
<d,, d'>2 <d a'' c>2~ \chords "D7" | % 25

\staff "1" ^\markup "弦乐留下 F♯ 和 C" a''4 \chords "D7" r4 r4 <c,, g'>4\p \\
\staff "2" d,2. r4 \\\
<a' c>2\> <fs c'>4\!\p r4 \\\
<d,, a'' c>2.\p r4 | % 26
```

从一片朦胧里，钢琴很清楚地问了两次。把 0:53 和 1:05 两处开头接起来听，都是 B–C–B–G，头一次用了两拍，第二次一拍就问完了。省下来的时间，倒像是给了低音。先是低弦一级一级往上走，随后钢琴左手也用八度追上来，一齐落到 D。右手的三度也跟着从 A–C、B–D、C–E 走到 D–F♯。我原以为是最后这一下特别响，仔细听，原来最后一步，上面那个声部多走了半音：要是顺着 A 自然小调把三度平移过去，末尾该是 D–F。低弦又在后半小节添了一个 C。等钢琴高音停了，弦乐里那一对 F♯ 和 C 还在响。

```lyl.play
[title "m. 27-30"]
[staves "solo,{pr-pl},upper,lower"]
[instrument-solo "Flute" "Fl."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \clef "treble" ^\markup "钢琴独奏" r1 \chords "F" \\\
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" \grace { c32[ e32] } a4.\p \tuplet 3/2 { b16[ a16 g16] } a2 \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" f,,8[ c'8] f8 r8 c'8[ f8] c8[ f8] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" r1 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" r1 | % 27

r1 \chords "G" \\\
\staff "1" r2 <d g>8.[ c'16]~ c8[ c'8] \\
\staff "2" g,8[ d'8] g8[ d8] b'8[ d,8] g8[ d8] \\\
r1 \\\
r1 | % 28

^\markup "第三拍笛声进入" r2 \chords "Am" c''2\p \\\
\staff "1" e'4\< r8 <b, e>8~ <b e>8 <b' e>4 <b' f'>8\! \\
\staff "2" a,8[ e'8] a4 a4 e'4 \\\
r2 <b' e>2\pp \\\
r2 a2\pp~ | % 29

b''2\mp\> fs8[ g8\!]~ g8[ c16 d16] \\\
\staff "1" r8 <a'' e'>8~ <a e'>4 r4 <c, g'>4 \\
\staff "2" a2. r4 \\\
<a' e'>2.\< <g c>4\! \\\
a2. g4 | % 30
```

照 D7 的脾气，F♯ 往上找 G，C 往下找 B，就能落到 G 大和弦。这里偏把 F♯ 撤掉，剩下一声很轻的 C–G，随即从 F 上弹起了老调子。弦乐迟迟没来，直到 1:24，钢琴已经弹到原该歇口气的地方，远处才浮起来一缕带气息的高声。刚才没走成的 F♯ 到 G，倒在笛子上轻轻滑过去了。

```lyl.play
[title "m. 31-34"]
[staves "{pr-pl},upper,lower"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" \grace { c'32[ e32] } a4.\mf \chords "Fmaj7" \tuplet 3/2 { b16[ a16 g16] } a2 \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" f,,8[ c'8] f8[ c'8] f8[ c8] f4 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <f a e'>1\mf \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <f,, f'>2\mf <f' a>2 | % 31

\staff "1" r4 \chords "G" <d' g>4 <d c'>4 <d g>4 \\
\staff "2" g,8[ d'8] g8[ d8] b'8[ d,8] g4 \\\
<g' d'>2 <g c>4 <g b>4 \\\
<g, g'>2 <g' c>4 <g b>4 | % 32

\staff "1" <d' g b>4. \chords "G/A" <c e a>8~ \chords "Am" <c e a>4 r4 \\
\staff "2" a,8[ e'8] a4 c8[ e,8] a8[ d8] \\\
<a' d>4 <a e'>2.~ \\\
<a, a'>1~ | % 33

\staff "1" ^\markup "低弦继续上行" e4\mp\< r4 r4 e4\! \\
\staff "2" a,8\<[ e'8] a8[ b8] c8[ e,8] a8[ e8\!] \\\
<a' e'>1 \\\
<a, a'>4\< <b b'>4 <c c'>4 <e e'>4\! | % 34
```

笛声还没飘远，钢琴就又弹了一遍主题的开头。第一遍夹在两句之间、从 D 小和弦转亮的四小节，整个省掉了。更要紧的是收尾。听第 33 小节，A 低音上右手先弹的仍是 G 大三和弦，三个音一道往下，D–G–B 落到 C–E–A，才安稳下来。[^slash] 到这里本来很适合慢慢收轻，右手也确实只剩前后两声 E。可这两声之间，低弦从 A 走过 B、C，直追到 E，越走越响。等不到上一遍那声叹息，细细的沙沙声已经进来了。

## 三、把一句的结尾弹成下一句的开头

```lyl.play
[title "m. 35-38"]
[staves "{pr-pl},upper,lower"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" ^\markup "B 落在强拍" b''16\mf[ \chords "Fmaj7(♯11)" a16 e16 c16] b'16[ a16 e8] <c c'>16[ b'8 e,16] <c c'>16[ b'16 <e, a>16 c16] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" f,,8\mf[ c'8] f8[ c8.] f16[ c8.] f16[ c8] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <a' e'>2\f <f c'>2 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <f, a>2\f <f b>2 | % 35

\staff "1" d''16[ \chords "G" c16 b16 f16] <c d'>16[ \arpeggio c'16 b16 a16] c,16[ d'16 c16 <c, b'>16] <d d'>16[ c'16 b16 d,16] \\
\staff "2" g,8[ d'8] g8[ d8.] g16[ d8] g8[ d8] \\\
<e c'>2\< <f g>4 <g d'>4\! \\\
<g, g' c>2 <g g' d'>2 | % 36

\staff "1" ^\markup "四次相同的下行" e''16[ \chords "Am" d16 a16 e16] e'16[ d16 a16 e16] e'16[ d16 a16 e16] e'16[ d16 a16 e16] \\
\staff "2" a,8[ e'8] a8[ e8] c'8[ e,8] a8[ e8] \\\
<a' e'>1\mf~ \\\
<a, a'>2 <e' b'>2 | % 37

\staff "1" \ottava #1 r16 b'''16[ c16\< b16] g16[ c,16 g'16 b16] g16[ c,16 a16 g16] a16[ b16\! a16 g16] \\
\staff "2" a,8[ e'8] a8[ e8] a8[ e8] a8[ e8] \\\
<a' e'>8[ <c e>8]~ <c e>4. <b d>8~ <b d>4 \\\
<e, a>8[ <e c'>8]~ <e c'>4. <e d'>8~ <e d'>4 | % 38
```

1:41 起，光跟着钢琴走就很愉快。脚下还是四小节一轮的 F–G–Am，右手却一上来就在 F 上敲出一个 B。这个增四度在强拍上一闪，立刻落到和弦里的 A。等到后半小节，低弦索性把 F 和 B 一起拉住，钢琴就在上面反复碰 C 和 B。那股清脆里有一点涩，跑得越快越好听。到了 A，照前面的习惯该喘口气了，右手却把一拍长的下行一连弹了四次。落稳了脚，反而跑开了。

```lyl.play
[title "m. 39-42"]
[staves "{pr-pl},upper,lower"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" c''16\f[ \chords "F" b16 g16\> c,16] c'16[ b16 g16 c,16] c'16[ b16 g16\! c,16] c'16[ b16 g16 c,16] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" f,,8[ c'8] a'8[ c,8] f8[ c8] f8[ c8] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <a' c>2 <f c'>2 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <f, a>2 <f b>2 | % 39

\staff "1" b''16\mf[ \chords "G" a16 e16 b16] b'16[ g16 <d e>16 b16] b'16[ <g a>16 d16 b16] b'16[ <g a>16 d16 b16] \\
\staff "2" g,8[ d'8] g8[ d8] g8[ d8] g8[ d8] \\\
<g' c>4. <g b>8 <b d>2 \\\
<g, g' c>2 <d' g d'>2 | % 40

\staff "1" b''16\<[ \chords "Am" c16 b16 g16] c,16[ <f g>16 b16 c16] b16[ g16 c,16\! g'16] b16[ c16 b16 g16] \\
\staff "2" a,8[ e'8] b'8[ e,8] c'8.[ f16] b8[ e,8] \\\
<e e'>4\< <c' e>2 <b e>8[ <e, e'>8\!] \\\
<a, a'>2 <e' b'>2 | % 41

\staff "1" ^\markup "从第三拍向下" b''16[ c16 b16 g16] c,16[ g'16 b16 c16] b16\f[ a16 g16 f16] e16[ d16 c16 b16] \\
\staff "2" a,8[ e'8] a8[ c8] e8[ a8] e8[ c8] \\\
<e c' e>2\f~ <e c' e>8[ <d d'>8]~ <d d'>8[ <e e'>8] \\\
<e, a c>2~ <e a c>8[ <e a>8]~ <e a>4 | % 42
```

第二轮的终点更难找。快到两分钟，右手又在 B 和 C 之间打转，底下的 A 足足给了它两小节。最后两拍忽然顺着音阶冲下来，一级也不跳，冲过 E，过了 C，还不停，停在 B 上。跟着这趟下行哼，很自然会把下一个 A 也哼出来。

```lyl.play
[title "m. 43-46"]
[staves "{pr-pl},upper,lower"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" a'8.\mp[ \chords "Fmaj7" <a, c e>16] <a c e>8[ <b d>16 <b d>16]~ <b d>16[ <g b>16 <g b>8] <b d>8[ e16 b16] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" f,,8[ c'8] f4 g,8[ \chords "Gmaj9" d'8] r16 g8[ d16] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <a' c e>4.\mf <a d a'>8 <a b fs'>4 <b d>8[ <b e>8] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <f, a c>2\mf <g b d>2 | % 43

\staff "1" ^\markup "B–D 后到 A–C" <b d>16[ <b d>8 <a c>16] \chords "Am" <a c>8[ <b d>16 <b d>16]~ <b d>16[ <c e>16 <c e>8] <g' a>16[ g16 e8] \\
\staff "2" a,16[ e'8.] r4 a8[ e8] a8[ e8] \\\
<e d'>8.[ <a c>16]~ <a c>4~ <a c>16[ <e e'>8.] <g d'>8[ <d d'>8] \\\
<a, a' b>8.[ <e' a c>16]~ <e a c>2 <e a>4 | % 44

\staff "1" c16[ \chords "Fmaj7" c8 <a c>16] <a c>8[ <g b>16 <g b>16]~ <g b>16[ <a c>8 <b d>16] <c e>8[ <b d>8] \\
\staff "2" f,,16[ c'8.] f8[ c8] g8[ \chords "Gmaj7" d'8] g8[ d8] \\\
<a' c e>4. <a c>8 <b d fs>4 <b e>8[ <b d>8] \\\
<f, a c>2 <g b d>2 | % 45

\staff "1" ^\markup "内声上行" <a c e>16\<[ \chords "Am" <a c e>8 <c f>16] <c f>8[ <d e g>16 <e g>16]~ <e g>16[ a16\! g16 a16] <e a>16[ <e a>16 <e a>8] \\
\staff "2" a,8[ e'8] a8[ e8] a8[ e8] r16 a16[ e8] \\\
<e c' e>8.\<[ <f c' f>16]~ <f c' f>8[ <g c g'>8]~ <g c g'>8\!\f[ <a d>8] <a e'>4 \\\
<a, a' c>2 <e' a d>4. <e a e'>8 | % 46
```

那个 A 恰好是新一轮 F 和弦的三音。旋律的落脚和低音的重新出发，碰在了同一拍。从这里起，原先各占一小节的 F 和 G 各分到两拍，A 也只剩一小节。和声走快了一倍，听觉上反倒腾出地方来，能听清后面有一条从容的弦乐旋律了。钢琴把刚才一路冲下来的音区让给了它，自己退到中间弹双音。

试着只弹第 43 小节后半和第 44 小节开头。钢琴在 G 低音上弹 B–D，很寻常。等低音升到 A，右手又按了两下 B–D，这时同一对音成了九度和十一度，直到第一拍的最后一个十六分音符才一起松到 A–C。与此同时，弦乐也从 B、D 往 A、C 收。**低音准时到了，和弦里最让人放心的那一对音却晚了大半拍。** 再过两小节，钢琴干脆一到 A 就给出完整的 A 小三和弦，随即让上面的 E 顺着 F、G 唱到 A。两次落脚离得这么近，一次往里收，一次往外舒展。

```lyl.play
[title "m. 47-50"]
[staves "{pr-pl},upper,lower"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" ^\markup "右手守住 E" <e c'>16\mf[ \chords "Fmaj7" <e c'>16 <e g b>8] <e c'>16[ <e c'>16 <e g b>8] <e c'>8[ <e g b>16 <e c'>8] <e g b>8[ <e c'>16] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" <f,, f'>16[ <f f'>16 <f f'>8] <f f'>16[ <f f'>16 <f f'>8] <g g'>8[ \chords "G" <g g'>16 <g g'>8] <g g'>8[ <g g'>16] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <a' e'>16\mf r8. <a e'>16 r8. <c f>16 r8. <c f>16 r8. \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" f,16\mp r8. f16 r8. g16 r8. g16 r8. | % 47

\staff "1" <e c'>8[ \chords "Am7" <e g b>8] <e c'>8[ <e g b>16 <e c'>16]~ <e c'>16[ <e g b>8 <e g c>16] <e g d'>8[ <e c'>8] \\
\staff "2" <a, a'>8[ <a a'>8] <a a'>8[ <a a'>16 <a a'>16]~ <a a'>16[ <a a'>8.] <a a'>8[ <a a'>8] \\\
<c' g'>16 r8. <c g'>16 r8. <c g'>16 r8. <c g'>16 r8. \\\
a16 r8. a16 r8. a16 r8. a16 r8. | % 48

\staff "1" <e c'>16\<[ \chords "F" <e c'>16 <e g b>8] <e c'>16[ <e c'>16 <e g b>8] <e c'>8[ <e g b>16 <e c'>8\!] <e g b>8[ <e c'>16] \\
\staff "2" <f,, f'>16[ <f f'>16 <f f'>8] <f f'>16[ <f f'>16 <f f'>8] <g g'>8[ \chords "G" <g g'>16 <g g'>8] <g g'>8[ <g g'>16] \\\
<c' a'>16 r8. <c a'>16 r8. <d b'>16 r8. <d b'>16 r8. \\\
f,16 r8. f16 r8. g16 r8. g16 r8. | % 49

\staff "1" ^\markup "末尾停在 D" <e c'>8[ \chords "Am" <e g b>8] <e c'>8[ <e g b>16 <e c'>16]~ <e c'>16[ <e g b>8\f <e c'>16] <e c'>8[ <e d'>8] \\
\staff "2" <a, a'>8[ <a a'>8] <a a'>8[ <a a'>16 <a a'>16]~ <a a'>16[ <a a'>8 <a a'>16] <a a'>8[ <a a'>8] \\\
<c' c'>16 r8. <c c'>16 r8. <c c'>16 r8. <c c'>16\f r8. \\\
a16 r8. a16 r8. a16 r8. a16 r8. | % 50
```

2:16，全曲最俏皮的几秒。听着像两只手抢着接话，单听钢琴，两手居然打得很齐。左手一串八度，右手每一下都有 E，顶上大半时候只在 C、B 之间换。把那些重复音省去，听右手的 E–G–B：放在 F 低音上，E 是大七度，B 是增四度，两个最亮的音挤在一块儿；到了 G，G–B 一下子有了根，E 还悬在六度上；到了 A，同一把 E 小三和弦又成了 Am9 的上面三音，顶上的 B 只消回到 C，小调的三音就出来了。手几乎不用挪，耳朵却一直追着那半音跑。

再加回弦乐，就听出那一点错落是怎么来的了。弦乐每拍只在开头点一下，钢琴偏把好些重音放在拍子中间，有时还从前一拍末尾连过来。两边一错开，中间就漏出很小的空隙。第 48 小节末尾，右手还从 D 收回 C；第 50 小节把最后两个音的先后颠倒了，往上一挑，停在 D。再落下来，两只手一下子都张开了。

## 四、两次琶音，两个去处

```lyl.play
[title "m. 51-52"]
[staves "solo,{pr-pl},upper,lower"]
[instrument-solo "Flute" "Fl."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \clef "treble" a''8.\mp\>[ \chords "Fmaj7" g16]~ g8.[ e16\!]~ e4~ e16[ d8.] \\\
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" \ottava #1 <a'' c e a>2\p \arpeggio <b d e b'>2 \arpeggio \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "treble" <f c' e>2 \arpeggio <g d' f>2 \arpeggio \chords "G7(add13)" \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <f a c>2\p <g b c>2 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <f,, f'>2\p <g g' d'>2 | % 51

^\markup "笛声停在七音" g''2~ \chords "Am7" g16[ e8.] g4 \\\
\staff "1" <c'' e a>2 \arpeggio r2 \\
\staff "2" <a' e' g>2 \arpeggio r2 \\\
<g' a b>2 <e a>2 \\\
<a, a'>1 | % 52
```

2:28，那一片亮声散开以后，笛声近得有些单薄。这里最容易听错的是速度。试着接着刚才的拍子数，钢琴照旧在第一、第三拍换和弦，下一小节第一拍到 A。刚才十来下蹦跳，现在只用手指从低向高拂过两次，拍子之间的时间，全让给了笛声。

钢琴的三把和弦值得慢慢弹一遍。第一把，左手 F–C–E，右手是 A 小三和弦，合起来是 **Fmaj7**。第二把，左手三个音各上行一级，到了 G–D–F，右手的 A、C 也跟着升到 B、D，唯独 E 不动。刚才 F 和弦的大七音，如今挂在 G7 上方，成了十三音。新来的 F 和旧的 E 分在两手，隔得那么远，仍听得出它们相差半音的那一点不和。第三把，左手又整齐地上行到 A–E–G，右手的 B 进到 C，两个手合成 **Am7**。钢琴到这里就歇了，笛子却偏停在这个七音 G 上，往 E 落了一下，又折回 G。脚下的弹力没了，那一点不安还留在气息里。

```lyl.play
[title "m. 53-55"]
[staves "solo,{pr-pl},upper,lower"]
[instrument-solo "Flute" "Fl."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \clef "treble" a''2\p\< \chords "Fmaj7" g2\! \\\
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" \ottava #1 <a'' c e a>2\pp \arpeggio <b d a'>2 \arpeggio \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "treble" <f c' e>2 \arpeggio <g d' f>2 \arpeggio \chords "G9" \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <a' c>2\< <g b c>2\! \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <f,, f'>2 <g g'>2 | % 53

^\markup "这次是 C♯" a''1~ \chords "A7" \\\
\staff "1" <a'' cs e g>2\p \arpeggio r2 \\
\staff "2" <a' e' g>2 \arpeggio r2 \\\
<g' a b cs>2 <a b cs e>2~ \\\
<a, a' e'>2\< <a e' cs'>2\!~ | % 54

^\markup "第四拍撤去长音" a''2.\mf r4 \\\
\staff "1" \ottava #0 r1 \\
\staff "2" \clef "bass" r1 \\\
<a' b cs e>4.\< <a cs e g>8\ff~ <a cs e g>4\! r4 \\\
<a, e' cs'>2.\ff r4 | % 55
```

第二遍，左手一个音也没改。右手在 G 上却先换了颜色：拿走原先留着的 E，最高音换成 A，合起来是 **G9**。笛子正从 A 落到 G，钢琴却把那个 A 留在上面。等到了下一小节，笛声果然回到 A，钢琴左手也照旧弹 A–E–G，右手却在里面放了一个 C♯。这一次落到的是 **A7**。

把左右手的距离收近，右手只挑出一条线，两遍连起来弹。下面是这四小节的和声缩谱，拿掉了琶音、重复音和其余声部，听听两次从 B 到下一个音，各走了多远。

```lyl.play
[title "m. 51-54"]
[staves "{pr-pl}"]
[instrument-pr-pl "Piano" "Pno."]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" a'2\mp \chords "Fmaj7" b2 \chords "G7" \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" <f, c' e>2 <g d' f>2 | % 51

\staff "1" ^\markup "半音" c'2 \chords "Am7" r2 \\
\staff "2" <a e' g>2 r2 | % 52

\staff "1" a'2 \chords "Fmaj7" b2 \chords "G7" \\
\staff "2" <f, c' e>2 <g d' f>2 | % 53

\staff "1" ^\markup "全音" cs'2 \chords "A7" r2 \\
\staff "2" <a e' g>2 r2 | % 54
```

第一遍，左手最上面的 F 往上走一个全音到 G，右手的 B 只往上走半音到 C。两音之间的增四度收成了纯四度。第二遍，B 到 C♯ 也走了一个全音，**三全音原封不动地搬高了一级**。这就是我觉得第二遍格外揪心的地方。前面那么多次从 G 走到 A，早就把耳朵教会了，到这里可以松一口气。偏偏这一次，连最紧的两个音也跟了过来。

到 2:41，钢琴已经不弹了，弦乐却还在替它改动这个和弦。中间一度只剩 A、B、C♯、E，挨得很近；临停前又把 B 换走，让 G 和 C♯ 重新碰在一起，猛地推到最响。这是笛声最后的七拍，守着同一个 A。越是听得见那一线声音不动，越觉得底下坐立不安。第四拍，长音齐齐断掉，只留下一声很轻的金属响。

## 五、最响的地方，钢琴往下走

```lyl.play
[title "m. 56-59"]
[staves "{pr-pl},upper,lower"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 84 \staff "1" \clef "treble" ^\markup "左手抢先" <f a c>16\f[ \chords "F" <f a c>16 <g b>8] <a c>8[ <g b>16 <a c>16]~ <a c>16[ <a c>16 <g b>8] <g c>8[ <g b>8] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" <f,, f'>16[ <f f'>16 <f f'>8] <f f'>8[ <f f'>16 <g g'>16]~ \chords "G" <g g'>16[ <g g'>16 <g g'>8] <g g'>8[ <g g'>8] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <c' a'>4\f <b fs'>4 <g d'>2 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <f, c'>4\f <f b>4 g4 <g d'>4 | % 56

\staff "1" <g' c>16[ \chords "Am7" <g c>16 <g b>8] <g c>8[ <g b>16 <g c>16]~ <g c>16[ <g b>8 <g c>16] <g d'>8[ e'16 g,16] \\
\staff "2" <a, a'>16[ <a a'>16 <a a'>8] <a a'>8[ <a a'>16 <a a'>16]~ <a a'>16[ <a a'>8 <a a'>16] <a a'>8[ <a a'>8] \\\
<e e'>2 <a e'>4 <e e'>8[ <e' g>8] \\\
<a, e' a>1 | % 57

\staff "1" <a' c>16[ \chords "F" <a c>16 <g b>8] <a c>8[ <g b>16 <a c>16]~ <a c>16[ <g b>8 <g b>16] <g c>8[ <g b>8] \\
\staff "2" <f,, f'>16[ <f f'>16 <f f'>8] <f f'>8[ <f f'>16 <g g'>16]~ \chords "G" <g g'>16[ <g g'>8 <g g'>16] <g g'>8[ <g g'>8] \\\
<c' e>4 <b e>4 <g d'>2 \\\
<f, c'>4 <f b>4 <g d'>2 | % 58

\staff "1" <a' c>16[ \chords "Am" <a c>16 <g b>8] <a c>8[ <g b>16 <a c>16]~ <a c>16[ <g b>8 <g b>16] c16[ a16 <b d>8] \\
\staff "2" <a, a'>16[ <a a'>16 <a a'>8] <a a'>8[ <a a'>16 <a a'>16]~ <a a'>16[ <a a'>8 <a a'>8] <a a'>8[ <a a'>16] \\\
<b' g'>2 <g g'>4. <e e'>8 \\\
<a, b'>2 <a g'>4. <a e'>8 | % 59
```

2:43，第一下砸得真痛快。A7 后面很容易接 D 小和弦，让 C♯ 上行到 D，G 落到 F。这里停了一拍，钢琴重重按下的却是 **F–A–C**。A 还在，C♯ 反向退回 C，E 往上挨到 F。两个半音一合，已经回到了那串跳音的开头。紧接着，左手的 G 还抢在第三拍前一个十六分音符就进来，右手却把 A–C 连过拍点，稍后才换成 G–B。速度只从每分钟 81 拍提到 84 拍，迈出去的劲头倒像快了一大截。

```lyl.play
[title "m. 60-62"]
[staves "{pr-pl},upper,lower"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 84 \staff "1" \clef "treble" \ottava #1 e''16\mf[ \chords "Fmaj7" <b c>16 g16 <d e>16] e'16[ c16 a16 d,16] d'16[ b16 <f g>16 d16] d'16[ b16 g16 d16] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" f,4 f'4 g,4 \chords "G" <g d' g>4 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <f c' a'>4\mf <f b f'>4 <g d' g>2 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <f, c'>4 <f b>4 g4 <g d'>4 | % 60

\staff "1" c''16\<[ \chords "Am" b16 a16 d,16] a'16[ b16 c16 d16] e16[ f16 g16 f16] e16\![ d16 c32 b32 a16] \\
\staff "2" \clef "treble" <a e' a>4 <e' a>4 a,4 <e' a>4 \\\
<e a e'>4 <e d' e>4 <a e'>4. <b g'>8 \\\
<a, a'>2.~ <a a'>8[ <a b'>8] | % 61

\staff "1" e''16[ \chords "Fmaj7" c16 <a b>16 e16] e'16[ c16 a16 e16] d'16[ b16 g16\f d16] d'16[ b16 g16 d16] \\
\staff "2" f,4 <c' f>4 g4 \chords "G" <d' g>4 \\\
<f c' a'>4.\< <f d' a'>8 <g c g'>4. <g b g'>8\! \\\
<f, c'>4. <f d'>8 <g c>4. <g b>8 | % 62
```

快到三分钟，鼓声几乎抢到前面，高处的琴音仍然颗颗分明。两次从 F 走到 G，听第二次尤其清楚。第 62 小节前半，钢琴右手把 A 小三和弦拆开，配上左手的 F，是刚才笛声底下那把 Fmaj7。后半，右手整把往下挪，弹成 G 大三和弦，左手却往上走到 G。两手已经合拢，弦乐还按着 C，直到最后一个八分音符才让给 B。一个 G 和弦，钢琴早早就把三音 B 弹给你听，弦乐偏偏要等到最后才肯认它。

```lyl.play
[title "m. 63-64"]
[staves "vocal,{pr-pl},upper,lower"]
[instrument-vocal "Voice" "Vox."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 84 \clef "treble" ^\markup "听左手的四拍" r1 \\\
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" \ottava #1 a'32\mp\<[ b32 c32 d32 e32 f32 g32 a32] b32[ c32 d32 e32 f32 g32 a32\!\f b32] c32[ d32 e32 f32 g32 a32\> g32 f32] e32[ d32 c32 b32 a32 g32 f32 f32\!\mf] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" <a,, a'>4 <a' e' a>4 <a' c e>4 <e' g b>4 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <a' d a'>4 <a e' a>4 <c e a>4 <g b a'>4\f \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <a, a'>4 <e' c'>4 <e d'>4 <g d'>4 | % 63

^\markup "引子的旋律" a'2\mf( \chords "Am" \grace { c32[ d32] } e2) \\\
\staff "1" <a'' e' a>8\mf[ <a e'>8] <a e'>8[ <e a>8] <e a>8[ <c e>8] <c e>8[ <e, a>8] \\
\staff "2" <a,, a'>4 <a' e' a>4 <e' a>4 <c a'>4 \\\
a'2\mp e2 \\\
<a, a'>2\mf <a e'>4 <a c'>4 | % 64
```

3:03，右手一卷而上，到了顶端，已经听不清一颗颗音的边界。把这道闪光遮住，单听左手，另有一趟很有力的上行：从很低的 A 八度起身，第二拍撑开五度和八度，第三拍才把 C 补进去，第四拍整个翻到 E–G–B。右手已经在往下掉了，左手却还在往上举。底下的弦乐此刻落到 G，添上 D。于是下一小节最低的 A 再度响起时，短短一拍里又走了一次 G 到 A。刚才挤在高处的声音一下让出好大的地方。

```lyl.play
[title "m. 64-67"]
[staves "vocal,{pr-pl},upper,lower"]
[instrument-vocal "Voice" "Vox."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 84 \clef "treble" ^\markup "引子的旋律" a'2\mf( \chords "Am" \grace { c32[ d32] } e2)~ \\\
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" \ottava #1 <a'' e' a>8\mf[ <a e'>8] <a e'>8[ <e a>8] <e a>8[ <c e>8] <c e>8[ <e, a>8] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" <a,, a'>4 <a' e' a>4 <e' a>4 <c a'>4 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" a'2\mp e2 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <a, a'>2\mf <a e'>4 <a c'>4 | % 64

e'4 \chords "Am" d8\<([ e8] fs8.[ g16] fs8\![ d8]) \\\
\staff "1" <a'' e' a>8[ <a e'>8] <a e'>8[ <e a>8] <e a>8[ <c e>8] <c e>8[ <a c>8] \\
\staff "2" <a,, a'>4 e''4 r4 <d fs>4 \\\
e4 d8[ e8] fs4 fs8[ d8] \\\
<a, a'>2 <d d'>2 \chords "D7" | % 65

c'8([ \chords "Am" d8] e2\f) r4 \\\
\staff "1" <a'' e' a>8[ <a e'>8] <a e'>8[ <e a>8] <e a>8[ <c e>8] <c e>8[ <e, a>8] \\
\staff "2" <a,, a'>4 <e'' a>4 <a, a'>4 <e' a>4 \\\
c8[ d8] e2 <e a>4~ \\\
<a, c'>4 <a a'>2.~ | % 66

r2. g''4 \\\
\staff "1" <a'' e' a>8\<[ <a e'>8] <a e'>8[ <e a>8] <e a>8[ <c e>8] <a c>8\![ <a c>8] \\
\staff "2" <a,, a'>4 <e'' a>4 <e c'>4 <e a>4 \\\
<e a>4 <e e'>4 <b' e>4 <g c>4 \\\
<a, a'>4 <e' c'>2 <g, g'>4 | % 67
```

我认出开头的旋律，往往要晚一小节。3:06 最先抓住耳朵的是近处一大片清亮的琴音，等稍远处的吟唱绕过 F♯，才听出它唱的是引子的后四小节。先前那个 E 弹完，钢琴得空一拍才接着说。现在人声一口气把 E 拖过了小节线。钢琴的用处也变了：刚才费力爬上去的高度，它现在每小节从头顶上往下走一趟。

听第二趟。人声和低弦半途转到 D，钢琴右手却几乎照抄第一趟，仍从 A、E 往下拆，到第四拍照样带出 C。第一趟这个 C 让人听清是 A 小调；第二趟左手恰好在它底下按了 D–F♯，同一个 C 成了 D7 的七音。再往下，人声也唱到 C，低音回到 A，刚才绷紧的音又软了下来。引子里只有一闪而过的一把 D 大三和弦，这回多出来的牵挂，来自钢琴坚持把原来那趟伴奏弹完。

```lyl.play
[title "m. 68-71"]
[staves "vocal,{pr-pl},upper,lower"]
[instrument-vocal "Voice" "Vox."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 84 \clef "treble" ^\markup "A 延入下一小节" a''4.\f( \chords "F" \tuplet 3/2 { b16[ a16 g16] } a2)~ \\\
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" \ottava #1 <a'' e' a>8\f[ <a c>8] <a c>8[ <e a>8] <e a>8[ <c e f>8] <c e>8[ <a c>8] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" <f,,, f'>4 <f'' a>4 <f c'>4 <f a>4 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <f a>2\mf <a e'>4 <a c>4 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <f,, c''>2\f <f' c'>2 | % 68

^\markup "人声先落到 G" a''4. \chords "G" g8~ g8[ d8] d4 \\\
\staff "1" <a'' e' a>8[ <a e'>8] <a e'>8[ <a d>8] <a d>8[ <g b>8] <g b>8[ <d g>8] \\
\staff "2" <g,, g'>4 <d'' g>4 <g b>4 <d g>4 \\\
<a' d>4. g8~ g8[ g8] <g b>4 \\\
<g, g' d'>4. <g g' c>8~ <g g' c>8 <g g' d'>4. | % 69

e'2\>~ \chords "Am" e4\! r4 \\\
\staff "1" <a'' e' a>8\f[ <a e'>8] <a e'>8[ <e a>8] <e a>8[ <c e>8] <c e>8[ <a c>8] \\
\staff "2" <a,, a'>4 <a' e'>4 <e' c'>4 <e a>4 \\\
e4. a8 <e c'>2 \\\
<a, e'>4. <a a'>8 <e' c'>2 | % 70

^\markup "弦乐短暂转向 D" \grace { c'32[ b32] } c2 r4 g'8\mp[ e8] \\\
\staff "1" <a'' e' a>8[ <a e'>8\>] <a e'>8[ <e a>8] <e a>8[ <c e>8] <c e>8[ <e, a>8\!] \\
\staff "2" <a,, a'>4 <e'' a>4 <e c'>4 <e a>4 \\\
<a' c>4 <b fs' a>4 <c g'>4 g8[ e8] \\\
<a, c'>4 <d b' d>4 <c c'>4 <e c'>4 | % 71
```

到了 3:17，那个带笑的小转弯终于唱出来了。这里我最喜欢听人声和钢琴怎样先后放掉一个 A。低音从 F 换到 G，人声的 A 却从前一小节连过来，成了 G 上方的九度，拖到第二拍后半才叹下来，落到 G。钢琴右手还舍不得走，从 A–E 换成 A–D，又弹一次 A–D，到第三拍后半才落到 G–B。[^delay] 这样，一声叹息有了两层，隔着整整一拍。等到下一小节，人声安安稳稳唱着 E，钢琴又可以从高处慢慢落下来了。

句尾还有一处很小的波折。听第 71 小节的第二拍，歌声只管拖着 C，钢琴也还在弹 A 和 E。要是只听钢琴和人声，当然还是 Am。可这一拍低弦绕到 D，上面又添了 F♯，原来安安稳稳的 C 忽然成了 D7 的七音。只过一拍，弦乐里 B 向上挪到 C，F♯ 也向上挪到 G，两个半音同时松开，低音却反向退到 C。这一来一回，歌声根本不用使劲，单是把一个音唱足两拍，里面就有了一次起伏。

## 六、最后一口气有多长

```lyl.play
[title "m. 72-75"]
[staves "vocal,{pr-pl},upper,lower"]
[instrument-vocal "Voice" "Vox."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 84 \clef "treble" ^\markup "F 上的 B" d'2.\mf c4 \\\
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" b''16\mf[ c16 b16 e,16] b'16[ c16 b16 e,16] b'16[ c16 b16 e,16] b'16[ c16 b16 e,16] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" f,8[ c'8] f8[ c8] f8[ c8] f8[ c8] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" d2.\mp c4 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <f,, f'>2.\mf f'4 | % 72

^\markup "低弦 F 到 E" b'4.\<( c8 d4 e8.[ fs16\!])~ \\\
\staff "1" b''16\>[ c16 b16 d,16] b'16[ c16 b16 d,16] b'16[ c16 b16 d,16] b'16[ c16 b16\! d,16] \\
\staff "2" f,8[ c'8] f8[ c8] f8[ c8] f8[ c8] \\\
b4. c8 d4 e8.[ fs16]~ \\\
<f,, f'>2 <f' c'>4 <e c'>4 | % 73

^\markup "F♯ 成了三音" fs'4 \chords "D" a2.\f~ \\\
\staff "1" a''16[ b16 a16 d,16] a'16[ b16 a16 d,16] a'16[ b16 a16 d,16] a'16[ b16 a16 d,16] \\
\staff "2" d,8[ a'8] d8[ a8] d8[ a8] d8[ a8] \\\
fs4 <fs a fs'>2.\mf~ \\\
<d, d'>4 <d a' d>2.~ | % 74

^\markup "弦乐内声 C 到 B" a''2.\< g4\! \\\
\staff "1" a''16\>[ b16 a16 d,16] a'16[ b16 a16 d,16] a'16[ b16 a16 d,16] a'16\mp[ b16 a16\! d,16] \\
\staff "2" d,8[ a'8] d8[ a8] d8[ a8] d8[ a8] \\\
<fs a fs'>4 <fs c' fs>4 <fs b fs'>4 <g c>4 \\\
<d, a' d>2 <a b'>8[ <b c'>8] <c c'>4 | % 75
```

3:29 左右，声音忽然柔下来，有点像刚才只剩笛声的那一阵。钢琴把两手收细，左手只在 F 和 C 之间来回，右手每一拍都从 B 绕到 C，再回到 B。刚才那一碰就过去的增四度，这里一连磨了八遍。人声从 D 慢慢退到 C，又退到 B，恰好停在钢琴一直不肯放过的那个音上。唱到这里，竟有点舍不得它往前走。

再听这一句怎样转亮。钢琴右手每拍最后那个不起眼的音，先从 E 换成 D，整整一小节等在那里。临近小节线，低弦从 F 退到 E，人声却从 E 抢先迈上 F♯。[^delay] 等下一拍低音再退到 D，那个尖尖的 F♯ 一动也不用动，已经是 D 大三和弦的三音了。钢琴这才把 B–C–B 换成 A–B–A。第一次听钢琴弹中间那句，是低音 D 等着 F 变成 F♯；这里轮到 F♯ 等低音来接它。只等了一个十六分音符。

```lyl.play
[title "m. 76-77"]
[staves "vocal,{pr-pl},upper,lower"]
[instrument-vocal "Voice" "Vox."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 84 \clef "treble" a''4.( \chords "F" \tuplet 3/2 { b16[ a16 g16] } a2)~ \\\
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" <f c'>8\f\<[ <e a>8] <e a>8.[ <a, e'>16] <a e'>8.[ <a g'>16] <a g'>8.\![ <a d>16] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" <f,,, f'>8[ c''8] f8[ c8] f8[ c8] f,8[ c'8] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <f a>2\< <a c e>4 <a c>4\! \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <f,, c' c'>2\f <f f' a>2 | % 76

^\markup "听钢琴的三度" a''8\ff[ \chords "G" g8]~ g2. \\\
\staff "1" <a d>8.[ <g b>16] <g b>8.[ <a c>16] <a c>4\ff <b d>4 \\
\staff "2" g,,8[ g'16 f'16] d8[ g8] d8[ g8] d8[ g,8] \\\
a'4\f g4 <g c>2 \\\
<g, a'>4 <g g'>4 <g g' c>2 | % 77
```

3:40，钢琴右手一下从高处落到人声下面。这一回，先别跟着歌声走，听右手较低的那个声部。开头按过 F、E，就在 A 上钉住了。上面换着弹 E、G、D，底下左手还在来回弹 F 和 C。于是，同一个 F 大三和弦里，先多了大七度，接着多了九度，临过小节线又多了六度。最后这一下 A–D 尤其巧，只占一个十六分音符，换了低音还要再按一次。D 刚才是 F 上方的六度，现在正好是 G 的五音，倒是一直很稳的 A 变成了需要往下落的九度。

全曲唱得最开的地方，歌声反倒先软下来。3:43 左右，又是 A 拖过小节线，落在 G 低音上。这一遍人声只等了半拍就滑到 G，钢琴里的 A–D 又迟一个十六分音符才落到 G–B。照说已经可以歇了，偏从这一对三度开始，钢琴一步一步往上推，**G–B、A–C、B–D**。人声已经不动，弦乐把中间的 C 拉到小节末尾，连最后那一下 B–D 也没能让 C 消失。很少有这样畅快又这样酸楚的几拍。耳朵跟着琴声使劲，心里却一直听得见刚才那一声往下的叹息。

```lyl.play
[title "m. 78-79"]
[staves "vocal,{pr-pl},upper,lower"]
[instrument-vocal "Voice" "Vox."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 84 \clef "treble" ^\markup "人声停在 A" a''1~ \chords "Am" \\\
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" e4 g4\> a4 b4\! \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" a,,8[ a'8] c8[ e8] a8[ c8] e8[ c8] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <e a>2 <a c>2 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <a, e' a>2\> <a e' c'>2\! | % 78

^\markup "钢琴继续上行" a''2\>~ a4\! r4 \\\
\staff "1" c'4\mp\> d4 e4 g4\! \\
\staff "2" \clef "treble" a8[ c8] e8[ a8] r8 e8 a,4 \\\
<a' c>4\> <a d>4 <a e'>4 a4\! \\\
<a, a' e'>1 | % 79
```

3:46，终于到了 A。又是七拍。把这七拍和笛声的最后七拍放在一起听，两次都是从 G 走到 A，过了两小节，又听见钢琴从 F 起头。差别就在这两小节里。笛声底下，钢琴只响了两拍，把 C♯ 和 G 留给弦乐，等着听它们要往哪儿去。这一回，左手从最低的 A 攀上来，第一个碰到的三音便是 C。等右手再弹到 G，下面的小三和弦早已铺开，G 到 A 只剩一步，钢琴自己就唱过去了。

这条新旋律从前面那对三度里的 D 接到 E，往后便一拍一个音往上走。最妙的是走到 B，恰好用完一小节；越过小节线就到了 C，弦乐早把 C 预备好了，在这儿和钢琴会合，陪着它走 D、走 E。钢琴弹到最后一个 G 的时候，人声刚好收住。我听着总觉得有一个人留在原地，另一个渐渐走远了。可真等到只剩一个声音，才发觉留下来的是离我越来越近的那架琴。

```lyl.play
[title "m. 80-83"]
[staves "{pr-pl},upper,lower"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 84 \staff "1" \clef "treble" ^\markup "弦乐还在" \grace { c'32[ e32] } a4. \chords "F/A" \tuplet 3/2 { b16[ a16 g16] } a2 \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "treble" f,8[ c'8] f8[ a8] c8[ a8] c8[ a8] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <a' a'>4.\pp r8 r2 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <a, a'>4\pp r2. | % 80

\staff "1" r4 \chords "G" g''4\p c4. g8 \\
\staff "2" g8[ d'8] g8[ b8] d4 r4 \\\
r1 \\\
r1 | % 81

\staff "1" ^\markup "C 还是本位音" a''4\> \chords "Am" d,4 <c e>4 g'4\! \\
\staff "2" a8[ e'8] a4 a8[ e8] r4 \\\
r1 \\\
r1 | % 82

\staff "1" ^\markup "C♯" r8. <e' a cs e>16\pp \arpeggio~ \chords "A" <e a cs e>2. \\
\staff "2" r8 <a e' a>8 \arpeggio~ <a e' a>2. \\\
r1 \\\
r1 | % 83
```

3:51 过后，钢琴从那个 G 接到 A，又转了一回小弯。弦乐还剩极轻的 A，低处只留一拍，高处多留半拍，恰好在钢琴要弹三连音的时候撤干净。第一次听到这句，是钢琴转完了弯，弦乐才悄悄进来，替它把尾音接长。这一回，弦乐把它送到转弯的地方，就让它自己弹下去了。

最后还有一点意外。走过 F 和 G，钢琴先老老实实落到 A 小和弦，第三拍那一对 C–E 听得清清楚楚。等到下一小节，左手轻轻滚出 A–E–A，右手稍晚一点才把 C♯ 放进来。小调曲子用同名大调的主和弦结束，叫皮卡第三度（Picardy third）。[^picardy] 两分多钟时也是这个 C♯，那一回有个 G 同它隔着三全音，迟迟不肯放，听得人屏住了气。这一回，G 已经在前一小节独自响过，等 C♯ 出来，陪着它的只有 A 和 E。

开头那一句弹了两遍，第二遍还没完，我已经在等第三遍。最后这几秒，明知道不会再有下一句，还是想把那点余音听完。

[^jiuhua]: [《开发者爆料之〈天涯明月刀〉民乐音律篇》](https://news.17173.com/content/2013-08-06/20130806084303310_all.shtml)，17173，2013 年 8 月 6 日，见「Track 4：时光钢琴曲」一节，记述了孟家庭院的场景、片段的扩写与首测时的用途。
[^tu]: 参与早期配乐录制的笛手屠化冰在[笛子与吉他版《时光》](https://www.bilibili.com/video/BV1p54y1B7FS)的简介里回忆了这段旋律的创作、钢琴版的改编和命名。
[^variation]: [《水墨国风音画一体 〈天涯明月刀〉音乐点评赏析》](https://news.17173.com/content/2015-07-19/20150719005526605_all.shtml)，17173，2015 年 7 月 19 日，见「时光（风之誓言）」「水榭藏锋（九华白昼）」与「重归九华」。
[^score]: 这是为对照录音整理的转写谱，并非官方总谱。钢琴据 MIDI 整理，笛声、无词人声、弦乐分部及打击乐依混音听辨。人声的装饰音、自由跑句的节奏和末尾余响作了近似处理。谱例按讨论需要节选声部，和弦标记有时只指钢琴两手，缩谱另作说明。
[^aeolian]: Megan Lavengood，[Modal Schemas](https://viva.pressbooks.pub/openmusictheory/chapter/modal-schemas/)，*Open Music Theory*，第 2 版。这里的降号以同主音大调为参照。书中特别区分以主和弦为目标的终止和周而复始的循环；本文只把有收束作用的那几次称为终止。
[^slash]: 斜线右边是低音，G/A 表示在低音 A 上弹 G 大三和弦。和弦符号及延伸音的记法见 Megan Lavengood，[Chord Symbols](https://viva.pressbooks.pub/openmusictheory/chapter/chord-symbols/)，*Open Music Theory*，第 2 版。
[^delay]: 前一个和弦的音留到下一个和弦里，再向下级进解决，是延留音；下一个和弦的音提前出现，是先现音。参见 John Peterson，[Embellishing Tones](https://viva.pressbooks.pub/openmusictheory/chapter/embellishing-tones/)，*Open Music Theory*，第 2 版。
[^picardy]: Brian Jarvis，[Modal Mixture](https://viva.pressbooks.pub/openmusictheory/chapter/modal-mixture/)，*Open Music Theory*，第 2 版，见「Picardy Third」。
