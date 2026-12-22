FINAL

# Proofread round 2 (independent) — 2026-w53-pt-ja (PT target × JA explanation, VOL.10)

Independent full proofread (fresh, skeptical). No files changed except this
report; no publish/insert/commit. Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-proof-pt-ja/`
(run.py/dump_reg.py run only in scratch copies, copies removed after).

## Verdict basis — zero findings

### Four SHA recomputed (match builder/KIT exactly)
- text `2026-w53-pt-ja.text.md` 54,861 B · `bf937feb1c5cede0905c78fb228570e71cad64a47c605a8fd05890fcb5d56cf4`
- print `A-Lucerna-VOL10.pdf` 1,124,165 B · `32b3b9032216d90d47c089204645cfcafff96c148b2765473cf21b433ca0cd41`
- web `2026-w53-pt-ja.web.pdf` 884,897 B · `35a5b7d889be2a7c253c967add4e4a9088fc3872dd86002ccfc72a3bf9fd89ce`
- ABSTRACT `ABSTRACT.txt` 672 B · `9837e8373124713715a3bf3805e0b41fd12754245c5ab10e68ef3dc02cd0173a`

### Japanese explanation layer, page by page
- Read all 8 pages in full (.text.md 1,100 lines + 8 cards + P8 note crops
  `qc/qc-p8-notes.png`, `qc/qc-p5-sidebar.png`, non-f prefix). Furniture
  matches W52 pt-ja with VOL.9→10: `VOL. 10　第10号`,
  `毎週ポルトガル語で　本文はポルトガル語、解説は日本語`,
  `ポルトガル語週刊 VOL.10`, pairing badge
  `ポルトガル語の本文、日本語の解説 — 日本語話者の読者のためのエディション`,
  footer/page line `{n} ページ（全8 ページ）`, gloss prefix `解説 — `.
- No Portuguese explanation residue: glosses (P1 bridge + P2–P6), exercise
  instructions/type names, P7 bridges x3, word-of-week (P1+P7), «あなたは？»
  prompts P2–P5, captions P1/P2/P3/P5/P7/P8, reader-letter label/disclosure,
  P8 head + all 150 answer notes are Japanese; Portuguese remains only as
  frozen core (articles/headlines/stems/options/matching definitions/keys/
  fact boxes/error clinic/quotes/model text/TO-FILL) and language-neutral
  grammar formulas (e.g. `eu vou + ver: vou ver`), as in pt-en.
  Changed source lines vs core-pt are the identical line set as pt-en
  (54/71/69/32/52 per content file).
- Writing bridge verbatim: 「正解は一つではありません。モデル文は下記（90語）。」
  Model text recount = 90 words.
- Builder's two same-string fixes verified in rendered product:
  Q134 key restored Portuguese `O feriado é na sexta, 1º.` while Q146 note
  is Japanese 「祝日は1日金曜です。」; P5 «JANEIRO EM NÚMEROS» sidebar lines
  restored Portuguese (`O BBB 27 estreia na segunda, 11 de janeiro…`,
  `As notas do ENEM saem na segunda, 18 de janeiro.`, `Em Portugal, as
  aulas voltam na segunda, 4 de janeiro.`) while Q67/Q68 notes are Japanese.
- Gloss headwords all present in the text; Japanese facts introduce nothing
  beyond this issue (silent fireworks = Fortaleza + São Paulo only, incl.
  ABSTRACT; Copacabana 13 palcos/70+ shows; Mega > R$ 1 bilhão, draw
  1 Jan 11h; wage R$ 1.743; 42-hour week; derby 29 Dec 20h45).

### Answers, dates, facts
- Registry (scratch dump, core vs edition): 150/150, numbering 1–150
  continuous, page/level/key diffs all empty; A2 47 / B1 72 / B2 31;
  by page 10/18/18/18/18/18/12/38. All 150 answers re-checked against
  stems/text/charts (49+32=81, 49−32=17, wage +R$ 122 ≈ 7.5%, Mega
  90/5/5, 1 in 50.063.860).
- Dates/weekdays with `date -d` (America/Sao_Paulo): 28 Mon, 29 Tue,
  30 Wed, 31 Thu, 1 Fri, 2 Sat, 3 Sun, 4 Mon, 5 Tue, 6 Wed, 7 Thu,
  11 Mon, 18 Mon, 25 Mon; 16 Dec Wed, 21 Dec Mon, 26 Dec Sat — all
  Japanese weekday forms match.
- TO-FILL: 14 markers / 13 items, verbatim and same order as core
  (source-string comparison identical; 14 in print/web text layers,
  14 occurrences in .text.md); nothing pre-written, no answer depends
  on them. VOL.9 letter promise carried to VOL.11 as disclosed on P7.
- Insert seed: excerpt «Na quinta, 31, o Brasil vira o ano de branco, na
  areia. Em Copacabana, no Rio, são 13 palcos e mais de 70 shows
  gratuitos pela cidade.» verbatim in P1 source; exercises=150.
- ABSTRACT: Japanese, single line, no ASCII double quotes, contains
  masthead/target/A2–B2/150 and frame 「今週の話題を素材にした150問の練習」;
  silent fireworks attributed only to Fortaleza and São Paulo.

### Mechanical gates (re-run independently)
- `freeze.py baseline` (scratch copy): 8/8 SVGs byte-identical, core
  integrity OK. `freeze.py diff` vs core-pt: rc 0, added CJK 4,029,
  added Latin strings 400 (CJK-boundary/rewrap fragments).
- `p8.py extract`: noted set 150/150. `p8.py compare`: CLEAN
  (missing=[], extra=0, uncertain=[], keydiff=[]).
- `occlusion_audit.py`: 0 flags (selftest 6 classes fired; NEW vs core 0).
  `boxtitle_check.py`: 20 titles, 297 body lines, 0 DEFECT/0 OBSERVE/
  0 marginal. `spill_sweep.py`: 31 boxes, 0 SPILL, 75 OBSERVE.
- pdftotext print vs web: 55,406 B each, byte-identical; TO-FILL 14/14.
- Fonts: SVG census Newsreader 1999 / Noto Serif CJK JP 442 / Noto Sans
  CJK JP 301 / UnifrakturMaguntia 1 — JP face only, no SC/TC/KR;
  `pdffonts` both PDFs JP faces only, all embedded/subset/unicode.
- Junction scan (print PDF, both directions): Latin→CJK 337,
  CJK→Latin/digit 276, minimum bbox gap 0.0 pt, no negative overlap;
  kinsoku line-start/line-end violations 0. P8 min font 10.12 pt
  (floor 9.75), last non-footer content clear of footer; page min fonts
  P1/P2/P3/P5/P7 11.62, P4/P6 12.75, P8 10.12 pt; 8 pp, 1462.5×2025 pt.
- .text.md internal semantics 0 (SOP/proofread/geometry/occlusion/freeze/
  scratch/core-pt/placeholder all 0; only the slug title line), standalone
  serif/sans lines 0. Reader surface carries no internal semantics.
- Visual: all 8 cards viewed one by one plus P8 answer-note and P5
  sidebar crops; no overflow, overlap, footer intrusion, clipped caption,
  or overstrike at Latin/CJK seams; captions match images and credits.

## Findings
None. One full independent round, zero problems — FINAL.
