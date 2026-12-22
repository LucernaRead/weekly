# WEEKLY-KIT — 2026-w53-ja-pt (VOL.10)

Fan-out edition: target Japanese, reader Portuguese. Issue dates
2026-12-28–2027-01-03. Built 2026-12-22 from core-ja; Japanese target
text frozen verbatim, explanation layer rewritten natively in
European Portuguese. Status: builder self-proofread complete
(proofread-round1.md), ready for independent proofread. Not
self-certified FINAL; not published (no insert/commit/push).

## Core (verified on disk before build)

Core: `/home/hatch/workspace/weekly-git/production/2026-w53/core-ja/`

| file | bytes | sha256 |
|---|---|---|
| 2026-w53-ja-zh-cn.text.md | 37,106 | 17b32f17aab3fdff7792466963a08eab3c0025c7eef63e0936b54eb2a3140701 |
| Lucerna-VOL10.pdf (print) | 916,662 | bbc51212cd92290ca406e315e809fdd52aea350394525c78904099c343df4ef8 |
| Lucerna-VOL10-ja-web.pdf | 1,764,869 | 9ca82918d7c2fa790ce0a1f1c3e5dce612ab1307377d2cac7413dd8410ab4719 |
| ABSTRACT.txt | 302 | 64f5c5a1a2726015afcf57cacb1c1bc36a182a7e37857ea254573dab33051295 |

Excerpt donor (published ja-de frontmatter, exercises=150):
「箱根駅伝の往路は、1月2日に行われます。朝8時に東京の大手町を出て、箱根の芦ノ湖まで走ります。」

## This edition — four deliverables

| file | bytes | sha256 |
|---|---|---|
| 2026-w53-ja-pt.text.md | 37,524 | 2ffa8789cbba3031e07dd7bd046aa52be94b43f41f2be240e4136dcde2889285 |
| Lucerna-VOL10-JA-PT.pdf (print) | 736,412 | 8dc89a6bf06d6059a9b12f4613f457a6a3f65e9b5e24508d15c32fe78f9a86a5 |
| Lucerna-VOL10-JA-PT-web.pdf | 1,368,222 | f857978e61d1b0b8a35bd313c9e085cd69264d594f602ff8fcb9a65381bde50a |
| ABSTRACT.txt | 390 | 0691da559656cb4622a022550b1d97438bd228e45eb5d9d013856f752041c6e5 |

ABSTRACT is one Portuguese line, no ASCII double quotes, framework
following W52 ja-pt (VOL.9→VOL.10). Print PDF under 1 MB. Both PDFs
8 pages, 1462.5 x 2025 pts.

## Contents

Headline: たすきをつなぐ正月、箱根駅伝. 150 exercises
(P1 10 / P2–P6 18 each / P7 12 / P8 38; A2 48 / B1 75 / B2 27;
completar 50, escolha múltipla 51, relacionar 12, construção de
frase 8, verdadeiro ou falso 11, cloze 13, traduz 4, escrita 1).
P8 writing model 150 chars. P8 answers last baseline y=2530.35,
min font 13.3 px (9.98 pt in print PDF spans).

Portuguese furniture follows W52 ja-pt: gloss prefix "Nota — ",
"Página {N} de 8", "— Página {N} —", footer "Lucerna　SEMANÁRIO
JAPONÊS VOL.10　Texto em japonês — explicações em português".
Explanation-layer numerals use Portuguese format (24.039 /
2.001–3.000 / 38,89 milhões / 69,9% / 100,0 km), corresponding to
the frozen answer keys and article figures printed in core format.
Japanese terms quoted in the Portuguese layer use 「…」; «…» only
around Latin text. European-Portuguese tu forms throughout
(E tu? / Fala de ti / Escreve / envia-as / receberes / gastas).

Fonts: Japanese core → Noto Serif/Sans CJK JP face; Portuguese layer
→ Newsreader (Latin). SC reader-layer routing disabled in
svglib.py. pdffonts (print and web): JP faces + Newsreader +
UnifrakturMaguntia only; no SC/TC/KR face in either PDF.

## TO-FILL (6, byte-identical to core, same order; fill only from
official/mainstream sources after the events, never invent)

1. P1 Hakone outbound/return/overall winners — after Jan 2–3.
2. P3 Kohaku running order + result — after NHK announcement / Dec 31.
3. P3 Record Taisho winning work — after Dec 30 broadcast.
4. P4 Hakone overall winner + seed rights — after Jan 3 return leg.
5. P4 New Year Ekiden winner — after Jan 1 race.
6. P4 University rugby semi-final results — after Jan 2 matches.

## Build reproduction

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-ja-pt/`
(make_map_pt.py / map.json 235 entries, 479 replacements applied;
apply_map.py count-verifies every replacement in memory before
writing, longest-old-first, re-applied from fresh core sources on
every fix cycle; render_locked.sh).

1. Copy core sources/assets/cards/svg into the edition dir.
2. `make_map_pt.py`, `apply_map.py`.
3. `tools/venv/bin/python run.py` — TOTAL 150, zero FLOW OVERFLOW /
   HEAD TOO WIDE / BOX TITLE TOO WIDE / OPTION TOO WIDE / MATCH
   RIGHT WRAPS. P7 teaser ends y=2551.72, P8 keys flow ends y=2442.
4. `dump_reg.py` (150 rows), `textmd.py . 2026-w53-ja-pt
   2026-w53-ja-pt.text.md "<title>"` — 506 items, pages 1–8.
5. Render under the shared render lock with available memory
   ≥500 MB (claimed 2026-12-22T07:26:40Z, MemAvailable 732,704 kB,
   released 07:34:31Z): `render.py` (cards 1950x2700 + raw print
   PDF 10,533,003 B), `tools/webpdf.py svg <scratch>/web-raw.pdf`
   (1,853,474 B), `tools/jpeg_passthrough.py` (8,776,523 B),
   `tools/font_dedup.py` → print 736,372 B,
   `tools/flate_to_jpeg.py --quality 80` → web 1,368,172 B.

## Gates (2026-12-22)

- freeze baseline (core): 8/8 SVGs byte-identical, core untouched.
- freeze diff --strict-cjk vs core: PASS, added CJK = 0 on every
  page. Added Latin strings 409 (Portuguese layer).
- p8 compare: CLEAN, 150/150 noted, missing/extra none,
  keydiff [137, 138, 139, 140] (Portuguese translation keys,
  expected).
- occlusion_audit (selftest OK): 0 flags, 0 new vs core.
- boxtitle_check: 35 titles, 476 body lines, 0 DEFECT/OBSERVE/marginal.
- spill_sweep: 35 boxes, 0 SPILL (110 OBSERVE).
- head_check on run log: PASS, 0 defects.
- ja-core-checks: golden PHRASE 1 each x8, kinsoku [], TO-FILL 6,
  VOL.10 present (10), VOL.9 0.
- style_check: 8 pages, paper present, badges 141, badge
  mismatches none, badge text Latin-only; P8 min font 9.98 pt.
- pdftotext print vs web: byte-identical, 52,004 B each (real
  text layer both; also identical to both raw PDFs).
- Render diff 72 dpi mean-abs: web raw vs flate q80 overall
  0.000076 (max page 0.000213) ≤ 0.0005, q80 kept.
  Print raw vs final overall 0.000162 (max page 0.000522).
- pdffonts: Japanese faces only (Noto Sans/Serif CJK JP) +
  Newsreader + UnifrakturMaguntia; no SC/TC/KR face in either PDF.
- text.md internal-semantics grep (saved, / exercises so far /
  wrap literals): 0. TO-FILL 6, same order as core.
- Cards: 8 x 1950x2700, all viewed page by page; Portuguese
  diacritics (á é í ó ú ã õ ç) render correctly; CJK↔Latin
  junctions show positive gaps, no overlap.

## Sources

Inherited from core-ja (trend-ja.md / core WEEKLY-KIT.md); no new
facts introduced in the Portuguese layer. Images: assets/CREDITS.md
(all CC0, carried from core).

## FIX log

- 2026-12-22 fix (independent round 2, NOT FINAL, 1 finding): P1
  trend-box source line restored to full meaning, W52 ja-pt
  precedent wording `Fontes e datas nos artigos; valores não
  exatos` (was `Fontes e datas: ver cada artigo.`, dropping the
  core's 非精确统计 qualifier). Portuguese explanation layer
  only (`content12.py:85`, scratch make_map/map synced); Japanese
  frozen text untouched. Whole issue re-rendered (8 pages,
  run.py TOTAL 150 zero warnings; render lock claimed
  2026-12-22T08:01:48Z MemAvailable 1,138,292 kB, released own
  lock 08:12:25Z; print raw 10,533,044 B -> jpeg passthrough
  8,776,564 B -> font_dedup 736,412 B; web raw 1,853,524 B ->
  flate_to_jpeg q80 1,368,222 B). text.md re-exported 506 items,
  byte-identical to before (37,524 B, same SHA — the line is not
  exported); ABSTRACT unchanged. Gates re-run: freeze diff
  --strict-cjk added CJK = 0 every page (added Latin 407);
  p8 compare CLEAN 150/150, keydiff [137, 138, 139, 140];
  occlusion 0 flags / 0 new vs core; boxtitle 35 titles / 476
  body lines 0 DEFECT/OBSERVE/marginal; spill 35 boxes 0 SPILL
  (110 OBSERVE); pdf_edge_scan 8 pages 0 TOUCH / 0 NEAR;
  style_check paper present, badges 141 mismatches none,
  P8 min font 9.98 pt; head_check PASS; pdftotext print = web
  byte-identical 52,019 B each, new line present in both;
  pdffonts JP faces + Newsreader + UnifrakturMaguntia only;
  text.md internal-semantics grep 0 (TO-FILL 6 by design);
  8 cards viewed, P1 new source line visible inside the trend
  box, no overflow (qc/p1-trendbox-fix.png). Not published;
  awaiting a fresh full independent round.
