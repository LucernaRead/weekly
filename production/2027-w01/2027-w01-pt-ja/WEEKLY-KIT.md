# WEEKLY KIT — 2027-w01-pt-ja (fan-out from core-pt, VOL.11), issue week 2027-01-04 – 2027-01-10

**Status:** built, rendered, all gates green; builder self-proofread round 1 complete; independent round 2
(`proofread-round2.md`, 3 JA findings) fixed 2026-12-28 (see FIX-LOG.md),
all gates rerun green; **not final** — a further independent
proofreading round follows. No insert, no commit, no push, no index.json.

Fan-out of core-pt (round-3 independent FINAL, zero findings). Only the
explanation layer was translated to Japanese, written natively; all
Portuguese target content (articles, headlines, stems, options, keys,
facts, model text, 14 TO-FILL placeholders) is unchanged except Q150
key/note (モデル文は上記) and furniture/badge. Changed-line set vs core
identical to pt-en (280 lines). Reference editions: 2026-w53-pt-ja
(Japanese furniture + svglib JP layer), 2027-w01-pt-en (translation
scope). Trend: core's `hidden_files/w01/trend-pt.md` (2026-12-28);
weekdays `date -d` America/Sao_Paulo Mon 2027-01-04 … Sun 2027-01-10,
Mon 01-11, Mon 01-18, Mon 2027-02-01, Fri 2027-03-19.

Insert seed (frontmatter, not done by builder): excerpt
«Na segunda, 4, Portugal volta às aulas e o mercado abre.»;
exercises=150.

## Core reference (recomputed read-only before and after, matches dispatch)
- text `2027-w01-pt-pt.text.md` 50,685 B · `4cbf72c8a973addb6939018d2a0f506623b87ab11188a99a2b562dc56597f71d`
- print `A-Lucerna-VOL11.pdf` 686,802 B · `e8bfd112f87f5a9dbe1fc58533572ec46da63e26f56045adb68b8086aa6ef150`
- web `2027-w01-pt-pt.web.pdf` 356,901 B · `83ddf9c547d16491ef0d706ce1f511cf0002072e2ffca27bb72957614f29da86`
- ABSTRACT 446 B · `424b01513088e90c2ab5f167f46efabd2d00b66aee11dcff753dc0e39a36c3e5`

## Spec
- SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green `#37402f`, olive
  `#46581f`, goose-yellow `#f6e08e`; Newsreader (Latin) + Noto Serif/Sans
  CJK **JP** face only (svglib from W53 pt-ja: `_jp_index` TTC 0, kern-off
  measure, kinsoku wrap, Latin->CJK junction pad, D2 trailing-space);
  UnifrakturMaguntia masthead `A Lucerna`.
- Furniture (W53 pt-ja, VOL.10 -> VOL.11): `VOL. 11　第11号` /
  `毎週ポルトガル語で　本文はポルトガル語、解説は日本語` /
  `2027年1月4日〜1月10日` /
  `ポルトガル語週刊　VOL.11　O RECOMEÇO　A POSSE　A TAÇA` /
  badge `ポルトガル語の本文、日本語の解説 — 日本語話者の読者のためのエディション`;
  footer `A Lucerna　ポルトガル語週刊 VOL.11　ポルトガル語本文　日本語解説`;
  page line `{n} ページ（全8 ページ）`; gloss prefix `解説 — `.
- 8 pages, contents/exercises as core-pt (P1 1–10 … P8 113–150;
  A2 47 / B1 72 / B2 31; types 文の完成 74 / 選択 49 / 語彙の組み合わせ 12 /
  文を作る 7 / 書きかえ 4 / 正誤 3 / 作文 1; model text 80 words).
  Images: same 6 PD/CC0 files, Japanese captions, credit lines unchanged.
- Print: CairoSVG + flate_to_jpeg q80 + font_dedup. Web: tools/webpdf.py
  + q80, text layer byte-identical to print.

## Translation scope
- Japanese: masthead furniture/badge, footer/page line, `解説 — ` gloss
  prefix and all gloss definitions (25 items P2–P6 + P1 bridge),
  instruction bridges/labels (穴埋め/文を作りなさい/書きかえなさい/作文/
  答えなさい/単語と意味を合わせなさい), type names, three P7 bridges,
  word-of-the-week definitions (P1+P7), あなたは？ prompts (P2–P5), photo
  captions (P1/P2/P3/P5/P7/P8), reader-letter label + disclosure,
  answers head, all 150 answer notes (4 formula notes language-neutral,
  unchanged), ABSTRACT.txt.
- Portuguese unchanged: articles, headlines, section/box heads, band
  subtitles, bylines, stems/options, matching definitions, keys
  (149/150; Q150 note key JA), fact boxes (2 note-string collisions
  reverted), error clinic, example letter, quotes + glosses, next-week
  preview, model text, 14 TO-FILL verbatim.
- Map: 193 entries / 430 replacements (scratch map.json via gen_map.py,
  two-phase apply_map.py, whole-quoted-string scoped).

## Build / repro commands
Work dir: `/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-pt-ja`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-pt-ja`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
```
python <scratch>/gen_map.py && python <scratch>/apply_map.py
# build only in scratch copy (run.py not run in edition dir):
cp -r assets *.py <scratch>/build/ && (cd <scratch>/build && python run.py)
python <scratch>/export_text.py   # 2027-w01-pt-ja.text.md from SVG
sh <scratch>/render_driver.sh     # lock-gated: render.py + webpdf.py + flate q80 x2 (in scratch/build)
python tools/font_dedup.py <scratch>/build/A-Lucerna-VOL11.pdf <out>  # print 3,173,843 -> 930,355 B
python tools/freeze.py baseline --build <core-pt> --core-svg <core-pt>/svg --out <scratch>/freeze-baseline
python tools/freeze.py diff --core-svg <core-pt>/svg --edition-svg <edition>/svg --json <scratch>/freeze-diff.json
python tools/p8.py compare --core-p8 <core-pt>/svg/p8-avaliacao.svg --edition-p8 <edition>/svg/p8-avaliacao.svg --total 150
python tools/occlusion_audit.py <edition>/svg --core <core-pt>/svg
python tools/boxtitle_check.py <edition>; python tools/spill_sweep.py <edition>
```
Render lock claimed atomically 2026-12-28T19:30:21Z (owner.txt verified
own, MemAvailable 1,218 MB >= 500 MB gate, foreground 0.3 s polling after
two earlier drivers lost lock races / a runtime restart before claiming);
released by owner. No other lock touched.

## Measurements
- run.py (scratch copy): TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE.
- freeze baseline 8/8 byte-identical, core integrity unchanged; freeze
  diff: added CJK 3,971 chars (3,955 before round-2 fix) = Japanese explanation layer; added Latin
  438 strings = reflow fragments at CJK boundaries (adjudicated as es-ja;
  source-level changed-line set identical to pt-en, 280 lines).
- p8 compare: CLEAN, 150/150, missing=[] extra=0 keydiff=[].
- occlusion_audit: 0 flags (selftest 6/6 planted), NEW vs core 0.
  boxtitle_check: 20 titles, 0 DEFECT. spill_sweep: 31 boxes, 0 SPILL
  (73 OBSERVE after round-2 fix; 72 before).
- pdftotext print = web = 53,694 B (53,645 before round-2 fix), byte-identical (cmp). TO-FILL in
  print text: 14. Both PDFs 8 pages, 1462.5×2025 pt. pdffonts print/web:
  Newsreader + UnifrakturMaguntia + Noto Serif/Sans CJK **JP only**,
  no SC/TC/KR, all emb/sub/uni yes.
- Render mean-abs-diff vs raw: print q80+dedup worst 0.000128 ≤ 0.0005;
  web q80 worst 0.000482 ≤ 0.0005. P8 min font 10.12 pt; lowest P8 text
  bbox bottom 1,905.7 pt (footer rule ~1,968 pt, no intrusion).
- Non-euc_jp kanji: none. All 8 cards viewed in full; badge visible P1;
  no tofu, overlap or footer intrusion.
- text `2027-w01-pt-ja.text.md` 53,132 B · `40de8a32c0f7c49eaec8fcb6f2adef2d70f5a98ef13eab6d22fa2bb4caa82ecc`
- print `A-Lucerna-VOL11.pdf` 931,271 B · `eae70ceec3a926922e335b7e85a12d012df90baab213061dd9edc402e78e9282`
- web `2027-w01-pt-ja.web.pdf` 770,996 B · `d74cd58be2632de7af70515bc5d3be9739c4537536648dd1891204c4bd7ad859`
- ABSTRACT.txt 454 B Japanese single line, no ASCII double quotes · `9cc7aa275f9b6c1a3618e131046e179865098b12ea4116ce2bdb8be404e90e42`

## TO-FILL (14, verbatim from core; fill at close, nothing pre-written)
P1: window closing date 1 vs 6 Feb; Benfica×Sporting derby 29 Dec;
São Silvestre champions 31 Dec; Mega da Virada numbers 1 Jan.
P3: Cantar os Reis de Ovar times 3/5/6 Jan.
P4: League Cup semi results 5/6 Jan; first official signings;
Copinha group qualifiers; 29/31 Dec + 2/3 Jan results;
Intercontinental final + December Liga Portugal; P4 note summary.
P5: Glass House cities + Big Day names 8 Jan.
P6: inauguration ceremony time 5 Jan; Mega numbers/winners/prize.
