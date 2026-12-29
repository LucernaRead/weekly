# WEEKLY KIT — 2027-w01-pt-ko (fan-out from core-pt, VOL.11), issue week 2027-01-04 – 2027-01-10

**Status:** built, rendered, all gates green; builder self-proofread round 1
complete (`proofread-round1.md`); **not final** — an independent
proofreading round follows. No insert, no commit, no push, no index.json.

Fan-out of core-pt (round-3 independent FINAL, zero findings). Only the
explanation layer was translated to Korean, written natively (해요체);
all Portuguese target content (articles, headlines, stems, options, keys,
facts, fact boxes, model text, 14 TO-FILL placeholders) is unchanged.
Changed-line set vs core identical to pt-en/pt-ja (280 lines; 2 fact-box
note-string collisions reverted). References: 2027-w01-pt-en/pt-ja
(translation scope), 2026-w53-pt-ko (Korean furniture/types/instr +
KR svglib). Trend: core `hidden_files/w01/trend-pt.md` (2026-12-28);
weekdays `date -d` America/Sao_Paulo Mon 2027-01-04 … Sun 2027-01-10,
Mon 01-11, Mon 01-18, Mon 2027-02-01, Fri 2027-03-19.
Insert seed: excerpt «Na segunda, 4, Portugal volta às aulas e o mercado
abre.»; exercises=150.

## Core reference (recomputed read-only, matches dispatch)
- text `2027-w01-pt-pt.text.md` 50,685 B · `4cbf72c8a973addb6939018d2a0f506623b87ab11188a99a2b562dc56597f71d`
- print `A-Lucerna-VOL11.pdf` 686,802 B · `e8bfd112f87f5a9dbe1fc58533572ec46da63e26f56045adb68b8086aa6ef150`
- web `2027-w01-pt-pt.web.pdf` 356,901 B · `83ddf9c547d16491ef0d706ce1f511cf0002072e2ffca27bb72957614f29da86`
- ABSTRACT 446 B · `424b01513088e90c2ab5f167f46efabd2d00b66aee11dcff753dc0e39a36c3e5`

## Spec
- SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green `#37402f`, olive
  `#46581f`, goose-yellow `#f6e08e`; Newsreader (Latin) + Noto Serif/Sans
  CJK **KR** face only (svglib from W53 pt-ko: `_kr_index` TTC 1, kern-off
  measure, D2 trailing-space, D2d Hangul junction guard);
  UnifrakturMaguntia masthead `A Lucerna`.
- Furniture (W53 pt-ko, VOL.10 -> VOL.11): `VOL. 11　제11호` /
  `매주 포르투갈어로` / `2027년 1월 4일–10일` /
  `포르투갈어 주간지　VOL.11　O RECOMEÇO　A POSSE　A TAÇA` /
  badge `포르투갈어 본문, 한국어 해설 — 한국어 독자를 위한 판`;
  footer `A Lucerna　포르투갈어 주간지 VOL.11　본문은 포르투갈어 해설은 한국어`;
  page line `제 {n} 면 / 총 {total} 면`; gloss prefix `해설 — `.
- 8 pages, contents/exercises as core-pt (P1 1–10 … P8 113–150;
  A2 47 / B1 72 / B2 31; types 문장 완성 74 / 선택 49 / 어휘 12 /
  문장 만들기 7 / 바꿔 쓰기 4 / 참/거짓 3 / 작문 1; model text 80 words).
  Images: same 6 PD/CC0 files, Korean captions, credit lines unchanged.
  Numbers keep Portuguese format inside Korean (R$ 1.743; 51,79%; 20h15).
- Print: CairoSVG + flate_to_jpeg q80 + font_dedup. Web: tools/webpdf.py
  + q80, text layer byte-identical to print.

## Translation scope
- Korean: masthead furniture/badge, footer/page line, `해설 — ` gloss
  prefix and all gloss definitions with meanings (25 items P2–P6 + P1
  bridge), instruction bridges/labels (빈칸 채우기/문장을 만드세요/
  바꿔 쓰세요/답하세요/단어와 뜻을 연결하세요/작문), type names, three
  P7 bridges, word-of-the-week definitions (P1+P7), 당신은요? prompts
  (P2–P5), photo captions (P1/P2/P3/P5/P7/P8), reader-letter label +
  disclosure, answers head, all 150 answer notes, ABSTRACT.txt.
- Portuguese unchanged: articles, headlines, section/box heads, band
  subtitles, bylines, stems/options, matching definitions, keys,
  fact boxes, error clinic, example letter, quotes, next-week preview,
  model text, 14 TO-FILL verbatim.
- Map: 193 entries / 430 replacements (scratch map.json via gen_map.py
  over pt-en scope, two-phase apply_map.py, count-verified; 2 fact-box
  collisions reverted count-asserted).

## Build / repro commands
Work dir: `/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-pt-ko`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-pt-ko`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
```
python <scratch>/gen_map.py && python <scratch>/apply_map.py
# build only in scratch copy (run.py not run in edition dir):
cp -r assets *.py <scratch>/build/ && (cd <scratch>/build && python run.py)
python <scratch>/export_text.py   # 2027-w01-pt-ko.text.md from SVG
sh <scratch>/render_driver.sh     # lock-gated: render.py + webpdf.py + flate q80 x2 + font_dedup print
python tools/freeze.py baseline --build <core-pt> --core-svg <core-pt>/svg --out <scratch>/freeze-baseline
python tools/freeze.py diff --core-svg <core-pt>/svg --edition-svg <edition>/svg --json <scratch>/freeze-diff.json
python tools/p8.py compare --core-p8 <core-pt>/svg/p8-avaliacao.svg --edition-p8 <edition>/svg/p8-avaliacao.svg --total 150
python tools/occlusion_audit.py <edition>/svg --core <core-pt>/svg
python tools/boxtitle_check.py <edition>; python tools/spill_sweep.py <edition>
python <scratch>/seam_scan.py     # Hangul junction scan
```
Render lock claimed atomically 2026-12-28T19:50:00Z (owner.txt verified
own, MemAvailable 2,455 MB >= 500 MB gate, foreground polling);
released by owner. No other lock touched.

## Measurements
- run.py (scratch copy): TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE.
- freeze baseline 8/8 byte-identical, core integrity unchanged; freeze
  diff: added CJK 3,622 chars = Korean explanation layer (adjudicated);
  added Latin 281 strings = reflow fragments at Hangul boundaries
  (source changed-line set identical to pt-en, 280 lines).
- p8 compare: CLEAN, 150/150 noted, missing=[] extra=0 keydiff=[].
- occlusion_audit: 0 flags (selftest 6/6 planted), NEW vs core 0.
  boxtitle_check: 20 titles, 0 DEFECT. spill_sweep: 31 boxes, 0 SPILL
  (90 OBSERVE). Seam scan: 523 Hangul junctions, min ink gap 0.84 pt,
  none below 0.5 pt gate.
- pdftotext print = web = 53,784 B, byte-identical (cmp). TO-FILL in
  print/web text: 14/14. Both PDFs 8 pages, 1462.5×2025 pt.
  pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto Serif/Sans
  CJK **KR only, no SC/TC/JP**, all emb/sub/uni yes.
- Render mean-abs-diff vs raw: print q80+dedup worst 0.000120 ≤ 0.0005;
  web q80 worst 0.000274 ≤ 0.0005. P8 min font 10.12 pt; lowest P8
  non-footer bbox bottom 1,913.3 pt (footer ~1,968 pt, no intrusion).
- All 8 cards viewed in full; badge visible P1; no tofu, overlap or
  footer intrusion.
- text `2027-w01-pt-ko.text.md` 53,326 B · `c1e9164d024433f2cba2acb6d1146812c74a4c94333d0b89140dd0f2a5217c63`
- print `A-Lucerna-VOL11.pdf` 754,540 B · `f867ada1f0147cc713c5d9aceb70774ad019ac640b73085d14edeba57b0a5c2b`
- web `2027-w01-pt-ko.web.pdf` 700,367 B · `d3021565cf88b6e1295cc5826dfe46b54be377e6bfe28cdcebd10b831df66d61`
- ABSTRACT.txt 453 B Korean single line, no ASCII double quotes · `840a3234593164a8fdde55798b4833ebc41050b6ea45607d7add01e6c0625e5c`

## TO-FILL (14, verbatim from core; fill at close, nothing pre-written)
P1: window closing date 1 vs 6 Feb; Benfica×Sporting derby 29 Dec;
São Silvestre champions 31 Dec; Mega da Virada numbers 1 Jan.
P3: Cantar os Reis de Ovar times 3/5/6 Jan.
P4: League Cup semi results 5/6 Jan; first official signings;
Copinha group qualifiers; 29/31 Dec + 2/3 Jan results;
Intercontinental final + December Liga Portugal; P4 note summary.
P5: Glass House cities + Big Day names 8 Jan.
P6: inauguration ceremony time 5 Jan; Mega numbers/winners/prize.
