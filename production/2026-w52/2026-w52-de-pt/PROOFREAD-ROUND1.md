# FINAL — W52 de-pt independent proofread round 1

Independent (new, skeptical, read-only) full round, 2026-12-15.
Zero findings. Builder self-check `proofread-round1.md` not overwritten.

## Four SHA-256 (recomputed, match KIT §6 and dispatch)

- `2026-w52-de-pt.text.md` 44,684 B
  `4d9cee013392592dc023ff211a8b04d0bf07dc7b2c61f089da86e48bbe833942`
- `Die-Lucerna-VOL9-de-pt.pdf` (print) 609,830 B
  `bafb83fb78b075c27a68605dfc74a33fe7d1256e05ef9e699c1cd92dddf1591d`
- `Die-Lucerna-VOL9-de-pt.web.pdf` (web) 320,659 B
  `a0192f8919ae67727aa9497236dfcdffa03fbe7d540a7d6d428accbbbcd483ab`
- `ABSTRACT.txt` 448 B
  `eba06f5e44ff3603b8275217375c3677f3274fb819e13d852856ecd3df8b4843`

Core-de four SHA/bytes also re-hashed: match KIT §1 exactly.

## What was checked

- Full text export read P1–P8 (all articles, glosses, 150 exercises,
  printed answers) and line-diffed against core-de text export:
  only the Portuguese explanation/furniture layer differs; German
  articles, prompts/options, keys/notes, captions, heads, chart
  labels, P7 lessons, teaser, MUSTER and `— SEITE n —` separators
  frozen. Registry vs core: 150/150, non-type field diffs = []
  (page/level/key/note identical, only type labels translated),
  numbering 1–150 continuous.
- Portuguese layer: European Portuguese throughout (chávena,
  comboio, equipa, aprendentes, basquetebol, dardos), reader
  addressed as tu consistently (E tu? / Vais / Vês / Escreve /
  Completa / Calcula / Decide / Ordena / Reescreve / Lê / Escolhe /
  corrige-os tu), no você, no Brazilianisms found, no residual
  German explanation layer; gloss headwords occur in their articles.
- Scoped-defect sweep, all clean: shortenings keep qualifiers
  (Glühwein "em 2026, cerca de 4,60 euros em média"; "Saldo anual
  até 3.539 euros: pedir até 31 de dezembro, senão caduca"); Euro
  clinic scoped to after-a-number with colloquial die Euros kept;
  Pfand = cup deposit returned on hand-back, "não faz parte do
  preço" (P3 gloss; FESTWÖRTER short form does not contradict);
  Sternsinger chalk 20*C+M+B+27 with 20/27 = 2027 and stars = Star
  of Bethlehem; Grundform = "a forma base" at both P4 comparative
  and P6 verb-form instructions; geheim = "votação secreta — não
  se sabe quem votou em quê" (result 44/83 printed, not denied);
  gold-sentence/And-you/teaser short strings lose no scope,
  denominator, modality, total or deadline anchor.
- Weekdays re-verified with `TZ='Europe/Berlin' date -d`:
  2026-12-21 Mon, 12-23 Wed, 12-24 Thu, 12-25 Fri, 12-26 Sat,
  12-27 Sun, 12-29 Tue, 12-31 Thu, 2027-01-01 Fri, 01-08 Fri —
  all as printed. Arithmetic re-checked (36,5+33,8+29,7=100;
  30−26=4; 14,60−13,90=0,70; 66,80−63=3,80; 2×25/33; 5+5=10).
- 8 cards viewed in full: badges, footers (`Página N de 8` 8/8) and
  page furniture correct on every page; no overflow, overlap,
  footer intrusion or box-edge spill; VOL.9/VOL.10 never split
  across lines; P1 Adventskranz photo (zoom-checked) shows four
  flames, three violet + one rose candle, matching the frozen
  German caption; other photos/captions/credits match (Dresden
  Stallhof, Kopfball/DVIDS, Library of Congress, Fußball 1905).
- TO-FILL: exactly 10 literal markers, 1–10 once each, verbatim
  1:1 with core (only line-wrap differs at no. 10), present in
  text export and both PDF text layers; nothing invented.
- PDFs: both 8 pages, 1462.5 × 2025 pts; pdftotext print vs web
  45,738 B each, byte-identical (cmp clean), 10 TO-FILL in each —
  web text layer present. ABSTRACT.txt: Portuguese, one line,
  no ASCII double quote, carries VOL.9, dates, themes, A2–B2,
  150 exercises. text.md first line `VOL. 9`; box titles complete;
  reader-corner disclosure complete (P7 intro, LESERBRIEFE
  no-real-letters disclosure with TO-FILL 10, P8 Portuguese heads).
- KIT measured numbers spot-recomputed and all match: text export
  1,759 lines, headline 25/56 stripped chars, MUSTER 100 words,
  P8 min font 13.0 units = 9.75 pt, per-page exercise counts
  10/18/18/18/18/18/12/38 = 150.

## Mechanical gates (re-run independently, read-only)

- occlusion_audit (with --core): selftest OK (6 planted classes),
  edition 0 flags, core 0 flags, NEW vs core 0. rc=0.
- freeze diff core→edition: rc=0; added CJK = 5 chars, all U+3000
  (P1 +2, P8 +3); added Latin strings 257, all explanation/furniture.
- p8 compare (--total 150): CLEAN, 150 noted both sides,
  missing=[], extra_count=0, uncertain=[], keydiff=[].
- boxtitle_check: 28 titles, 235 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. spill_sweep: 32 boxes, 0 SPILL, 86 OBSERVE
  (neighbouring headings/exercise lines, non-spill on inspection).

## Verdict

FINAL — one full independent round, zero findings. TO-FILL 1–10
remain pending by their due dates (18–28 Dec / before VOL.10) and
must be filled by correction when due; P8 answers at the 9.75 pt
floor and P1 headline flow 1841 are inherited from core and
recorded in the KIT. No file other than this report was written.
