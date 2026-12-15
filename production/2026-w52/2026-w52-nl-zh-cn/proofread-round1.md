# Self-proofread round 1 — 2026-w52-nl-zh-cn (takeover, 2026-12-14 EST)

Not FINAL; independent proofread required.

Takeover audit: predecessor had copied core-nl, applied 2 furniture rules
(footer pairing 正文荷兰语/讲解简体中文; P1 subtitle 荷兰语正文/简体中文讲解),
ported D2 trailing-space fix into svglib.py, exported text.md + ABSTRACT,
built 8 SVGs, and passed freeze baseline 8/8, p8 compare CLEAN
(keydiff=[]), occlusion 0, boxtitle 0 DEFECT, spill 0 SPILL. Render had
not run (lock wait). Sources judged trustworthy: content34/56/7/8
byte-identical to core, content12/bslib4 differ only in the 2 furniture
strings, registry TSV identical to core. Continued, not rebuilt.

Core explanation layer is already Simplified Chinese (core convention),
so no explanation translation was needed or done; Simplified written
natively in core, never converted from Traditional. Dutch core layer
frozen verbatim (freeze diff: 0 added Latin strings; added CJK 118 =
footer/subtitle pairing furniture only).

Full read of text.md (8 pages, ex 1-150, all keys/notes): dates/weekdays
verified TZ=Europe/Amsterdam date -d (21 Mon, 24 Thu, 25 Fri, 27 Sun,
15 Tue). Serious Request Glazen Huis closes Thu 24 Dec 20:00; Top 2000
from Fri 25 Dec 00:00. TO-FILL 9 printed verbatim (T1, T2x2, T3x2, T4,
T5, T6, T7). Golden sentences verbatim from P1-P6 with Chinese glosses;
EN JIJ prompts kept with Chinese; VOL.10 preview kept. Keys spot-verified
against stems/text (incl. 56 finales, 110 doneer, 111 zing, 137-140
translation, 150 model 92 words). No Traditional characters found in
sample scan; SC font faces in svglib (Noto Sans/Serif CJK SC).

Fixes this round (text.md export only, no SVG change): first-line title
now carries masthead/VOL.9/theme; matching-exercise labels 25-28/141-144
changed from English EXERCISE to 练习. ABSTRACT single line, Simplified,
no ASCII double quotes.

Remaining gates after render: cards viewed, pdftotext print==web,
render diff q80, pdffonts. See WEEKLY-KIT.md.

Post-render: 8 cards viewed clean (badge/footer pairing visible, no
overflow/overlap/footer intrusion); pdftotext print==web 50,622 B;
q80 render diff print 0.000083 / web 0.000140; pdffonts SC faces only.
Self-check complete; independent proofread still required.
