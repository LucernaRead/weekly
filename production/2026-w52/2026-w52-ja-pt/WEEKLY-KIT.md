# WEEKLY-KIT — 2026-w52-ja-pt (VOL.9)

Fan-out edition: target Japanese, reader Portuguese. Issue dates
2026-12-21–2026-12-27. Built 2026-12-14 from core-ja FINAL round4;
Japanese target text frozen verbatim, explanation layer rewritten
natively in Portuguese. Status: builder self-proofread complete,
independent round2 NOT FINAL (8 Portuguese-layer defects); all 8 fixed
2026-12-14/15 and re-rendered 2026-12-15, ready for a fresh independent
round. Not self-certified FINAL.

## Core (verified on disk before build)

Core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-ja/`

| file | bytes | sha256 |
|---|---|---|
| 2026-w52-ja-zh-cn.text.md | 38,325 | 2350bdcd0d3aa54d62913e34a9150b75a0d6d4b07fa8a289d05dedca8e7aa81c |
| Lucerna-VOL9.pdf (print) | 916,947 | 26867896ba1cbe5fbf8a0ebc583ac11838c712b0cf0c7c6c3916e5dca46b8bf2 |
| Lucerna-VOL9-ja-web.pdf | 1,732,763 | 74f12d2b6470b1806214cad2eec2482df1b70fbe3bceaa2da9f18bb1a4c8736d |
| ABSTRACT.txt | 357 | 6552c7689405203926f2ff3e0e9648a0593b07e67f5855da3c39225191a63b87 |

TO-FILL 5 in core, same order here; Kōhaku red 21 + white 21 +
2 specials, Q31 key A = 42.

## This edition — four deliverables

| file | bytes | sha256 |
|---|---|---|
| 2026-w52-ja-pt.text.md | 38,769 | 1474759e1b3cc3688e7281321989c29ecfd2b3bac43914cb131d8d1beb39edfb |
| Lucerna-VOL9-JA-PT.pdf (print) | 709,865 | c9137b5476c21cb631d48d089659dfdc1e9a2132130cceb85bebb61dac267ac3 |
| Lucerna-VOL9-JA-PT-web.pdf | 1,352,371 | c76d7997b8b6ff556a9b385abf4b3264879e19bea8e6122ffbf1f0352d86e009 |
| ABSTRACT.txt | 344 | ac1b78b49fdbe3901496965873d4714079b6b51a8e36cbf69b8765d132cc5dff |

ABSTRACT is one Portuguese line, no ASCII double quotes. Print PDF
under 1 MB. Both PDFs 8 pages, 1462.5 x 2025 pts.

## Contents

Headline: M-1グランプリ、新王者が決定. 150 exercises
(P1 10 / P2–P6 18 each / P7 12 / P8 38; A2 48 / B1 75 / B2 27;
completar 50, escolha múltipla 51, relacionar 12, construção de
frase 8, verdadeiro ou falso 11, cloze 13, traduz 4, escrita 1).
P8 writing model 152 chars. P8 answers last baseline y=2530.35,
min font 13.3 px (9.98 pt in print PDF spans).

Portuguese furniture follows W51 ja-pt: gloss prefix "Nota — ",
"Página {N} de 8", "— Página {N} —", footer "Lucerna　SEMANÁRIO
JAPONÊS VOL.9　Texto em japonês — explicações em português".
Explanation-layer numerals use Portuguese format (45.473 /
218.570 / 20,8% / 2,7 vezes / 21,0975 km / 19,38 mil milhões),
corresponding to the frozen answer keys and article figures printed
in core format (45,473 / 20.8% / 21.0975) — e.g. P8 note 88 reads
"45,473 — 「嵐」: 45.473 votos". Japanese terms quoted in the
Portuguese layer use 「…」; «…» only around Latin text.
までに rendered inclusive throughout ("até 27 de dezembro,
inclusive"; clinic/frame "(até, inclusive)").

## TO-FILL (5, preserved verbatim from core, same order; fill only
from official sources after the events, never invent)

1. P1 M-1 champion name/result — after the Dec 20 final.
2. P3 Kōhaku song list — when NHK announces.
3. P4 figure-skating champions — after Dec 26 (women) / Dec 27 (men).
4. P4 high-school ekiden men's + women's champion schools — after Dec 20.
5. P4 Emperor Cup quarter-final results — after Dec 23.

## Build reproduction

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-ja-pt/`
(make_map_pt.py / map.json 254 entries, 495 replacements;
apply_map.py count-verifies every replacement in memory before
writing, longest-old-first; render_locked.sh).

1. Copy core sources/assets/cards/svg into the edition dir.
2. `make_map_pt.py`, `apply_map.py` (re-applied from fresh core
   sources on every fix cycle).
3. `tools/venv/bin/python run.py` — TOTAL 150, zero FLOW OVERFLOW /
   HEAD TOO WIDE / BOX TITLE TOO WIDE / OPTION TOO WIDE / MATCH
   RIGHT WRAPS. P7 teaser ends y=2549.24, P8 keys flow ends y=2457.
4. `textmd.py . 2026-w52-ja-pt 2026-w52-ja-pt.text.md "<title>"` —
   497 items, pages 1–8.
5. Render under the shared render lock with available memory
   ≥500 MB (first claim 2026-12-14T19:07:20Z, 1704 MB, killed by a
   tool timeout during render.py, lock released; final claim
   2026-12-14T21:15:29Z, available 811 MB, released 21:28:34Z):
   `render.py` (cards 1950x2700 + raw print PDF 11,732,413 B),
   `tools/webpdf.py svg <scratch>/web-raw.pdf` (1,837,543 B),
   `tools/jpeg_passthrough.py` (9,975,933 B),
   `tools/font_dedup.py` → print 709,733 B,
   `tools/flate_to_jpeg.py --quality 80` → web 1,352,241 B.

## Gates (2026-12-14)

- freeze baseline: 8/8 SVGs byte-identical on rebuild.
- freeze diff --strict-cjk vs core: PASS, added CJK = 0 on every
  page (no target text added; footer/quiz separators adjusted so
  no extra U+3000). Added Latin strings 403 (Portuguese layer).
- p8 compare: CLEAN, 150/150 noted, missing/extra none,
  keydiff [137, 138, 139, 140] (Portuguese translation keys,
  expected, no new keydiff).
- occlusion_audit (selftest OK): 0 flags, 0 new vs core.
- boxtitle_check: 35 titles, 444 body lines, 0 DEFECT/OBSERVE/marginal.
- spill_sweep: 35 boxes, 0 SPILL (121 OBSERVE).
- head_check on run log: PASS, 0 defects.
- ja-core-checks: golden PHRASE 1 each x8, kinsoku 0, TO-FILL 5,
  VOL.9 present, VOL.8 0.
- style_check: 8 pages, paper present, badges 141, badge
  mismatches none, badge text Latin-only; P8 min font 9.98 pt.
- pdftotext print vs web: byte-identical, 53,304 B each (real
  text layer both).
- Render diff 72 dpi mean-abs: web raw vs flate q80 overall
  0.000076 (max page 0.000213) ≤ 0.0005, q80 kept (no q85 needed).
  Print raw vs final overall 0.000162 (max page 0.000522, P8 photo
  downscale).
- pdffonts: Japanese faces only (Noto Sans/Serif CJK JP) +
  Newsreader + UnifrakturMaguntia; no Simplified Chinese face in
  either PDF. JP face never SC.
- Cards: 8 x 1950x2700, all viewed; Portuguese diacritics
  (á é í ó ú ã õ ç) render correctly; enlarged junction crops
  (P1 trend footer, P7 clinic) show positive CJK↔Latin gaps, no
  negative-kern overlap.

## Sources

Inherited from core-ja (trend-ja.md / core WEEKLY-KIT.md); no new
facts introduced in the Portuguese layer. Images: assets/CREDITS.md
(all CC0 / public domain, carried from core).

## Round2 fix + re-render (2026-12-15, takeover)

Fixed all 8 round2 defects in the Portuguese layer only (map re-applied
from fresh core sources): 優勝 título de campeão; 風物詩 a cena típica
da estação; reader-letter note now includes as cartas verdadeiras dos
leitores + a melhor redação do número anterior (VOL.10 unbroken);
note 96 4.144 artigos até abril de 2027, inclusive; 冬至 solstício de
inverno everywhere (P2 band, P7 bridge, notes 13/18); note 58 campeões
individuais masculinos e femininos; notes 50/53 58 escolas em cada
categoria, masculina e feminina; note 100 postais de Ano Novo.
Same-class sweep: all 137 exercise notes re-checked vs core (scope/
denominator/modality/month qualifiers retained), golden phrases,
E tu? boxes, band/box titles, tu-form consistency, text first line
VOL.9, P8 passage Japanese frozen (freeze added CJK = 0).
Re-render 2026-12-15 under render lock (claimed 18:18:16Z, available
1663 MB, released 18:24:28Z): run.py TOTAL 150 zero warnings (P7 teaser
ends y=2578.24, P8 keys y=2487; answers max baseline y=2530.35, min
font 13.3 px = 9.98 pt), 8 cards + print + web all re-rendered.
Gates: freeze --strict-cjk added CJK 0 (added Latin 407); p8 CLEAN
150/150 keydiff [137,138,139,140]; occlusion 0; boxtitle 35 titles
443 lines 0; spill 35 boxes 0 SPILL; head PASS; ja-core-checks
TO-FILL 5 VOL.9; style badges 141 mismatches none P8 min 9.98 pt;
pdftotext print = web byte-identical 53,537 B; both PDFs 8 pages
1462.5 x 2025 pts; pdffonts JP faces only, no SC; web q80 render diff
overall 0.000076 max page 0.000213 ≤ 0.0005 (q80 kept, no q85);
print raw vs final 0.000162. 8 cards viewed clean.

## Round3 fix + re-render (2026-12-15)

Fixed the single round3 defect in the Portuguese layer only (map
re-applied from fresh core sources; sole source diff vs pre-fix):
P8 note 147 "Se atrasar, nao chega..." -> "Se te atrasares, nao
chega no dia de Ano Novo" (European-Portuguese tu form; core note
subject is the reader). Same-class sweep of the whole Portuguese
layer (content*.py + ABSTRACT + text.md, incl. golden phrases,
E tu? boxes, band/box titles, instructions, answer notes):
voce/seu/sua 0, 3rd-person-singular imperative instructions 0
(escolha multipla is the exercise-type noun), Se/Quando + 3sg
future subjunctive 0 after fix, estar+gerund 0, Brazilian lexicon
(celular/onibus/trem/tela/banheiro/etc.) 0; EP forms present
(autocolantes, em direto, aprende/Pratica ja/Le/Escreve/envia-as/
E tu?/teu/Fala de ti/procura/faz/completa/constroi/traduz).
Re-render 2026-12-15 under render lock (claimed 18:55:56Z,
available 1200 MB, released 18:59:45Z): run.py TOTAL 150 zero
warnings, textmd 497 items, 8 cards + print + web re-rendered.
Gates: freeze --strict-cjk added CJK 0 (added Latin 407, unchanged);
p8 CLEAN 150/150 keydiff [137,138,139,140]; occlusion 0 flags/0 new;
boxtitle 35 titles 443 lines 0; spill 35 boxes 0 SPILL (115 OBSERVE);
head PASS; ja-core-checks TO-FILL 5 VOL.9; style badges 141
mismatches none, P8 min 9.98 pt; pdftotext print = web
byte-identical 53,542 B; both PDFs 8 pages 1462.5 x 2025 pts;
pdffonts JP faces only (Noto Sans/Serif CJK JP) + Newsreader +
UnifrakturMaguntia, no SC; web q80 render diff overall 0.000076
max page 0.000213 <= 0.0005 (q80 kept, no q85). 8 cards viewed clean.
SHA-256: text 1474759e1b3cc3688e7281321989c29ecfd2b3bac43914cb131d8d1beb39edfb
38,769 B (unchanged; answer notes not in text.md); print
9408c33e668a2fcd00c9720410625c89e255c2e5fddc217126bbf431e544f753
709,869 B; web q80 34f338223f39821cb8707a1ec123957b520d57ae73d5554e21688636c4dc656c
1,352,383 B; ABSTRACT ac1b78b49fdbe3901496965873d4714079b6b51a8e36cbf69b8765d132cc5dff
344 B (single line, no ASCII double quote, unchanged).
