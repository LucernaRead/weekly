# WEEKLY-KIT — 2026-W53 nl-ja (De Lucerna VOL.10)

Fan-out edition: Dutch target text frozen from core-nl, explanation layer
rewritten natively in Japanese for Japanese readers. Builder self-proofread
complete; independent proofreading pending. Not published: no insert, commit,
push, or index.json change.

- Week / VOL: 2026-W53, VOL.10, 2026-12-28–2027-01-03
- Headline: Het eerste oud en nieuw zonder eigen vuurwerk
- Word of week: sterretjes (P1 + P7)
- Excerpt seed (verbatim from published nl-en frontmatter): Dit jaar steekt Nederland zelf geen vuurwerk af. Donderdag 31 december is oudejaarsavond, de eerste jaarwisseling met het landelijke vuurwerkverbod. Sinds 1 augustus 2026 mag je als particulier geen F2-, F3- en F4-vuurwerk meer kopen, bezitten of afsteken.
- exercises=150

## Core verification

Core FINAL: core-nl/proofread-round6-independent.md (2026-12-21, zero
findings) supersedes the core KIT "NOT FINAL" note. Core four SHA recomputed
and matched:

- text 2026-w53-nl-nl.text.md, 51,165 B, cfed4e31e428808d49a4fa25b9c22fe8dc921673607b7b9ac1269b1df7daeda0
- print De-Lucerna-VOL10.pdf, 2,299,383 B, a3c6c290043c7d8041b8edbf1fb0bdd12d43d325ffeed3cc0224e354b178ec72
- web De-Lucerna-VOL10-web.pdf, 825,757 B, 370eab49d62cb2e20494ddd696b91dd55b4522373a12ad5232921062924b1857
- ABSTRACT.txt, 531 B, 5bfda8911e105e3a5092daf04697a2ab601c8f4fac187402f9f6ed1b697bc799

## Registry

TOTAL 150; levels A2 46 / B1 72 / B2 32; pages 10/18/18/18/18/18/12/38.
Types: 文の完成 64, 選択問題 45, 語彙の組み合わせ 8, 正誤問題 7,
文の組み立て 8, 穴埋め選択 13, 翻訳 4, 作文 1. Model essay 90 words.
Sanctioned exceptions: translation keys 137/138 in Japanese, stems 139/140
in Japanese with Dutch keys frozen, writing key 150 in Japanese
(registry keydiff [137, 138, 150]; P8 printed-key diff [137, 138]).

## TO-FILL (equal to core, same order, not pre-written; 8 printed markers)

- T1 ×2 (P1+P6): verloop oudejaarsavond en shows, 1 januari, gemeenten/politie
- T2 ×2 (P1+P3): eindstand Serious Request, 24 december 20:00 uur, NPO 3FM
- T3 (P2): uitslag Oudejaarstrekking, 31 december om middernacht, nederlandseloterij.nl
- T4 (P3): begintijden oudejaarsconferences, 31 december, programmagids
- T5 (P4): kampioenen NK Allround & Sprint, 28 december, schaatsen.nl
- T6 (P4): kwartfinalisten WK darts, 30 december

## Furniture and typography

Japanese furniture inherits W52 nl-ja same slots, VOL.9 → VOL.10. Footer:
De Lucerna オランダ語週刊 VOL.10 オランダ語本文 日本語解説; page
{n} / 8 ページ; gloss prefix 注 — ; bridge prefix 解説｜. Writing form:
作文の問題です（正解は一つではありません。モデル文は下記。）
svglib.py from W53 en-ja: Noto Serif/Sans CJK JP faces only, _D5_READER=cjk,
kinsoku, D2 trailing-space advance, Latin→CJK junction pad, all-runs
kern-off measurement. One layout change: P6 Dutch head
"VOOR WIE IS DIT BELANGRIJK?" set at 24pt (was 25) to fit kern-off width;
Dutch text unchanged. Dutch bylines, captions, stems/options/keys (except
sanctioned exceptions), TO-FILL markers and image credits unchanged.
Images PD/CC0 as in core KIT; archival photos captioned archiefbeeld.

## Build

- /home/hatch/workspace/weekly-git/tools/venv/bin/python run.py (in edition dir)
- Render under atomic lock /home/hatch/workspace/weekly-git/tools/render.lock.d
  (owner.txt verified, own lock released; final claim 2026-12-22T02:59:59Z,
  available 2039 MB): render.py + tools/webpdf.py inside lock;
  tools/flate_to_jpeg.py --quality 80 on print and web outside lock;
  tools/font_dedup.py on print after q80.
- Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-nl-ja/
  (map.json two-stage counted: 257 entries, 495 occurrences; qc/ crops)

## Gates (final build)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE warnings.
- freeze baseline: core SVGs reproduced 8/8, core integrity unchanged.
- freeze diff rc 0: added CJK 3177 (Japanese explanation layer, expected);
  added Latin strings are rewrap/run fragments only; removed strings are
  Chinese explanation/furniture and rewrap fragments; no Dutch article,
  headline, stem or key removed except sanctioned 137/138/150.
- p8 compare: CLEAN, core noted 150, edition noted 150, missing=[],
  extra=0, uncertain=[], keydiff=[137, 138].
- occlusion audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle: 25 titles, 355 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal.
- spill sweep: 26 boxes, 81 candidates, 0 SPILL, 81 OBSERVE.
- pdftotext print = web byte-identical (55,909 B); raw = slim for both.
- Render diff raw vs final mean-abs: print mean 0.000085, worst page
  0.000183; web mean 0.000141, worst 0.000303 (gate ≤0.0005).
- pdfinfo: both 8 pages, 1462.5 × 2025 pts.
- pdffonts: Newsreader, UnifrakturMaguntia, Noto Serif/Sans CJK JP only;
  all embedded/subset/ToUnicode; no SC/TC/KR.
- SVG font census: Newsreader / Noto Sans CJK JP / Noto Serif CJK JP /
  UnifrakturMaguntia only. Min font 15.5 (P1–P7), 13.5 (P8 answers).
  P8 last baseline y=2536.9, clearance 59.1 to footer rule y=2596.
- Junction scan (CJK↔Latin/digit, 648 junctions): min gap −0.07
  (rounding), no overstrike; enlarged P8 answer crops checked in qc/.
- Kinsoku scan: 0 line-start/line-end violations.
- TO-FILL count 8 in .text.md, print text layer and web text layer.
- .text.md internal semantics 0; standalone serif/sans lines 0.
- Dates verified with TZ=Europe/Amsterdam date -d: 2026-12-28 Mon,
  12-31 Thu, 2027-01-01 Fri, 01-02 Sat, 01-03 Sun, 01-04 Mon, 01-08 Fri
  (plus 12-24 Thu, 12-25 Fri, 12-27 Sun, 12-29 Tue, 12-30 Wed,
  2027-01-10 Sun, 2025-07-01 Tue, 2026-08-01 Sat).
- All 8 cards viewed; badge/footer pairing visible every page.

## Edition four SHA

- 2026-w53-nl-ja.text.md, 57,321 B, d8a749aa986a36656d456038a241ff8cc7ab9a97db632a996807be17a45340e7
- De-Lucerna-VOL10.pdf, 1,133,697 B, 6fc07ae9772200346ec9e7e869a4ce18da21cff4ee2b27273e68d461343f34fc
- De-Lucerna-VOL10-web.pdf, 1,002,357 B, 2da11c20d4333ea6202f445a0cc41b7a8c6ded421bc77c9e4b8fc7b79274604b
- ABSTRACT.txt, 797 B, b0bd439566333605d857e09008a701fbad40f311429ce7401ca48ea81fec4bfd

## Files

True sources (content12/34/56/7/8.py, bslib4.py, svglib.py, run.py,
render.py, dump_reg.py), assets/, svg/ (8), cards/ (8),
De-Lucerna-VOL10.pdf, De-Lucerna-VOL10-web.pdf, 2026-w53-nl-ja.text.md,
WEEKLY-KIT.md, ABSTRACT.txt, SYNC-LOG.md, proofread-round1.md.
Independent proofreading pending; not FINAL.

## FIX log (2026-12-21, proofread round 2 findings 1-2, .text.md only)

Root cause: the builder export dumped every string literal from the
content sources (AST order), so colour codes, Flow tags, print() log
labels and registry dict keys leaked into the reader surface, exercises
printed level/type/key/note before the stem, and the answer appendix
came from a stale registry TSV (answer 86 note still 億万長者).
Fix: regenerated .text.md from the current sources with a clean
exporter that runs the sources in a scratch copy and captures only
visible-text calls in reading order (paragraph level; exercises as
練習問題 n [level]: stem, match rights lettered, printed P8 answers,
page headings and footers, W52 nl-ja form; export header unchanged).
Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fix-nl-ja/
(export_clean.py, old/new text, removed/added line lists, fresh registry).
- Scratch-copy SVGs 8/8 byte-identical to edition svg/; no re-render.
- print/web/ABSTRACT byte-identical to the SHA above (unchanged).
- Internal semantics grep 0 per class: colour codes, saved/ends/flow/
  P8-keys, registry fragments (by level/by page/model words/page/key/
  note/type/level standalone), standalone serif/sans, font names,
  SOP/proofread/lint/scratch; 億万長者 0, 百万長者 in answer 86 and P6 chart.
- Exercises 1-150 sequential; answers vs fresh registry 150/150
  (key + note, printed form); TO-FILL 8.
- Diff vs old export (non-empty lines 1350 -> 707): removed instances
  992 = 63 internal/log + 369 level/type/instr dump + 150 old
  registry-form answer appendix + 409 lines still present as substrings
  of the new numbered-exercise / printed-answer / quote-reference /
  model lines + 1 measurement-only string that was never printed;
  added 349 = 150 numbered exercises + 150 printed-form answers +
  8 page headings + 16 footer lines + 8 answer page groups + 8 lettered
  match rights + 8 golden-sentence translations with printed (Pagina n)
  reference + 1 model with printed Tekstmodel: prefix. Golden sentences
  8/8, reader letter and model essay spot-checked against print surface.
- Freeze added-CJK count corrected above: 3179 -> 3177 (measured;
  builder freeze-diff.log TOTAL and round-2 proofreader agree).
Not FINAL: fresh full independent proofread round still required (SOP §8).
