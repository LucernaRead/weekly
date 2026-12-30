# FIX-LOG — 2027-w01-it-ko round2 fix (2026-12-28)

Source: proofread-round2.md (NOT FINAL, 4 classes). Core it text
575fa8f75f267a6ce8988241d8f33d84426c72351a03288a77dac60560ce266b
unchanged; TO-FILL 8 preserved (text/print/web 8/8/8).

1. Footer eojeol space eaten (8/8) + 2. P8 answer eojeol spaces eaten +
   3. Junction spaces (la calza: 베파나, Commons, 퍼블릭) and particle
   detachment (70% 를): root cause in svglib — CairoSVG advances each
   glyph by its advance rounded to whole px (Serif KR Hangul 12.56px@13
   draws at 13px pitch; Sans KR 15.64px@17 at 16px; Newsreader likewise),
   while run advance used unrounded kern-off width, so each following
   run started too far left and ate the space; the proportional 2.5%
   Latin->CJK junction pad conversely detached particles after long
   Latin runs. Fix (de-ko D2c/D2d parity): drawn advance =
   max(kern-off, per-glyph rounded sum) in Page.text (wrap/text_w keep
   kern-off — rounded wrap rewrapped the core and overflowed P4/P6);
   proportional pad replaced by D2d Hangul junction ink-gap guard
   (>=1.2px). Same-class sweep: all footer/P8/gloss/caption junctions
   re-rendered; probe ink gaps footer 해설은–한국어 7px, P8 eojeol
   5–7px, la calza: 9px, Commons, 7px, 70%를 1px (attached). One gloss
   line rewraps (separator moves up, same line count); text.md otherwise
   identical (52,896 B).
4. ABSTRACT rewritten smooth (…를 소재로 한 연습 150제(A2–B2 수준),
   한국어 해설로 이탈리아어 읽기를 배우는 한국어 독자를 위한 판);
   single line, no ASCII double quotes, all elements kept.

Rebuild: scratch copy under render.lock.d (atomic mkdir + owner.txt,
own lock released; claimed try=14 avail=1053MB 2026-12-28T20:39:35Z,
released 20:41:01Z; memory gate >=500MB). run.py TOTAL 150, zero
FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE; P8-keys ends y=2484/2552.

Gates re-run: freeze baseline 8/8 byte-identical, diff added CJK 3,623 /
Latin 397 (rewrap fragments); p8 compare CLEAN 150/150 keydiff=[];
occlusion 0 flags (selftest OK); boxtitle 36 titles 0 DEFECT/0 OBSERVE;
spill 29 boxes 0 SPILL/152 OBSERVE; pdftotext print=web 111,108 B
byte-identical; both PDFs 8 pages 1462.5x2025pt; pdffonts Newsreader +
UnifrakturMaguntia + Noto Sans/Serif CJK KR only, emb=yes; 8 cards
viewed (contact sheets + footer/P7/P8 crops), spaces clear, no
overflow/overlap/footer intrusion.

New SHA256: text 86ccf0b3fbc1b44b4e84c4ea3a2763bea6b9834ac664ee09731baeab95bc4244
(52,896 B); print 594b9e9f409fffaf7b57e8cd024f183cd5db33b45b817cdb6e0b876c2caec913
(517,296 B); web 354208450e6015b77f1eff54e3076fe96c3c268abe2098b389a184c7c289f2ed
(758,173 B); ABSTRACT 893d5648057cee9957d1b999ea3d522629900d3463848486a6dc65f6370c916f
(401 B). Not published, no git, not self-certified FINAL; awaiting
independent re-proofread.
