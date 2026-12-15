# FIX round 3 — 2026-w52-ko-fr (ko target, fr reader, VOL.9)

Fixes for the 5 findings in PROOFREAD-round2.md (French explanation
layer only; Korean core frozen byte-for-byte, TO-FILL 7 unchanged).
Not FINAL: a fresh full independent proofread is still required.

## Changes (count-verified literal replacements, scratch apply_fix.py)

1. 연휴 no longer « jours fériés » (공휴일 keeps « jour férié
   officiel »): P1 gloss + word box « jours de congé qui se
   suivent », P2 date box « 27 décembre, dernier jour de congé »,
   P7 quote « Les jours de congé vont du vendredi au dimanche. »,
   P8 Q140 stem « trois jours de congé de suite », notes 23
   « Trois jours de congé dès vendredi », 106 « Jours de congé du
   vendredi au dimanche », 117 « Dernier jour de congé : 27 déc. »,
   141 « 연휴 = jours de congé qui se suivent b », 149 « Trois
   jours de congé », ABSTRACT « trois jours de congé ». Same-class
   sweep: remaining « férié » in sources/print text is only
   공휴일 « jour férié officiel ».
   (First wording « dernier jour du long week-end » wrapped below
   the P2 date box — spill_sweep 1 SPILL — shortened to « dernier
   jour de congé », one line, spill back to 0.)
2. Note 112 now matches note 74: « Jisoo présente un gala de fin
   d'année pour la 1re fois ». Notes 69/128: « An Yu-jin présente
   le Gayo Daejeon pour la 5e année ».
3. Notes 51/56/64: « jusqu'à 1 h du matin » (×3). Notes 48/62:
   « 3e min de la 1re mi-temps de la prolongation » (연장 전반).
4. P4 gloss 풍경 « scène » → « paysage » (무대 « scène » kept).
5. Notes 90/96 name the rate: « Cas suspects 7–12 ans : 125,9 pour
   1 000, le plus élevé », « Cas suspects en hausse 7 semaines de
   suite » (의사환자 분율).

## Rebuild

run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE; textmd
40,667 B, 558 items; render under tools/render.lock.d (available
1,224MB at claim, own lock released) + webpdf + flate_to_jpeg q80
+ font_dedup. Print raw 7,590,838 B → slimmed 595,237 B; web raw
2,041,197 B → slimmed 1,197,920 B.

## Gates (rerun on final build)

- freeze.py baseline 8/8 byte-identical, core SVGs unchanged;
  freeze.py diff added CJK 38 (P7 10, P8 28, Korean quoted in
  French notes, as round 2), added Latin strings 471.
- p8.py compare CLEAN, 150 = 150 noted, missing=[], extra=0,
  keydiff=[137, 138, 139].
- occlusion_audit 0 flags (selftest fired); boxtitle 102 titles
  0 DEFECT / 0 OBSERVE / 0 marginal; spill_sweep 52 boxes 0 SPILL.
- check_core gloss fails 0, orphan 0; check_gloss 11 misses, same
  false-positive class as round 2.
- pdftotext print = web byte-identical 51,543 B (>0); raw vs
  slimmed text byte-identical both. Raster mean-abs raw vs slimmed
  at 100dpi: print max 0.000083, web max 0.000278 (≤0.0005, q80
  stands, no q85).
- pdfinfo 8 pages both, 1462.5×2025 pt. pdffonts print+web:
  Newsreader + Noto Serif/Sans CJK KR + UnifrakturMaguntia only,
  no SC face. Han ideographs 0, U+FFFD 0. TO-FILL exactly 7 in
  text.md and print text.
- CJK↔Latin letter junction scan (PyMuPDF char boxes, gap<1pt
  incl. negative): 14 hits, all legitimate no-space compounds
  (광주FC, K리그1, KBS홀, MBC와, KBS의), no eaten gloss space.
- P8 answer min font 9.98pt; P8 last answer baseline 1886.3pt;
  P8 keys flow ends 2426/2540.
- ABSTRACT French single line, no ASCII double quote, 613 B.
- Cards P1/P2/P4/P7/P8 viewed: no overflow, overlap, truncation
  or footer intrusion; P2 date box one line.

## Four SHA (new)

- text 40,667 B
  `da2d0b590e7a48a3cf570ec8fa8b88388881e5db8006d6189e1ba741dd21c428`
- print 595,237 B
  `f8ca03c0f0707ba82a22402b8eef6eb2778ab040e7997364a4f32c0659eb64c4`
- web 1,197,920 B
  `581a91d243b0bdb9ed14f7a7b5a5b167f17ca1dc21e8670bfe53636217d8c349`
- ABSTRACT 613 B
  `9d4aa3d8a66b2f0455c093c20c6cad4e80d2d9e59c2f80d0a75775ffc907e246`

Core unchanged (recomputed at start, matches dispatch). Still
requires a fresh full independent proofread; not self-certified.
