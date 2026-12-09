---
title: 一首夜曲的两个身份
tags:
  - chopin
  - nocturne
  - music-analysis
subtitle: 肖邦《降 D 大调夜曲》Op.27 No.2 的和声、变奏与呼吸
categories:
  - 音乐
  - 音乐分析
date: 2026-12-06 16:20:00
---


```lyl
\staff "1" \key df \major \time 6/8 \tempo "Lento sostenuto" 4.=50 s2. \\
\staff "1" \clef "treble" s2. \\
\staff "2" \clef "bass" \stemDown df,,16\sustainOn[ f''(-1-3 af, f'-1 df)-2-4 f,(-5] df[ f' af, f' df f,)] | 
```

夜曲大概是肖邦作品里最容易被听成"背景音乐"的一类。旋律漂亮，伴奏规整，情绪温和，于是它常常在咖啡馆里被执行成一串没有重量的音响。可如果真把 Op.27 No.2 的谱子摊开，会看到一件怪事：这首曲子从头到尾都是 6/8 拍，速度标记只有开头的 *Lento sostenuto*，没有一次调号之外的剧烈转折，可是它的张力却一直在涨——涨到第 42 小节的时候，你会觉得这个降 D 大调的"温柔"已经绷到了极限。

这篇文章想解释的就是这件事：一首结构上如此"不变"的曲子，为什么听起来那么不安。

<!-- more -->

全曲谱面如下（点击 ▶ 可直接试听；记谱由 OMR 标注结果人工校订，共 77 小节）：

```lyl.play
[title "Nocturne in D♭ major, Op. 27 No. 2"]
[composer "Frédéric Chopin"]

\staff "1" \key df \major \time 6/8 \tempo "Lento sostenuto" 4.=50 s2. \\
\staff "1" \clef "treble" s2. \\
\staff "2" \clef "bass" \stemDown df,,16\sustainOn[ f''(-1-3 af, f'-1 df)-2-4 f,(-5] df[ f' af, f' df f,)] | %1

\staff "1" \key df \major \time 6/8 \stemDown f'4.( ef8[ df8. f,16-1]) \\
\staff "2" \stemDown df,16([ f' af, f' df f,)] df(\mp[ f' af, f' df f,)] | %2

\staff "1" \key df \major \time 6/8 \stemUp af'4.-1-2~ \stemDown af8((\<[ df) f\!)] \\
\staff "2" \stemDown df,16([ f' af, f' df f,()] df[ f' af, f' df f,)] | %3

\staff "1" \key df \major \time 6/8 \stemDown bf''4.~-5 bf16-4([ af e-2 f-1-3 c df)] \\
\staff "2" \stemDown df,16([ f' af, f' df f,)] df([ f' af, f' df f,\sustainOff)] | %4

\staff "1" \key df \major \time 6/8 \stemUp a'2.(-> \\
\staff "2" \stemDown df,,16\sustainOn[ gf'' a, gf' ef gf,-5] df-5[ gf' a, gf' ef gf,\sustainOff] | %5

\staff "1" \key df \major \time 6/8 \stemDown bf'4.) bf16\rest c'(-5[ bf-4 f-1 af-3 gf)\!-2] \\
\staff "2" \stemDown df,16\sustainOn[ gf' bf, gf' ef gf,] df[ gf' bf, gf' ef gf,\sustainOff] | %6

\staff "1" \key df \major \time 6/8 \stemDown f'4-1 ef8\<-3~ ef-2([ f gf)\!-4] \\
\staff "2" \stemDown c,16\sustainOn[ gf'' a, gf' ef gf,\sustainOff] bf,\sustainOn[ gf'' bf, gf' ef gf,\sustainOff] | %7

\staff "1" \key df \major \time 6/8 \stemUp \grace { gf''8(\trill\trill\f } \stemDown gf'4.)-5 \stemUp \grace { ef8[ df bff gf ef-3] } \stemDown c16\<-2-.[ df(-3-. d-1-. ef-. f\!-. gf-4-.]) \\
\staff "2" \stemDown bff,16\sustainOn[ gf'' bff, gf' df ef,\sustainOff] af,\sustainOn[ gf'' af, gf' c, ef,\sustainOff] | %8

\staff "1" \key df \major \time 6/8 \stemDown g''4(-1~ g32[ af bf) af-1] f4.~ \\
\staff "2" \stemDown df,,16\sustainOn[ e'' g, e' bf df,\sustainOff] df,\sustainOn[ f'' af, f' df f,\sustainOff] | %9

\staff "1" \key df \major \time 6/8 \stemDown <df' f>8(\<[ <ef gf>8.-3\p <bf df>16\>\!-1-2] <c ef>8-1-4[ <df f>-3-5 <a c>\!-1-2]) \\
\staff "2" \stemDown bf,16\sustainOn[ f'' bf, f' df f,\sustainOff] bf,\sustainOn[ f'' a, f' ef f,\sustainOff] | %10

\staff "1" \key df \major \time 6/8 s4. \stemDown bf'8\< \tuplet 3/2 { a16(-1[ bf-2 b)-2] } s8 \\
\staff "1" \stemDown <c' ef>8-1->[ <bf df>16-2-3] bf32\rest <df bf'> \tuplet 3/2 { <df bf'>16([ <c af'> <bf gf'>)\!] } \stemUp f'4-> \tuplet 3/2 { <c f>16-1-.[ <df f>-2-. <ef f>\!-3-.] } \\
\staff "2" \stemDown bf,16\sustainOn[ f'' bf, f' df f,\sustainOff] f,\sustainOn[ f'' c f ef a,\sustainOff] | %11

\staff "1" \key df \major \time 6/8 \stemDown <df' f>8(-2-4[ <ef gf>8.-3-5 <bf df>16(-1-2] \stemUp \grace <bf df>8 \stemDown <df f>16.-2-5[ <c ef>32-1-4] \stemUp \grace f8 \stemDown \tuplet 3/2 { <c ef>16(-2-4[ <bf df> <c ef>)] } <df f>16-.[ bf32\rest <a c>(-1-3] \\
\staff "2" \stemDown bf,16\sustainOn[ f'' bf, f' df f,\sustainOff] bf,\sustainOn[ f'' a, f' ef f,\sustainOff] | %12

\staff "1" \key df \major \time 6/8 s2 s8. s32 \stemDown af''] \\
\staff "1" s4 \stemDown df'8[ d16 af'] \tuplet 3/2 { d,16[ a' d,\!] } af'16 s \\
\staff "1" \stemDown <c' ef>8-2-4->[ <bf df>16] bf\rest \stemUp bf'8(-3->~[ bf16 cf-2-4] \tuplet 3/2 { bf16(-1-3[ af-2-4 bf)-1-3] } f'16-2-5 af,32\rest bf \\
\staff "2" \stemDown bf,16\sustainOn[ f'' bf, f' df f,\sustainOff] bf,\sustainOn[ af'' bf, af' d, f,\sustainOff] | %13

\staff "1" \key df \major \time 6/8 \stemDown <gf'' bf>8(-2-4[ <af cf>-3-5 <ef gf>)-1-2] \tuplet 3/2 { <gf bf>16-3-5[ <f af> <gf bf> <f af>-1-3 <ef gf> <f af>)] } <gf bf>16-.[ df32\rest <d f>(-1-3] \\
\staff "2" \stemDown ef,,16\sustainOn[ gf'' bf, gf' ef gf,\sustainOff] ef\sustainOn[ af' bf, af' d, f,\sustainOff] | %14

\staff "1" \key df \major \time 6/8 \stemDown <f' af>8-2-4[ <ef gf>16)] bf32\rest <gf' ef'>[ \tuplet 3/2 { <gf ef'>16(\>-2-5 <f df'>-1-4 <ef cf'>)\!-2-5] <d bf'>\<-.[ <bf bf'>-. <b bf'>-.] <c bf'>-.[ <cs bf'>-. <d bf'>-.] <ef bf'>-.[ <e bf'>-. <f bf>)\!-.] } \\
\staff "2" \stemDown ef,16\sustainOn[ gf' bf, gf' ef gf,\sustainOff] bf,\sustainOn[ af'' bf, af' d, f,\sustainOff] | %15

\staff "1" \key df \major \time 6/8 \tuplet 5/4 { <gf'' bf>16[ <af cf>16 <gf bf>16 <f af>16 <gf bf>16] } <af cf>16[ r32 <ef gf>32]( \grace <ef gf>8( <gf bf>16[)) r32 <f af>32] \tuplet 3/2 { <f af>16[ <ef gf>16 r32 <f af>32] } \tuplet 3/2 { <f af>16[ <gf bf>16 r32 <d f>32] } \\
\staff "2" \stemDown ef,,16\sustainOn[ gf'' bf, gf' ef gf,\sustainOff] ef\sustainOn[ af' bf, af' d, f,\sustainOff] | %16

\staff "1" \key df \major \time 6/8 \stemUp \grace { f'32 } \stemDown <f af>8)-. bf,\rest <ef gf>\<->~~ <ef gf>([ <d gf> <df gf>\!] \\
\staff "2" \stemDown ef,16\sustainOn[ gf' bf, gf' ef gf,\sustainOff] bff,\sustainOn[ df' ef, df' gf, ef\sustainOff] | %17

\staff "1" \key df \major \time 6/8 \stemDown <c' gf'>8.\f[ <bff bff'>16 <af af'>8(~] <af af'>([ <gf gf'> <df df'>] \\
\staff "2" \stemDown af,16\sustainOn[ c' ef, c' gf ef\sustainOff] \stemUp bff4.->\sustainOn \\
\staff "2" s4. \stemDown bff,16[ bff' ef, bff' gf ef\sustainOff] | %18

\staff "1" \key df \major \time 6/8 \stemUp <c c'>4 af'8(\p \tuplet 3/2 { bff16[ cf-2 bff] } \stemDown af16[ bff-1 ff'16.-4 ef32)-3] \\
\staff "2" \stemDown af,16\sustainOn[ af'-1 ef-3 af gf af,\sustainOff] df-4\sustainOn[ ff' gf, ff' bff, df,(-4\sustainOff] | %19

\staff "1" \key df \major \time 6/8 \stemDown ef'8-2 bf16\rest <bff bff'>\f[ <af af'>8]~ <af af'>\>[~ <af af'>32(-4-5 <gf gf'> <af af'> <gf gf'>-4] <ff ff'>-4-5[ <ef ef'> <ff ff'>) <ef ef'>] \\
\staff "2" \stemDown c,16)-5\sustainOn[ ef' gf, ef' af, gf\sustainOff] \stemUp bff,4.->\sustainOn \\
\staff "2" s4. \stemDown bff,16[ df' ef, df' gf, ef\sustainOff] | %20

\staff "1" \key df \major \time 6/8 \stemUp <c c'>8-. bf'\rest bf16\rest af-2\pp \tuplet 3/2 { bff16(\<-3[ cf bff] } \stemDown af16-2[ bff-3] \stemUp \grace { bff4( } \stemDown ff'16)-5[ df32\rest ef-4~] \\
\staff "2" \stemDown af,16\sustainOn[ af' ef af gf af,(\sustainOff] df)\sustainOn[ ff' gf, ff' bff, df,\sustainOff] | %21

\staff "1" \key df \major \time 6/8 \stemDown ef'4-3 bf8\rest ef4.(-4-> \\
\staff "2" \stemDown c,16(\sustainOn[ ef' gf, ef' bff\sustainOff gf)] cf,(\sustainOn[ ef' gf, ef' bff gf)\sustainOff] | %22

\staff "1" \key df \major \time 6/8 \stemDown ef'4.( d-4) \\
\staff "2" \stemDown cf,16\sustainOn[ ef' f, ef' af, f-3] b,\sustainOn[ e'\sustainOff e,-4\sustainOn d'-1 gs,-2 e\sustainOff] | %23

\staff "1" \key df \major \time 6/8 \stemDown cs'4)-3 bf8\rest df4.->~ \\
\staff "2" \stemDown a,16\sustainOn[ cs' e, cs' a e\sustainOff] bff\sustainOn[ df' ef, df' gf, ef\sustainOff] | %24

\staff "1" \key df \major \time 6/8 \stemDown df'8(-4[ c)-4 bf-3->~] bf16(\<[ af-2 bf c-1 df\! ef)] \\
\staff "2" \stemDown af,16\sustainOn[ c' ef, c' gf df\sustainOff] af\sustainOn[ af' c, af' gf af,\sustainOff] | %25

\staff "1" \key df \major \time 6/8 \stemDown f'4. ef8[ df8. f,16)] \\
\staff "2" \stemDown df,,16\sustainOn[ f'' af, f' df f,] df[ f' af, f' df f,] | %26

\staff "1" \key df \major \time 6/8 \stemUp af'4.\<-2~ \stemDown af8-1[ df f(] \\
\staff "2" \stemDown df,16[ f' af, f' df f,] df[ f' af, f' df f,] | %27

\staff "1" \key df \major \time 6/8 \stemDown bf''4.)-5~ bf16([ af e) f( c) df(] \\
\staff "2" \stemDown df,16->[ f' af, f' df f,] df[ f' af, f' df f,\sustainOff] | %28

\staff "1" \key df \major \time 6/8 \stemUp a'2.(-> \\
\staff "2" \stemDown df,,16\sustainOn[ gf'' a, gf' df gf,] df[ gf' a, gf' d gf,\sustainOff] | %29

\staff "1" \key df \major \time 6/8 \stemDown bf'4) bf8\rest bf16\rest c'([ bf f af gf)\!] \\
\staff "2" \stemDown df,16\sustainOn[ gf' bf, gf' ef gf,] df[ gf' bf, gf' ef gf,\sustainOff] | %30

\staff "1" \key df \major \time 6/8 \stemDown f'4\> ef8(\! ef16\<[ d ef e f16. gf32)\!] \\
\staff "2" \stemDown c,16\sustainOn[ gf'' a, gf' ef gf,\sustainOff] bf,\sustainOn[ gf'' bf, gf' ef gf,\sustainOff] | %31

\staff "1" \key df \major \time 6/8 \stemUp \grace gf''8 \stemDown gf'8[~ \tuplet 3/2 { gf16 ef16 df16 bff16 gf16 ef16] } c16 bff32\rest af32 ef'32[ c'32 a,32] e'32[ df'32 bf,32] f'32[ d'32 b,32] gf'32[ ef'32 c,32] \\
\staff "2" \stemDown bff,16->\sustainOn[ gf'' bff, gf' df ef,\sustainOff] af,\sustainOn[ gf'' af, gf' c, ef,\sustainOff] | %32

\staff "1" \key df \major \time 6/8 <g'' e'>8.[ <af f'>16] \tuplet 3/2 { <af f'>16[ <bf gf'>16 r32 <af f'>32] } \grace <af f'>8( <f, df'>4.) \\
\staff "2" \stemDown df,,16\sustainOn[ f'' af, f' df f,] df[ f' af, f' df af\sustainOff] | %33

\staff "1" \key df \major \time 6/8 \stemDown <e' cs'>8))[ <fs d'>)-2-5 <cs a'>(-1-4] <e cs'>16\<-2-5[ <d b'>-4\prall <cs as'>\!-3 <d b'>-4 <e cs'>)-5 bf32\rest <b gs'>(-1-4] \\
\staff "2" \stemDown cs,16\sustainOn[ e' e,-4 e' a, e\sustainOff] d\sustainOn[ e' e,-4 e' gs, e\sustainOff] | %34

\staff "1" \key df \major \time 6/8 \stemDown <d' b'>8)-2-5-.[ f16\rest <cs a'>(\!-1-4] \tuplet 3/2 { <cs a'>16-1-5[ <cs gs'> <cs fs>)-.] } <d e>8.[ <as e'>16\<-2-5-. <b e>-2-5-. <bs e>\!-1-4] \\
\staff "2" \stemDown cs,16\sustainOn[ e' e, e' a, e\sustainOff] gs,\sustainOn[ e'' e, e' d e,\sustainOff] | %35

\staff "1" \key df \major \time 6/8 \stemDown <cs' e>4(-2-4 <d fs>16)[ <a cs>] \stemUp \grace { <gs cs> } \stemDown <cs e>16.-3-5[ <b d>32-2-4] \tuplet 3/2 { <b d>16\<-1-4\prall[ <as cs>-2-3 <b d>-1-4] } <b d>32-2-4[ <cs e>)-3-5 b\rest <gs b>(\!-1-2] \\
\staff "2" \stemDown a,16\sustainOn[ e'' e, e' cs e,\sustainOff] e,\sustainOn[ e'' gs, e' d e,\sustainOff] | %36

\staff "1" \key df \major \time 6/8 \stemDown <b' d>8\>-2-4([ <a cs>\!-1-3)] <cs a'>\<-2-5->~ <cs a'>[ <cs a'> <cs a'>)] \\
\staff "2" \stemDown a,16\sustainOn[ e'' a, e' cs e,\sustainOff] ds,\sustainOn[ fs'' a, fs' cs ds,\sustainOff] | %37

\staff "1" \key df \major \time 6/8 \stemDown cs'4.~ \tuplet 3/2 { cs16[ ds-2 cs-1 } bs8] \stemUp gs'16-4-. bs,32\rest \stemDown <bs ds>(-1-3 \\
\staff "1" \stemUp gs''8[ a s16 gs] fs8~[ \tuplet 3/2 { fs16( e-2 fs-3] } s8 \\
\staff "2" \stemDown gs,16\sustainOn[ fs'' gs, fs' cs ds,\sustainOff] gs,\sustainOn[ fs'' gs, fs' bs,\sustainOff ds,] | %38

\staff "1" \key df \major \time 6/8 \stemDown <ds' fs>8)\>-2-4~[ \tuplet 3/2 { <ds fs>16(\! <cs e>) } cs32\rest <e cs'>(] \tuplet 3/2 { <e cs'>16[ <gs b>)-2 <fs a>32(-3] <e gs>16)\<-2[ <gs, gs'>(-. <a gs'>-.] <as gs'>-.[ <b gs'>-. <bs gs'>-.] <cs gs'>32-.[ <css gs'>-. <ds gs>-. <e gs>-. <es gs>16)\!-.] } \\
\staff "2" \stemDown gs,16\sustainOn[ e'' gs, e' cs e,] gs,,[ e''' gs, e' cs e,\sustainOff] | %39

\staff "1" \key df \major \time 6/8 \stemDown <fs' gs>8[ \stemUp \grace { b } \stemDown <fs a>( <fs gs>] <fs ds'>16)-. bf,\rest <e gs>8-.~[ <ds gs>-.] \\
\staff "2" \stemDown gs,16\sustainOn[ ds'' fs, ds' bs ds,] gs,,-> ds'''[ fs, ds' bs ds,\sustainOff] | %40

\staff "1" \key df \major \time 6/8 \stemDown ds'4. s \\
\staff "1" \stemUp gs''4( fs8) bf,\rest \stemDown <c ef gf>\<-.[ <cf ef gf>] \\
\staff "2" \stemDown a,16->\sustainOn[ ds' fs, ds' bs\sustainOff ds,] a,->\sustainOn[ ef''' gf, ef' cf\sustainOff ef,] | %41

\staff "1" \key df \major \time 6/8 \stemDown <bf' ef gf>8-. \stemUp \grace { gf'\f } \stemDown gf'4(-> gf16()[ d-3] \tuplet 3/2 { ef16-4[ a,-1 bf-2] f-1[ gf-4 d)-2] } \\
\staff "2" \stemDown bf,16->\sustainOn[ ef' gf, ef' bf gf] bf,,[ ef'' gf, ef' bf ef,\sustainOff] | %42

\staff "1" \key df \major \time 6/8 \stemDown <bff' ef gf>8(-1-3-4-. \stemUp \grace { gf'\f } \stemDown gf'4)(-5 gf16()[ d-3] \tuplet 3/2 { ef16-4[ af,-1 bff\!-2] f-1[ gf-4 d)-2] } \\
\staff "2" \stemDown cf,16->\sustainOn[ ef' gf, ef' bff ef,] cf,[ ef'' gf, ef' bff ef,\sustainOff] | %43

\staff "2" \key df \major \time 6/8 \stemUp c,4.->\sustainOn cs4->\sustainOn d8->\sustainOn \\
\staff "1" \stemDown <a' ef' gf>8(-1-3-4-. \stemUp \grace { gf'\f } \stemDown gf'4 <a,, cs fs>8 <fs' fs'> <a, c fs> \\
\staff "2" \stemDown c,16[ ef' gf, ef' a, ef\sustainOff] cs[ cs' fs,\sustainOff a)] d,[ c'\< | %44

\staff "2" s8 \stemUp ef,4\sustainOn s4. \\
\staff "1" \grace fs'8\sustainOff \stemDown fs'8()-5[ \tuplet 3/2 { gf16() f-5 e-1-4] } \tuplet 3/2 {gf,[ ef'-3 d-5] } \tuplet 3/2 { df-4[ ef, c'(-4-5] } \tuplet 3/2 { bf[ a)-1-4 c,] } \tuplet 3/2 { af'-3[ g\!-4 gf)-3] } \\
\staff "2" \stemDown f,16 a] ef16[ c' gf af] \stemDown af,16[ gf'' af, gf' c, ef,\!\sustainOff] | %45

\staff "1" \key df \major \time 6/8 \stemDown f'4.(-5 ef8[ df8. f,16)] \\
\staff "2" \stemDown df,,16\sustainOn[ f'' af, f' df f,] df[ f' af, f' df f,] | %46

\staff "1" \key df \major \time 6/8 \stemUp af'4.~ \stemDown af8\<[ df f] \\
\staff "2" \stemDown df,16[ f' af, f' df f,] df[ f' af, f' df f,] | %47

\staff "1" \key df \major \time 6/8 \stemDown bf''4.~ bf16([ af e f c-1 df-2] \\
\staff "2" \stemDown df,16[ f' af, f' df f,] df[ f' af, f' df f,\sustainOff] | %48

\staff "1" \key df \major \time 6/8 \stemDown cf'2.)-1->\f \\
\staff "2" \stemDown df,,16\sustainOn\f[ f'' af, f' df f,] df[ f' af, f' df f,\sustainOff] | %49

\staff "1" \key df \major \time 6/8 \stemDown cf''4.~ \tuplet 3/2 { cf16([ g-2 af g fs-1 g bf-4 af f)-1] } \\
\staff "2" \stemDown df,16\sustainOn[ f' af, f' df f,] df[ f' af, f' df f,\sustainOff] | %50

\staff "1" \key df \major \time 6/8 \stemDown ef'4.(-3-> df4\trill) \grace { ef8([ df c df ef f gf-1 af bf c df ef f gf)-1] } \\
\staff "2" \stemDown df,,16\sustainOn[ f'' af, f' cf f,] df[ f' af, f' cf f,] | %51

\staff "1" \key df \major \time 6/8 bf''16[ af32 cf32 gf32 af32 gf32 css32 gf32 aff32 gf32 css32 f,32 gf32 f32 <aff css>32 e32 f32 e32 css'32 ef,32 ff32 ef32 css'32 ef,32 df32 eff32 df32 c32 df32 eff32 f32 gf32 f32 gf32 af32 bf32 dss32 css32 bf32 af32 af32 f32 df32 cf32 af'32 f32 df32 cf32] \\
\staff "2" \stemDown df,16[ f' af, f' cf f,] df[ f' af, f' cf f,\sustainOff] | %52

\staff "1" \key df \major \time 6/8 bf'16[ a32 bf32] cf32[ \tuplet 3/2 { bf16 df16 cf16 bf16] } bf16 bf'16 \\
\staff "2" \stemDown d,16\sustainOn[ f' af, f' bf, f] d[ f' af, f' bf, f\sustainOff] | %53

\staff "1" \key df \major \time 6/8 \ottava #0 \stemDown <gf'' bf>8(\>-2-4[ <af cf>-3-5 <ef gf>)\!-1-3] <gf bf>16\<[ f32\rest <f af>-1-3-4\prall] \tuplet 3/2 { <f af>16(-2[ <ef gf> <f af>] } <gf bf>16)-.[ df32\rest <d f>\!-1-3] \\
\staff "2" \stemDown ef,16\sustainOn[ gf' bf, gf' ef gf,\sustainOff] ef\sustainOn[ af' bf, af' d,\sustainOff f,] | %54

\staff "1" \key df \major \time 6/8 \stemDown <f' af>8(-2-4[ <ef gf>16)-1-3] bf32\rest <gf' ef'>-1-5 \tuplet 3/2 { <gf ef'>16(-2-4-5[ <f df'>-1 <ef cf'>)-2-5] <d bf'>\<-1-4-.-.[ <gf, bf'> <g gf'>-. <a bf'>-. <as bf'>-.-. <bf bf'> <c bf'>-.] <e bf'>\!-.-.[ <f bf>] } \\
\staff "2" \stemDown ef,16\sustainOn[ gf' bf, gf' ef gf,\sustainOff] bf,\sustainOn[ af'' bf, af' d,\sustainOff f,] | %55

\staff "1" \key df \major \time 6/8 \stemDown <gf'' bf>8([ <af cf>8.-> <ef gf>16()] \stemUp \grace { gf8 } \stemDown <gf bf>16([ f32\rest <f af>\prall] \tuplet 3/2 { <f af>16[ <ef gf>-> <f af>] <f af>[ <gf bf>)-. <d f>(]) } \\
\staff "2" \stemDown ef,,16\sustainOn[ gf'' bf, gf' ef gf,\sustainOff] ef\sustainOn[ af' bf, af' d,\sustainOff f,] | %56

\staff "1" \key df \major \time 6/8 \stemDown <f' af>8[ <ef gf>)] <bf' gf'>-2-5~~ <bf gf'>16[ <af f'>-1-4-.] \tuplet 3/2 { <gf ef'>16-2-5-.[ <f df'>-1-4-. <ef c'>-3-5-.] <df bf'>-1-4-.[ <c af'>-1-3 <bf gf'>-2-5-.] } \\
\staff "2" \stemDown ef,16\sustainOn[ gf' bf, gf' ef gf,\sustainOff] gf,\sustainOn[ ef'' gf, ef' bf ef,\sustainOff] | %57

\staff "1" \key df \major \time 6/8 \stemDown <af' f'>8\<-1-4\p[ <bf gf'>-2-5 <af f'>\!-1-4] <gf ef'>[ <f df'> <df f>] \\
\staff "2" \stemDown af,16(\sustainOn[ df' f, df' f, af,)-5\sustainOff] bf-4-4\sustainOn[ df'-1-4 f,-2-5 df'-2 bf-1 bf,-3-5\sustainOff]) | %58

\staff "1" \key df \major \time 6/8 \stemUp <df af'>4. <df ef bf'>-> \\
\staff "2" \stemDown f,,16(-5\sustainOn[ af' df, af' df, f,)\sustainOff] gf(\sustainOn[ bf' df, bf' ef, gf,)\sustainOff] | %59

\staff "1" \key df \major \time 6/8 \stemUp <af df ef>4.((-3 \grace { ef'8(\<[ af))-! df ef af } \ottava #1 \grace { df[ ef af)\! df] } \stemDown ef4(-5-> \stemUp \grace { df8\>[ af ef] \ottava #0 df[ af ef df af\!] } \\
\staff "2" \stemDown af,,16(\sustainOn[ df'' ef, df' af ef] af,([ df' ef, df' af ef)\sustainOff]) | %60

\staff "1" \key df \major \time 6/8 \stemUp ef4.-> <af, af'>-1-4-5 \\
\staff "1" s4. \stemDown f8.([ ef16] \tuplet 3/2 { f16[ ef df)] } \\
\staff "2" \stemDown af,,16->\sustainOn[ df'' ef, df' gf, ef\sustainOff] af,(\sustainOn[ c' ef, c' gf af,)\sustainOff] | %61

\staff "1" \key df \major \time 6/8 \stemUp df4 bf''8\rest \stemDown df(-4-> g,4) \\
\staff "2" \stemDown df,,16(\sustainOn[ f''\p af, f' df\sustainOff f,)] df(\sustainOn[ ff' bf, ff' df g,)-4] | %62

\staff "2" \key df \major \time 6/8 \ottava #0 \stemDown df,16(-5\sustainOn[ ef' a, ef' c gf-4\sustainOff)] \stemUp df4.-5\sustainOn \\
\staff "1" \stemDown c''8(-> gf4) cf8(-> f,4) \\
\staff "2" s4. \stemDown df,16([ d' af d cf f,)-4\sustainOff] | %63

\staff "2" \key df \major \time 6/8 \stemUp df,4.-5\sustainOn df\sustainOn \\
\staff "1" \stemDown bf''8(-> e,4)-! bff'8(-> ef,4)-2 \\
\staff "2" \stemDown df,16[ df' g, ef' bf e,\sustainOff] df([ df' gf, df' bff ef,)\sustainOff] | %64

\staff "1" \key df \major \time 6/8 \stemUp af''2.~ \\
\staff "2" \stemUp df,4.\sustainOn df \\
\staff "1" bf'4\rest \stemDown af16(\<-1[ bf-.] c-1-.[ df d-1-.-. ef-. f)\! gf-4] \\
\staff "2" \stemDown df,16([ c' gf c af ef)] df([ c' gf c af ef)\sustainOff] | %65

\staff "1" \key df \major \time 6/8 \stemUp af''4 bf,8\rest bf\rest \ottava #1 \stemDown df'[ \stemUp \grace { bf'( } \stemDown g,)] \\
\staff "1" \stemDown f'4  s2 \\
\staff "2" \stemDown df,,16\sustainOn[ f'' af, f' df f,\sustainOff] df\sustainOn[ ff' bf, ff' df g,\sustainOff] | %66

\staff "1" \key df \major \time 6/8 bf''8\rest \stemDown c[ \stemUp \grace { a'( } \stemDown gf,]) c\rest cf->[ \stemUp \grace { af'( } \stemDown f,]) \\
\staff "2" \stemUp df,4.\sustainOn df4\sustainOn s8 \\
\staff "2" \stemDown df,16[ ef' a, ef' c gf\sustainOff] df[ d' af d cf f,-.\sustainOff] | %67

\staff "1" \key df \major \time 6/8 bf''8\rest \stemDown bf->[ \stemUp \grace { g'( } \stemDown e,]) bf'\rest bff->[ \stemUp \grace { gf'( } \stemDown ef,)] \ottava #0 \\
\staff "2" \stemUp df,4.\sustainOn df\sustainOn \\
\staff "2" \stemDown df,16[ df' g, df' bf e,\sustainOff] df[ df' gf, df' bff ef,\sustainOff] | %68

\staff "1" \key df \major \time 6/8 \ottava #0 \stemDown af''4.~ af16(-.[ g-3-. gf-1-2-. f-. ef-2-.-. f-3]) \\
\staff "1" \stemUp af''2.-4->\sustainOn~ \\
\staff "2" \stemUp df,4.\sustainOn df \\
\staff "2" \stemDown df,16[ c' gf c af ef] df[ c' gf c af ef\sustainOff] | %69

\staff "1" \key df \major \time 6/8 \stemDown df'2.-1 \\
\staff "1" \stemUp af''4.( f16(\<[ gf-2-3 g-4 af c-3-5 bf)] \\
\staff "2" \stemDown df,,16\sustainOn[ df'' df, df' f, af,] df,[ df'' df, df' f, af,\sustainOff] | %70

\staff "1" \key df \major \time 6/8 \stemDown c'16(-2[ df( d-1-2 ef gf f)-3] ef4 af,8-. \\
\staff "1" \stemUp af''4.-1-3-5~ af16-2-5[ g-4 gf-3 f-5 ef f] \\
\staff "2" \stemDown df,,16\sustainOn[ c'' ef, c' gf af,\sustainOff] df,\sustainOn[ c'' ef, c' gf af,\sustainOff] | %71

\staff "1" \key df \major \time 6/8 \stemDown bf'16[ af g-1 af( \stemUp \grace { c8-2 } \stemDown bf16)-2 af] af4. \\
\staff "1" \stemUp df'4.()-1-4 f16[ gf-3-5 g af-4 c-3 bf] \\
\staff "2" \stemDown df,,16\sustainOn[ df'' df, df' f, af,] df,[ df'' df, df' f, af,\sustainOff] | %72

\staff "1" \key df \major \time 6/8 \stemDown c'16-2[ df d-1-2 ef gf-4 f] ef4 af,8 \\
\staff "1" \stemUp af''4.-1-3-5~ af16[ g-4 gf-3 f-5 ef f] \\
\staff "2" \stemDown df,,16\sustainOn[ c'' ef, c' gf af,\sustainOff] df,\sustainOn[ c'' ef, c' gf af,\sustainOff] | %73

\staff "1" \key df \major \time 6/8 \stemUp <f df'>2.) \\
\staff "2" \stemDown df,,16\sustainOn[ df'' df, df' f, af,] df,[ df'' df, df' f, af,] | %74

\staff "1" \key df \major \time 6/8 \tuplet 7/6 { <af' f'>16-1-3([ <bf gf'>-1-4 <c af'>-2-5 <df bf'>-1-4 <ef c'>-2-5 <f df'>-1-4 <gf ef'>-2-5)] } \ottava #1 \tuplet 7/6 { <af f'>16[ <bf gf'> <c af'> <df bf'> <ef c'> <f df'> <gf ef'>] } \\
\staff "2" \stemDown df,,16[ df'' df, df' f, af,] df,[ df'' df, df' f, af,] | %75

\staff "1" \key df \major \time 6/8 \stemDown <bf''' f'>4-2-5 \ottava #0 bf,,8\rest <af f'>4.(( \\
\staff "2" \stemUp df,,4 df'8\rest \stemDown <af af'>4.~ | %76

\staff "1" \key df \major \time 6/8 \stemUp <f df'>2.))\fermata \bar "|." \\
\staff "2" \stemDown <df, af'>2.)\fermata \bar "|." | %77
```

## 一、一对同音异名的夜曲

Op.27 包含两首夜曲，第一首是升 c 小调（四个升号），第二首是降 D 大调（五个降号）。两首写于 1833–1836 年间，1836 年分由伦敦 Wessel、巴黎 Schlesinger、莱比锡 Breitkopf & Härtel 印行，题献给 Thérèse d'Apponyi 伯爵夫人。Op.27 也是肖邦夜曲出版方式的一个转折点：作品 9 与 15 都是三首一辑，从 Op.27 起，生前出版的夜曲一律成对出现。它们在钢琴上是同一个键开始的位置，在记谱和调性感觉上却是两个世界。

这层关系不是巧合。Alison Hood 在《Intraopus Connections in Chopin's Nocturnes, Opus 27》里把两首当作一个整体来读：两首都以左手独自的六连音开始，右手都在高出十度的地方、从**三音**进入；两首的尾声都是两个声部先互相应答、再合流，左手先单独响一次，最后右手把一个高音留在上方。第一首结尾的和弦音，大部分被第二首的左手直接接了过去；第一首最后那个升 E，抬高一个八度、改写成 F，正好是第二首旋律的第一个音。

所以与其说这是两首独立的夜曲，不如说第二首在替第一首"收尾"。Hood 的论证更激进：第一首的结束在 Schenker 意义上并不完满——终止在下层八度、没有属和弦支撑、最后的终止是变格终止，还需要上方八度再来一次才算真正落定。而这个"没落定"的感觉，恰好由第二首的结尾补上。第一首的线条下降落在第 93–94 小节，第二首落在第 61–62 小节；两次都落在低八度的空八度上，但第二首前面紧跟着一个根音位置的属和弦，听起来结实得多。Hood 还比了两个收尾的手势：第一首的终止向外张开、强调 5̂，第二首的琶音向内收拢、落在 1̂。

一个旁证来自波兰音乐学界的"整合音轴"研究：这套技术成熟于 1835 年前后，在 Op.27 两首里形态最完整，之后才被搬到《第二谐谑曲》这类更大规模的作品上。不过两首的用法并不相同——第一首的结构音轴就是主三和弦 C♯–E–G♯，与调性骨架完全重合；第二首的音轴却与"调性上重要的音"分离，被强调的是几个不属于调性结构音的邻音（第 4 小节的 B♭ 靠力度、时值与音响被推出来，同小节的 C 几乎无人注意，于是两个音都被降八度重复一次，好让听者记得住）。

## 二、曲式：三段式是一个过于省事的说法

多数分析给出这样的骨架：

| 段落 | 小节 |
|---|---|
| 主题 A（主句） | 1–14 |
| 主题 A（副句） | 15–17 |
| 主题 B | 18–25 |
| A 的回归（主句） | 26–33 |
| A 的回归（副句，新写法） | 34–40 |
| 主题 C（顶点） | 41–45 |
| A 的回归（主句） | 46–53 |
| A 的回归（副句，扩展） | 54–61 |
| 尾声 | 62–77 |

把它叫作 ABA 并不会错，但会漏掉最重要的东西：A 不是"回来"，是"长大"。MusiLLection 的综述用了一个更准确的词——**自由分节（free strophic）或轮转式（rotational）展开**：每一次 A 出现，环绕它的装饰、内声部和和声密度都往上加一层，整个过程像同一个人在不同年纪重复同一句话，语速、停顿、重音全变了，句子还是那句。

Hood 另有一套分段：以主题回归为准，划成 1–25、26–45、46–77 三个阶段。两种划法并不矛盾，依据不同：一种以主题回归为准，一种以展开的完成度为准。本文按前表的小节号行文，与文末标注谱一致。

## 三、织体：一个几乎不变的地面

左手是这首曲子的地基，而且是一块故意做得单调的地基。它基本是同一个形状：低音区一个音，加上中高音区的分解音型，靠延音踏板连成一片。

这个不变性值得单独讨论。它带来的第一件事是**距离感**：低音在 d♭₂ 一带，左手的分解音型一路摸到 f⁴，而旋律还在它之上，中间空出一大片，声音像隔着一层空气传过来。第二件事是**责任转移**：伴奏既然不负责叙述，叙述就全压在右手上了；反过来，右手再怎么自由，只要左手那块地基还在，曲子就不会散。

也正因为地基不动，任何一点变化都变得格外显眼。到第 34 小节之后，左手的低音开始移动，到 41–45 小节变成一条半音级的爬升。Hood 明确指出这条半音上行是顶点张力的主要来源之一：这里一点点位移所产生的紧张，比任何渐强都有效。（按谱面，落点为 a–b♭–c♭–c/c♯–a♭。）

## 四、和声语言：半音邻音才是主角

如果只听旋律，会觉得这首夜曲很"顺"；其实它的顺，是建立在大量半音邻音上的。

旋律从**三音 F** 开始，而不是主音——这一开始就埋下了一个"没落到根上"的引力。第 4 小节里，E♮ 到 F、C 到 D♭ 这两组半音邻音几乎是并置出现的；第 5 小节更直接：本应出现的 A♭ 被换成 **A♮，并且整整一小节停在这个音上**。小节内不作任何解决，一个调外音被置于最显眼的位置。

这个悬置在第 6 小节得到回答：A♮ 上行到 B♭。而 B♭ 这个音一旦站稳，左手的低音也跟着走到同一音级，旋律里的东西就这样沉进低音里去了——Hood 把这称作"旋律事件迁移为低音线"，是这首曲子和第一首共有的核心手法。同一组邻音在次中音声部里还长出自己的线：第 6 小节 A♮ 到 B♭，第 7 小节 A♮ 在小节内又退回 B♭。

第 8 小节是这条线索的一个小型总结。低音出现 **B♭♭**，向下解决到 A♭，再落到 D♭，完成 B♭♭–A♭–D♭ 这个动作——第一首夜曲里最重要的半音邻音关系，在这里被压缩成三拍。同一时刻右手向上跳一个八度，奏出高音的 **G♭** 并标 *sforzando*。G♭ 是 F 的上方半音邻音，但 Hood 指出：在这一阶段它只在低八度上得到解决，因为那个高八度随即被放弃了。到这里，短短八个小节里已经出现过：六度的旋律轮廓、半音邻音、A♮ 被改写成 B♭♭ 的等音关系、旋律音变成低音。第一首夜曲里布下的几条线索，在这里被压缩成了一个缩影。

再往后是 B 段（18–25）。这一段在整个曲子里只出现一次，事件密度也最高：八度构成的强奏宣告、随即转成弱奏的"恳求"、再强、再弱。第 24 小节的和声开始真正转向——左手的分解音型变成了 **a–c♯–e**，一个货真价实的 A 大三和弦。A♮ 这个从第 5 小节起就一直在制造麻烦的音，此刻成了 ♭VI 的根音（也就是临时主音化的落点）。它持续不了多久，第 26 小节主题就回来了，但这次接触已经预告了后面的第 34–38 小节。

## 五、三次回归，三种装饰

主题的三次回归不是复述，而是三种不同的"再叙述"。

**第一次（26–33）** 大体照原样，变化集中在小节末尾。第 32 小节末有一个 *leggierissimo* 的连音组（Rendon 记作"四组三连音"）[^leggissimo]，音区被推到极高处：这是全曲第一次让声音脱离中音区，也是后面顶点的一次预演。Hood 特别提到，从这一小节起，高音 **G♭** 不再只在下八度解决，它在上八度也终于得到解决——第 8 小节留下的那个悬案，到这里补上了一半。

**第二次（34–40）** 是整首曲子最特殊的一段。调号里的降号被换成升号，左手低音从前一小节的 D♭ 原地改写为 **C♯**——同一个键，另一种理解。和声在这里被理解成 A 大调，然后走向 G♯ 的属和声。听感上，你会期待它解决到升 c 小调，也就是**第一首夜曲的调**。这是 Hood 分析中最关键的一步：第一首夜曲结尾那个"没落定"的升 c，在这里被当成一个真正的调性目标来对待，虽然最终并没有真的去成。Hood 还指出，这一段把六度同时用在织体和旋律上：旋律用六度加厚，第 37 小节的轮廓里既有 C♯ 向下的六度，也有 C♯ 向上的六度跳进，第 38 小节 A 大调走到 G♯ 的属。她给这一整段的定位很要紧：它是第 24–26 小节那个"主题前置段"的巨大扩张——也就是说，和声冒险的引信早在 B 段末尾就埋好了。

如果把这一段和开头的主题并排看，会发现它是主题的放大：开头是 G♭ 邻音解决到 F、B♭♭ 解决到 A♭；这一段把同一个"邻音解决"的过程扩张成了整个和声进行——A 大调走向升 G，升 G 再被读成 A♭，也就是降 D 大调的属音。一个邻音动机由此扩展为整段的调性旅程。

真正完成这次"出走"的是第 37–46 小节的声部进行（Hood 的例 5）：低音 G♯ 被等音改写成 A♭，再解决到主音；高音声部把 F♯ 改写成 G♭，再向下解决到 F。两个声部各做一次同样的操作，升号区就这样被翻译回降号区。

**第三次（46–61）** 是"顶点之后的回归"，语气完全不同。第 49 小节，右手不做 A♮，而是停在 **C♭** 上整小节，并且是 *forte*。C♭ 是 B♭ 的另一个半音邻音，和前面用过的 A♮ 恰好对称。但这一次它不制造新问题：C♭ 被抬高一个八度，力度随即掉到 *pp*，然后进入第 51 小节那段以装饰音写成的华彩。按 Hood 的说法，这里有一种松弛感，因为没有新的矛盾被启动。经过了第 34–45 小节的折腾，C♭ 只是一个姿态，不再是威胁。

华彩本身也值得一说：Hood 指出第 51 小节那段从 C♭ 移向 B♭ 的装饰，本质上是同一条邻音动机的密集重复；第 53 小节 B♭ 在下层八度解决（低音为 D♭），而上八度的 B♭ 则被留作第 54 小节的先行进入。装饰不是绕开结构，它就是结构被说了一遍又一遍。

到第 55 小节，主题里那个向上的六度跳进又出现了一次；第 57 小节，**G♭** 以 *con forza* 进入——重音、弱拍位置，前面挂着一个八度的上行跳进，后面跟一段 *appassionato* 的六度下行旋律。Hood 认为这段 *appassionato* 不是新材料，而是主主题的改写：它同样从 F 下行一个六度到 A♭，同样把邻音 B♭ 放在被强调的位置，区别只在于织体换成了平行的六度。至于 G♭，它从第 8 小节起就一直是 F 的上方邻音、一路制造麻烦，到这里只在旋律里作为 F 的上方邻音出现，失去了先前的支配地位——按 Hood 的说法，它被"降级"了。

## 六、顶点：一个不换拍的爆发

第 41–45 小节是这首曲子的顶点，而它的写法相当克制：没有换拍，没有换速度，调号也没变。所有能量都来自同一件东西的密度上升——装饰音、内声部、和弦厚度、音区跨度。

顶点的重复可以数清楚。第 42、43、44 小节的第二拍上各有一个重音的高音 **G♭**：装饰音先探一下，长音砸下来（四分音符，占掉小节中间两拍），紧接着又用十六分音符把同一个音重复一次。第 45 小节那一次写成 **F♯**，随即改写成 G♭，再落到 F♮——同一个键在四拍里被念了两遍名字，然后收回成 F。所以更准确的说法是：G♭ 在高音区砸了三次，第四次以 F♯ 的面目出现、又被改回来。

低音在这五小节里走一条半音上行：**A**（第 41 小节）—**B♭**—**C♭**—**C♯**（第 44 小节还有 C 与 D）—最后折回属音 **A♭**。C♭ 与 C♯ 是同一个键的两种写法：顶点内部就发生了等音改写，调号里的降号正是在这里被升号顶掉、又被顶回来。**顶点的力度来自低音的位移，不是来自旋律的加花。**

## 七、尾声：结构解决与音区重建

尾声（62–77）是全曲结构上最讲究的一段，因为它要同时解决两件事：把调性彻底关掉，以及把音区重新送回上方。真正的结构解决其实在第 61–62 小节就已经发生——降 D 落在空八度上；Hood 说这一步结实，却还不够：**F** 这个音在全曲里极强、始终居于支配地位，而这一次解决只落在低八度，开头建立起来的那个高音区并没有被重新拿到。

开头是一个下行的半音线条。按谱面读，第 63 小节右手是 C–G♭ 和 C♭–F 两对音，第 64 小节是 B♭–E 和 B♭♭–E♭，四对全是**三全音**。三全音在主题与 B 段里几乎不出现，Hood 注意到这一点，并把它和第一首夜曲的主题轮廓联系起来——第一首的主题本身就靠三全音撑开，而它的尾声用五度作了回答。这里的四对三全音，像是隔着一首曲子在打招呼。

Hood 把尾声读成"两次尝试"。第一次要落下层的 d♭₂，却没有落成：下行线条里带着 B♭♭–A♭，而 **A♭** 被给了很大的重量，成为上行线条的目标音，持续了一整小节。第二次成功了——第 70 小节的强拍上，降 D 在 A♭ 之下到达。这个收束里裹着 B♭♭–A♭–D♭，正是全曲第 8 小节做过的那个动作。第 72 小节的低声部又提醒一次 B♭–A♭，随后一个最简的 **F–D♭** 总结把音乐送进第 74 小节——那里左手单独响，和第一首夜曲的做法一样。

最后三小节把话说轻。第 75 小节是一串上行的六度跑动，把 F 一路送到钢琴的最高音区；第 76 小节做一次极轻的过渡；第 77 小节整首曲子落在 **F–D♭** 上，加延长记号。开头那个"从三音进入、迟迟不落到主音"的悬念，在这里用同样的两个音作答，只是这次不再需要解决什么了。

## 八、演奏：自由从哪里来

这首曲子最难的悖论是：它必须听起来自由，但自由必须从一块稳定的 6/8 里长出来，不能把 6/8 拆掉。

几份分析的说法可以互相补足：

- 左手不能机械。MusiLLection 的说法是：伴奏要"稳而不僵"，节奏一旦被处理成节拍器的均匀，右手的呼吸就断了。
- 右手的自由要落在**句内**，不是句与句之间。MusiLLection 观察到旋律常用小小的延迟把重心从正拍推到句子内部，倚音在解决之前制造一点摩擦；也有右手的不规则分组横跨 6/8，让旋律暂时脱离小节，而底下的脉动仍在。所以 rubato 应该发生在乐句内部的重心转移上，而不是把整句拖长。
- 装饰不是点缀，而是形式本身。每一次主题回归都靠颤音、回音、fioritura 来标记"这一次和上一次不一样"。把装饰弹成炫技的独立事件，等于把曲式结构拆掉了。
- 顶点不需要加速。第 41–45 小节的能量来自和声与低音密度，硬加力度或赶速度反而会让那五下 G♭ 变得一样重。
- 结尾是收进去，不是喊出去。MusiLLection 提醒，*calando*、*smorzando*、*dolcissimo* 在这里不只是音量减小，它们改变的是声音"还在不在场"的方式。
- 第 45–46 小节的力度存在版本差异：Paderewski 版在 45 小节标 *crescendo*、46 小节标 *f*；Henle 版 45 小节标 *diminuendo*、46 小节不加记号；Oxford 版又在 45 加 *crescendo*、46 加 *ff*。Hood 还提到 Jędrzejewicz 夫人的藏本上，*diminuendo* 被划掉，旁边用铅笔写了 *crescendo* 与 *ff*。也就是说，顶点收尾到底是"继续涨"还是"开始退"，谱子上本来就没有定论。

Hood 另指出一处演奏上的关联：Op.27 两首连奏时，第二首的结尾会让第一首听起来更完整。这不是要求必须连着弹——很多伟大的钢琴家都是分开弹的——但知道这层关系之后，第二首尾声的分量会不一样。

## 九、逐段细读：半音邻音怎样组织全曲

本节以功能和声的术语逐段分析全曲，所据框架为 Open Music Theory 第二版（下称 OMT）[^omt]：主功能 T、下属功能 S、属功能 D[^omt-tsd]；延长与换位延长（change-of-figure prolongation）；终止分类，即半终止 HC、完满正格终止 PAC、不完满正格终止 IAC，以及按属上的声部写法分出的 simple cadence 与 compound cadence——后者即属上的 4–3 悬挂；调式交替（mixture）；副属和弦（applied chord，如 V7/vi）与临时主音化（tonicization）及其与转调的界线；停在属上（standing on the dominant）；半音模进；共同音减七和弦（CT°⁷）。凡已有研究给出的判断，标（Hood）、（PMJ）；未标注者为本文依谱面与标注谱所得的读法。

先固定几个音。按 OMT 的唱名，降 D 大调里 do = D♭、re = E♭、mi = F、fa = G♭、sol = A♭、la = B♭、ti = C，降七级 te = C♭。有一个键需要两个名字：OMT 的半音唱名按方向取名，上行用升高的音节、下行用降低的音节。同一个键，写作 A♮ 是 si（升高的 sol），倾向向上到 la；写作 B♭♭ 是 le（降低的 la），倾向向下到 sol。OMT 把 ti 与 le 列为最突出的两个倾向音：ti 在属功能里向上到 do；le 向下到 sol，而且这一倾向"较少依赖功能"[^omt-le]。

肖邦的拼法与方向一一对应：这个键随后上行的地方，谱面写 A♮（第 5、7、41 小节）；随后落到 A♭ 的地方，谱面写 B♭♭（第 8、17、18、22、43 小节）；第 24 小节先写 A（A 大三和弦），后半改写 B♭♭，再落到第 25 小节的 A♭。Hood 把等音改写列为这首曲子的五个前提之一，并专门指出 A♮ 被改写为 B♭♭（Hood）；拼法本身就标明了方向。这首曲子的张力因此可以归结成一个问题：这个键作 si 还是作 le。作 si 向上到 la，音乐就滑向 vi 与 ♭VI；作 le 向下到 sol，音乐就回到属。

**开篇（1–8）：一次主功能延长，一次半终止**

```lyl.play
[title "m. 1-4"]

\staff "1" \clef "treble" \key df \major \time 6/8 \tempo "Lento sostenuto" 4.=50 s2. \\
\staff "1" \clef "treble" s2. \\
\staff "2" \clef "bass" \stemDown df,,16\sustainOn[_\markup "T" \chords "D♭" f''(-1-3 af, f'-1 df)-2-4 f,(-5] df[ f' af, f' df f,)] | %1

\staff "1" \key df \major \time 6/8 \stemDown f'4.( ef8[ df8. f,16-1]) \\
\staff "2" \stemDown df,16([ f' af, f' df f,)] df(\mp[ f' af, f' df f,)] | %2

\staff "1" \key df \major \time 6/8 \stemUp af'4.-1-2~ \stemDown af8((\<[ df) f\!)] \\
\staff "2" \stemDown df,16([ f' af, f' df f,()] df[ f' af, f' df f,)] | %3

\staff "1" \key df \major \time 6/8 \stemDown bf''4.~-5 bf16-4([ af e-2_\markup "me-mi" f-1-3 c df)]_\markup "ti-do" \\
\staff "2" \stemDown df,16([ f' af, f' df f,)] df([ f' af, f' df f,\sustainOff)] | %4
```

第 1–4 小节是一个延长的主功能（T———，横线表示延长的跨度）：左手保持 D♭ 上的分解三和弦，右手在其上换位（F–E♭–D♭–F、A♭、B♭、C）。低音不动而上声部改换，即 OMT 所说的换位延长（change-of-figure prolongation）[^omt-prolong]，四个小节在功能上只是一个和弦。旋律从 mi（F）而非 do 进入；Hood 指出这是两首夜曲共同的起法（Hood）。功能上，它使主和弦一开始就带着"尚未落到根音"的引力。

```lyl.play
[title "m. 4"]

\staff "1" \clef "treble" \key df \major \time 6/8 \tempo "Lento sostenuto" 4.=50 \stemDown bf''4.~-5 bf16-4([ af e-2_\markup "me-mi" f-1-3 c df)]_\markup "ti-do" \\
\staff "2" \clef "bass" \stemDown df,16([ f' af, f' df f,)] df([ f' af, f' df f,\sustainOff)] | %4
```

第 4 小节末两组半音邻音并置：me（E♮）→mi（F）与 ti（C）→do（D♭）。前者是从小调借来的三音，调式交替最轻的一种；后者是必须解决的导音。两个倾向音在同一拍里并排出现，把升、降两个方向的拉力同时摆出。

```lyl.play
[title "m. 5-8"]

\staff "1" \clef "treble" \key df \major \time 6/8 \tempo "Lento sostenuto" 4.=50 \stemUp a'2.(->_\markup "si" \chords "A/D♭" \\
\staff "2" \clef "bass" \stemDown df,,16\sustainOn[ gf'' a, gf' ef gf,-5] df-5[ gf' a, gf' ef gf,\sustainOff] | %5

\staff "1" \key df \major \time 6/8 \stemDown bf'4.)_\markup "la" bf16\rest c'(-5[ bf-4 f-1 af-3 gf)\!-2] \\
\staff "2" \stemDown df,16\sustainOn[ gf' bf, gf' ef gf,] df[ gf' bf, gf' ef gf,\sustainOff] | %6

\staff "1" \key df \major \time 6/8 \stemDown f'4-1 ef8\<-3~ ef-2([ f gf)\!-4] \\
\staff "2" \stemDown c,16\sustainOn[ gf'' a, gf' ef gf,\sustainOff] bf,\sustainOn[ gf'' bf, gf' ef gf,\sustainOff] | %7

\staff "1" \key df \major \time 6/8 \stemUp \grace { gf''8(\trill\trill\f } \stemDown gf'4.)-5 \stemUp \grace { ef8[ df bff gf ef-3] } \stemDown c16\<-2-.[ df(-3-. d-1-. ef-. f\!-. gf-4-.]) \\
\staff "2" \stemDown bff,16\sustainOn[_\markup "le" \chords "ii6/4♭5" gf'' bff, gf' df ef,\sustainOff] af,\sustainOn[_\markup "HC" \chords "A♭7" gf'' af, gf' c, ef,\sustainOff] | %8
```

第 5–8 小节整体转入下属：第 5–6 小节是 ii4/2，第 7 小节的 vii°7 只是经过，把 ii4/2 送到 ii6/4（低音 B♭ 是五音）；第 8 小节前半低音再换成 B♭♭，和弦仍落在 ii 的 6/4 位置上，只是五音被压低成 le，后半落到 A♭7。第 8 小节停在根音位置的属七上，按 OMT 的终止分类，这就是半终止（HC）：乐句以 V 收尾，不解决[^omt-cadence]。

这一段真正的和声事件就是这个键。第 5 小节右手的 A♮ 占满整小节，它不是装饰音：ii 的五音 B♭（la）被它的下方半音邻音顶替了。谱面写作 A♮，即 si。第 6 小节它上行到 la（A♮→B♭），旋律落定，左手同一位置随之改音；第 7 小节它仍写作 A♮，在内声再答一次。到第 8 小节，低音改写成 B♭♭，即 le，向下解决到 A♭（sol）。同一个键，作 si 时在上方声部向上走，作 le 时在低音向下走。两条出路在这里第一次同时出现，谱面用两种拼法把它们分开，整首曲子就在这两条路之间来回。

**B 段（17–25）：A♮/B♭♭ 从邻音升格为和弦根音**

```lyl.play
[title "m. 17-18"]

\staff "1" \clef "treble" \key df \major \time 6/8 \tempo "Lento sostenuto" 4.=50 \stemUp \grace { f'32 } \stemDown <f af>8)-. bf,\rest <ef gf>\<->~~ <ef gf>([ <d gf> <df gf>\!] \\
\staff "2" \clef "bass" \stemDown ef,16\sustainOn[ gf' bf, gf' ef gf,\sustainOff] bff,\sustainOn[_\markup "le" \chords "ii6/4♭5" df' ef, df' gf, ef\sustainOff] | %17

\staff "1" \key df \major \time 6/8 \stemDown <c' gf'>8.\f[ <bff bff'>16 <af af'>8(~] <af af'>([ <gf gf'> <df df'>] \\
\staff "2" \stemDown af,16\sustainOn[_\markup "V7" \chords "A♭7" c' ef, c' gf ef\sustainOff] \stemUp bff4.->\sustainOn \\
\staff "2" s4. \stemDown bff,16[_\markup "le" bff' ef, bff' gf ef\sustainOff] | %18
```

第 17 小节后半低音又落回 B♭♭，右手在弱拍给出带重音的 E♭–G♭；Hood 说一个切分的 G♭ 重新挑起了 B♭♭–A♭ 的问题（Hood）。换成功能语言，就是下属区收束时 le 又被推回低音，而属（A♭）迟迟不来。第 18 小节前半出现 A♭7，后半低音第三次写成 B♭♭，和弦是 B♭♭–E♭–G♭，即第 22 小节那个 vii°7 缺了根音 C 的残形。

```lyl.play
[title "m. 22-25"]

\staff "1" \clef "treble" \key df \major \time 6/8 \tempo "Lento sostenuto" 4.=50 \stemDown ef'4-3 bf8\rest ef4.(-4-> \\
\staff "2" \clef "bass" \stemDown c,16(\sustainOn[_\markup "vii°7" \chords "vii°7" ef' gf, ef' bff\sustainOff gf)] cf,(\sustainOn[_\markup "♭VII7" \chords "C♭7" ef' gf, ef' bff gf)\sustainOff] | %22

\staff "1" \key df \major \time 6/8 \stemDown ef'4.( d-4) \\
\staff "2" \stemDown cf,16\sustainOn[ ef' f, ef' af, f-3] b,\sustainOn[_\markup "V6/5/♭VI" \chords "E7" e'\sustainOff e,-4\sustainOn d'-1 gs,-2 e\sustainOff] | %23

\staff "1" \key df \major \time 6/8 \stemDown cs'4)-3 bf8\rest df4.->~ \\
\staff "2" \stemDown a,16\sustainOn[_\markup "♭VI" \chords "A" cs' e, cs' a e\sustainOff] bff\sustainOn[_\markup "le" df' ef, df' gf, ef\sustainOff] | %24

\staff "1" \key df \major \time 6/8 \stemDown df'8(-4[ c)-4 bf-3->~] bf16(\<[ af-2 bf c-1 df\! ef)] \\
\staff "2" \stemDown af,16\sustainOn[_\markup "V" \chords "A♭7" c' ef, c' gf df\sustainOff] af\sustainOn[ af' c, af' gf af,\sustainOff] | %25
```

第 22 小节前半把它补齐成 vii°7（C–E♭–G♭–B♭♭，以 C 为低音）：le 在这里是导七和弦的七音，OMT 在讲 vii°7 时正是把 le 列为属功能和弦里新出现的倾向音，去向仍是向下到 sol。后半低音落到 C♭（te），四个音成为 C♭–E♭–G♭–B♭♭，可以读成 ♭VII7。B♭♭ 仍是七音，换了一个和弦继续悬着，没有落到 A♭。第 23 小节把低音 C♭ 改写成 B，后半的 E7（E–G♯–B–D，低音 B 的六五位置）是 V6/5/♭VI，直接推向下一小节；第 24 小节落到 a–c♯–e（低音 A），旋律里 C♯ 与 D♭ 并置，后半低音又改回 B♭♭，第 25 小节接 A♭ 属持续。

```lyl.play
[title "m. 24"]

\staff "1" \clef "treble" \key df \major \time 6/8 \tempo "Lento sostenuto" 4.=50 \stemDown cs'4)-3 bf8\rest df4.->~ \\
\staff "2" \clef "bass" \stemDown a,16\sustainOn[_\markup "♭VI" \chords "A" cs' e, cs' a e\sustainOff] bff\sustainOn[_\markup "le" df' ef, df' gf, ef\sustainOff] | %24
```

这个 A 大三和弦就是 ♭VI。按 OMT 的写法 ♭VI = le–do–me[^omt-mixture]，在降 D 大调里应拼作 B♭♭–D♭–F♭。Hood 说 A♮ 被改写为 B♭♭、C♮ 被改写为 D♭（Hood），说的正是这件事：第 5 小节那个悬在主和弦之上的调外音，在这里成了 ♭VI 的根音。所以第 24 小节不宜只读成"临时拿 A 当主音"：它是这个键第一次从邻音升格为和弦根。谱面在这里写 A，按 Hood 的等音读法即 le，后半小节的 B♭♭ 也把它拼了回来。它只维持到第 26 小节主题回来，但已经把第 34 小节之后的路标立好了。按 OMT 的判据，这还不能算转调：转调必须在新调上出现终止，这里没有；它只是一次临时主音化[^omt-tonicization]。

**副句（9–17）：模进与两个副属和弦**

```lyl.play
[title "m. 9"]

\staff "1" \clef "treble" \key df \major \time 6/8 \tempo "Lento sostenuto" 4.=50 \stemDown g''4(-1~ g32[ af bf) af-1] f4.~ \\
\staff "2" \clef "bass" \stemDown df,,16\sustainOn[_\markup "CT°7" \chords "D♭°7" e'' g, e' bf df,\sustainOff] df,\sustainOn[ f'' af, f' df f,\sustainOff] | %9
```

第 9 小节的和弦是 D♭–E–G–B♭，等音即 D♭°7，与随后的主和弦共根，是 OMT 所说的共同音减七和弦（CT°⁷）[^omt-ct]：根音不变，只给主功能加一层摩擦。按 OMT 的构造法核对：D♭ 是共同音（所修饰和弦的根音），E 是三音 F 的下方半音邻音，G 与 B♭ 分别是五音 A♭ 的下方半音与上方全音邻音，四个音全部对得上。它是全曲反复出现的减七音响之一，共同音在 do 上；后面第 22 小节的减七是 vii°7（le 作七音），第 41 小节的则落在低音 A 上。

```lyl.play
[title "m. 10-17"]

\staff "1" \clef "treble" \key df \major \time 6/8 \tempo "Lento sostenuto" 4.=50 \stemDown <df' f>8(\<[ <ef gf>8.-3\p <bf df>16\>\!-1-2] <c ef>8-1-4[ <df f>-3-5 <a c>\!-1-2]) \\
\staff "2" \clef "bass" \stemDown bf,16\sustainOn[_\markup "vi" \chords "B♭m" f'' bf, f' df f,\sustainOff] bf,\sustainOn[ f'' a, f' ef f,\sustainOff] | %10

\staff "1" \key df \major \time 6/8 s4. \stemDown bf'8\< \tuplet 3/2 { a16(-1[ bf-2 b)-2] } s8 \\
\staff "1" \stemDown <c' ef>8-1->[ <bf df>16-2-3] bf32\rest <df bf'> \tuplet 3/2 { <df bf'>16([ <c af'> <bf gf'>)\!] } \stemUp f'4-> \tuplet 3/2 { <c f>16-1-.[ <df f>-2-. <ef f>\!-3-.] } \\
\staff "2" \stemDown bf,16\sustainOn[ f'' bf, f' df f,\sustainOff] f,\sustainOn[_\markup "V7/vi" \chords "F7" f'' c f ef a,\sustainOff] | %11

\staff "1" \key df \major \time 6/8 \stemDown <df' f>8(-2-4[ <ef gf>8.-3-5 <bf df>16(-1-2] \stemUp \grace <bf df>8 \stemDown <df f>16.-2-5[ <c ef>32-1-4] \stemUp \grace f8 \stemDown \tuplet 3/2 { <c ef>16(-2-4[ <bf df> <c ef>)] } <df f>16-.[ bf32\rest <a c>(-1-3] \\
\staff "2" \stemDown bf,16\sustainOn[ f'' bf, f' df f,\sustainOff] bf,\sustainOn[ f'' a, f' ef f,\sustainOff] | %12

\staff "1" \key df \major \time 6/8 s2 s8. s32 \stemDown af''] \\
\staff "1" s4 \stemDown df'8[ d16 af'] \tuplet 3/2 { d,16[ a' d,\!] } af'16 s \\
\staff "1" \stemDown <c' ef>8-2-4->[ <bf df>16] bf\rest \stemUp bf'8(-3->~[ bf16 cf-2-4] \tuplet 3/2 { bf16(-1-3[ af-2-4 bf)-1-3] } f'16-2-5 af,32\rest bf \\
\staff "2" \stemDown bf,16\sustainOn[ f'' bf, f' df f,\sustainOff] bf,\sustainOn[_\markup "V7/ii" \chords "B♭7" af'' bf, af' d, f,\sustainOff] | %13

\staff "1" \key df \major \time 6/8 \stemDown <gf'' bf>8(-2-4[ <af cf>-3-5 <ef gf>)-1-2] \tuplet 3/2 { <gf bf>16-3-5[ <f af> <gf bf> <f af>-1-3 <ef gf> <f af>)] } <gf bf>16-.[ df32\rest <d f>(-1-3] \\
\staff "2" \stemDown ef,,16\sustainOn[_\markup "ii" \chords "E♭m" gf'' bf, gf' ef gf,\sustainOff] ef\sustainOn[ af' bf, af' d, f,\sustainOff] | %14

\staff "1" \key df \major \time 6/8 \stemDown <f' af>8-2-4[ <ef gf>16)] bf32\rest <gf' ef'>[ \tuplet 3/2 { <gf ef'>16(\>-2-5 <f df'>-1-4 <ef cf'>)\!-2-5] <d bf'>\<_\markup "B♭ pedal"-.[ <bf bf'>-. <b bf'>-.] <c bf'>-.[ <cs bf'>-. <d bf'>-.] <ef bf'>-.[ <e bf'>-. <f bf>)\!-.] } \\
\staff "2" \stemDown ef,16\sustainOn[ gf' bf, gf' ef gf,\sustainOff] bf,\sustainOn[ af'' bf, af' d, f,\sustainOff] | %15

\staff "1" \key df \major \time 6/8 \tuplet 5/4 { <gf'' bf>16[ <af cf>16 <gf bf>16 <f af>16 <gf bf>16] } <af cf>16[ r32 <ef gf>32]( \grace <ef gf>8( <gf bf>16[)) r32 <f af>32] \tuplet 3/2 { <f af>16[ <ef gf>16 r32 <f af>32] } \tuplet 3/2 { <f af>16[ <gf bf>16 r32 <d f>32] } \\
\staff "2" \stemDown ef,,16\sustainOn[_\markup "ii" \chords "E♭m" gf'' bf, gf' ef gf,\sustainOff] ef\sustainOn[ af' bf, af' d, f,\sustainOff] | %16

\staff "1" \key df \major \time 6/8 \stemUp \grace { f'32 } \stemDown <f af>8)-. bf,\rest <ef gf>\<->~~ <ef gf>([ <d gf> <df gf>\!] \\
\staff "2" \stemDown ef,16\sustainOn[ gf' bf, gf' ef gf,\sustainOff] bff,\sustainOn[_\markup "le" \chords "ii6/4♭5" df' ef, df' gf, ef\sustainOff] | %17
```

第 10–13 小节延长 vi：右手成片的三度、六度双音，第 11 小节后半左手给出 F7（低音 F），即 V7/vi——副属和弦，功能仍记在降 D 大调里。第 13 小节后半到第 15 小节换成 V7/ii（B♭7）与 ii（E♭m）交替，把下属短暂地临时主音化；第 16 小节落回 ii。第 15–16 小节上方固定在一个 B♭ 上，下方声部半音级爬升（B–C–C♯–D–E♭–E–F）；第 41–45 小节的顶点会用同一个手法，只是规模大得多。第 17 小节 ii 之后低音又落到 le，副句就在这个未决的音上结束。

**升号区（33–40）：一次没有完成的转调**

```lyl.play
[title "m. 33-38"]

\staff "1" \clef "treble" \key df \major \time 6/8 \tempo "Lento sostenuto" 4.=50 <g'' e'>8.[ <af f'>16] \tuplet 3/2 { <af f'>16[ <bf gf'>16 r32 <af f'>32] } \grace <af f'>8( <f, df'>4.) \\
\staff "2" \clef "bass" \stemDown df,,16\sustainOn[_\markup "I" \chords "D♭" f'' af, f' df f,] df[ f' af, f' df af\sustainOff] | %33

\staff "1" \key df \major \time 6/8 \stemDown <e' cs'>8))[ <fs d'>)-2-5 <cs a'>(-1-4] <e cs'>16\<-2-5[ <d b'>-4\prall <cs as'>\!-3 <d b'>-4 <e cs'>)-5 bf32\rest <b gs'>(-1-4] \\
\staff "2" \stemDown cs,16\sustainOn[_\markup "♭VI6" \chords "A/C♯" e' e,-4 e' a, e\sustainOff] d\sustainOn[ e' e,-4 e' gs, e\sustainOff] | %34

\staff "1" \key df \major \time 6/8 \stemDown <d' b'>8)-2-5-.[ f16\rest <cs a'>(\!-1-4] \tuplet 3/2 { <cs a'>16-1-5[ <cs gs'> <cs fs>)-.] } <d e>8.[ <as e'>16\<-2-5-. <b e>-2-5-. <bs e>\!-1-4] \\
\staff "2" \stemDown cs,16\sustainOn[ e' e, e' a, e\sustainOff] gs,\sustainOn[ e'' e, e' d e,\sustainOff] | %35

\staff "1" \key df \major \time 6/8 \stemDown <cs' e>4(-2-4 <d fs>16)[ <a cs>] \stemUp \grace { <gs cs> } \stemDown <cs e>16.-3-5[ <b d>32-2-4] \tuplet 3/2 { <b d>16\<-1-4\prall[ <as cs>-2-3 <b d>-1-4] } <b d>32-2-4[ <cs e>)-3-5 b\rest <gs b>(\!-1-2] \\
\staff "2" \stemDown a,16\sustainOn[ e'' e, e' cs e,\sustainOff] e,\sustainOn[ e'' gs, e' d e,\sustainOff] | %36

\staff "1" \key df \major \time 6/8 \stemDown <b' d>8\>-2-4([ <a cs>\!-1-3)] <cs a'>\<-2-5->~ <cs a'>[ <cs a'> <cs a'>)] \\
\staff "2" \stemDown a,16\sustainOn[ e'' a, e' cs e,\sustainOff] ds,\sustainOn[_\markup "ii°7" \chords "D♯ø7" fs'' a, fs' cs ds,\sustainOff] | %37

\staff "1" \key df \major \time 6/8 \stemDown cs'4.~ \tuplet 3/2 { cs16[ ds-2 cs-1 } bs8] \stemUp gs'16-4-. bs,32\rest \stemDown <bs ds>(-1-3 \\
\staff "1" \stemUp gs''8[ a s16 gs] fs8~[ \tuplet 3/2 { fs16( e-2 fs-3] } s8 \\
\staff "2" \stemDown gs,16\sustainOn[_\markup "V7" \chords "G♯7" fs'' gs, fs' cs ds,\sustainOff] gs,\sustainOn[ fs'' gs, fs' bs,\sustainOff ds,] | %38
```

第 33 小节还是主和弦；第 34 小节低音原地写成 C♯，和弦是 A–C♯–E，即 ♭VI 的第一转位。Hood 把这一步读作等音改写：D♭ 变成 C♯，降号侧暂时让位给升号侧（Hood）。第 35–36 小节低音走到 G♯ 与 A，第 37 小节出现 D♯ø7（D♯–F♯–A–C♯），正是升 c 小调的 ii°7；第 38 小节是 G♯7，升 c 小调的 V7。耳朵到这里期待的是升 c 小调——也就是第一首夜曲的调（Hood）。

```lyl.play
[title "m. 39-40"]

\staff "1" \clef "treble" \key df \major \time 6/8 \tempo "Lento sostenuto" 4.=50 \stemDown <ds' fs>8)\>-2-4~[ \tuplet 3/2 { <ds fs>16(\! <cs e>) } cs32\rest <e cs'>(] \tuplet 3/2 { <e cs'>16[ <gs b>)-2 <fs a>32(-3] <e gs>16)\<-2[ <gs, gs'>(-. <a gs'>-.] <as gs'>-.[ <b gs'>-. <bs gs'>-.] <cs gs'>32-.[ <css gs'>-. <ds gs>-. <e gs>-. <es gs>16)\!-.] } \\
\staff "2" \clef "bass" \stemDown gs,16\sustainOn[_\markup "on V" \chords "C♯m/G♯" e'' gs, e' cs e,] gs,,[ e''' gs, e' cs e,\sustainOff] | %39

\staff "1" \key df \major \time 6/8 \stemDown <fs' gs>8[ \stemUp \grace { b } \stemDown <fs a>( <fs gs>] <fs ds'>16)-. bf,\rest <e gs>8-.~[ <ds gs>-.] \\
\staff "2" \stemDown gs,16\sustainOn[ ds'' fs, ds' bs ds,] gs,,-> ds'''[ fs, ds' bs ds,\sustainOff] | %40
```

但升 c 小调始终没有真正到来：第 39–40 小节是整小节的 G♯ 持续，属被延长成 OMT 所说的"停在属上"[^omt-standing]，而不是解决。按 OMT 的判据，没有新调上的终止就不是转调；这一段因此只能算一次以 ♭VI 为临时主音的扩展，而它最终停在属上，把问题原样递给了顶点。Hood 另有定位：这一整段是第 24–26 小节那个"主题前置段"的放大（Hood）。这与上面的读法吻合——第 24 小节只是把 le 扶成根，第 34 小节则把同一个 ♭VI 铺成了一个调性区域。

**顶点（41–45）：一个减七和弦的连续换名**

```lyl.play
[title "m. 41"]

\staff "1" \clef "treble" \key df \major \time 6/8 \tempo "Lento sostenuto" 4.=50 \stemDown ds'4. s \\
\staff "1" \stemUp gs''4( fs8) bf,\rest \stemDown <c ef gf>\<-.[ <cf ef gf>] \\
\staff "2" \clef "bass" \stemDown a,16->\sustainOn[_\markup "vii°7" \chords "A-B♯-D♯-F♯" ds' fs, ds' bs\sustainOff ds,] a,->\sustainOn[ ef''' gf, ef' cf\sustainOff ef,] | %41
```

第 41 小节是全曲等音关系的枢轴。前半低音 A，和弦写作 A–B♯–D♯–F♯，即升 c 小调的 vii°7；后半还是低音 A，和弦改写成 A–C♭–E♭–G♭，上方换回降号侧的拼法。四个音一个没变，名字全换了，这是 Hood 例 5 之前的那一步（Hood）。低音写 A 而不写 B♭♭，下一小节它正是向上走到 B♭：拼法又一次标明了方向（si→la）。

```lyl.play
[title "m. 42-44"]

\staff "1" \clef "treble" \key df \major \time 6/8 \tempo "Lento sostenuto" 4.=50 \stemDown <bf' ef gf>8-. \stemUp \grace { gf'\f } \stemDown gf'4(-> gf16()[ d-3] \tuplet 3/2 { ef16-4[ a,-1 bf-2] f-1[ gf-4 d)-2] } \\
\staff "2" \clef "bass" \stemDown bf,16->\sustainOn[_\markup "ii6/4" \chords "E♭m/B♭" ef' gf, ef' bf gf] bf,,[ ef'' gf, ef' bf ef,\sustainOff] | %42

\staff "1" \key df \major \time 6/8 \stemDown <bff' ef gf>8(-1-3-4-. \stemUp \grace { gf'\f } \stemDown gf'4)(-5 gf16()[ d-3] \tuplet 3/2 { ef16-4[ af,-1 bff\!-2] f-1[ gf-4 d)-2] } \\
\staff "2" \stemDown cf,16->\sustainOn[_\markup "♭VII7" \chords "C♭7" ef' gf, ef' bff ef,] cf,[ ef'' gf, ef' bff ef,\sustainOff] | %43

\staff "2" \key df \major \time 6/8 \stemUp c,4.->\sustainOn cs4->\sustainOn d8->\sustainOn \\
\staff "1" \stemDown <a' ef' gf>8(-1-3-4-. \stemUp \grace { gf'\f } \stemDown gf'4 <a,, cs fs>8 <fs' fs'> <a, c fs> \\
\staff "2" \stemDown c,16[_\markup "♭VII7" \chords "A°7" ef' gf, ef' a, ef\sustainOff] cs[ cs' fs,\sustainOff a)] d,[ c'\< | %44
```

从这里开始的低音是一条半音上行：A（41）—B♭（42）—C♭（43）—C/C♯/D（44）—F→A♭（45）。Hood 认为顶点张力的主要来源就是这条位移（Hood）。比"张力"更具体的是，它经过的和弦大多还是那同一个减七：第 43 小节的 C♭–E♭–G♭–B𝄫 与第 41 小节后半的 A–C♭–E♭–G♭ 是同一组音，低音从 A 挪到 C♭，同一个和弦就从"A 上的减七"变成了根音位置的 ♭VII7，A 也随之被拼回 B♭♭（le）；第 44 小节前半的 A–C–E♭–G♭ 又是这组音换回 A 的拼法。减七和弦对称，所以可以随着低音一小节一小节地挪，而和弦性质不变——这正是 OMT 所说的半音模进得以成立的条件[^omt-sequence]。中间只有第 42 小节的 E♭m/B♭（ii6/4）不是减七，它是这一串换名中唯一的稳定点。

顶点因此不是新材料，而是把降号侧那组"借用和弦"用最强力度重说了一遍，只不过借用的核心变成了 A♮/B♭♭ 这个键上的减七。PMJ 从另一个角度给出旁证：高音 G♭ 是整首曲子的顶点音，第 42–45 与 57 小节是它最响的落点（PMJ）；G♭ 恰好是这个减七的七音。

```lyl.play
[title "m. 45"]

\staff "2" \time 6/8 \tempo "Lento sostenuto" 4.=50 \clef "bass" s8 \stemUp ef,4\sustainOn s4. \\
\staff "1" \clef "treble" \grace fs'8\sustainOff \stemDown fs'8()-5[ \tuplet 3/2 { gf16() f-5 e-1-4] } \tuplet 3/2 {gf,[ ef'-3 d-5] } \tuplet 3/2 { df-4[ ef, c'(-4-5] } \tuplet 3/2 { bf[ a)-1-4 c,] } \tuplet 3/2 { af'-3[ g\!-4 gf)-3] } \\
\staff "2" \stemDown f,16 a]_\markup "V7/vi" \chords "F7" ef16[ c' gf af] \stemDown af,16[_\markup "V7" \chords "A♭7" gf'' af, gf' c, ef,\!\sustainOff] | %45
```

第 45 小节是收口：低音从 F 走到 A♭，和声从 F7（V7/vi）落到 A♭7（V7）；高音先写 F♯、随即改写成 G♭、再落到 F♮（Hood 例 5）。属回来了，A♮/B♭♭ 退场。

**终止（60–62）：属上的四—三悬挂与完满终止**

```lyl.play
[title "m. 58-61"]

\staff "1" \clef "treble" \key df \major \time 6/8 \tempo "Lento sostenuto" 4.=50 \stemDown <af' f'>8\<-1-4\p[ <bf gf'>-2-5 <af f'>\!-1-4] <gf ef'>[ <f df'> <df f>] \\
\staff "2" \clef "bass" \stemDown af,16(\sustainOn[_\markup "I" \chords "D♭" df' f, df' f, af,)-5\sustainOff] bf-4-4\sustainOn[_\markup "vi" \chords "B♭m" df'-1-4 f,-2-5 df'-2 bf-1 bf,-3-5\sustainOff]) | %58

\staff "1" \key df \major \time 6/8 \stemUp <df af'>4. <df ef bf'>-> \\
\staff "2" \stemDown f,,16(-5\sustainOn[_\markup "I6" \chords "D♭/F" af' df, af' df, f,)\sustainOff] gf(\sustainOn[_\markup "ii6/5" \chords "E♭m7/G♭" bf' df, bf' ef, gf,)\sustainOff] | %59

\staff "1" \key df \major \time 6/8 \stemUp <af df ef>4.((-3 \grace { ef'8(\<[ af))-! df ef af } \ottava #1 \grace { df[ ef af)\! df] } \stemDown ef4(-5-> \stemUp \grace { df8\>[ af ef] \ottava #0 df[ af ef df af\!] } \\
\staff "2" \stemDown af,,16(\sustainOn[_\markup "V 4-3" \chords "A♭" df'' ef, df' af ef] af,([ df' ef, df' af ef)\sustainOff]) | %60

\staff "1" \key df \major \time 6/8 \stemUp ef4.-> <af, af'>-1-4-5 \\
\staff "1" s4. \stemDown f8.([ ef16] \tuplet 3/2 { f16[ ef df)] } \\
\staff "2" \stemDown af,,16->\sustainOn[_\markup "V7" \chords "A♭7" df'' ef, df' gf, ef\sustainOff] af,(\sustainOn[ c' ef, c' gf af,)\sustainOff] | %61
```

第 58–59 小节是顶点之后的退潮：I6–vi–I6–ii6/5，功能从主滑到下属，力度与音区一起收。第 60–61 小节把属铺满：低音 A♭，上面叠着 D♭（四音）与 E♭（五音），第 61 小节再加入 G♭ 与 C，成为 A♭7。四音 D♭ 一直悬在属上，低音 A♭ 反复出现，OMT 把这种写法归入 compound cadence（复合终止）的第一种形式，即属上的 4–3 悬挂——正是这里发生的事。

```lyl.play
[title "m. 62"]

\staff "1" \clef "treble" \key df \major \time 6/8 \tempo "Lento sostenuto" 4.=50 \stemUp df4 bf''8\rest \stemDown df(-4-> g,4) \\
\staff "2" \clef "bass" \stemDown df,,16(\sustainOn[_\markup "PAC" \chords "D♭" f''\p af, f' df\sustainOff f,)] df(\sustainOn[ ff' bf, ff' df g,)-4] | %62
```

第 62 小节落到 D♭，高音是 do，属在前、主在后且都在根音位置——按 OMT 的分类这是完满正格终止（PAC）。Hood 强调第二首比第一首结实（Hood），在功能上就是这一点：第一首的收尾没有根音位置的属支撑，这里有一个完整的 V7–I。

**尾声（62–77）：半音模进与两次落点**

```lyl.play
[title "m. 62-64"]

\staff "1" \clef "treble" \key df \major \time 6/8 \tempo "Lento sostenuto" 4.=50 \stemUp df4 bf''8\rest \stemDown df(-4-> g,4) \\
\staff "2" \clef "bass" \stemDown df,,16(\sustainOn[_\markup "PAC" \chords "D♭" f''\p af, f' df\sustainOff f,)] df(\sustainOn[ ff' bf, ff' df g,)-4] | %62

\staff "2" \key df \major \time 6/8 \ottava #0 \stemDown df,16(-5\sustainOn[ ef' a, ef' c gf-4\sustainOff)] \stemUp df4.-5\sustainOn \\
\staff "1" \stemDown c''8(->_\markup "C-G♭" gf4) cf8(->_\markup "C♭-F" f,4) \\
\staff "2" s4. \stemDown df,16([ d' af d cf f,)-4\sustainOff] | %63

\staff "2" \key df \major \time 6/8 \stemUp df,4.-5\sustainOn df\sustainOn \\
\staff "1" \stemDown bf''8(->_\markup "B♭-E" e,4)-! bff'8(->_\markup "B♭♭-E♭" ef,4)-2 \\
\staff "2" \stemDown df,16[ df' g, ef' bf e,\sustainOff] df([ df' gf, df' bff ef,)\sustainOff] | %64
```

第 62 小节后半开始，右手连续给出四对三全音：C–G♭、C♭–F、B♭–E、B♭♭–E♭，两个声部各自半音下行（C–C♭–B♭–B♭♭ 与 G♭–F–E–E♭）。OMT 把保持音程大小与性质、整体移位的手法叫半音模进；这里移位的单位正是半音，而音程始终是三全音。

```lyl.play
[title "m. 65-70"]

\staff "1" \clef "treble" \key df \major \time 6/8 \tempo "Lento sostenuto" 4.=50 \stemUp af''2.~_\markup "V" \chords "A♭7/D♭" \\
\staff "2" \clef "bass" \stemUp df,4.\sustainOn df \\
\staff "1" bf'4\rest \stemDown af16(\<-1[ bf-.] c-1-.[ df d-1-.-. ef-. f)\! gf-4] \\
\staff "2" \stemDown df,16([ c' gf c af ef)] df([ c' gf c af ef)\sustainOff] | %65

\staff "1" \key df \major \time 6/8 \stemUp af''4 bf,8\rest bf\rest \ottava #1 \stemDown df'[ \stemUp \grace { bf'( } \stemDown g,)] \\
\staff "1" \stemDown f'4  s2 \\
\staff "2" \stemDown df,,16\sustainOn[ f'' af, f' df f,\sustainOff] df\sustainOn[ ff' bf, ff' df g,\sustainOff] | %66

\staff "1" \key df \major \time 6/8 bf''8\rest \stemDown c[ \stemUp \grace { a'( } \stemDown gf,]) c\rest cf->[ \stemUp \grace { af'( } \stemDown f,]) \\
\staff "2" \stemUp df,4.\sustainOn df4\sustainOn s8 \\
\staff "2" \stemDown df,16[ ef' a, ef' c gf\sustainOff] df[ d' af d cf f,-.\sustainOff] | %67

\staff "1" \key df \major \time 6/8 bf''8\rest \stemDown bf->[ \stemUp \grace { g'( } \stemDown e,]) bf'\rest bff->[ \stemUp \grace { gf'( } \stemDown ef,)] \ottava #0 \\
\staff "2" \stemUp df,4.\sustainOn df\sustainOn \\
\staff "2" \stemDown df,16[ df' g, df' bf e,\sustainOff] df[ df' gf, df' bff ef,\sustainOff] | %68

\staff "1" \key df \major \time 6/8 \ottava #0 \stemDown af''4.~ af16(-.[ g-3-. gf-1-2-. f-. ef-2-.-. f-3]) \\
\staff "1" \stemUp af''2.-4->\sustainOn~_\markup "V" \chords "A♭/D♭" \\
\staff "2" \stemUp df,4.\sustainOn df \\
\staff "2" \stemDown df,16[ c' gf c af ef] df[ c' gf c af ef\sustainOff] | %69

\staff "1" \key df \major \time 6/8 \stemDown df'2.-1 \\
\staff "1" \stemUp af''4.( f16(\<[ gf-2-3 g-4 af c-3-5 bf)] \\
\staff "2" \stemDown df,,16\sustainOn[_\markup "I" \chords "D♭" df'' df, df' f, af,] df,[ df'' df, df' f, af,\sustainOff] | %70
```

这组模进出现两遍：第 62–64 小节一遍，第 66–68 小节原样一遍（第 65 小节是两次之间的属和弦）。谱面上的两遍正对应 Hood 的"两次尝试"：第一次要落下的 d♭₂ 没有落成，第 69 小节的 A♭ 占了整整一小节的分量（Hood）；第二次在第 70 小节成功，强拍上 D♭ 在 A♭ 之下到达（Hood）。这个收束里裹着 B♭♭–A♭–D♭，正是第 8 小节做过的动作。

```lyl.play
[title "m. 71-77"]

\staff "1" \clef "treble" \key df \major \time 6/8 \tempo "Lento sostenuto" 4.=50 \stemDown c'16(-2[ df( d-1-2 ef gf f)-3] ef4 af,8-. \\
\staff "1" \stemUp af''4.-1-3-5~_\markup "T" \chords "D♭" af16-2-5[ g-4 gf-3 f-5 ef f] \\
\staff "2" \clef "bass" \stemDown df,,16\sustainOn[ c'' ef, c' gf af,\sustainOff] df,\sustainOn[ c'' ef, c' gf af,\sustainOff] | %71

\staff "1" \key df \major \time 6/8 \stemDown bf'16[ af_\markup "B♭-A♭" g-1 af( \stemUp \grace { c8-2 } \stemDown bf16)-2 af] af4. \\
\staff "1" \stemUp df'4.()-1-4 f16[ gf-3-5 g af-4 c-3 bf] \\
\staff "2" \stemDown df,,16\sustainOn[ df'' df, df' f, af,] df,[ df'' df, df' f, af,\sustainOff] | %72

\staff "1" \key df \major \time 6/8 \stemDown c'16-2[ df d-1-2 ef gf-4 f] ef4 af,8 \\
\staff "1" \stemUp af''4.-1-3-5~ af16[ g-4 gf-3 f-5 ef f] \\
\staff "2" \stemDown df,,16\sustainOn[ c'' ef, c' gf af,\sustainOff] df,\sustainOn[ c'' ef, c' gf af,\sustainOff] | %73

\staff "1" \key df \major \time 6/8 \stemUp <f df'>2.)_\markup "T" \chords "D♭" \\
\staff "2" \stemDown df,,16\sustainOn[ df'' df, df' f, af,] df,[ df'' df, df' f, af,] | %74

\staff "1" \key df \major \time 6/8 \tuplet 7/6 { <af' f'>16-1-3([ <bf gf'>-1-4 <c af'>-2-5 <df bf'>-1-4 <ef c'>-2-5 <f df'>-1-4 <gf ef'>-2-5)] } \ottava #1 \tuplet 7/6 { <af f'>16[ <bf gf'> <c af'> <df bf'> <ef c'> <f df'> <gf ef'>] } \\
\staff "2" \stemDown df,,16[ df'' df, df' f, af,] df,[ df'' df, df' f, af,] | %75

\staff "1" \key df \major \time 6/8 \stemDown <bf''' f'>4-2-5 \ottava #0 bf,,8\rest <af f'>4.(( \\
\staff "2" \stemUp df,,4 df'8\rest \stemDown <af af'>4.~ | %76

\staff "1" \key df \major \time 6/8 \stemUp <f df'>2.))\fermata_\markup "I" \chords "D♭" \bar "|." \\
\staff "2" \stemDown <df, af'>2.)\fermata \bar "|." | %77
```

第 71–77 小节是最后的主功能延长：低声部在第 72 小节再提醒一次 B♭–A♭（Hood 把这句比作第一首夜曲第 22、89 小节的动机），第 74 小节左手独自把分解走完，第 75 小节把音区推到全曲最高，第 77 小节落在 D♭ 大三和弦上，高音是 do。开头那个"从三音进入、迟迟不落到根上"的悬念，最后用主和弦加一个明确的 do 收住。

| 小节 | 功能 | 主要事件 |
|---|---|---|
| 1–4 | T——— | 换位延长；mi 起句；me→mi 与 ti→do |
| 5–8 | S → D，HC | A♮ 作 si 上行到 la，B♭♭ 作 le 下行到 sol；停在根音位置 V7 |
| 9–17 | T 延长 + 副属 | CT°⁷；vi 被 V7/vi 临时主音化；ii 被 V7/ii 临时主音化 |
| 18–25 | ♭VII → ♭VI | le 再次占低音；V6/5/♭VI；♭VI 到达 |
| 26–33 | T | 主题原样回归 |
| 34–40 | ♭VI → V/♯c | 等音改写；ii°7 与 V7 指向升 c；停在属上 |
| 41–45 | 模进 → D | 减七的连续换名（41、43、44 是同一组音）；ii6/4 作稳定点；V7/vi → V7 |
| 46–53 | T → 华彩 | 主题第三次回归；te（C♭）在 49–53 小节停留、移向 B♭ |
| 54–61 | S/D 扩张 → V | 副句扩张；G♭ 再现；属上的四—三悬挂 |
| 62–77 | T（含扩展） | 半音模进两遍；两次落点；主功能收束 |

## 十、这些材料各自交代了什么

本节区分文献结论与读谱所得，按覆盖范围排列：

| 来源 | 提供的小节级细节 | 没覆盖到的 |
|---|---|---|
| Hood 2010 | 全文最细：第 5–8 小节邻音的迁移、第 17 小节 G♭ 的再挑起、第 23–24 小节的等音改写、第 32 小节高音 G♭ 的双层解决、第 34–46 小节的升号区与例 5 的声部进行、第 45–46 小节的版本分歧、第 49–53 小节 C♭ 的处理、尾声的两次尝试与第 70–72 小节的收束 | 第 9–16、18–22、26–31、54–61 小节几乎不涉及；不给和声的逐音分析 |
| Polish Music Journal（音轴技法） | 第 4 小节 B♭/C 的力度与括号处理；例 2 标出第 10、14、18 小节的旋律节点；高音 G♭ 在第 42–45、57 小节的顶点角色 | 只谈"音轴"，不谈节奏、织体、力度细节；第 2 小节以后的大段不涉及 |
| MusiLLection 2026 | 曲式定位（自由分节/轮转）、77 小节的规模、结尾"向琴键顶端退去"的听感、第二首有誊清稿作雕版底本 | **对第二首没有小节级分析**（文中提到的第 29、84 小节属第一首） |
| Mesi Rendon 2025 | 第 32 小节附近的练习经验（右手四连音组）、整体聆听导向的描述 | 无小节编号，属演奏笔记 |
| NIFC 条目 | 体裁定位的一句话 | 无分析 |
| 本文的逐段分析 | 全部 77 小节的和声骨架、功能划分与力度记号，均在标注谱上逐一核对 | 第 52 小节华彩的拼法、第 60 小节装饰音链的细节受 OMR 限制，只取可确认的部分 |

结论是：**Hood 是唯一提供成体系小节级论证的来源，但她有意省略了 A 段内部的大量重复**（第 26–31 小节在她笔下只是"和前面一样"），而重复处的细微差别恰恰是这首夜曲最需要听的地方。第 9–16、18–22、54–61 几段缺少文献依据，属本文的读谱所得；谱面存疑处（如第 53 小节的低音）已在正文中标明。

## 附：本文引用的小节和谱面依据

本文的小节号对应 Rubinstein 录音的 OMR 标注谱（77 小节，6/8，降 D 大调；以两份 Rubinstein 视频交叉校对）。标注谱由机器识别，个别小节仍有误读：第 39 小节附近的连音堆叠、第 50–53 小节的装饰性片段在谱面上是碎裂的。下表只列可在标注谱上逐音核对的事实，存疑处不列入。

| 小节 | 谱面上的事实 | 对应文中的说法 |
|---|---|---|
| 1 | 左手 d♭ 起，右手整小节休止 | 与 No.1 平行的开场；地基先于主题 |
| 2 | 旋律从 f 开始（三音） | 主题不从主音起，留下解决引力 |
| 4 | 出现 E♮→F、C→D♭ | 半音邻音并置 |
| 5 | 右手 A♮ 占满整小节 | 调外音被置于显眼位置，不作解决 |
| 6 | A♮ 上行到 B♭ | 悬置的第一次回答 |
| 8 | 低音 B♭♭→A♭，右手下行装饰花音 | 等音关系与旋律沉入低音 |
| 10–13 | 平行三度/六度的和弦织体 | 第二声部进入，"独白"变"对话" |
| 17 | 低音落回 B♭♭，右手弱拍 E♭–G♭ 双音带重音 | B♭♭–A♭ 的问题被 G♭ 重新挑起 |
| 18–21 | 整小节 B♭♭ 八度（*sf*）与弱奏段落交替；19 起出现 F♭、C♭ | B 段只在全曲出现一次 |
| 23 | 低音 C♭→B，后半为 E–G♯–B–D | 全曲第一个升号 G♯；等音改写 |
| 24 | 左手分解为 a–c♯–e；旋律内 C♯ 与 D♭ 先后出现 | A 大三和弦即 ♭VI（B♭♭–D♭–F♭）的等音写法；le 由邻音变成和弦根音 |
| 26 | 主题原样回归 | 第一次回归 |
| 32 | 极高音区的 *leggissimo* 连音组 | 第一次脱离中音区 |
| 33→34 | 低音 D♭ 改写为 C♯ | 等音改读，进入升号记法与 A 大调 |
| 36–38 | 低音 A→D♯→G♯ | A 大调走向升 G 属和声 |
| 41–45 | 低音 A→B♭→C♭→C♯（44 还有 C、D）→A♭ | 顶点的半音上行；C♭/C♯ 在顶点内部换名 |
| 42–44 | 每小节第二拍一个重音高音 G♭，装饰音领入 | 顶点被数出来 |
| 45 | 高音 F♯→G♭→F♮，随后散成三连音 | 等音改写与收回（Hood 例 5） |
| 49 | 右手 C♭ 占满整小节，*forte* | 第三个半音邻音，姿态而非威胁 |
| 51 | 装饰音写成的华彩，从 C♭ 移向 B♭ | 邻音动机的密集重复 |
| 53 | B♭ 落定，低音 D♭（谱面此处 OMR 漏降号） | 第 54 小节的先行进入；D♭→E♭ |
| 54–61 | 副句扩展，装饰更细 | 第三次回归 |
| 55 | 向上的六度跳进 | 主题手势重现，*appassionato* 的引子 |
| 57 | 低音 G♭，*con forza* | 曾制造麻烦的邻音降级为装饰 |
| 61–62 | 降 D 在低八度空八度落定 | 结构解决；高音区尚未重建 |
| 63–64 | C–G♭、C♭–F、B♭–E、B♭♭–E♭ | 尾声的四对三全音 |
| 69 | 上行线条的高点 A♭，持续一整小节 | 第一次尝试未落到 d♭₂，A♭ 被加权 |
| 70 | 强拍上降 D 在 A♭ 之下到达 | 第二次尝试成功 |
| 72 | 低声部再现 B♭–A♭ | 核心邻音的最后一次提醒 |
| 74 | 右手留 F–D♭ 全音符，左手独自走完分解 | 与第一首夜曲相同的收法 |
| 77 | F–D♭ 加延长记号 | 用开头的两个音作答 |

## 参考资料

- Alison Hood, "Intraopus Connections in Chopin's Nocturnes, Opus 27", in *The Sources of Chopin's Style: Inspirations and Contexts*, ed. Artur Szklener (Warszawa: Narodowy Instytut Fryderyka Chopina, 2010), 16 pp., ISBN 978-83-917410-7-8. 开放 PDF：<https://mural.maynoothuniversity.ie/id/eprint/2367/1/AH_Intraopus.pdf>；本地副本 `design.local/chopin-27-2/hood-related-paper.pdf`，与前者同一版本。本文凡标"Hood 的例 N"处，指该文谱例 1–5。
- Mesi Rendon, "F. Chopin's Nocturne Opus 27 No. 2 in D♭ Major: an Analysis", 2025. <https://mesirendon.com/articles/chopin-nocturne-op-27-no-2-in-db-major/>
- MusiLLection, "Frédéric Chopin — Nocturnes, Op. 27 (Analysis)", 2026. <https://www.musillection.com/2026/04/frederic-chopin-nocturnes-op-27-analysis.html>
- Polish Music Journal, "Chopin's Integrative Technique and its Repercussions for 20th-Century Music", vol. 2. <https://polishmusic.usc.edu/research/publications/polish-music-journal/vol2/chopin-integrative-technique/>
- Open Music Theory, 2nd ed. <https://viva.pressbooks.pub/openmusictheory/> 本文第九节的功能标记、终止分类、唱名与倾向音的说法均依此书。所据各章：Introduction to Harmony, Cadences, and Phrase Endings；64 Chords as Prolongations；Cadential 6/4；Leading-Tone Chord；Tonicization；Modal Mixture；Chromatic Sequences；Common-Tone Chords。各章链接见脚注。
- Fryderyk Chopin Institute (NIFC), "Nocturne in D flat major, Op. 27 No. 2". <https://chopin.nifc.pl/en/chopin/kompozycja/271> 该条目称这首夜曲为"浪漫曲式夜曲的理想具体化"（ideal concretisation of the romance variety of nocturne），属体裁定位，不含小节分析。
- Greg Niemczuk 的讲座分析（被 Mesi Rendon 引用，涉及尾声"恋人分离—重逢"的解读）：<https://www.youtube.com/watch?v=BY7iNXKR2GI>
- Tonebase 的逐小节课程大纲：<https://www.tonebase.co/tracks/piano-chopin-nocturne-d-flat-op-27-no-2>
- 乐谱：IMSLP, *Nocturnes, Op. 27*。 <https://imslp.org/wiki/Nocturnes,_Op.27_(Chopin,_Fr%C3%A9d%C3%A9ric)>

未直接引用：NIFC 的作品条目（动态渲染，仅有体裁定位一句）；Hood 专著第 13 章（付费）；LSU 的博士论文、Niemczuk 的视频讲座与 Tonebase 大纲（无可用文本）；黄嘉璇（《重庆科技学院学报》2008 年第 10 期）、杨健（《黄钟》2010 年第 3 期）（付费库，未取全文）。文中"恋人分离—重逢"一说转引自 Rendon。

[^leggissimo]: Mesi Rendon 把自己在这一段的练习经验写进了文章：他花了很长时间才把右手的四连音组练松。这类"演奏者笔记"虽然不构成理论证据，但很适合说明这一段的技术门槛在哪里。

[^omt]: Open Music Theory, 2nd ed. <https://viva.pressbooks.pub/openmusictheory/>。本节所用各章的分章链接见下。

[^omt-tsd]: "Introduction to Harmony, Cadences, and Phrase Endings"，<https://viva.pressbooks.pub/openmusictheory/chapter/intro-to-harmony/>。T/S/D 功能记号与终止的基本用法见该章。

[^omt-prolong]: "64 Chords as Prolongations"（换位延长及 6/4 和弦的延长用法），<https://viva.pressbooks.pub/openmusictheory/chapter/64-chords-as-prolongations/>。

[^omt-cadence]: 终止分类依 OMT 第一版的 cadenceTypes（simple、compound、double，含数字低音写法）与第二版 "Cadential 6/4"，<https://viva.pressbooks.pub/openmusictheory/chapter/cadential-64/>。复合终止的第一种形式即属上的 4–3 悬挂。

[^omt-mixture]: "Modal Mixture"，<https://viva.pressbooks.pub/openmusictheory/chapter/modal-mixture/>。大调中 ♭VI = le–do–me。

[^omt-tonicization]: "Tonicization"，<https://viva.pressbooks.pub/openmusictheory/chapter/tonicization/>。副属和弦记在本地调内；临时主音化与转调以新调上是否出现终止区分。

[^omt-standing]: 停在属上属 OMT 乐句模型中的常见延长手法，见 "Performing Harmonic Analysis Using the Phrase Model"，<https://viva.pressbooks.pub/openmusictheory/chapter/performing-harmonic-analysis-using-the-phrase-model/>。

[^omt-sequence]: "Chromatic Sequences"，<https://viva.pressbooks.pub/openmusictheory/chapter/chromatic-sequences/>。减七和弦的对称性使半音模进可以在不改和弦性质的前提下逐音移位。

[^omt-ct]: "Common-Tone Chords"，<https://viva.pressbooks.pub/openmusictheory/chapter/common-tone-chords/>。构造规则：共同音为所修饰和弦的根音；五音配上方全音、下方半音邻音；三音配下方半音邻音。

[^omt-le]: 倾向音依 OMT 第一版 tendencyTonesFunctionalDissonances（ti→do；le→sol，"less dependent on function"）与 chromaticSolfege（升高音节上行、降低音节下行）；le 作 vii°7 的七音见第二版 "Leading-Tone Chord"，<https://viva.pressbooks.pub/openmusictheory/chapter/leading-tone-chord/>。
