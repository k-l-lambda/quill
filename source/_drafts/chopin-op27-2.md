---
title: 一首夜曲的两个身份
subtitle: 肖邦《降 D 大调夜曲》Op.27 No.2 的和声、变奏与呼吸
tags:
  - chopin
  - nocturne
  - music-analysis
categories:
  - 音乐
  - 音乐分析
date: 2026-12-06 16:20:00
---

```lyl
\staff "1" \key df \major \time 6/8 \tempo "Lento sostenuto" 4=75 s2. \\
\staff "1" \clef "treble" s2. \\
\staff "2" \clef "bass" \stemDown df,,16\sustainOn[ f''(-1-3 af, f'-1 df)-2-4 f,(-5] df[ f' af, f' df f,)] | 
```

夜曲大概是肖邦作品里最容易被听成"背景音乐"的一类。旋律漂亮，伴奏规整，情绪温和，于是它常常在咖啡馆里被执行成一串没有重量的音响。可如果真把 Op.27 No.2 的谱子摊开，会看到一件怪事：这首曲子从头到尾都是 6/8 拍，速度标记只有开头的 *Lento sostenuto*，没有一次调号之外的剧烈转折，可是它的张力却一直在涨——涨到第 42 小节的时候，你会觉得这个降 D 大调的"温柔"已经绷到了极限。

这篇文章想解释的就是这件事：一首结构上如此"不变"的曲子，为什么听起来那么不安。

<!-- more -->

全曲谱面如下（点击 ▶ 可直接试听；记谱由 OMR 标注结果人工校订，共 77 小节）：

```lyl.play
\staff "1" \key df \major \time 6/8 \tempo "Lento sostenuto" 4=75 s2. \\
\staff "1" \clef "treble" s2. \\
\staff "2" \clef "bass" \stemDown df,,16\sustainOn[ f''(-1-3 af, f'-1 df)-2-4 f,(-5] df[ f' af, f' df f,)] | %1

\staff "1" \key df \major \time 6/8 \stemDown f'4.( ef8[ df8. f,16-1] \\
\staff "2" \stemDown df,16([ f' af, f' df f,)] df(\mp[ f' af, f' df f,)] | %2

\staff "1" \key df \major \time 6/8 \stemUp af'4.-1-2~ \stemDown af8((\<[ df f\!] \\
\staff "2" \stemDown df,16([ f' af, f' df f,()] df[ f' af, f' df f,)] | %3

\staff "1" \key df \major \time 6/8 \stemDown bf''4.~-5 bf16-4([ af e-2 f-1-3 c df)] \\
\staff "2" \stemDown df,16([ f' af, f' df f,)] df([ f' af, f' df f,\sustainOff)] | %4

\staff "1" \key df \major \time 6/8 \stemUp a'2.(-> \\
\staff "2" \stemDown df,,16\sustainOn[ gf'' a, gf' ef gf,-5] df-5[ gf' a, gf' ef gf,\sustainOff] | %5

\staff "1" \key df \major \time 6/8 \stemDown bf'4.) bf16\rest c'(-5[ bf-4 f-1 af-3 gf)\!-2] \\
\staff "2" \stemDown df,16\sustainOn[ gf' bf, gf' ef gf,] df[ gf' bf, gf' ef gf,\sustainOff] | %6

\staff "1" \key df \major \time 6/8 \stemDown f'4-1 ef8\<-3~ ef-2([ f gf)\!-4] \\
\staff "2" \stemDown c,16\sustainOn[ gf'' a, gf' ef gf,\sustainOff] bf,\sustainOn[ gf'' bf, gf' ef gf,\sustainOff] | %7

\staff "1" \key df \major \time 6/8 \stemUp \grace { gf''8(\trill\trill\f } \stemDown gf'4.)-5 \stemUp \grace { ef8[ df bff gf ef-3] } \stemDown c16\<-2-.[ df(-3-. d-1-. ef-. f\!-. gf-4-.] \\
\staff "2" \stemDown bff,16\sustainOn[ gf'' bff, gf' df ef,\sustainOff] af,\sustainOn[ gf'' af, gf' c, ef,\sustainOff] | %8

\staff "1" \key df \major \time 6/8 \stemDown g''4(-1~ g32[ af bf) af-1] f4.~ \\
\staff "2" \stemDown df,,16\sustainOn[ e'' g, e' bf df,\sustainOff] df,\sustainOn[ f'' af, f' df f,\sustainOff] | %9

\staff "1" \key df \major \time 6/8 \stemDown <df' f>8((\<[ <ef gf>8.-3\p <bf df>16\>\!-1-2] <c ef>8-1-4[ <df f>-3-5 <a c>\!-1-2] \\
\staff "2" \stemDown bf,16\sustainOn[ f'' bf, f' df f,\sustainOff] bf,\sustainOn[ f'' a, f' ef f,\sustainOff] | %10

\staff "1" \key df \major \time 6/8 s4. \stemDown bf'8\< \tuplet 3/2 { a16(-1[ bf-2 b)-2] } s8 \\
\staff "1" \stemDown <c' ef>8-1->[ <bf df>16-2-3] bf32\rest <df bf'> \tuplet 3/2 { <df bf'>16([ <c af'> <bf gf'>)\!] } \stemUp f'4-> \tuplet 3/2 { <c f>16-1-.[ <df f>-2-. <ef f>\!-3-.] } \\
\staff "2" \stemDown bf,16\sustainOn[ f'' bf, f' df f,\sustainOff] f,\sustainOn[ f'' c f ef a,\sustainOff] | %11

\staff "1" \key df \major \time 6/8 \stemDown <df' f>8(-2-4[ <ef gf>8.-3-5 <bf df>16(-1-2] \stemUp \grace <bf df>8 \stemDown <df f>16.-2-5[ <c ef>32-1-4] \stemUp \grace f8 \stemDown \tuplet 3/2 { <c ef>16(-2-4[ <bf df> <c ef>)] } <df f>16-.[ bf32\rest <a c>(-1-3] \\
\staff "2" \stemDown bf,16\sustainOn[ f'' bf, f' df f,\sustainOff] bf,\sustainOn[ f'' a, f' ef f,\sustainOff] | %12

\staff "1" \key df \major \time 6/8 s2 s8. s32 \stemDown af''] \\
\staff "1" s4 \stemDown df'8[ d16 af'] \tuplet 3/2 { d,16[ a' d,\!] } af'16 s \\
\staff "1" \stemDown <c' ef>8-2-4->[ <bf df>16)] bf\rest \stemUp bf'8(-3->~[ bf16 cf-2-4] \tuplet 3/2 { bf16(-1-3[ af-2-4 bf)-1-3] } f'16-2-5 af,32\rest bf \\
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

\staff "1" \key df \major \time 6/8 \stemDown <bf' ef gf>8-. \stemUp \grace { gf'(\f } \stemDown gf'4(-> gf16()[ d-3] \tuplet 3/2 { ef16-4[ a,-1 bf-2] f-1[ gf-4 d)-2] } \\
\staff "2" \stemDown bf,16->\sustainOn[ ef' gf, ef' bf gf] bf,,[ ef'' gf, ef' bf ef,\sustainOff] | %42

\staff "1" \key df \major \time 6/8 \stemDown <bff' ef gf>8(-1-3-4-. \stemUp \grace { gf'\f } \stemDown gf'4(-5 gf16()[ d-3] \tuplet 3/2 { ef16-4[ af,-1 bff\!-2] f-1[ gf-4 d)-2] } \\
\staff "2" \stemDown cf,16->\sustainOn[ ef' gf, ef' bff ef,] cf,[ ef'' gf, ef' bff ef,\sustainOff] | %43

\staff "2" \key df \major \time 6/8 \stemUp c,4.->\sustainOn cs4(->\sustainOn d8(->\sustainOn \\
\staff "1" \stemDown <a' ef' gf>8(-1-3-4-. \stemUp \grace { gf'\f } \stemDown gf'4 <a,, cs fs>8 <fs' fs'> <a, c fs> \\
\staff "2" \stemDown c,16[ ef' gf, ef' a, ef\sustainOff] cs[ cs' fs,\sustainOff a)] d,[ c'\< | %44

\staff "2" s8 \stemUp ef,4\sustainOn s4. \\
\staff "1" \grace fs'8\sustainOff \stemDown fs'8()-5[ \tuplet 3/2 { gf16() f-5 e-1-4] } \tuplet 3/2 {gf,[ ef'-3 d-5] } \tuplet 3/2 { df-4[ ef, c'(-4-5] } \tuplet 3/2 { bf[ a)-1-4 c,] } \tuplet 3/2 { af'-3[ g\!-4 gf)-3] } \\
\staff "2" \stemDown f,16 a] ef16[ c' gf af)] \stemDown af,16[ gf'' af, gf' c, ef,\!\sustainOff] | %45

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

\staff "1" \key df \major \time 6/8 \stemDown <gf'' bf>8([ <af cf>8.-> <ef gf>16()] \stemUp \grace { gf8 } \stemDown <gf bf>16([ f32\rest <f af>\prall] \tuplet 3/2 { <f af>16[ <ef gf>-> <f af>] <f af>[ <gf bf>)-. <d f>(] } \\
\staff "2" \stemDown ef,,16\sustainOn[ gf'' bf, gf' ef gf,\sustainOff] ef\sustainOn[ af' bf, af' d,\sustainOff f,] | %56

\staff "1" \key df \major \time 6/8 \stemDown <f' af>8[ <ef gf>)] <bf' gf'>-2-5~~ <bf gf'>16[ <af f'>-1-4-.] \tuplet 3/2 { <gf ef'>16-2-5-.[ <f df'>-1-4-. <ef c'>-3-5-.] <df bf'>-1-4-.[ <c af'>-1-3 <bf gf'>-2-5-.] } \\
\staff "2" \stemDown ef,16\sustainOn[ gf' bf, gf' ef gf,\sustainOff] gf,\sustainOn[ ef'' gf, ef' bf ef,\sustainOff] | %57

\staff "1" \key df \major \time 6/8 \stemDown <af' f'>8\<-1-4\p[ <bf gf'>-2-5 <af f'>\!-1-4] <gf ef'>[ <f df'> <df f>)] \\
\staff "2" \stemDown af,16(\sustainOn[ df' f, df' f, af,)-5\sustainOff] bf(-4-4\sustainOn[ df'-1-4 f,-2-5 df'-2 bf-1 bf,-3-5\sustainOff] | %58

\staff "1" \key df \major \time 6/8 \stemUp <df af'>4. <df ef bf'>-> \\
\staff "2" \stemDown f,,16(-5\sustainOn[ af' df, af' df, f,)\sustainOff] gf(\sustainOn[ bf' df, bf' ef, gf,)\sustainOff] | %59

\staff "1" \key df \major \time 6/8 \stemUp <af df ef>4.((-3 \grace { ef'8(\<[ af))-! df ef af } \ottava #1 \grace { df[ ef af)\! df] } \stemDown ef4(-5-> \stemUp \grace { df8(\>[ af ef] \ottava #0 df[ af ef df af\!] } \\
\staff "2" \stemDown af,,16(\sustainOn[ df'' ef, df' af ef] af,([ df' ef, df' af ef)\sustainOff] | %60

\staff "1" \key df \major \time 6/8 \stemUp ef4.-> <af, af'>(-1-4-5 \\
\staff "1" s4. \stemDown f8.[ ef16] \tuplet 3/2 { f16[ ef df)] } \\
\staff "2" \stemDown af,,16->\sustainOn[ df'' ef, df' gf, ef\sustainOff] af,(\sustainOn[ c' ef, c' gf af,)\sustainOff] | %61

\staff "1" \key df \major \time 6/8 \stemUp df4 bf''8\rest \stemDown df(-4-> g,4) \\
\staff "2" \stemDown df,,16(\sustainOn[ f''\p af, f' df\sustainOff f,)] df(\sustainOn[ ff' bf, ff' df g,)-4] | %62

\staff "2" \key df \major \time 6/8 \ottava #0 \stemDown df,16(-5\sustainOn[ ef' a, ef' c gf-4\sustainOff)] \stemUp df4.(-5\sustainOn \\
\staff "1" \stemDown c''8(-> gf4) cf8(-> f,4) \\
\staff "2" s4. \stemDown df,16[ d' af d cf f,)-4\sustainOff] | %63

\staff "2" \key df \major \time 6/8 \stemUp df,4.(-5\sustainOn df(\sustainOn \\
\staff "1" \stemDown bf''8(-> e,4)-! bff'8(-> ef,4)-2 \\
\staff "2" \stemDown df,16[ df' g, ef' bf e,\sustainOff] df[ df' gf, df' bff ef,)\sustainOff] | %64

\staff "1" \key df \major \time 6/8 \stemUp af''2.~ \\
\staff "2" \stemUp df,4.(\sustainOn df( \\
\staff "1" bf'4\rest \stemDown af16(\<-1[ bf-.] c-1-.[ df d-1-.-. ef-. f)\! gf)-4] \\
\staff "2" \stemDown df,16[ c' gf c af ef)] df[ c' gf c af ef)\sustainOff] | %65

\staff "1" \key df \major \time 6/8 \stemUp af''4 bf,8\rest bf\rest \ottava #1 \stemDown df'[ \stemUp \grace { bf'( } \stemDown g,)] \\
\staff "1" \stemDown f'4  s2 \\
\staff "2" \stemDown df,,16\sustainOn[ f'' af, f' df f,\sustainOff] df\sustainOn[ ff' bf, ff' df g,\sustainOff] | %66

\staff "1" \key df \major \time 6/8 bf''8\rest \stemDown c[ \stemUp \grace { a'( } \stemDown gf,]) c\rest cf->[ \stemUp \grace { af'( } \stemDown f,]) \\
\staff "2" \stemUp df,4.\sustainOn df4\sustainOn s8 \\
\staff "2" \stemDown df,16[ ef' a, ef' c gf\sustainOff] df[ d' af d cf f,-.\sustainOff] | %67

\staff "1" \key df \major \time 6/8 bf''8\rest \stemDown bf->[ \stemUp \grace { g'( } \stemDown e,]) bf'\rest bff->[ \stemUp \grace { gf'( } \stemDown ef,)] \ottava #0 \\
\staff "2" \stemUp df,4.\sustainOn df\sustainOn \\
\staff "2" \stemDown df,16[ df' g, df' bf e,\sustainOff] df[ df' gf, df' bff ef,\sustainOff] | %68

\staff "1" \key df \major \time 6/8 \ottava #0 \stemDown af''4.~ af16(-.[ g-3-. gf-1-2-. f-. ef-2-.-. f-3] \\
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

Hood 另有一套分段：以主题回归为准，划成 1–25、26–45、46–77 三个阶段。两种划法不矛盾，只是取景框不同：一个看主题，一个看"展开完成度"。本文行文时按前一张表的小节号（与文末标注谱一致）。

## 三、织体：一个几乎不变的地面

左手是这首曲子的地基，而且是一块故意做得单调的地基。它基本是同一个形状：低音区一个音，加上中高音区的分解音型，靠延音踏板连成一片。

这个"不变"值得单独说。它带来的第一件事是**距离感**：低音在 d♭₂ 一带，左手的分解音型一路摸到 f⁴，而旋律还在它之上，中间空出一大片，声音像隔着一层空气传过来。第二件事是**责任转移**：伴奏既然不负责叙述，叙述就全压在右手上了；反过来，右手再怎么自由，只要左手那块地基还在，曲子就不会散。

也正因为地基不动，任何一点变化都变得格外显眼。到第 34 小节之后，左手的低音开始移动，到 41–45 小节变成一条半音级的爬升。Hood 明确指出这条半音上行是顶点张力的主要来源之一：这里一点点位移所产生的紧张，比任何渐强都有效。（具体落点按谱面读作 a–b♭–c♭–c/c♯–a♭。）

## 四、和声语言：半音邻音才是主角

如果只听旋律，会觉得这首夜曲很"顺"；其实它的顺，是建立在大量半音邻音上的。

旋律从**三音 F** 开始，而不是主音——这一开始就埋下了一个"没落到根上"的引力。第 4 小节里，E♮ 到 F、C 到 D♭ 这两组半音邻音几乎是并置出现的；第 5 小节更直接，肖邦把本应出现的 A♭ 换成了 **A♮，并且整整一小节都停在它上面**。这一小节几乎什么都不做，就是让一个"错音"待在那儿，等人开始怀疑它。

怀疑在第 6 小节得到回答：A♮ 上行到 B♭。而 B♭ 这个音一旦站稳，左手的低音也跟着走到同一音级，旋律里的东西就这样沉进低音里去了——Hood 把这称作"旋律事件迁移为低音线"，是这首曲子和第一首共有的核心手法。同一组邻音在次中音声部里还长出自己的线：第 6 小节 A♮ 到 B♭，第 7 小节 A♮ 在小节内又退回 B♭。

第 8 小节是这条线索的一个小型总结。低音出现 **B♭♭**，向下解决到 A♭，再落到 D♭，完成 B♭♭–A♭–D♭ 这个动作——第一首夜曲里最重要的半音邻音关系，在这里被压缩成三拍。同一时刻右手向上跳一个八度，奏出高音的 **G♭** 并标 *sforzando*。G♭ 是 F 的上方半音邻音，但 Hood 指出：在这一阶段它只在低八度上得到解决，因为那个高八度随即被放弃了。到这里，短短八个小节里已经出现过：六度的旋律轮廓、半音邻音、A♮ 被改写成 B♭♭ 的等音关系、旋律音变成低音。第一首夜曲里布下的几条线索，在这里被压缩成了一个缩影。

再往后是 B 段（18–25）。这一段在整个曲子里只出现一次，事件密度也最高：八度构成的强奏宣告、随即转成弱奏的"恳求"、再强、再弱。第 24 小节的和声开始真正转向——左手的分解音型变成了 **a–c♯–e**，一个货真价实的 A 大三和弦。A♮ 这个从第 5 小节起就一直在制造麻烦的音，此刻被扶正成了临时主音。它持续不了多久，第 26 小节主题就回来了，但这次接触已经预告了后面的第 34–38 小节。

## 五、三次回归，三种装饰

主题的三次回归不是复述，而是三种不同的"再叙述"。

**第一次（26–33）** 大体照原样，变化集中在小节末尾。第 32 小节末有一个 *leggierissimo* 的连音组（Rendon 记作"四组三连音"），音区被推到极高处：这是全曲第一次让声音脱离中音区，也是后面顶点的一次预演。Hood 特别提到，从这一小节起，高音 **G♭** 不再只在下八度解决，它在上八度也终于得到解决——第 8 小节留下的那个悬案，到这里补上了一半。

**第二次（34–40）** 是整首曲子最特殊的一段。调号里的降号被换成升号，左手低音从前一小节的 D♭ 原地改写为 **C♯**——同一个键，另一种理解。和声在这里被理解成 A 大调，然后走向 G♯ 的属和声。听感上，你会期待它解决到升 c 小调，也就是**第一首夜曲的调**。这是 Hood 分析里最漂亮的一处：第一首夜曲结尾那个"没落定"的升 c，在这里被当成一个真正的调性目标来对待，虽然最终并没有真的去成。Hood 还指出，这一段把六度同时用在织体和旋律上：旋律用六度加厚，第 37 小节的轮廓里既有 C♯ 向下的六度，也有 C♯ 向上的六度跳进，第 38 小节 A 大调走到 G♯ 的属。她给这一整段的定位很要紧：它是第 24–26 小节那个"主题前置段"的巨大扩张——也就是说，和声冒险的引信早在 B 段末尾就埋好了。

如果把这一段和开头的主题并排看，会发现它是主题的放大：开头是 G♭ 邻音解决到 F、B♭♭ 解决到 A♭；这一段把同一个"邻音解决"的过程扩张成了整个和声进行——A 大调走向升 G，升 G 再被读成 A♭，也就是降 D 大调的属音。一个小动机，长成了一段四十秒的和声旅程。

真正完成这次"出走"的是第 37–46 小节的声部进行（Hood 的例 5）：低音 G♯ 被等音改写成 A♭，再解决到主音；高音声部把 F♯ 改写成 G♭，再向下解决到 F。两个声部各做一次同样的操作，升号区就这样被翻译回降号区。

**第三次（46–61）** 是"顶点之后的回归"，语气完全不同。第 49 小节，右手不做 A♮，而是停在 **C♭** 上整小节，并且是 *forte*。C♭ 是 B♭ 的另一个半音邻音，和前面用过的 A♮ 恰好对称。但这一次它不制造新问题：C♭ 被抬高一个八度，力度随即掉到 *pp*，然后进入第 51 小节那段以装饰音写成的华彩。Hood 说这里有一种"松弛感"，因为没有新的矛盾被启动——这句话很准确。经过了第 34–45 小节的折腾，C♭ 只是一个姿态，不再是威胁。

华彩本身也值得一说：Hood 指出第 51 小节那段从 C♭ 移向 B♭ 的装饰，本质上是同一条邻音动机的密集重复；第 53 小节 B♭ 在下层八度解决（低音为 D♭），而上八度的 B♭ 则被留作第 54 小节的先行进入。装饰不是绕开结构，它就是结构被说了一遍又一遍。

到第 55 小节，主题里那个向上的六度跳进又出现了一次；第 57 小节，**G♭** 以 *con forza* 进入——重音、弱拍位置，前面挂着一个八度的上行跳进，后面跟一段 *appassionato* 的六度下行旋律。Hood 认为这段 *appassionato* 不是新材料，而是主主题的改写：它同样从 F 下行一个六度到 A♭，同样把邻音 B♭ 放在被强调的位置，区别只在于织体换成了平行的六度。至于 G♭，它从第 8 小节起就一直是 F 的上方邻音、一路制造麻烦，到这里只在旋律里作为 F 的上方邻音出现，失去了先前的支配地位——按 Hood 的说法，它被"降级"了。

## 六、顶点：一个不换拍的爆发

第 41–45 小节是这首曲子的顶点，而它的写法相当克制：没有换拍，没有换速度，调号也没变。所有能量都来自同一件东西的密度上升——装饰音、内声部、和弦厚度、音区跨度。

顶点本身可以数出来。G♭ 在高音区一共响了五次：第 42 小节一次，第 43 小节一次，第 44 小节两次，第 45 小节最后一次，然后散成三连音，回到主题。

低音在这五小节里走一条完整的半音上行：从 A 起步，逐格爬到 C♯，再折回属音 A♭。**顶点的力度来自低音的位移，不是来自旋律的加花。** 旋律在高处反复敲同一个 G♭，而地面在它下面一格一格往上顶——这才是那五下 G♭ 为什么一下比一下重。

## 七、尾声：把话说完，然后让它散掉

尾声（62–77）是全曲结构上最讲究的一段，因为它要同时解决两件事：把调性彻底关掉，以及把音区重新送回上方。真正的结构解决其实在第 61–62 小节就已经发生——降 D 落在空八度上；Hood 说这一步结实，却还不够：**F** 这个音在全曲里极强、始终居于支配地位，而这一次解决只落在低八度，开头建立起来的那个高音区并没有被重新拿到。

开头是一个下行的半音线条。按谱面读，第 63 小节右手是 C–G♭ 和 C♭–F 两对音，第 64 小节是 B♭–E 和 B♭♭–E♭，四对全是**三全音**。三全音在这首曲子的正文里几乎不出现，Hood 注意到这一点，并把它和第一首夜曲的主题轮廓联系起来——第一首的主题本身就靠三全音撑开，而它的尾声用五度作了回答。这里的四对三全音，像是隔着一首曲子在打招呼。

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
- 有一处该知道版本差异。第 45–46 小节的力度，各家并不一致：Paderewski 版在 45 小节标 *crescendo*、46 小节标 *f*；Henle 版 45 小节标 *diminuendo*、46 小节不加记号；Oxford 版又在 45 加 *crescendo*、46 加 *ff*。Hood 还提到 Jędrzejewicz 夫人的藏本上，*diminuendo* 被划掉，旁边用铅笔写了 *crescendo* 与 *ff*。也就是说，顶点收尾到底是"继续涨"还是"开始退"，谱子上本来就没有定论。

Hood 还提了一个对演奏者有用的点：Op.27 两首连奏时，第二首的结尾会让第一首听起来更完整。这不是要求必须连着弹——很多伟大的钢琴家都是分开弹的——但知道这层关系之后，第二首尾声的分量会不一样。

## 附：本文引用的小节和谱面依据

本文的小节号对应 Rubinstein 录音的 OMR 标注谱（77 小节，6/8，降 D 大调；我们手头有两个 Rubinstein 视频，交叉校对过）。这份谱是机器识别的结果，个别小节仍有误读——其中第 39 小节附近的连音堆叠、以及第 50–53 小节的装饰性片段在谱面上是碎裂的。下面列的引用只包括我在谱面上能逐音核对的音高与和声骨架，凡有疑处均已回避。

| 小节 | 谱面上的事实 | 对应文中的说法 |
|---|---|---|
| 1 | 左手 d♭ 起，右手第三拍进入 | 与 No.1 平行的开场；地基的建立 |
| 2 | 旋律从 f 开始（三音） | 主题不从主音起，留下解决引力 |
| 4 | 出现 E♮→F、C→D♭ | 半音邻音并置 |
| 5 | 右手 A♮ 占满整小节 | 用"错音"制造悬念 |
| 6 | A♮ 上行到 B♭ | 悬念的第一次回答 |
| 8 | 低音 B♭♭→A♭，右手下行装饰花音 | 等音关系与旋律沉入低音 |
| 10–13 | 平行三度/六度的和弦织体 | 第二声部进入，"独白"变"对话" |
| 17–21 | 强奏八度宣告与弱奏段落交替 | B 段只在全曲出现一次 |
| 24 | 左手分解为 a–c♯–e | A 大三和弦，临时拿 A♮ 当主音 |
| 26 | 主题原样回归 | 第一次回归 |
| 32 | 极高音区的 *leggissimo* 连音组 | 第一次脱离中音区 |
| 33→34 | 低音 D♭ 改写为 C♯ | 等音改读，进入升号记法与 A 大调 |
| 36–38 | 低音 A→D♯→G♯ | A 大调走向升 G 属和声 |
| 41–43 | 低音 A→B♭→C♭ | 顶点的半音上行 |
| 42–45 | 高音 G♭ 出现五次 | 顶点被数出来 |
| 49 | 右手 C♭ 占满整小节，*forte* | 第三个半音邻音，姿态而非威胁 |
| 51 | 装饰音写成的华彩，从 C♭ 移向 B♭ | 邻音动机的密集重复 |
| 53 | 低八度 B♭ 解决，低音 D♭ | 第 54 小节的先行进入 |
| 54–61 | 副句扩展，装饰更细 | 第三次回归 |
| 55 | 向上的六度跳进 | 主题手势重现，*appassionato* 的引子 |
| 57 | 低音 G♭，*con forza* | 曾制造麻烦的邻音降级为装饰 |
| 61–62 | 降 D 在低八度空八度落定 | 结构解决；高音区尚未重建 |
| 63–64 | C–G♭、C♭–F、B♭–E、B♭♭–E♭ | 尾声的四对三全音 |
| 69 | 上行线条的高点 A♭，持续一整小节 | 第一次尝试未落到 d♭₂，A♭ 被加权 |
| 70 | 强拍上降 D 在 A♭ 之下到达 | 第二次尝试成功 |
| 72 | 低声部再现 B♭–A♭ | 核心邻音的最后一次提醒 |
| 74 | F–D♭ 总结后左手单独响 | 与第一首夜曲相同的收法 |
| 77 | F–D♭ 加延长记号 | 用开头的两个音作答 |

## 参考资料

- Alison Hood, "Intraopus Connections in Chopin's Nocturnes, Opus 27", in *The Sources of Chopin's Style: Inspirations and Contexts*, ed. Artur Szklener (Warszawa: Narodowy Instytut Fryderyka Chopina, 2010), 16 pp., ISBN 978-83-917410-7-8. 开放 PDF：<https://mural.maynoothuniversity.ie/id/eprint/2367/1/AH_Intraopus.pdf>；本地副本 `design.local/chopin-27-2/hood-related-paper.pdf`，与前者同一版本。本文凡标"Hood 的例 N"处，指该文谱例 1–5。
- Mesi Rendon, "F. Chopin's Nocturne Opus 27 No. 2 in D♭ Major: an Analysis", 2025. <https://mesirendon.com/articles/chopin-nocturne-op-27-no-2-in-db-major/>
- MusiLLection, "Frédéric Chopin — Nocturnes, Op. 27 (Analysis)", 2026. <https://www.musillection.com/2026/04/frederic-chopin-nocturnes-op-27-analysis.html>
- Polish Music Journal, "Chopin's Integrative Technique and its Repercussions for 20th-Century Music", vol. 2. <https://polishmusic.usc.edu/research/publications/polish-music-journal/vol2/chopin-integrative-technique/>
- Fryderyk Chopin Institute (NIFC), "Nocturne in D flat major, Op. 27 No. 2". <https://chopin.nifc.pl/en/chopin/kompozycja/271>
- Greg Niemczuk 的讲座分析（被 Mesi Rendon 引用，涉及尾声"恋人分离—重逢"的解读）：<https://www.youtube.com/watch?v=BY7iNXKR2GI>
- Tonebase 的逐小节课程大纲：<https://www.tonebase.co/tracks/piano-chopin-nocturne-d-flat-op-27-no-2>
- 乐谱：IMSLP, *Nocturnes, Op. 27*。 <https://imslp.org/wiki/Nocturnes,_Op.27_(Chopin,_Fr%C3%A9d%C3%A9ric)>

未取得：NIFC 的作品条目（动态渲染，抓取只得空白）；Hood 专著第 13 章（付费）；LSU 的博士论文（页面为跳转壳）；Niemczuk 的视频讲座与 Tonebase 大纲（非文本/付费），文中"恋人分离—重逢"一说转引自 Rendon，未直接听取。黄嘉璇（《重庆科技学院学报》2008 年第 10 期）、杨健（《黄钟》2010 年第 3 期）两篇中文文献为付费库资源，未取全文，故未引用。

[^nifc]: NIFC 的条目称这首夜曲为"浪漫曲式夜曲的理想具体化"（ideal concretisation of the romance variety of nocturne）——体裁定位，不含小节分析。该页为动态渲染，本次抓取只剩空白，引文沿自早先的调研记录。

[^leggissimo]: Mesi Rendon 把自己在这一段的练习经验写进了文章：他花了很长时间才把右手的四连音组练松。这类"演奏者笔记"虽然不构成理论证据，但很适合说明这一段的技术门槛在哪里。
