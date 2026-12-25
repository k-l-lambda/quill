---
title: 九华雨落，时光深处
tags:
  - shiguang
  - tymyd
  - music-analysis
subtitle: 《天涯明月刀 OL》插曲《时光》的钢琴写法与和声
categories:
  - 音乐
  - 音乐分析
date: 2026-12-23 17:35:16
headimg: /images/tymyd-time/banner.webp
title_display: true
---


```lyl
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" r4 b''8\p[ g8] g8[ e8] e8[ c8] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "treble" a8\pp[ e'8] a8[ c8] e4 r4 | % 1

\staff "1" r4 b''8[ g8\<] g8[ e8] e8[ c8\!] \\
\staff "2" a8[ e'8] a8[ c8] e4 r4 | % 2
```

《时光》的琴声第一次出现在《天涯明月刀 OL》的九华剧情里。来时一路晴好，过了水榭，天渐渐阴了。等赶到孟家，大雨里满院都是血迹，惨案已经发生了。[^jiuhua]

这段旋律是田汨在 2012 年为《天涯明月刀》写的第一批配乐之一，起初连曲名也没有。后来赵鸿飞把它改编成钢琴曲，取名《时光》。[^tu] 孟家庭院那一小段配乐在开发团队里很受欢迎，扩写成完整的乐曲以后，成了 2013 年首次技术测试时官网的主题音乐，也用在同名宣传片里。游戏中再回九华，还能在《水榭藏锋》的开头和《重归九华》里听见这支曲调的变奏。[^variation]

开头几声钢琴清凉、疏落，和院子里的雨很相称。顺着这点淡淡的惆怅听下去，很难料到曲子中间竟有那么快活的一段。尤其从第 47 小节起，低处一蹬，上面短短地应一声，接连几下，颇有些得意。到了第 51 小节，四周又静得连笛声拐弯时漏出去的一点气都听得清。

从跳奏到笛声独唱，钢琴换和弦的步子丝毫没变。还是两拍 F，两拍 G，下一小节到 A。刚才脚下使劲一蹬的地方，这会儿正好轻轻滚开一把琶音。

还有一处更巧。第 54 小节第一拍，笛声落在高音 A 上，一停就是七拍。第 78 小节第一拍，无词的吟唱也在同一个 A 上停了七拍。前一次，笛声越平稳，底下的弦乐越绷越紧，直到全曲骤然停顿。后一次，歌声渐渐淡去，钢琴却在这七拍里唱出了一句新旋律。

等到只剩钢琴，开头那份安静也回来了。只是开头停下来，像在等一句回答；到了结尾，明知道话已经说完了，倒还舍不得那一点余音。

<!-- more -->

下面的对照谱按录音和 MIDI 整理。全曲 83 小节，A 小调，4/4 拍。点击 ▶ 可以听全曲。下文的小节号与这份总谱一致。[^score]

{% lilylet "lilylet/tymyd-time.lyl" %}

钢琴右手在高音 A 上打的那个小转弯，串起了全曲。头一回，它招来了弦乐。隔了好长一阵，打这个转的换成了人的嗓子，钢琴倒忙着给它伴奏。等钢琴再把这句接回手里，全曲只剩四小节了。

| 段落 | 小节 | 旋律在谁手里 |
|---|---|---|
| 引子 | 1–6 | 钢琴独奏，后四小节后来由人声唱出 |
| 主段 | 7–18 | 钢琴唱三句，头尾两句从同一个转音起头 |
| 连接 | 19–26 | 钢琴问两遍，第二遍低弦接上来 |
| 主段变奏 | 27–34 | 省去中间一句，笛声从两句之间穿过 |
| 中段 | 35–50 | 钢琴从跑句转到和弦跳奏，弦乐旋律浮出来 |
| 回归准备 | 51–63 | 笛声独唱，钢琴与鼓声重新加入，冲到高处 |
| 再现 | 64–79 | 无词吟唱从引子唱起，再唱主段的三句 |
| 尾声 | 80–83 | 钢琴接回主段的末句 |

## 一、钢琴的尾音有多长

```lyl.play
[title "m. 1-2"]
[staves "{pr-pl}"]
[instrument-pr-pl "Piano" "Pno."]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" ^\markup "两手相向" r4 b''8\p[ g8] g8[ e8] e8[ c8] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "treble" a8\pp[ \chords "Am9" e'8] a8[ c8] e4 r4 | % 1

\staff "1" r4 b''8[ g8\<] g8[ e8] e8[ c8\!] \\
\staff "2" a8[ e'8] a8[ c8] e4 r4 | % 2
```

开头最清楚的是高处一点硬亮的琴音，轻轻一碰，四周就漾开一圈很软的回声。妙在这圈回声比高音还早。左手从低处往上弹了一拍，右手才从高音 B 落下来。两手越走越近，到了第三拍，左手按住一个 E，半拍以后右手就在同一个琴键上接了过去。

两手相向而行，合起来铺开一个 A 小九和弦。左手把根音、三音、五音弹全了，小调的主和弦安安稳稳。右手最先弹出的却是九音 B 和七音 G。它们悬得高，离底下的 A 很远，弹得又比左手清楚。尤其是那个 B，往下一步就是 A，偏偏跳过它去找 G。第一遍，B 轻轻一碰就过去了。第二遍，左手才弹出开头那两个音，高处那一声已经叫人惦记起来。这里还没有多少悲意，琴声里倒有一点小心翼翼的好奇，像是怕惊动了什么。

```lyl.play
[title "m. 3-6"]
[staves "{pr-pl}"]
[instrument-pr-pl "Piano" "Pno."]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" ^\markup "旋律从这里起" a'2 \chords "Am" \grace { c32[ d32] } e2\mp \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "treble" a8[ e'8] a4 r2 | % 3

\staff "1" r4 d'8[ e8] fs8.\>[ g16] fs8[ d8\!] \\
\staff "2" r2 <d fs a>4 \arpeggio \chords "D" r4 | % 4

\staff "1" c'8[ \chords "Am" d8] e2\p r4 \\
\staff "2" a8[ e'8] a4 r2 | % 5

\staff "1" ^\markup "空五度" r2. g''4\mp \\
\staff "2" \clef "bass" \grace { a,,32 } <a' e'>2.\pp r4 | % 6
```

第 3 小节第一拍，右手不再等，和低音一齐落到 A。两个小小的装饰音把它送到第三拍的 E，轻巧得近乎俏皮。眼看旋律就要顺顺当当地唱下去，下一小节第一拍却空了。等右手重新开口，几个音又挨得很紧，急急地攀到 G，随即退了回来。前面两小节那样匀净的水声，到这里忽然有了说话的口气。

在 A 小调里，下属和弦原是 D 小三和弦。第 4 小节第三拍，旋律唱到 F♯，左手同时滚开一把 D 大三和弦。下属和弦的三音升高了半音，透出一点明亮的多利亚色彩。D 和弦与主和弦共用一个 A，另外两个音回落到 C 和 E，绕了这小小一圈，仍旧回到原来的地方。可到了第 6 小节第一拍，左手忽然往很深的地方一沉，只留下 A 和 E 的空五度。这一次，右手足足空了三拍。越是听得清那两个低音怎样慢慢衰减，越显得上面空。开头的清凉里，第一次有了点孤单。

## 二、同一个转弯，前后两种口气

```lyl.play
[title "m. 7-10"]
[staves "{pr-pl},upper,lower"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" ^\markup "弦乐接住尾音" \grace { e'32 } <c a'>4. \chords "F" \tuplet 3/2 { b'16[ a16 g16] } a2 \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "treble" f,8[ c'8] f8[ a8] c4 r4 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" r2 <e a>2\pp \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" r2 <f,, a'>2\pp | % 7

\staff "1" r2 <d' g>4 d4 \\
\staff "2" g8[ \chords "G" d'8] g8[ b8] r2 \\\
<g' a>2\< <d g>2\! \\\
<g, g'>2 <g b'>2 | % 8

\staff "1" ^\markup "先听见五度" e'4. \chords "Am" <b e>8~ <b e>4 r4 \\
\staff "2" a8[ e'8] a4 r2 \\\
<a e'>2 <g' b>2 \\\
<a, e'>2 <c e>4 d4 | % 9

\staff "1" \grace { c'32[ b32] } c2 r4 g'8[ e8] \\
\staff "2" a8[ e'8] a4 r2 \\\
<a' b>2\mp <a c>4 g4 \\\
<a, e'>2. g'4 | % 10
```

三拍的空白之后，钢琴先挑起一声 G，引出主题。高音 A 略带一点笑意，往上一挑，绕到下面，再回来。回来时比出发时更饱满，琴声的尾巴里多了一点细细的颤动。弦乐等到第三拍才进来，恰好把起音藏在钢琴重新按下 A 的那一下里。到第 8 小节，右手又歇了两拍。刚才那一声 A 却还在，弦乐把它带过了小节线，底下的 F 已经换成了 G。又是钢琴停下来，这一次，身后有了回应。

**F 大三和弦、G 大三和弦、A 小三和弦** 这一趟上行，在这里第一次走全。最后一步落得格外安稳。G 大三和弦跟 A 小三和弦没有一个共同音，低音从 G 往上一步到 A，旋律也从 D 往上一步到 E，两个外声部一齐落在主和弦的根音和五音上。至于大小调的分别，要等下一小节钢琴略带装饰地弹出 C，才格外分明。

往前再退一步，开头的 F 就亲切得多。它和 A 小三和弦共用 A、C 两个音，弦乐进来时还添了 E，等于把整个主和弦轻轻搁在 F 低音上。上面这么熟，底下却已经离开了家。**F 起下属作用，把音乐带出去；G 接过属的任务，把方向转回 A；到了 A，才有两小节的工夫把话说完。** 这是自然小调终止常用的走法。[^aeolian] 这里没有导音 G♯ 那种非往上挨半步不可的急迫，末了还容得下两声很轻的补白。

```lyl.play
[title "m. 11-14"]
[staves "{pr-pl},upper,lower"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" d'2 \chords "Dm" r4 r8 <e, c'>8 \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "treble" d,8[ a'8] d8[ e8] f4 r4 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <a' e'>2\< <f a>2\! \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <d,, d'>2\mp <d f'>2 | % 11

\staff "1" ^\markup "等到句末才有 F♯" <e g b>4.\< <e c'>8 d'4\mf e8.\! \grace { a,32[ d32] } fs16 \\
\staff "2" d,8[ a'8] d2 r4 \\\
<e a>1\mf \\\
<d,, a''>1~ | % 12

\staff "1" \ottava #1 r4 r8 <fs' fs'>8\>~ \chords "D7" <fs fs'>8[ <a a'>8]~ <a a'>8[ <d d'>8\!] \\
\staff "2" a8[ d8] fs4 r2 \\\
<a' c>2\p <e c'>2 \\\
<d,, a''>2 <fs fs'>2 | % 13

\staff "1" <fs'' fs'>4\p \chords "D" r4 r4 g,4 \\
\staff "2" d,8[ <a' d fs>8] <d fs>8[ g8] <d g a>8[ a8] d8[ a8] \\\
<fs a>2\< <g a>4 <a d>4\! \\\
<a, d>2 <d a'>2 | % 14
```

补的那两声越来越低，下一句落到 D，突然认真起来。低弦把 D 拉得很深，钢琴左手从下往上，先碰到九音 E，才挨到 F。刚才在主和弦里听惯了的 E，到小下属上，和决定小调色彩的 F 只隔半音。弦乐也在这时从 A、E 换到 F、A。那一点恳切来得很慢，像一句话说到半截，才让人听明白它的分量。

第 12 小节第二拍后半，钢琴从 C 赶到第三拍的 D，这两下格外饱满。旋律往上唱得越来越急，听来几乎有点委屈。底下还守着 D，弦乐却把 F 让了出来，只拉 A 和 E。一直挨到小节最后一个十六分音符，钢琴才用 F♯ 把这片小下属的颜色翻过来。到了第 13 小节，右手忽然歇了一拍半。再弹这一个 F♯，已经轻了许多，琴声成对地隔着八度往高处跳，一颗比一颗清脆，最后几声几乎有了玻璃的质感。刚要听清那一点委屈，就被这几声漂亮的琴音岔开了。

这些亮点底下还有一声很轻的 C。钢琴在 F♯、A、D 之间跳，弦乐却把 C 拉住，底下的 F♯ 和它构成三全音，D 大三和弦也就有了属七和弦的紧张。照这个势头，接下来很可能要去 G。可随后 C 先退去，低音还在 D 和 A 之间，只有旋律轻轻点了一下 G。听上去像是走远了，和声却一直在下属附近盘桓。等到最上面那颗亮点也听不见了，钢琴又在很近的地方开口。

```lyl.play
[title "m. 15-18"]
[staves "{pr-pl},upper,lower"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" ^\markup "钢琴低八度起步" \grace { c'32[ e32] } a4.\mf \chords "F" \tuplet 3/2 { b16[ a16 g16] } a2 \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" f,,8[ c'8] f8[ a8] c8[ f8] r4 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <a c>2 <f' a>2 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <f,, f'>2\mf <f c''>2 | % 15

\staff "1" r4 g''4 c4.\> g8\! \\
\staff "2" g,8[ \chords "G" d'8] g8[ b8] d8[ g8] r4 \\\
<b g'>2\mf <d g>2 \\\
<g, g'>1 | % 16

\staff "1" ^\markup "低音先到" a''4 \chords "Am" a,4 b4 d4 \\
\staff "2" a,8[ a'8] c8[ a8] d8[ a8] f'4 \\\
<g' a>2 <a b>4 <f a>4~ \\\
<a, e'>2\> <a a'>2\!~ | % 17

\staff "1" c'4\> b4 g4 e4\!\p \\
\staff "2" e8[ a,8] d8[ a8] r8 a8 a4 \\\
<f a>2\> <g a>2\! \\\
<a, a'>1 | % 18
```

还是那一点笑意，这回底下多了一股很深的暖意。前面那几颗高音把距离拉得那么开，偏在此时，左手把起点放低了一个八度，弦乐也不再等，第一拍就用低低的 F 八度接住它。先前的 F♯ 落回本位 F，明亮的大下属转到和主和弦更亲近的降六级。两边都留得住 A，听上去很自然，好像中间那阵激动已经过去了。

第 17 小节第一拍，低音从 G 回到 A，钢琴右手同时够到了高音 A，亮得有些刺眼。下一拍，右手忽然掉下整整一个八度，刚才那声好像还悬在头顶，近处说话的声音已经低了。弦乐在 A 低音上留下 F 和 A，钢琴左手却先一步从 F 退到 E。两个声部一时错开半音，主和弦里便还带着一点下属的酸楚。等右手终于也落到 E，弦乐早已松开那个 F。句子走到末尾，连琴音的边缘也软了下来。起头那个小转弯还带着笑，隔着这一声疲倦的叹息再回味，倒像是想起了一件当时很快活的事。

## 三、琴声从近处传到远处

```lyl.play
[title "m. 19-22"]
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

\staff "1" ^\markup "E 成了大七音" \grace { a32[ c32] } e4\mf \chords "Fmaj7" r8 <a, c>8~ <a c>8[ <e' c'>8] r8 <e' c'>8 \\
\staff "2" f,,8[ c'8] f4 r4 c'4 \\\
<a' e'>4\< <g a>2.\! \\\
<f, a>1~ | % 21

\staff "1" <e' a>4\p \chords "Fmaj9" r8 <g, c>8~ <g c>4 r4 \\
\staff "2" f,8[ c'8] e2 r4 \\\
<g' c>2.\mp r4 \\\
<f, a>2. r4 | % 22
```

第 19 小节，钢琴从这一片朦胧里清清楚楚地跳出来。开头两拍短短问了一声，回答却来得很慢。问的时候，低弦把上一句的 A 又多留了两拍。等它一撤，右手的双音就隔半拍响一下，听得清每一次按键，也听得清两次按键之间有多静。左手挪到 E 上，右手的三度却从 B、D 走到 C、E，弦乐又轻轻接进 A。低处换了音，和声却还在小调主和弦上停留。

第 21 小节第一拍，低处落下一声很实在的 F。弦乐把刚才的 A、E 原样带过小节线，E 因而从主和弦的五音变成了 F 的大七音。再往后，弦乐又添上九音 G，钢琴把 E 和 C 隔着八度弹了两次，一次比一次高。照主题的走法，F 过后该是 G，再往上一步就能回到 A。这里却把 F 留了两小节。第 22 小节，琴声渐轻，弦乐还托着 G 和 C，直到第四拍，两边同时收住。回答来得这样温柔，事情却还没说定。

```lyl.play
[title "m. 23-26"]
[staves "{pr-pl},upper,lower"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" ^\markup "一拍" <e' b'>16\mp\>[ \chords "Am" c'16 b16 g16] e4\! r8 <b, e>4 <a c>8 \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" a,8[ e'8] a8[ e8] a4 e4 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" r1 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" r1 | % 23

\staff "1" ^\markup "低弦先走" r4 r8 b4\< <a c>8 <b d>8[ <c e>8\!] \\
\staff "2" a,8[ e'8] a4 r8 <a,, a'>8 <b b'>8[ <c c'>8] \\\
r2 <a' e'>4\p\< <c g'>4\! \\\
r4 a,4\mp b4 c4 | % 24

\staff "1" <d fs>4 \chords "D" r8 <d fs d'>8~ <d fs d'>8 <d' d'>4\mf a'8~ \\
\staff "2" <d,, d'>8[ a'8] d4 a'4 a4 \\\
<fs d' a'>2\mf <a d a'>2 \\\
<d,, d'>2 <d a'' c>2~ \chords "D7" | % 25

\staff "1" ^\markup "C 与 F♯" a''4 \chords "D7" r4 r4 <c,, g'>4\p \\
\staff "2" d,2. r4 \\\
<a' c>2\> <fs c'>4\!\p r4 \\\
<d,, a'' c>2.\p r4 | % 26
```

第 23 小节再问一遍，听来就有点急了。还是 B 绕到 C 再落下来，先前要用两拍，这回第一拍就说完了。随即又静了下来。钢琴还弹得很轻，底下已经有一股劲从远处赶来。低弦先动，钢琴左手等它走出第一步，才用更低的八度赶上去。低音一级一级爬，右手也跟着往上挪一对三度。最后一步本可以顺着小调落在 D、F 上，上面却多迈了半音，迎面扑来一声 F♯。

前面是钢琴越弹越轻，把这个音送到远处。这回钢琴和弦乐一齐从正面按实了它，低弦又从下面添了 C。到第 26 小节第三拍，钢琴的高音已歇，弦乐反而把 F♯ 和 C 单独露给人听。**同一个 D7，先前给下属添了一点亮色，这里却很像在替 G 和弦开路。** F♯ 再升半音就到 G，C 降半音就到 B，连两个声部该往哪边走都听得出来。[^secondary] 第四拍，弦乐忽然全撤了。钢琴刚才还在高处响得那么直白，这时只在中间音区很轻地补了两个音，C 和 G。前一拍还那么恳切，这一声却短得有些局促，像是话说多了，忽然收住。

```lyl.play
[title "m. 27-30"]
[staves "solo,{pr-pl},upper,lower"]
[instrument-solo "Flute" "Fl."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \clef "treble" r1 \\\
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" \grace { c32[ e32] } a4.\p \chords "F" \tuplet 3/2 { b16[ a16 g16] } a2 \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" f,,8[ c'8] f8 r8 c'8[ f8] c8[ f8] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" r1 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" r1 | % 27

r1 \\\
\staff "1" r2 <d g>8.[ c'16]~ c8[ c'8] \\
\staff "2" g,8[ \chords "G" d'8] g8[ d8] b'8[ d,8] g8[ d8] \\\
r1 \\\
r1 | % 28

^\markup "第三拍换气" r2 c''2\p \\\
\staff "1" e'4\< \chords "Am" r8 <b, e>8~ <b e>8 <b' e>4 <b' f'>8\! \\
\staff "2" a,8[ e'8] a4 a4 e'4 \\\
r2 <b' e>2\pp \\\
r2 a2\pp~ | % 29

b''2\mp\> fs8[ g8\!]~ g8[ c16 d16] \\\
\staff "1" r8 <a'' e'>8~ <a e'>4 r4 <c, g'>4 \\
\staff "2" a2. r4 \\\
<a' e'>2.\< <g c>4\! \\\
a2. g4 | % 30
```

第 27 小节，钢琴又弹起那个小转弯。刚才留下的 C 没有往下找 B，倒成了新一句 F 和弦的五音。D7 指向的 G 大和弦隔了一小节才出现。隔着这个熟悉的小转弯，G 的作用也变了：原本可以在这里落脚，现在它接在 F 后面，又把音乐引向 A。刚才几乎哽住的声音，换成了很日常的口气。

第 29–30 小节，钢琴用高音区的双音模仿**空谷回音**，衬着长笛或箫那样悠扬的长音。第 29 小节第一拍，一声清亮的 E 从近处传出去。空了半拍，第二拍后半，右手在低一个八度的 E 下面配了一个 B。第三拍后半，这对双音整个高了一个八度；第四拍后半，下面的 B 又高了一个八度。三声都在后半拍响起，彼此正好隔着一拍，像同一声呼唤从一层比一层远的山壁上折回来。

有意思的是，琴声越传越远，力度却还在渐强。第三拍，弦乐极轻地拉出 B、E，笛声从上方吹进来，起先只是一缕微微发虚的气息，渐渐凝成一个清亮的 C。这个 C 正是底下 A 小和弦的三音。它一口气吹足两拍，钢琴恰好在这口气里应了两声：头一声和弦乐的 B、E 严丝合缝地叠在一起，后一声已经越过了笛声。琴音一颗颗分得越清楚，越显出中间那一缕笛声的绵长。

第四拍后半那声回音还有一点变化。照前两声的音程，最高处该是 E，钢琴却多抬了半音，弹成 B、F。纯四度张成了三全音，清亮的回声里忽然带了一点刺。第 30 小节第一拍，笛声从 C 滑到 B，弦乐已换到 A、E。钢琴又等了半拍，才在高八度应出这对 A、E。到了第三拍，钢琴右手歇下来，笛声独自从 F♯ 轻轻转到 G。琴音的余响还在，笛声已经悠悠地荡开了。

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

\staff "1" ^\markup "弦乐 C 到 B" r4 <d' g>4 <d c'>4 <d g>4 \\
\staff "2" g,8[ \chords "G" d'8] g8[ d8] b'8[ d,8] g4 \\\
<g' d'>2 <g c>4 <g b>4 \\\
<g, g'>2 <g' c>4 <g b>4 | % 32

\staff "1" <d' g b>4. \chords "G/A" <c e a>8~ \chords "Am" <c e a>4 r4 \\
\staff "2" a,8[ e'8] a4 c8[ e,8] a8[ d8] \\\
<a' d>4 <a e'>2.~ \\\
<a, a'>1~ | % 33

\staff "1" ^\markup "低弦上行" e4\mp\< r4 r4 e4\! \\
\staff "2" a,8\<[ e'8] a8[ b8] c8[ e,8] a8[ e8\!] \\\
<a' e'>1 \\\
<a, a'>4\< <b b'>4 <c c'>4 <e e'>4\! | % 34
```

笛声还没飘远，宽厚的弦声就接上了。少了中间那句在 D 上的徘徊，两个小转弯离得很近。上一遍，琴声冲高以后掉了整整一个八度，慢慢收轻。这一遍，接连两次收拢，都没能把句子收住。

第一次在 G 上。钢琴唱到 C，弦乐跟上去，又在第四拍把 C 降到 B，四度让给三度，和弦终于清楚了。第二次更迟，低音都到 A 了，右手还按着刚才的 G 大三和弦。这一把 **G/A** 里，B 和 D 是 A 上方的九度和十一度，等三个声部一道往下挪到 C、E、A，属的余劲才消完。[^slash]

第 34 小节，钢琴右手只在第一拍和第四拍各弹了一声 E。头一声很轻，底下的弦乐在拉 A。中间两拍，低弦走过 B、C，越走越响。等第二声 E 出来，低弦的上声部恰好追到了钢琴的同一个 E。前面几次，钢琴一停，话就像咽了回去。这一次，恰是空出来的两拍让后面的声音赶了上来。

## 四、脚下的拍子

```lyl.play
[title "m. 35-38"]
[staves "{pr-pl},upper,lower,<kick,hat>"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]
[instrument-kick "Kick Drum" "Kick"]
[instrument-hat "Hi-Hat / Shaker" "Hat"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" ^\markup "B 向下到 A" b''16\mf[ \chords "Fmaj7(♯11)" a16 e16 c16] b'16[ a16 e8] <c c'>16[ b'8 e,16] <c c'>16[ b'16 <e, a>16 c16] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" f,,8\mf[ c'8] f8[ c8.] f16[ c8.] f16[ c8] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <a' e'>2\f <f c'>2 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <f, a>2\f <f b>2 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 \stemUp c8\p c8\rest c8\rest c8 c2\rest \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 \stemUp c8\p c8\rest c8 c8\rest c8 c8\rest c8 c8\rest | % 35

\staff "1" d''16[ \chords "G" c16 b16 f16] <c d'>16[ \arpeggio c'16 b16 a16] c,16[ d'16 c16 <c, b'>16] <d d'>16[ c'16 b16 d,16] \\
\staff "2" g,8[ d'8] g8[ d8.] g16[ d8] g8[ d8] \\\
<e c'>2\< <f g>4 <g d'>4\! \\\
<g, g' c>2 <g g' d'>2 \\\
\stemUp c8 c16\rest c16 c8\rest c8 c2\rest \\\
\stemUp c8[ c16] c16\rest c8[ c8] c8[ c8] c8[ c8] | % 36

\staff "1" e''16[ \chords "Am" d16 a16 e16] e'16[ d16 a16 e16] e'16[ d16 a16 e16] e'16[ d16 a16 e16] \\
\staff "2" a,8[ e'8] a8[ e8] c'8[ e,8] a8[ e8] \\\
<a' e'>1\mf~ \\\
<a, a'>2 <e' b'>2 \\\
\stemUp c8 c8\rest c8\rest c8 c2\rest \\\
\stemUp c8[ c8] c8[ c8] c8[ c8] c8[ c8] | % 37

\staff "1" \ottava #1 r16 b'''16[ c16\< b16] g16[ c,16 g'16 b16] g16[ c,16 a16 g16] a16[ b16\! a16 g16] \\
\staff "2" a,8[ e'8] a8[ e8] a8[ e8] a8[ e8] \\\
<a' e'>8[ <c e>8]~ <c e>4. <b d>8~ <b d>4 \\\
<e, a>8[ <e c'>8]~ <e c'>4. <e d'>8~ <e d'>4 \\\
\stemUp c8 c16\rest c16 c8\rest c8 c2\rest \\\
\stemUp c8[ c16] c16\rest c8[ c8] c8[ c8] c8[ c8] | % 38
```

第 35 小节，踩镲在头两拍上细细地嚓、嚓两声，脚步忽然就轻了。低鼓头一下同钢琴左手踩在一起，第二下却落在第二拍的后半。上面的亮声还在一颗颗往下滚，脚底下已经弹了回来。先前每一句都带着一点欲言又止的迟疑，这里连停顿也有了弹性。

高处第一颗音又是 B。开头它在 A 上，是一颗悬得很远的九音；现在低音换了 F，弦乐托着 A 和 E，B 成了大七和弦上格外明亮的升十一音。钢琴碰一下就退到 A，低弦却在后半小节把 F 和 B 一起拉住。换到 G，刚才有棱角的 B 正好成了三音，偏又有一个 C 从弦乐里顶出来。琴声不停地把 C 磨回 B，后面那片长声还有一点涩。直到 A 落下，弦乐把中间那些挤在一起的音让开，拉出空旷的五度，钢琴才放开手，一口气把同一趟下行跑了四遍。

主段里，两小节的主和弦够琴声慢慢地散尽。这里恰好够它跑完一小节，再蹿高一个八度。**原先用来收尾的和声，现在接连不断地起头。** 前半曲那一点急切还在，只是先前急着等一句回答，如今一句没完，下一句就从高处冒出来了。

```lyl.play
[title "m. 39-42"]
[staves "{pr-pl},upper,lower,<kick,snare,hat>"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]
[instrument-kick "Kick Drum" "Kick"]
[instrument-snare "Snare Drum" "Sn."]
[instrument-hat "Hi-Hat / Shaker" "Hat"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" ^\markup "小鼓加入" c''16\f[ \chords "F" b16 g16\> c,16] c'16[ b16 g16 c,16] c'16[ b16 g16\! c,16] c'16[ b16 g16 c,16] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" f,,8[ c'8] a'8[ c,8] f8[ c8] f8[ c8] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <a' c>2 <f c'>2 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <f, a>2 <f b>2 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 \stemUp c8\mp\< c8\rest c8\rest c8 c8\rest c8 r4\! \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 r4\mp\< \stemUp c8 c8\rest c4\rest c8\! c8\rest \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 \stemUp c8\mp\<[ c8] c8[ c8] c8[ c8] c8\![ c8] | % 39

\staff "1" b''16\mf[ \chords "G" a16 e16 b16] b'16[ g16 d16 b16] b'16[ g16 d16 b16] b'16[ g16 d16 b16] \\
\staff "2" g,8[ d'8] g8[ d8] g8[ d8] g8[ d8] \\\
<g' c>4. <g b>8 <b d>2 \\\
<g, g' c>2 <d' g d'>2 \\\
\stemUp c8 c16\rest c16 c8\rest c8 c8\rest c8 c4\rest \\\
c4\rest \stemUp c8 c8\rest c4\rest c8 c8\rest \\\
\stemUp c8[ c16] c16\rest c8[ c8] c8[ c8] c8[ c8] | % 40

\staff "1" b''16\<[ \chords "Am" c16 b16 g16] c,16[ g'16 b16 c16] b16[ g16 c,16\! g'16] b16[ c16 b16 g16] \\
\staff "2" a,8[ e'8] b'8[ e,8] c'8.[ f16] b8[ e,8] \\\
<e e'>4\< <c' e>2 <b e>8[ <e, e'>8\!] \\\
<a, a'>2 <e' b'>2 \\\
\stemUp c8 c8\rest c8\rest c8 c8\rest c8 c4\rest \\\
c4\rest \stemUp c8 c8\rest c4\rest c8 c8\rest \\\
\stemUp c8[ c8] c8[ c8] c8[ c8] c8[ c8] | % 41

\staff "1" ^\markup "下行不停在主和弦" b''16[ c16 b16 g16] c,16[ g'16 b16 c16] b16\f[ a16 g16 f16] e16[ d16 c16 b16] \\
\staff "2" a,8[ e'8] a8[ c8] e8[ a8] e8[ c8] \\\
<e c' e>2\f~ <e c' e>8[ <d d'>8]~ <d d'>8[ <e e'>8] \\\
<e, a c>2~ <e a c>8[ <e a>8]~ <e a>4 \\\
\stemUp c8 c16\rest c16 c8\rest c8 c8\rest c8 c4\rest \\\
c4\rest \stemUp c8 c8\rest c4\rest c8 c8\rest \\\
\stemUp c8[ c16] c16\rest c8[ c8] c8[ c8] c8[ c8] | % 42
```

第 39 小节，第二轮一起头，脚下忽然结实起来。小鼓在第二、第四拍各补了一下，低鼓还常在拍缝里催它。那条稍带酸楚的长声还在。第 40 小节低音从 F 换到 G 时，钢琴只花一拍就从带 A、E 的花样收进干净的 G 大三和弦，弦乐里的 C 却拖到第二拍后半才肯让给 B。上面早跑出去了，后面还牵着一点。到第 41 小节，钢琴和弦乐从第一拍一起渐强，带出一种人越聚越多、彼此催着往前跑的兴奋。

这一回，到了 A 也找不着句尾。钢琴把 B 和 C 来回弹，隔半音的两个音，一个是主三和弦外面的九音，一个是里面的三音。到最后两拍，右手终于从高处顺着音阶一路下来，过了 E，过了 C，居然停在 B。离主音 A 只剩一步，最后这一步却留到了小节线那边。

```lyl.play
[title "m. 43-46"]
[staves "{pr-pl},upper,lower,<kick,snare,hat>"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]
[instrument-kick "Kick Drum" "Kick"]
[instrument-snare "Snare Drum" "Sn."]
[instrument-hat "Hi-Hat / Shaker" "Hat"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" ^\markup "A 成了三音" a'8.\mp[ \chords "Fmaj7" <a, c e>16] <a c e>8[ <b d>16 <b d>16]~ <b d>16[ <g b>16 <g b>8] <b d>8[ e16 b16] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" f,,8[ c'8] f4 g,8[ d'8] r16 g8[ d16] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <a' c e>4.\mf <a d a'>8 <a b fs'>4 <b d>8[ <b e>8] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <f, a c>2\mf <g b d>2 \chords "Gmaj9" \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 \stemUp c8\mf c8\rest c8\rest c8 c8\rest c8 c4\rest \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 c4\rest \stemUp c8\mf c8\rest c4\rest c8 c8\rest \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 \stemUp c8\mf[ c8] c8[ c8] c8[ c8] c8[ c8] | % 43

\staff "1" ^\markup "双音晚到" <b d>16[ <b d>8 <a c>16] \chords "Am" <a c>8[ <b d>16 <b d>16]~ <b d>16[ <c e>16 <c e>8] a'16[ g16 e8] \\
\staff "2" a,16[ e'8.] r4 a8[ e8] a8[ e8] \\\
<e d'>8.[ <a c>16]~ <a c>4~ <a c>16[ <e e'>8.] <g d'>8[ <d d'>8] \\\
<a, a' b>8.[ <e' a c>16]~ <e a c>2 <e a>4 \\\
\stemUp c8 c16\rest c16 c8\rest c8 c8\rest c8 c4\rest \\\
c4\rest \stemUp c8 c8\rest c4\rest c8 c8\rest \\\
\stemUp c8[ c16] c16\rest c8[ c8] c8[ c8] c8[ c8] | % 44

\staff "1" c16[ \chords "Fmaj7" c8 <a c>16] <a c>8[ <g b>16 <g b>16]~ <g b>16[ <a c>8 <b d>16] <c e>8[ <b d>8] \\
\staff "2" f,,16[ c'8.] f8[ c8] g8[ d'8] g8[ d8] \\\
<a' c e>4. <a c>8 <b d fs>4 <b e>8[ <b d>8] \\\
<f, a c>2 <g b d>2 \chords "Gmaj7" \\\
\stemUp c8 c8\rest c8\rest c8 c8\rest c8 c4\rest \\\
c4\rest \stemUp c8 c8\rest c4\rest c8 c8\rest \\\
\stemUp c8[ c8] c8[ c8] c8[ c8] c8[ c8] | % 45

\staff "1" ^\markup "弦乐向上" <a c e>16\<[ \chords "Am" <a c e>8 <c f>16] <c f>8[ <d e g>16 <e g>16]~ <e g>16[ a16\! g16 a16] <e a>16[ <e a>16 <e a>8] \\
\staff "2" a,8[ e'8] a8[ e8] a8[ e8] r16 a16[ e8] \\\
<e c' e>8.\<[ <f c' f>16]~ <f c' f>8[ <g c g'>8]~ <g c g'>8\!\f[ <a d>8] <a e'>4 \\\
<a, a' c>2 <e' a d>4. <e a e'>8 \\\
\stemUp c8 c16\rest c16 c8\rest c8 c8\rest c8 c4\rest \\\
c4\rest \stemUp c8 c8\rest c4\rest c8 c8\rest \\\
\stemUp c8[ c16] c16\rest c8[ c8] c8[ c8] c8[ c8] | % 46
```

旋律终于落到 A，脚下却已换了 F。刚刚唱到的主音，落下去就成了下一轮和弦的三音。低处的 F 加上弦乐完整的 A 小三和弦，又是很暖的 F 大七和弦。新一句从这里起，旧一句也在这里才唱完，听不出两句之间有一道缝。

第 43 小节起，热闹里忽然听清了一句长话。钢琴刚从高处一路跑下来，留在中间音区忙着弹双音。那条一直跟在后面的弦声便露了出来，饱满，拐弯时还带一点弓弦摩擦的粗糙。热闹一点没减，听来却很亲切，像在人群里忽然辨出一个熟悉的声音。

和声换得比刚才快了一倍，F 和 G 各只占两拍，弦乐却有时间把每个弯都唱足。第三拍，低音换到 G，弦乐上方唱的却是 F♯。这个大七度离上方的根音只差半音，亮里有一点刺，却少了 G7 中本位 F 和 B 构成的三全音。底下仍靠 G 走到 A 收束，上面却能从容地往回唱。

两次抵达也很不同。第 44 小节，钢琴把刚才 G 和弦里的 B、D 又按了两下，弦乐也留住这两个音。A 低音上已经有了 E，偏缺最能说明大小调的 C。挨到第一拍最后一个十六分音符，两边一起往 A、C 里收，那一下软得像叹了口气。第 46 小节却一上来就给足 A 小三和弦。低音站稳，弦乐把 E 推到 F、再推到 G，钢琴从下面钻出来，替它够到 A。这一轮才算尽兴。

```lyl.play
[title "m. 47-50"]
[staves "{pr-pl},upper,lower,<kick,snare,hat>"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]
[instrument-kick "Kick Drum" "Kick"]
[instrument-snare "Snare Drum" "Sn."]
[instrument-hat "Hi-Hat / Shaker" "Hat"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" ^\markup "钢琴守住 E" <e c'>16\mf[ \chords "Fmaj7" <e c'>16 <e g b>8] <e c'>16[ <e c'>16 <e g b>8] <e c'>8[ <e g b>16 <e c'>8] <e g b>8[ <e c'>16] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" <f,, f'>16[ <f f'>16 <f f'>8] <f f'>16[ <f f'>16 <f f'>8] <g g'>8[ \chords "G" <g g'>16 <g g'>8] <g g'>8[ <g g'>16] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <a' e'>16\mf r8. <a e'>16 r8. <c f>16 r8. <c f>16 r8. \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" f,16\mp r8. f16 r8. g16 r8. g16 r8. \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 \stemUp c8\f c8\rest c8.\rest c16 c8\rest c8 c4\rest \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 c4\rest \stemUp c8\f c8\rest c4\rest c8 c8\rest \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 \stemUp c8\f[ c8] c8\rest c16 c16\rest c16[ c16] c8\rest c8\rest c8 | % 47

\staff "1" <e c'>8[ \chords "Am7" <e g b>8] <e c'>8[ <e g b>16 <e c'>16]~ <e c'>16[ <e g b>8 <e g c>16] <e g d'>8[ <e c'>8] \\
\staff "2" <a, a'>8[ <a a'>8] <a a'>8[ <a a'>16 <a a'>16]~ <a a'>16[ <a a'>8.] <a a'>8[ <a a'>8] \\\
<c' g'>16 r8. <c g'>16 r8. <c g'>16 r8. <c g'>16 r8. \\\
a16 r8. a16 r8. a16 r8. a16 r8. \\\
\stemUp c8 c8\rest c8.\rest c16 c8\rest c8 c4\rest \\\
c4\rest \stemUp c8 c8\rest c4\rest c8 c8\rest \\\
\stemUp c8[ c8] c8\rest c16 c16\rest c16[ c16] c8\rest c8\rest c8 | % 48

\staff "1" ^\markup "弦乐换了和弦音" <e c'>16\<[ \chords "Fmaj7" <e c'>16 <e g b>8] <e c'>16[ <e c'>16 <e g b>8] <e c'>8[ <e g b>16 <e c'>8\!] <e g b>8[ <e c'>16] \\
\staff "2" <f,, f'>16[ <f f'>16 <f f'>8] <f f'>16[ <f f'>16 <f f'>8] <g g'>8[ \chords "G" <g g'>16 <g g'>8] <g g'>8[ <g g'>16] \\\
<c' a'>16 r8. <c a'>16 r8. <d b'>16 r8. <d b'>16 r8. \\\
f,16 r8. f16 r8. g16 r8. g16 r8. \\\
\stemUp c8\< c8\rest c8.\rest c16 r8\! c8 c4\rest \\\
r4\< \stemUp c8 c8\rest r4\! c8 c8\rest \\\
\stemUp c8\<[ c8] c8\rest c16 c16\rest c16\![ c16] c8\rest c8\rest c8 | % 49

\staff "1" <e c'>8[ \chords "Am" <e g b>8] <e c'>8[ <e g b>16 <e c'>16]~ <e c'>16[ <e g b>8\f <e c'>16] <e c'>8[ <e d'>8] \\
\staff "2" <a, a'>8[ <a a'>8] <a a'>8[ <a a'>16 <a a'>16]~ <a a'>16[ <a a'>8 <a a'>16] <a a'>8[ <a a'>8] \\\
<c' c'>16 r8. <c c'>16 r8. <c c'>16 r8. <c c'>16\f r8. \\\
a16 r8. a16 r8. a16 r8. a16 r8. \\\
\stemUp c8 c8\rest c8.\rest c16 c8.\rest c16 c8\rest c8 \\\
c4\rest \stemUp c8 c8\rest c4\rest c8 c8\rest \\\
\stemUp c8[ c8] c8\rest c16 c16\rest c16[ c8] c16\rest c8\rest c8 | % 50
```

第 47 小节第一拍，刚才还那么会唱的弦乐一下子变得有棱有角，每拍只点开头那一个十六分音符。小鼓仍守着二、四拍，钢琴两手合得很齐，偏把几下重音抢在拍子前面。最有趣的是低鼓，时而跟着钢琴左手一起蹬，时而等它弹完才补一下。原来听着像两个人故意抢话的地方，要拆开这么多声部才找得着那一点空隙。

钢琴右手倒很省事，几乎一直按着 E，上面轮换 C 和 B。低音在 F，C 是五音，一换成 B，立刻又是那点闪亮的增四度。到了 G，情形刚好倒过来，B 安稳，C 悬着。到了 A，两者又换一次身份，B 往上挨到 C 才听清小调。**同一个半音，低音每走一步，哪边紧、哪边松就跟着换一次。** 右手不用换地方，已经有了来回逗弄的口气。

第二轮几乎照弹，偏是弦乐换了个主意。前一轮在 G 上，弦乐点的是 C 和 F，跟钢琴的 E、B 拼在一起，连着两对半音。后一轮换成 D 和 B，干干脆脆把 G 大三和弦补齐；等走到 A，又把 C 用八度打得格外响。越到后来越整齐，几乎有点得意。钢琴却把上一遍末尾那声从 D 收回 C 的回答倒了过来，最后往上一挑，停在 D。这一挑之后，脚下忽然空了。

## 五、笛声的七拍

```lyl.play
[title "m. 51-52"]
[staves "solo,{pr-pl},upper,lower,<crash>"]
[instrument-solo "Flute" "Fl."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]
[instrument-crash "Crash Cymbal" "Cym."]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \clef "treble" ^\markup "只剩一击镲" a''8.\mp\>[ g16]~ g8.[ e16\!]~ e4~ e16[ d8.] \\\
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" \ottava #1 <a'' c e a>2\p \arpeggio \chords "Fmaj7" <b d e b'>2 \arpeggio \chords "G7(add13)" \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "treble" <f c' e>2 \arpeggio <g d' f>2 \arpeggio \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <f a c>2\p <g b c>2 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <f,, f'>2\p <g g' d'>2 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 \stemUp c8\mf c8\rest c4\rest c2\rest | % 51

^\markup "笛声留在七音" g''2~ g16[ e8.] g4 \\\
\staff "1" <c'' e a>2 \arpeggio \chords "Am7" r2 \\
\staff "2" <a' e' g>2 \arpeggio r2 \\\
<g' a b>2 <e a>2 \\\
<a, a'>1 \\\
R1 | % 52
```

第 51 小节第一拍，镲只响了一下。亮声向四周散开，第二拍，方才每次都准时赶到的小鼓没来。脚下那股弹力一下子消失了。笛声却从第一拍就已经在唱，先从 A 落到 G，再落到 E，几个音都从前一拍的末尾拖进下一拍。原来清清楚楚的拍点，转眼就被这一口气抹平了。

第 29 小节，钢琴的回音一声比一声高，把笛声送到了空谷深处。这里钢琴两拍才轻轻漾开一次，笛声近得连拐弯时微微发虚、差一点没接上的气息都听得清。刚才那么多声音争着接话，如今每一个空隙，都只够听见这一口气的起伏。

底下仍照旧两拍换一次和弦。钢琴刚才拿来跳奏的那个 E，贯穿了前后两把琶音。第一把，左手把 F、C 和 E 摊开，右手托起一个 A 小三和弦。这个起下属作用的 F 大七和弦，里面已经藏着完整的主和弦。两手再拉开这么远，大七度的摩擦便只剩一层很薄的亮色。

第二把，左手三个音各上行一级，到了 G、D、F。右手的 A、C 跟着走到 B、D，唯独 E 留在原处。它现在是 G7 上方的十三音，和左手新来的 F 隔着大七度。笛子正好也从上面落到 E，等琴声换过了才往 D 退。钢琴把不和的两个音分置两端，笛子在中间替它们唱出一个去处。这个 G 一面把低音引向 A，一面又让刚才的音久久不散。

第三把终于落到 A。G7 里那个 B 如期升到了 C，低音却没有跟着落到 C，而是从 G 上行到 A。原本可以成为大调主音的 C，在这里成了 A 小和弦的三音。钢琴左手还带着七音 G，弦乐又把 G、A、B 三个音挨在一起拉住。钢琴弹完这一把就歇了，笛子偏偏拣那个 G 唱，往 E 落了一下，又折回 G。主和弦已经到了，笛声离主音还差一步。

```lyl.play
[title "m. 53-55"]
[staves "solo,{pr-pl},upper,lower,<hat>"]
[instrument-solo "Flute" "Fl."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]
[instrument-hat "Hi-Hat / Shaker" "Hat"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \clef "treble" a''2\p\< g2\! \\\
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" \ottava #1 <a'' c e a>2\pp \arpeggio \chords "Fmaj7" <b d a'>2 \arpeggio \chords "G9" \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "treble" <f c' e>2 \arpeggio <g d' f>2 \arpeggio \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <a' c>2\< <g b c>2\! \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <f,, f'>2 <g g'>2 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 R1 | % 53

^\markup "七拍的 A" a''1~ \\\
\staff "1" <a'' cs e g>2\p \arpeggio \chords "A7" r2 \\
\staff "2" <a' e' g>2 \arpeggio r2 \\\
<g' a b cs>2 <a b cs e>2~ \\\
<a, a' e'>2\< <a e' cs'>2\!~ \\\
R1 | % 54

^\markup "听弦乐的 G" a''2.\mf r4 \\\
\staff "1" \ottava #0 r1 \\
\staff "2" \clef "bass" r1 \\\
<a' b cs e>4.\< <a cs e g>8\ff~ \chords "A7" <a cs e g>4\! r4 \\\
<a, e' cs'>2.\ff r4 \\\
c2.\rest c8\rest \stemUp c8\mp | % 55
```

第二遍，笛声终于跨上那一步，长长地唱了一个 A。它再往下落到 G 时，钢琴却把 A 留在了最高处。上一遍这儿挂着的是 E，这次换成了 G 和弦的九音 A。低音还在 G 上，下一小节的落点已经从高处透了出来。

第 54 小节第一拍，笛声回到 A，一直唱到第 55 小节第三拍结束。钢琴左手也一个音没改，仍从 G、D、F 走到 A、E、G。可是右手落下去的三音从 C 变成了 C♯。这个 **A7** 站在主音上，却有了另一个和弦的属功能：里面的 C♯ 要往上找 D，G 要往下找 F，仿佛还得再走到小下属，才能把这一口气吐出来。[^secondary]

这七拍里，钢琴只弹了头两拍。接下来的五拍，弦乐越收越紧。先从和弦里抽走 G，留下紧挨着的 A、B、C♯，下方又把 C♯ 加厚。第 55 小节第二拍后半，弦乐忽然撤掉 B，把 G 挪到最高处，离笛子守着的 A 只有一步。那一线高声几乎就要被它淹没了。第三拍推到最响，第四拍笛声与弦乐齐齐停住。最叫人屏息的，反倒是停住以后那半拍。紧跟着一声很轻的金属响，像是脚还没迈出去，重心已经往前移了。

把刚才两遍琶音的距离收近，右手各取一条内声，便能听清为什么同样从 G 走到 A，第二次反而更紧。下面是钢琴的和声缩谱，保留左手的三条线，把右手移低，略去重复音和高处的装饰色彩。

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

第一遍，左手最上面的 F 升一个全音到 G，右手的 B 只升半音到 C，两声之间的增四度便收成了纯四度。第二遍，B 到 C♯ 也走了一个全音。**左手每次都在平行上移，第二遍连右手也跟着它，把整个三全音往上搬了一级。** 低音明明走完了那条再熟悉不过的路，最紧的两个音竟一起跟到了终点。难怪笛子越唱得安稳，底下越叫人坐立不安。

## 六、鼓声把人送到高处

```lyl.play
[title "m. 56-59"]
[staves "{pr-pl},upper,lower,<kick,lowtom,hightom,snare,hat,crash>"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]
[instrument-kick "Kick Drum" "Kick"]
[instrument-lowtom "Low Tom" "L. Tom"]
[instrument-hightom "High Tom" "H. Tom"]
[instrument-snare "Snare Drum" "Sn."]
[instrument-hat "Hi-Hat / Shaker" "Hat"]
[instrument-crash "Crash Cymbal" "Cym."]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 84 \staff "1" \clef "treble" ^\markup "左手抢先" <f a c>16\f[ \chords "F" <f a c>16 <g b>8] <a c>8[ <g b>16 <a c>16]~ <a c>16[ <a c>16 <g b>8] <g c>8[ <g b>8] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" <f,, f'>16[ <f f'>16 <f f'>8] <f f'>8[ <f f'>16 <g g'>16]~ \chords "G" <g g'>16[ <g g'>16 <g g'>8] <g g'>8[ <g g'>8] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <c' a'>4\f <b fs'>4 <g d'>2 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <f, c'>4\f <f b>4 g4 <g d'>4 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 \stemUp c8\f[ c8] c8.\rest c16 c16 c8\rest c16 c4\rest \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 R1 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 R1 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 c4\rest \stemUp c8\f c8\rest c16\rest c8 c16\rest c8 c8\rest \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 c8\rest \stemUp c8\f c8\rest c16 c16\rest c16 c8.\rest c8\rest c16[ c16] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 \stemUp c8\f c8\rest c4\rest c2\rest | % 56

\staff "1" <g' c>16[ \chords "Am7" <g c>16 <g b>8] <g c>8[ <g b>16 <g c>16]~ <g c>16[ <g b>8 <g c>16] <g d'>8[ e'16 g,16] \\
\staff "2" <a, a'>16[ <a a'>16 <a a'>8] <a a'>8[ <a a'>16 <a a'>16]~ <a a'>16[ <a a'>8 <a a'>16] <a a'>8[ <a a'>8] \\\
<e e'>2 <a e'>4 <e e'>8[ <e' g>8] \\\
<a, e' a>1 \\\
\stemUp c8[ c8] c4\rest c16 c8\rest c16 c4\rest \\\
R1 \\\
R1 \\\
c4\rest \stemUp c8 c8\rest c16\rest c8 c16\rest c8 c8\rest \\\
c8\rest \stemUp c8 c8\rest c8 c16 c8.\rest c8\rest c16[ c16] \\\
R1 | % 57

\staff "1" <a' c>16[ \chords "F" <a c>16 <g b>8] <a c>8[ <g b>16 <a c>16]~ <a c>16[ <g b>8 <g b>16] <g c>8[ <g b>8] \\
\staff "2" <f,, f'>16[ <f f'>16 <f f'>8] <f f'>8[ <f f'>16 <g g'>16]~ \chords "G" <g g'>16[ <g g'>8 <g g'>16] <g g'>8[ <g g'>8] \\\
<c' e>4 <b e>4 <g d'>2 \\\
<f, c'>4 <f b>4 <g d'>2 \\\
\stemUp c8[ c8] c4\rest c16 c8\rest c16 c4\rest \\\
R1 \\\
R1 \\\
c4\rest \stemUp c8 c8\rest c16\rest c8 c16\rest c8 c8\rest \\\
c8\rest \stemUp c8 c8\rest c8 c16 c8.\rest c8\rest c16[ c16] \\\
R1 | % 58

\staff "1" ^\markup "嗵鼓接过节奏" <a' c>16[ \chords "Am" <a c>16 <g b>8] <a c>8[ <g b>16 <a c>16]~ <a c>16[ <g b>8 <g b>16] c16[ a16 <b d>8] \\
\staff "2" <a, a'>16[ <a a'>16 <a a'>8] <a a'>8[ <a a'>16 <a a'>16]~ <a a'>16[ <a a'>8 <a a'>8] <a a'>8[ <a a'>16] \\\
<b' g'>2 <g g'>4. <e e'>8 \\\
<a, b'>2 <a g'>4. <a e'>8 \\\
\stemUp c8 c8\rest c8.\rest c16 c16\rest c16 c8\rest c4\rest \\\
c2.\rest c8\rest \stemUp c16\f[ c16] \\\
c2\rest c8\rest \stemUp c8\f c16[ c16] c8\rest \\\
c4\rest \stemUp c8 c8\rest c16\rest c16 c8\rest c4\rest \\\
c8\rest \stemUp c8 c8\rest c16 c16\rest c16 c8.\rest c4\rest \\\
R1 | % 59
```

第 56 小节第一拍砸得真痛快。A7 蓄足了向 D 小和弦解决的势头，落下来的却是响亮的 F 大三和弦。它和预期的小下属只差一个音，同样有 F 和 A，偏用 C 代替了 D。这样一来，C♯ 不必往上走，折回半音就能重入熟悉的 F 和弦。**要等着它解决的地方，正好成了重新出发的地方。**

这一下的分量还来自拍子。镲和低鼓、钢琴两手正面撞在一起，第二拍还没过完，左手的 G 八度已抢先闯进来。右手把 A、C 连过拍点，等低音换好才往下让到 G、B。低处催，上面拖，速度从 ♩ = 81 提到 ♩ = 84，听着却像忽然迈开了大步。走到 A，钢琴仍在敲那对 C 和 B，弦乐把 E 拉成八度。鼓点这样硬，背后的声音还是软的，倒有些像给自己壮胆。

```lyl.play
[title "m. 60-62"]
[staves "{pr-pl},upper,lower,<kick,lowtom,hightom,snare,hat,crash>"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]
[instrument-kick "Kick Drum" "Kick"]
[instrument-lowtom "Low Tom" "L. Tom"]
[instrument-hightom "High Tom" "H. Tom"]
[instrument-snare "Snare Drum" "Sn."]
[instrument-hat "Hi-Hat / Shaker" "Hat"]
[instrument-crash "Crash Cymbal" "Cym."]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 84 \staff "1" \clef "treble" \ottava #1 ^\markup "右手回到高处" e''16\mf[ \chords "Fmaj7" c16 g16 d16] e'16[ c16 a16 d,16] d'16[ b16 g16 d16] d'16[ b16 g16 d16] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" f,4 f'4 g,4 \chords "G" <g d' g>4 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <f c' a'>4\mf <f b f'>4 <g d' g>2 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <f, c'>4 <f b>4 g4 <g d'>4 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 \stemUp c8 c8\rest c8.\rest c16 c8.\rest c16 c4\rest \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 R1 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 R1 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 c4\rest \stemUp c8 c8\rest c16\rest c8 c16\rest c8 c8\rest \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 c8\rest \stemUp c8 c8\rest c16 c16\rest c16 c8.\rest c4\rest \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 \stemUp c8 c8\rest c4\rest c2\rest | % 60

\staff "1" c''16\<[ \chords "Am" b16 a16 d,16] a'16[ b16 c16 d16] e16[ f16 g16 f16] e16\![ d16 c32 b32 a16] \\
\staff "2" \clef "treble" <a e' a>4 <e' a>4 a,4 <e' a>4 \\\
<e a e'>4 <e d' e>4 <a e'>4. <b g'>8 \\\
<a, a'>2.~ <a a'>8[ <a b'>8] \\\
\stemUp c8[ c8] c4\rest c16 c8\rest c16 c4\rest \\\
c2.\rest c8\rest \stemUp c16[ c16] \\\
c2\rest c8\rest \stemUp c16 c16\rest c16[ c16] c8\rest \\\
c4\rest \stemUp c8 c8\rest c16\rest c16 c8\rest c4\rest \\\
c8\rest \stemUp c8 c8\rest c8 c16 c8.\rest c4\rest \\\
R1 | % 61

\staff "1" ^\markup "听弦乐的 C" e''16[ \chords "Fmaj7" c16 a16 e16] e'16[ c16 a16 e16] d'16[ b16 g16\f d16] d'16[ b16 g16 d16] \\
\staff "2" f,4 <c' f>4 g4 \chords "G" <d' g>4 \\\
<f c' a'>4.\< <f d' a'>8 <g c g'>4. <g b g'>8\! \\\
<f, c'>4. <f d'>8 <g c>4. <g b>8 \\\
\stemUp c8[ c8] c4\rest c16 c8\rest c16 c4\rest \\\
R1 \\\
R1 \\\
c4\rest \stemUp c8 c8\rest c16\rest c8 c16\rest c8 c8\rest \\\
c8\rest \stemUp c8 c8\rest c8 c16 c8.\rest c4\rest \\\
R1 | % 62
```

第 59 小节末尾，嗵鼓从高处滚到低处。紧接着第 60 小节第一拍，一声镲把高处的琴音衬得格外清楚，颗颗都亮了出来。第一趟，右手到了 G 就把大三和弦从上往下抖开，连弹两遍。接下来的 A 小和弦由左手和弦乐守住，腾出右手往上跑；钢琴刚掉头往下，嗵鼓也跟着由高到低应了一遍。鼓声几乎要抢到前面，下一小节第一拍，高处的 E 又清清楚楚地越了过去。开头那几声钢琴也是这样清亮，落键却极轻，四周静得能听见回音。这里隔着整片弦乐和鼓声，倒有了迎着风大声叫出一个名字的痛快。

第二趟更巧。第 62 小节，起先右手弹的整个是 A 小三和弦，放在左手的 F 上，正是刚才衬笛声的 F 大七和弦。换到 G，右手的三个音都往下走一级，左手却往上走一级。低音在催着回家，高处已先把回家要用的和弦让了出去。弦乐这时还在 G 上拉着 C，等到最后一个八分音符，才把四度让给三度 B。钢琴早已弹过好几回的音，等弦乐也认准了它，才真有了临到门口的迫切。

```lyl.play
[title "m. 63-64"]
[staves "vocal,{pr-pl},upper,lower,<kick,lowtom,hightom,snare,hat,crash>"]
[instrument-vocal "Voice" "Vox."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]
[instrument-kick "Kick Drum" "Kick"]
[instrument-lowtom "Low Tom" "L. Tom"]
[instrument-hightom "High Tom" "H. Tom"]
[instrument-snare "Snare Drum" "Sn."]
[instrument-hat "Hi-Hat / Shaker" "Hat"]
[instrument-crash "Crash Cymbal" "Cym."]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 84 \clef "treble" ^\markup "先听左手" r1 \\\
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" \ottava #1 a'32\mp\<[ b32 c32 d32 e32 f32 g32 a32] b32[ c32 d32 e32 f32 g32 a32\!\f b32] c32[ d32 e32 f32 g32 a32\> g32 f32] e32[ d32 c32 b32 a32 g32 f32 f32\!\mf] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" <a,, a'>4 <a' e' a>4 <a' c e>4 <e' g b>4 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <a' d a'>4 <a e' a>4 <c e a>4 <g b a'>4\f \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <a, a'>4 <e' c'>4 <e d'>4 <g d'>4 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 \stemUp c8\< c8\rest c4\rest c16 c8\rest c16 r4\!\ff \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 c2.\rest c8\rest \stemUp c16\ff[ c16] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 r2\< c8\rest \stemUp c16 c16\rest c16\!\ff[ c16] c8\rest \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 r4\< \stemUp c8 c8\rest c16\rest c16 c8\rest r4\!\ff \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 r8\< \stemUp c8 c8\rest c8 c16 c8.\rest r4\!\ff \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 R1 | % 63

^\markup "引子的旋律" a'2\mf( \grace { c32[ d32] } e2) \\\
\staff "1" <a'' e' a>8\mf[ \chords "Am" <a e'>8] <a e'>8[ <e a>8] <e a>8[ <c e>8] <c e>8[ <e, a>8] \\
\staff "2" <a,, a'>4 <a' e' a>4 <e' a>4 <c a'>4 \\\
a''8\mp[ e8 a,8 e8] a'8[ e8 c8 a8] \\\
\stemUp a2\mf e'2 \\
\stemDown a,1 \\\
R1 \\\
R1 \\\
R1 \\\
R1 \\\
R1 \\\
\stemUp c8\f c8\rest c4\rest c2\rest | % 64
```

第 63 小节，钢琴腾空而起。头两拍还听得清一粒一粒的音，到第三拍后半的高音 A，已经连成了一道光。右手随即掉头往下，左手还在往上举。两手迎面靠近，下一小节又一下子分到钢琴的两端。落下来的第一声格外响，四周反倒显得空旷。

这次腾空的劲头，来自左手的四拍。它从很低的 A 八度起身，添进 E，再把三音 C 补齐，到第三拍才托起完整的主和弦。第四拍，左手翻到 E 小三和弦，低弦落到 G 又添上 D，合起来有了 G 大和弦的根、三、五音，另带着 E。才刚落稳，音乐又退回了主和弦前面那一步。高、低嗵鼓恰在这拍接连滚下，下一拍只剩一声镲。低音第二次抵达 A，才听清人声也在唱 A。

## 七、同一把和弦，八次落下

```lyl.play
[title "m. 64-67"]
[staves "vocal,{pr-pl},upper,lower,<crash>"]
[instrument-vocal "Voice" "Vox."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]
[instrument-crash "Crash Cymbal" "Cym."]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 84 \clef "treble" ^\markup "引子旋律回归" a'2\mf( \grace { c32[ d32] } e2)~ \\\
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" \ottava #1 <a'' e' a>8\mf[ \chords "Am" <a e'>8] <a e'>8[ <e a>8] <e a>8[ <c e>8] <c e>8[ <e, a>8] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" <a,, a'>4 <a' e' a>4 <e' a>4 <c a'>4 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" a''8\mp[ e8 a,8 e8] a'8[ e8 c8 a8] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" \stemUp a2\mf e'2~ \\
\stemDown a,1 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "percussion" \staffLineCount #1 \stemUp c8\f c8\rest c4\rest c2\rest | % 64

^\markup "第三拍低弦先换到 D" e'4 d8\<([ e8] fs8.[ g16] fs8\![ d8]) \\\
\staff "1" <a'' e' a>8[ \chords "Am" <a e'>8] <a e'>8[ <e a>8] <e a>8[ <c e>8] <c e>8[ <a c>8] \\
\staff "2" <a,, a'>4 e''4 r4 <d fs>4 \chords "D7" \\\
a''8[ e8 a,8 e8] a'8[ e8 c8 a8] \\\
\stemUp e4 d8[ e8] fs8.[ g16] fs8[ d8] \\
\stemDown a,2 d2 \chords "D(add9)" \\\
R1 | % 65

^\markup "C 回到三音" c'8([ d8] e2\f) r4 \\\
\staff "1" <a'' e' a>8[ \chords "Am" <a e'>8] <a e'>8[ <e a>8] <e a>8[ <c e>8] <c e>8[ <e, a>8] \\
\staff "2" <a,, a'>4 <e'' a>4 <a, a'>4 <e' a>4 \\\
a''8[ e8 a,8 e8] a'8[ e8 c8 a8] \\\
\stemUp c8[ d8] e2.~ \\
\stemDown a,1~ \\\
R1 | % 66

r2. g''4 \\\
\staff "1" <a'' e' a>8\<[ <a e'>8] <a e'>8[ <e a>8] <e a>8[ <c e>8] <a c>8\![ <a c>8] \\
\staff "2" <a,, a'>4 <e'' a>4 <e c'>4 <e a>4 \\\
a''8[ e8 a,8 e8] a'8[ e8 c8 a8] \\\
\stemUp e2. g4 \\
\stemDown a,4 e2 \chords "Am/E" g4 \chords "Am7/G" \\\
R1 | % 67
```

第 64 小节第一拍，人声和钢琴一同进来，最鲜明的却还是近处一片清亮的琴音。后面那道略带鼻音的吟唱慢慢涨起来，直到第 65 小节第三拍唱到 F♯，在 G 上轻轻拐了个弯，引子的轮廓才清晰起来。连那两个俏皮的小装饰音都回来了。第一次钢琴弹到 E，下一小节得停一拍才接着说；现在人声一口气把 E 拖过了小节线。

这八小节里，钢琴右手每次回到高处，第一把都按 **A–E–A**。外面是一个八度，里面填一个五度。既没有 C，也没有 C♯，甚至连 A 是不是根音，都得等下面的声部来定。前四小节，钢琴左手每次都用很低的 A 八度接它。后四小节，左手先换到 F，再到 G，最后两次才回到 A。高处那片清亮的琴音始终在同一个地方，底下的和声却已走完了两句。

### 一趟琶音，两种步子

第 64 小节，右手从 A 的八度往下，依次落在 A–E、E–A、C–E，最后落到低处的 E–A。只取每一把最上面的音，从高到低只有 A 和 E 交替，音域却跨了整整两个八度。决定小调色彩的 C 藏在双音的下方。真正使它连成一片的，是中间三对双音每对都弹两下：**前一拍的后半拍先弹出新的双音，下一拍正拍再把它弹一遍。** 左手恰在第二下换位置。同一对音，头一下领着左手走，第二下又和它碰在一起。琴槌的声音清清楚楚，和声却像一口气铺到了底。

第一拍左手只给根音，第二拍加进五音 E，第三拍仍是 E 和 A。等到第三拍后半，右手才把三音 C 带进来，第四拍左手再从低处接住这个 C。人声早已从 A 唱到了 E，钢琴用了大半小节，才把开头空旷的五度填成温暖的 A 小三和弦。低弦始终拉着 A，左手最后落到 C，整片和声仍稳稳地立在主音上。

弦乐的步子又不一样。中弦低一个八度跟着人声唱，上方的弦乐却把钢琴一小节的路分成两趟。到了第三拍，钢琴已经落低，弦乐忽又从高音 A 出发，穿过还在往下走的钢琴双音。

### 右手还在弹 A 小和弦，低音已经到了 D

第 65 小节只在右手最后一下改了落点，和声却在半途拐了弯。前两拍仍在主和弦上。第三拍，钢琴左手恰好休止，低弦先落到 D，人声和中弦同时唱出 F♯。这时右手按着的 E、A，原来是主和弦的五音和根音，一下变成了 D 大和弦的九音和五音。后半拍琴声落到 C、E，又添了小七度。到第四拍，左手才把 D、F♯ 按实，右手最后落在 A、C，**两手各弹一对三度，合起来恰好是一把 D7**。

这一次 D7 保留了引子里大下属的作用，没有按属七和弦的惯性走向 G。第 66 小节低音直接回到 A，刚才右手最后那声 C，恰由人声在同一音高上接了过去。七音就地变回了主和弦的三音。引子里大下属回主和弦，只有一闪而过的亮色；这里多出来的那一点牵挂，来自右手迟迟不肯离开原来的琶音。换了低音，旧和弦的音反倒把新和弦最有味道的七度、九度都唱了出来。

第 67 小节，旋律空了三拍，直到第四拍才挑起一声 G。和引子第 6 小节一模一样。那时，上面迟迟没有声音，底下只有一把渐渐消失的空五度。这一次，人声歇了，中弦还把上一小节的 E 多唱了三拍，钢琴和上方弦乐照旧一趟趟从高处落下来。**同样长的停顿，头一回像把话咽了回去，这一回，只是从容地换一口气。**

等人声重新开口，中弦也从 E 转到 G，最低处的弦声同时落在 G 上。钢琴却把 A、C 这对双音提早了半拍，第四拍连弹两下。上一拍还是以 E 为低音的主和弦，到了这一拍，钢琴的 A、C、E 一个没换，合起来已是七音在低音的 **Am7/G**。

**跨过小节线，低音从 G 下到 F，上方的 A、C、E 却全都留了下来。** A 从根音变成三音，C 从三音变成五音，E 从五音变成大七音。前一句收尾的 Am7/G，就这样接到了下一句开头的 Fmaj7。

```lyl.play
[title "m. 68-69"]
[staves "vocal,{pr-pl},upper,lower"]
[instrument-vocal "Voice" "Vox."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 84 \clef "treble" ^\markup "同一把 A–E–A" a''4.\f( \tuplet 3/2 { b16[ a16 g16] } a2)~ \\\
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" \ottava #1 <a'' e' a>8\f[ \chords "Fmaj7" <a c>8] <a c>8[ <e a>8] <e a>8[ <c e f>8] <c e>8[ <a c>8] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" <f,,, f'>4 <f'' a>4 <f c'>4 <f a>4 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" a''8\mf[ c,8 a8 f8] a'8[ f8 c8 a8] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" \stemUp a'1~ \\
\stemDown <f,, c''>2\f <f' c'>2 | % 68

^\markup "两次落到 G" a''4. g8~ g8[ d8] d4 \\\
\staff "1" <a'' e' a>8[ \chords "G6/9" <a e'>8] <a e'>8[ <a d>8] \chords "G(add9)" <a d>8[ <g b>8] \chords "G" <g b>8[ <d g>8] \\
\staff "2" <g,, g'>4 <d'' g>4 <g b>4 <d g>4 \\\
a''8[ d,8 b8 g8] g'8[ d8 b8 g8] \\\
\stemUp a'4. g8~ g8[ d8] d4 \\
\stemDown <g, g'>1 | % 69
```

### 低音往上，右手往下

第 68 小节第二拍后半，人声用一个三连音唱出那个带笑的小转弯。钢琴左手从第一拍极低的 F 八度起身，往后每拍都守着 F，交替配上 A 和 C，把下属功能的降六级和弦撑得很宽。右手的第一把还是 A–E–A，第二下却不再重复开头几小节的 A–E，而是早早落到 A–C。第一把里露出的 E 随即让给了 C，大七度的那一点酸楚才露面就松了。到第三拍后半，右手又把 C、E、F 一起按下去。开头远隔好几个八度的 F 和 E，竟在同一只手里挤成了半音。人声转完那一圈，仍停在高音 A 上，里面细细的颤动却越来越清楚。下面的声音从相隔几个八度聚到只差半音，衬得歌声在原处也能慢慢长大。

第 69 小节，低音从 F 升到 G，右手仍从原处起步。刚才 F 和弦的三音 A、大七音 E，现在成了 G 上方的九度和六度。左手第二拍补上 D，上方弦乐也带出 B，合起来是带六度、九度的 G 大和弦。它承担着把音乐送回主和弦的属功能，右手却一直拖到第三拍后半，才把那些额外的音一层层卸下来。

先是 E 往下退到 D，右手还留着 A；再是 A–D 落到 G–B，最后只剩 D–G。前一次退让正赶上人声从 A 叹到 G，后一次却比人声晚了整整一拍。[^delay] 这便是一声叹息从远处传到近处的来由。人声与中弦先落，钢琴稍后才在高处应它。等右手终于只剩一个干净的四度，底下的 G 也要走了。

```lyl.play
[title "m. 70-71"]
[staves "vocal,{pr-pl},upper,lower"]
[instrument-vocal "Voice" "Vox."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 84 \clef "treble" e'2\>~ e4\! r4 \\\
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" \ottava #1 <a'' e' a>8\f[ \chords "Am" <a e'>8] <a e'>8[ <e a>8] <e a>8[ <c e>8] <c e>8[ <a c>8] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" <a,, a'>4 <a' e'>4 <e' c'>4 <e a>4 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" a''8[ e8 a,8 e8] a'8[ e8 c8 a8] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" \stemUp e2. r4 \\
\stemDown a,2 e'2 \chords "Am/E" | % 70

^\markup "C 下方的低音" \grace { c'32[ b32] } c2 r4 g'8\mp[ e8] \\\
\staff "1" <a'' e' a>8[ \chords "Am" <a e'>8\>] <a e'>8[ <e a>8] <e a>8[ <c e>8] <c e>8[ <e, a>8\!] \\
\staff "2" <a,, a'>4 <e'' a>4 <e c'>4 <e a>4 \\\
a''8[ e8 a,8 e8] a'8[ e8 c8 a8] \\\
\stemUp c2 r4 g'8[ e8] \\
\stemDown a,4 d4 \chords "Am/D" c4 \chords "Am/C" e4 \chords "Am7/E" | % 71
```

### 回到 A，琶音还是那一趟

第 70 小节，人声从 D 升到 E，低音也从 G 升到 A，两个外声部一起回到主和弦。右手又从高处落下一趟。**这一小节和第 65 小节，右手的八次触键逐音相同。** 差别全在底下。上一回第四拍，左手弹 D、F♯，右手落在 A、C，拼成了 D7；这一回，左手弹 E、A，右手仍落在 A、C，拼成的却是以 E 为低音的 A 小三和弦。上一回是把和声带出去，这一回只是给刚回到的主和弦换个转位，让它多停一会儿。

第 71 小节，右手换回第 64 小节的原型，连最后一下低处的 E–A 也一样。钢琴两手用的始终只有主和弦的三个音。句尾那一点曲折，全由低弦绕出来。歌声把 C 唱足两拍，头一拍底下是 A，第二拍换成 D，于是原来安稳的三音 C 和旁边的 E，重又有了七度、九度的牵扯。这次没有 F♯，也没有本位 F，听不出一个明确的大小三度，记作 **Am/D** 更贴切。歌声一收，低音退到 C，再到 E，主和弦的两个转位接连掠过。人声和中弦临走前补了两声 G、E，七音轻轻擦过，又回到五音上。

这两句都从同样的高度落下。前一句在主和弦与大下属之间往返，后一句循着主题熟悉的降六级、降七级回到主和弦。八次起手一模一样，真正改写每一趟琶音的，常常是它落到一半时，低处换掉的那一个音。

## 八、还是七拍

```lyl.play
[title "m. 72-75"]
[staves "vocal,{pr-pl},upper,lower"]
[instrument-vocal "Voice" "Vox."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 84 \clef "treble" ^\markup "F 上方的 B" d'2.\mf c4 \\\
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" b''16\mf[ \chords "F" c16 b16 e,16] b'16[ c16 b16 e,16] b'16[ c16 b16 e,16] b'16[ c16 b16 e,16] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" f,8[ c'8] f8[ c8] f8[ c8] f8[ c8] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <f a>2\mp f2 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" \stemUp d2.\mp c4 \\
\stemDown <f,, f'>1~ | % 72

^\markup "F♯ 先到" b'4.\<( c8 d4 e8.[ fs16\!])~ \\\
\staff "1" b''16\>[ c16 b16 d,16] b'16[ c16 b16 d,16] b'16[ c16 b16 d,16] b'16[ c16 b16\! d,16] \\
\staff "2" f,8[ c'8] f8[ c8] f8[ c8] f8[ c8] \\\
f1 \\\
\stemUp b4. c8 d4 e8.[ fs16]~ \\
\stemDown <f,, f'>2 f4 e4 | % 73

fs'4 a2.\f~ \\\
\staff "1" a''16[ \chords "D" b16 a16 d,16] a'16[ b16 a16 d,16] a'16[ b16 a16 d,16] a'16[ b16 a16 d,16] \\
\staff "2" d,8[ a'8] d8[ a8] d8[ a8] d8[ a8] \\\
<a' fs'>1\mf~ \\\
\stemUp fs1~ \\
\stemDown <d,, d'>1~ | % 74

^\markup "听内声的 C" a''2.\< g4\! \\\
\staff "1" a''16\>[ \chords "D" b16 a16 d,16] a'16[ b16 a16 d,16] a'16[ b16 a16 d,16] a'16\mp[ b16 a16\! d,16] \\
\staff "2" d,8[ a'8] d8[ a8] d8[ a8] d8[ a8] \\\
<a' fs'>4 <c fs>4 \chords "D7/A" <b fs'>4 <g c>4 \\\
\stemUp fs2. g4 \\
\stemDown <d,, d'>4 a'4 a8[ b8] c4 | % 75
```

第 72 小节第一拍，声音忽然柔下来。人声往低处唱，里面透出一层圆润、稍暗的弦声。音色里又有了第 51 小节笛声初起时的那份孤单。两处的底色也很近，都是低低的 F，上面还留着大七音 E。那时一把琶音散开，琴声渐稀，把空处留给了笛子。这里钢琴却一拍也不肯空，细细地在 B 和 C 之间绕。人声从 D 慢慢退到 C，又退到 B，恰好停在琴声每拍都要回来找的地方。

照前面的习惯，F 低音一来，接下来该轮到 G。这里 F 偏偏赖着不走。头两拍有 A、有 C，听得出是大和弦；随后上弦撤掉 A，只留下 F，钢琴还在上方一遍遍碰 B。原先大七和弦上闪一下就走的升十一音，少了三音的衬托，渐渐只听得见它与低音之间空落落的增四度。钢琴每拍末尾的 E 也悄悄换成了 D，提前一小节，替下一片和声预备好了根音。

最动人的一瞬很短。低音从 F 退到 E，人声和中弦却从 E 抢先迈上 F♯。上弦仍有本位 F，两个颜色擦身而过，只挤了一个十六分音符。[^delay] 等低音再退到 D，刚才发紧的 F♯ 一动也不用动，已经是大下属和弦的三音。第一次是 D 在下面等 F 变亮，这一次轮到 F♯ 在上面等 D 来接它。人声随即舒展开来，唱到 A，钢琴也把绕了八遍的音型往下挪，跟着它在 A 上打转。眼看已经到了句尾，歌声却在这个 A 上又流连了六拍。

这六拍里，弦乐的变化很细。歌声还停在 A，内声已经从 A 换到 C，再往下挪到 B。换到 C 的一拍，底下是 A，上面有 F♯，一瞬间又听见 D7 的紧张。若真把 G 当作目的地，C 往下走到 B，F♯ 往上走到 G，刚好合拢。这里却拆开来做。C 先走，F♯ 又留了一拍；等它终于到了 G，低音反而走到了 C。一个和弦的两个倾向音都走了想走的路，预想中的 G 大和弦却没落地。[^secondary] 等下一声低低的 F 响起，熟悉的主题已经在唱了。

```lyl.play
[title "m. 76-77"]
[staves "vocal,{pr-pl},upper,lower"]
[instrument-vocal "Voice" "Vox."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 84 \clef "treble" ^\markup "钢琴移到人声下方" a''4.( \tuplet 3/2 { b16[ a16 g16] } a2)~ \\\
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" <f c'>8\f\<[ \chords "F" <e a>8] <e a>8.[ <a, e'>16] <a e'>8.[ <a g'>16] <a g'>8.\![ <a d>16] \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" <f,,, f'>8[ c''8] f8[ c8] f8[ c8] f,8[ c'8] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <f a>2\< <a c e>4 <a c>4\! \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <f,, c' c'>2\f <f f' a>2 | % 76

^\markup "三度向上" a''8\ff[ g8]~ g2. \\\
\staff "1" <a d>8.[ \chords "G" <g b>16] <g b>8.[ <a c>16] <a c>4\ff <b d>4 \\
\staff "2" g,,8[ g'16 f'16] d8[ g8] d8[ g8] d8[ g,8] \\\
a'4\f g4 <g c>2 \\\
<g, a'>4 <g g'>4 <g g' c>2 | % 77
```

第 76 小节第一拍，琴声一下从歌声上方降到它的脚下。刚才高音区不停打转的十六分音符，换成了有分量的双音。左手从很深的地方弹开，右手较低的那个声部从 F 经 E 落到 A，就守在那里。另一声部先配 E，换到 G，再换成 D。放在 F 的底色上，大七度的微酸、九度的空阔，最后都收进一个很朴素的四度 A、D 里。

这对音只先露了一个十六分音符，换到 G 低音又弹一下。方才额外添上的 D 找到了位置，成了 G 的五音；原来稳稳当当的 A 却忽然悬在九度上。第 77 小节第一拍后半，人声从 A 滑到 G，钢琴又迟一个十六分音符才跟着叹下去。比前一回隔了整整一拍的回声贴得近多了。最响的地方，这一声往下滑的弯竟这样软。

歌声停在 G，钢琴却从刚落下的那对三度开始，一级一级往上推。G、B 把和弦按实；挪到 A、C，主和弦的根音和三音仿佛提前到了，底下的 G 却纹丝不动；再挪到 B、D，明明又回到 G 的和弦音，弦乐还把刚才的 C 拉着不放。最后这一下，钢琴的 B 和弦乐的 C 隔着半音。近处的琴声还在使劲往上走，远处那声叹息却没有散。

前一次，笛声守着一个音，弦乐越挤越紧，最响处忽然断了。这里钢琴也推到了强音，歌声却先软下来，顺势把下一句接了过去。前一次的紧张，急着要有个下文；这一回的酸楚，倒像是舍不得这句话这么快唱完。

```lyl.play
[title "m. 78-79"]
[staves "vocal,{pr-pl},upper,lower"]
[instrument-vocal "Voice" "Vox."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 84 \clef "treble" ^\markup "第二个七拍" a''1~ \\\
\key a \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" e4 \chords "Am" g4\> a4 b4\! \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" a,,8[ a'8] c8[ e8] a8[ c8] e8[ c8] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <e a>2 <a c>2 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <a, e' a>2\> <a e' c'>2\! | % 78

^\markup "钢琴接着唱" a''2\>~ a4\! r4 \\\
\staff "1" c'4\mp\> d4 e4 g4\! \\
\staff "2" \clef "treble" a8[ c8] e8[ a8] r8 e8 a,4 \\\
<a' c>4\> <a d>4 <a e'>4 a4\! \\\
<a, a' e'>1 | % 79
```

第 78 小节第一拍，歌声回到 A。又是七拍。

两次都是从 G 走到 A，过了两小节，钢琴又从 F 起头。笛声那一次，钢琴只弹一把，把 C♯ 和 G 留给弦乐，三全音的张力一直悬到停顿前。这一次，左手从最低的 A 爬上来，碰到的第一个三音就是本位 C。右手随后也弹到 G，却不在那里停，下一拍就走到了 A。**三音相差半音，同样七拍的长音便有了相反的去向。** 笛声底下的属七和弦还催着音乐往前走，人声底下的主和弦却稳得足以让另一句旋律从容展开。

笛声那七拍，钢琴只陪了开头两拍。歌声这七拍，钢琴从第一拍起就一拍一个音，接过上一句末尾那对三度的上声部，从 D 走到 E，接着往上唱。走到 B，恰好用完一小节；跨过小节线，弦乐已把 C 预备好了，陪着它走 D、走 E。

第 79 小节，钢琴和人声都在渐弱，琴声却一声比一声清楚。歌声拖着同一个元音，颤动渐渐变细；钢琴每走一步，都有一次清晰的起音。到了第四拍，人声收住，钢琴还要往上走到 G。一直停在原处的那个声音渐渐远了，一路往上走的那个，反倒近在跟前。

```lyl.play
[title "m. 80-83"]
[staves "{pr-pl},upper,lower"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-upper "Strings" "Str. I"]
[instrument-lower "Cello" "Str. II"]

\key a \minor \numericTimeSignature \time 4/4 \tempo 4 = 84 \staff "1" \clef "treble" ^\markup "弦乐只送半句" \grace { c'32[ e32] } a4. \chords "F/A" \tuplet 3/2 { b16[ a16 g16] } a2 \\
\key a \minor \numericTimeSignature \time 4/4 \staff "2" \clef "treble" f,8[ c'8] f8[ a8] c8[ a8] c8[ a8] \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "treble" <a' a'>4.\pp r8 r2 \\\
\key a \minor \numericTimeSignature \time 4/4 \clef "bass" <a, a'>4\pp r2. | % 80

\staff "1" r4 g''4\p c4. g8 \\
\staff "2" g8[ \chords "G" d'8] g8[ b8] d4 r4 \\\
r1 \\\
r1 | % 81

\staff "1" ^\markup "C 还原" a''4\> \chords "Am" d,4 <c e>4 g'4\! \\
\staff "2" a8[ e'8] a4 a8[ e8] r4 \\\
r1 \\\
r1 | % 82

\staff "1" ^\markup "C♯" r8. <e' a cs e>16\pp \arpeggio~ \chords "A" <e a cs e>2. \\
\staff "2" r8 <a e' a>8 \arpeggio~ <a e' a>2. \\\
r1 \\\
r1 | % 83
```

第 80 小节第一拍，钢琴从那个 G 轻轻接到 A，又转了一回小弯。人声与弦乐的余韵还没散尽，忽然又听得出这架琴有多小。它接得太自然了，仿佛中间什么也没发生。偏在这一刻，刚才那一大段快活才显得那么远。

原来交接时，弦乐还多留了一点。钢琴左手已经从 F 起步，低弦却把上句的 A 留了一拍，合起来先是 F 大三和弦的第一转位。低音还没离开主音，下一句已经开始。上面的 A 多留半拍，恰好在钢琴要弹三连音时撤干净。第一次听到这句，钢琴转完了弯，弦乐才进来替它接长尾音。这一次，弦乐把它送到转弯的地方，就让它自己弹下去了。开头带着几分天真的那声招呼，到这里轻得很体贴。

最后的 G 和弦仍旧领回 A 小和弦。第 82 小节第三拍，右手那对 C、E 清清楚楚。第四拍单独响起的 G 又给句尾留了一点悬念。第 83 小节第一拍，左手等了半拍才从低处轻轻滚出空五度，和引子末尾遥相呼应。右手再晚一个十六分音符把 C♯ 放进去，顶上亮了一点。小调作品用同名大调主和弦作结，叫皮卡第三度。[^picardy] 这里最见分寸的是，先让小调好好地结束，再补上这一点暖意。前一次 C♯ 来时，G 还和它一同响着；这一次，G 已在前一小节独自响过，陪着 C♯ 的只剩 A 和 E。它哪里也不用去了。

最后那把和弦在第一拍就弹完了，余下整整三拍。引子里，钢琴空出三拍，等来一声 G；再现时，人声也等了三拍，在同一个 G 上开口。这一次，三拍过去，再没有新的声音。只有和弦顶上那一点亮慢慢淡下去，淡到分不清究竟在哪一刻结束。

开头的安静叫人等着下一声，末尾的安静却叫人留恋上一声。

[^jiuhua]: [《开发者爆料之〈天涯明月刀〉民乐音律篇》](https://news.17173.com/content/2013-08-06/20130806084303310_all.shtml)，17173，2013 年 8 月 6 日，见「Track 4：时光钢琴曲」一节，记述了孟家庭院的场景、片段的扩写与首测时的用途。
[^tu]: 参与早期配乐录制的笛手屠化冰在[笛子与吉他版《时光》](https://www.bilibili.com/video/BV1p54y1B7FS)的简介里回忆了这段旋律的创作、钢琴版的改编和命名。
[^variation]: [《水墨国风音画一体 〈天涯明月刀〉音乐点评赏析》](https://news.17173.com/content/2015-07-19/20150719005526605_all.shtml)，17173，2015 年 7 月 19 日，见「时光（风之誓言）」「水榭藏锋（九华白昼）」与「重归九华」。
[^score]: 这是为对照录音整理的转写谱，并非官方总谱。钢琴据 MIDI 整理，笛声、无词人声、弦乐分部及打击乐依混音听辨。人声的装饰音、自由跑句的节奏和末尾余响作了近似处理。谱例省去整段休止的声部。再现段中弦与人声的分配、上方弦乐的分解音型是按录音推想的一种写法。和弦标记只提示骨架。第 51–54 小节的琶音按钢琴两手标记，另附一例缩谱；第 64–71 小节则计入低弦与旋律，斜线右侧标出实际低音。
[^aeolian]: Megan Lavengood，[Modal Schemas](https://viva.pressbooks.pub/openmusictheory/chapter/modal-schemas/)，*Open Music Theory*，第 2 版。这里的降号以同主音大调为参照。书中特别区分以主和弦为目标的终止和周而复始的循环；本文只把有收束作用的那几次称为终止。
[^slash]: 斜线右边是低音，G/A 表示在低音 A 上弹 G 大三和弦。和弦符号及延伸音的记法见 Megan Lavengood，[Chord Symbols](https://viva.pressbooks.pub/openmusictheory/chapter/chord-symbols/)，*Open Music Theory*，第 2 版。
[^delay]: 前一个和弦的音留到下一个和弦里，再向下级进解决，是延留音；下一个和弦的音提前出现，是先现音。参见 John Peterson，[Embellishing Tones](https://viva.pressbooks.pub/openmusictheory/chapter/embellishing-tones/)，*Open Music Theory*，第 2 版。
[^secondary]: 关于副属和弦与暂时主音化，参见 Megan Lavengood、John Peterson，[Tonicization](https://viva.pressbooks.pub/openmusictheory/chapter/tonicization/)，*Open Music Theory*，第 2 版。这里借副属关系说明预期的去向，并不表示乐曲已经转调。
[^picardy]: Brian Jarvis，[Modal Mixture](https://viva.pressbooks.pub/openmusictheory/chapter/modal-mixture/)，*Open Music Theory*，第 2 版，见「Picardy Third」。
