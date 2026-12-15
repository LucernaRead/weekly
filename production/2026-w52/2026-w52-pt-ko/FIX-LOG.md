# FIX-LOG — 2026-w52-pt-ko (takeover, 2026-12-15)

First builder was drained waiting for the render lock: sources, SVG,
text.md and ABSTRACT existed; no PDFs, no WEEKLY-KIT, no proofread
report, cards were stale core copies. Takeover re-audited the Korean
layer, fixed 9 items, rebuilt, re-ran all gates, rendered print+web+8
cards under the shared render lock, and wrote KIT + self-proofread.

Fixes (two-phase count-verified, scratch fix_takeover.py):
1. Q5 note: Mega da Virada 기본 베팅은 R$ 6.00 → 최소 베팅은 R$ 6,00.
2. Q148 note: 기본 베팅은 R$ 6.00 → 최소 베팅은 R$ 6,00.
3. Q14 note: 가장 비싼 것은 … 항공편 → 가장 비싼 날은 26일 토요일.
4. P4 E VOCÊ?: 쉽니까/뜁니까 → 쉬나요/뛰나요 (해요체 consistency).
5. Q81 note: 수업 subject restored (포르투갈에서는 수업이 1월 4일 …).
6. Q104 note: Pai Natal predicate completed (… 브라질에서는 «Papai Noel»입니다).
7. Q149 note: stray final period removed.
8. ABSTRACT: 계속 경기하는 포르투갈.
9. ABSTRACT: 상금이 R$ 10억을 넘을 것으로 추정되는 Mega da Virada.

Render: lock claimed 2026-12-15T18:04Z (avail ≥500 MB gate, atomic
mkdir, owner w52-pt-ko-takeover), render.py + webpdf.py + flate q80
(print also font_dedup; web q85 measured, not needed), released by
owner 18:07Z. One stale lock (w52-nl-ru-fix, pid dead, its render
already finished and PDFs on disk) was removed after immediate owner
re-verification; no live lock was touched.

## Round-2 independent proofread fix (2026-12-15, NOT FINAL -> fixed)
1. text.md title line now carries masthead/VOL.9/theme
   (A Lucerna 포르투갈어 주간지 VOL.9 — Natal de chinelo …);
   export_text.py title updated in scratch.
2+3. Footer 해설은한국어 + CJK/Latin junctions (voltar. 부정사,
   tiver. 시각, «quem» 뒤에는, Theater 객석, começar 현재형 class):
   source strings already had spaces/periods; PIL kerned measure
   under-advanced runs vs CairoSVG unkerned drawing. Ported
   D2/D2c/D2d junction guard (it-ko/fr-ko/de-ko) into svglib.py,
   with max(per-glyph rounded, unkerned) floor (13.5px answers).
   Junction scan: 739/-3.03pt -> 691/-0.77pt (bbox artefacts).
4. P7 disclosure 여러분 -> 당신의 편지 + new theme «새해 첫 주»
   (example + no real letter + best texts not received + VOL.10
   deferral + new theme all present).
5. Answer-note final periods: Q104/Q108/Q149 plus same-class
   Q102/Q112 (씁니다) found by full scan; fragment gloss notes
   (X = …, 주어 + …) keep core style without period.
Rebuilt + re-rendered print/web/8 cards under render lock
(owner w52-pt-ko-round2fix, avail 1,318MB); all gates re-run
(see WEEKLY-KIT Measurements/Gate results). No insert/commit/push.
