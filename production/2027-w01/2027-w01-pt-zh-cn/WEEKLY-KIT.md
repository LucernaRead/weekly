# WEEKLY KIT — 2027-w01-pt-zh-cn (fan-out from core-pt, VOL.11), issue week 2027-01-04 – 2027-01-10

**Status:** built, rendered, all gates green; builder self-proofread round 1
complete (`proofread-round1.md`); **not final** — an independent
proofreading round follows. No insert, no commit, no push, no index.json.

Fan-out of core-pt (round-3 independent FINAL per core KIT). Only the
explanation layer was translated to Simplified Chinese, written natively;
all Portuguese target content (articles, headlines, stems, options, keys,
facts, model text, 14 TO-FILL placeholders) is unchanged — registry check:
page/level/key 150/150 identical except Q150 key (Texto modelo acima ->
范文见上, printed note only); all 150 notes translated. Reference editions:
2027-w01-pt-en (scope/build), 2026-w53-pt-zh-cn (zh-cn furniture/badge/
译注｜ prefix). Simplified/Traditional independent; zh-tw not consulted;
traditional-sample character scan 0. Trend: core `hidden_files/w01/trend-pt.md`;
weekdays `date -d` Mon 2027-01-04 … Sun 2027-01-10, 11 Mon, 18 Mon,
1 Feb Mon, 19 Mar Fri.

## Core reference (recomputed read-only, matches dispatch)
- text `2027-w01-pt-pt.text.md` 50,685 B · `4cbf72c8a973addb6939018d2a0f506623b87ab11188a99a2b562dc56597f71d`
- print `A-Lucerna-VOL11.pdf` 686,802 B · `e8bfd112f87f5a9dbe1fc58533572ec46da63e26f56045adb68b8086aa6ef150`
- web `2027-w01-pt-pt.web.pdf` 356,901 B · `83ddf9c547d16491ef0d706ce1f511cf0002072e2ffca27bb72957614f29da86`
- ABSTRACT 446 B · `424b01513088e90c2ab5f167f46efabd2d00b66aee11dcff753dc0e39a36c3e5`

## Spec
- SOP §1.1: 1950×2700, Newsreader (Latin) + Noto Sans/Serif CJK SC
  (explanation layer; svglib `_D5_READER=cjk`, SC faces), UnifrakturMaguntia
  masthead `A Lucerna`. pdffonts print+web: SC only, no TC/JP/KR face.
- Badge P1 visible: 正文葡萄牙语　讲解简体中文 — 面向简体中文读者的葡萄牙语周报;
  footer every page: A Lucerna　葡萄牙语周报 VOL.11　正文葡萄牙语　讲解简体中文;
  page line 第{n}版／共8版; gloss prefix 译注｜ (5, as core).
- 8 pages, exercises as core (P1 1–10 … P8 113–150; A2 47 / B1 72 / B2 31;
  model text 80 words). Images: same 6 PD/CC0 files, Chinese captions,
  credit lines unchanged. Every gloss/vocab entry carries a Chinese gloss.

## Translation scope
- Chinese: masthead furniture, footer/page line, 译注｜ gloss definitions
  (25 items P2–P6 + P1 bridge), instruction bridges/labels, type names
  (完成句子/单选/词汇配对/造句/改写句子/判断/写作), three P7 bridges,
  word-of-the-week definitions, And-you prompts (P2–P5), photo captions,
  reader-letter label + disclosure, answers head, all 150 answer notes,
  ABSTRACT.txt.
- Portuguese unchanged: articles, headlines, section/box heads, stems/options,
  matching definitions, keys (149/150; Q150 note key zh), fact boxes (2
  note-string collisions reverted), error clinic, example letter, quotes,
  next-week preview, model text, 14 TO-FILL.
- Map: 193 entries / 430 replacements (scratch map.json via gen_map.py,
  two-phase apply_map.py count-verified, whole-quoted-string scoped).

## Build / repro commands
Edition: `/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-pt-zh-cn`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-pt-zh-cn`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Build in scratch copy `build/` (not in edition dir); products copied back.
```
python <scratch>/gen_map.py && python <scratch>/apply_map.py
cd <scratch>/build && python run.py        # TOTAL 150, zero warnings
python <scratch>/export_text.py            # text.md from SVG
sh <scratch>/render_driver.sh              # lock+avail>=500MB foreground poll
python tools/font_dedup.py <print-q80> A-Lucerna-VOL11.pdf
python tools/freeze.py baseline --build <scratch>/build --core-svg <scratch>/build/svg
python tools/freeze.py diff --core-svg <core-pt>/svg --edition-svg <scratch>/build/svg
python tools/p8.py compare --core-p8 <core-pt>/svg/p8-avaliacao.svg --edition-p8 <scratch>/build/svg/p8-avaliacao.svg --total 150
python tools/occlusion_audit.py <scratch>/build/svg --core <core-pt>/svg
python tools/boxtitle_check.py <scratch>/build; python tools/spill_sweep.py <scratch>/build
```
Render lock claimed atomically 2026-12-28T20:14:01Z (owner.txt verified own,
MemAvailable 2,962 MB, 1 s foreground polling); released by owner.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE; P8-keys y=2299/2560,
  P8 min answer font 10.12 pt, max P8 bbox bottom 1971.7 pt (footer clear).
- freeze baseline 8/8 byte-identical, core integrity unchanged; freeze diff:
  added CJK 2,843 chars = Chinese explanation layer; removed long lines only
  the P1 caption (translated); added Latin strings are re-wrapped keys/terms.
- p8 compare: CLEAN, 150/150, missing=[] extra=0 keydiff=[].
- occlusion_audit: 0 flags (selftest 6/6 planted), NEW vs core 0.
  boxtitle_check: 20 titles, 0 DEFECT. spill_sweep: 31 boxes, 0 SPILL.
- pdftotext print = web = 49,735 B, byte-identical; TO-FILL 14 in text.md
  and print text. Render mean-abs-diff (72 dpi grey) worst page: print
  q80+font_dedup 0.000160, web q80 0.000244, both ≤0.0005.
- 8 cards viewed (+ P1 top / P8 answers crops): badge visible, no overflow/
  overlap/footer intrusion/tofu; gloss entries all carry Chinese glosses.
- text `2027-w01-pt-zh-cn.text.md` 49,256 B · `0dae9ddd90c5a5066ffe488371c052ec96f8b6b7d767044d8c9ddc5c5c8a3e4b`
- print `A-Lucerna-VOL11.pdf` 897,772 B · `a60eb35073e824bfd13d40ffd7adb77890a6096a64aeff45c867253c22eb0306`
- web `2027-w01-pt-zh-cn.web.pdf` 708,781 B · `9eda9f80d1f28b620f4417d0f2263d0a4f9156915cc973be788ac3b7c2f662d9`
- ABSTRACT.txt 456 B Simplified Chinese single line, no ASCII double quotes ·
  `c3d027248ae3f68547ac08163e8331bb5915d3102837ae4730056d7e6bd35854`

## TO-FILL (14, verbatim from core; fill at close)
P1: window closing date 1 vs 6 Feb; Benfica×Sporting derby 29 Dec;
São Silvestre champions 31 Dec; Mega da Virada numbers 1 Jan.
P3: Cantar os Reis de Ovar times 3/5/6 Jan.
P4: League Cup semi results 5/6 Jan; first official signings;
Copinha group qualifiers; 29/31 Dec + 2/3 Jan results;
Intercontinental final + December Liga Portugal; P4 note summary.
P5: Glass House cities + Big Day names 8 Jan.
P6: inauguration ceremony time 5 Jan; Mega numbers/winners/prize.

## FIX-LOG
- 2026-12-28 round2 kinsoku fix (6 line-start CJK punctuation, explanation
  layer only; core pt text 4cbf72c8…f71d unchanged, TO-FILL 14 kept):
  P3 gloss presépio 耶稣诞生场景模型。->耶稣诞生模型。; P3 caption
  巴西的一支三王节庆典乐队->巴西三王节庆典乐队; P7 B1 bridge
  带日期的过去用->过去带日期用; P7 B2 bridge «quem»之后用->«quem»后用
  (both colons now line-end); P8 H bridge 没有唯一答案->无唯一答案.
  Full-book kinsoku scan (left-edge + same-baseline predecessor):
  old SVG 6 hits = the reported 6, new SVG 0. Rebuilt in scratch
  scratch-fix-pt-zh-cn-r2, render lock claimed/released by owner,
  font_dedup on print. Gates rerun: TOTAL 150 zero warnings; freeze
  baseline 8/8 identical, diff added CJK 2,843; p8 CLEAN 150/150
  missing=[] extra=0 keydiff=[]; occlusion 0 flags NEW 0; boxtitle
  20 titles 0 DEFECT; spill 31 boxes 0 SPILL; pdftotext print=web=
  49,735 B byte-identical, TO-FILL 14; pdffonts print+web SC only,
  8 pages each; 8 cards + P3/P7/P8 crops viewed, fixes clean.
  Not final: independent proofreading round follows. No insert/commit.
