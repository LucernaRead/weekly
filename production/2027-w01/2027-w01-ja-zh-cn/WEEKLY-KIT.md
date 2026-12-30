# WEEKLY-KIT — 2027-w01-ja-zh-cn (VOL.11)

Edition: Japanese target × Simplified Chinese reader, issue
2027-01-04–01-10, VOL.11, 8 pages, A2–B2, 150 exercises
(A2 48 / B1 75 / B2 27; per page 10/18/18/18/18/18/12/38).
Builder self-proofread round 1 complete (`proofread-round1.md`);
**not FINAL** — independent proofread required (SOP §8), and the
7 by-design TO-FILL bridges are pending the post-event fill.
No insert, no commit, no push, index.json untouched.

## Source / core verification

Core `/home/hatch/workspace/weekly-git/production/2027-w01/core-ja/`
is itself the Japanese-text + Simplified-Chinese-explanation form
(core KIT; independent round 3 zero new findings, NOT FINAL only
for TO-FILL). Core four SHA recomputed before and after, unchanged:
text 38,971 B `1848326c40886be3561bbbfce7aaac926a919a437b09ba22e19cbae69d8cc804`;
print 925,848 B `9f836cfc347a24a26abe0c82609ad0a4d86085a3a55113f88bfd2ec8574752f9`;
web 1,777,119 B `cc4471b80807503d563a77c7ce00c5a4d5a10f85e5aa5b59f3338155dc229d2d`;
ABSTRACT 313 B `ee445ebe64802e72a503d0bca20caea51dfe8af8aa488d13414975f9e1e13384`.

This edition copies the core sources/assets byte-identically
(content*.py, bslib4.py, svglib.py, run.py, dump_reg.py, textmd.py,
ja-core-checks.py, assets/, ABSTRACT.txt); the only source change
is `render.py` BASE repointed to this edition dir and print name
`Lucerna-VOL11-ja-zh-cn.pdf` (W53 ja-zh-cn naming convention),
patched by exec Python replace with count assertions. The
explanation layer is already native Simplified Chinese (every
vocab entry carries a Chinese gloss; zh-tw not consulted), so no
translation map was needed; all 8 rebuilt SVGs are byte-identical
to the core SVGs. Masthead pairing visible: top line
「毎週、日本語で　每周一期　日本人が読んでいる日本語を読む」,
「日本語版　VOL.11」, footer every page
「Lucerna　日语周报 VOL.11　LUCERNA JAPANESE WEEKLY」, page line
「第N版／共8版」. Headline `仕事始めの月曜、街が動き出す`;
excerpt first sentence `1月4日（月よう日）は、仕事始めです。`

## Contents / TO-FILL (same as core)

P1 仕事始め lead + 二十歳のつどい; P2 life （大発会/初市/小寒/七草）;
P3 二十歳のつどい + 十日戎； P4 春高バレー/花園/高校サッカー/
大学ラグビー； P5 二十歳 + 共通テスト； P6 十八歳で大人、二十歳で
祝う (10-municipality chart, scope labelled); P7 language focus,
error clinic, golden phrases, VOL.12 preview; P8 test + 150
answers with Chinese notes. Trend/facts: core KIT +
`hidden_files/w01/trend-ja.md`; images CC0, `assets/CREDITS.md`.

TO-FILL 7 carried verbatim, none filled, no answer depends on
them: P1 大発会 day movement (after Jan 4); P3 二十歳のつどい
scenes (after Jan 10–11); P3 紅白 result (after Dec 31);
P4 春高バレー champions (after Jan 10); P4 花園 champion
(after Jan 7); P4 大学ラグビー champion (after Jan 10);
P4 箱根駅伝 winner (after Jan 3). Grep: text.md 7,
pdftotext print 7, web 7.

## Build reproduction

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-ja-zh-cn/`
(build copy, run/gate/render logs, reg.tsv, raw PDFs, qc/).
Python `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Build in scratch copy, not the edition dir.

1. `run.py` → 8 SVG, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO
   WIDE / BOX TITLE TOO WIDE / OPTION TOO WIDE warnings.
2. `dump_reg.py reg.tsv` (151 lines, notes nonempty 150/150);
   `textmd.py . 2027-w01-ja-zh-cn 2027-w01-ja-zh-cn.text.md
   "Lucerna 日语周报 VOL.11 — 仕事始めの月曜、街が動き出す・二十歳のつどい・七草"`
   (byte-identical to core text.md).
3. Render under atomic lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d`
   (mkdir + owner.txt verified own, MemAvailable 3,170 MB at
   claim / 2,558 MB before webpdf, ≥500 MB gate, foreground 5 s
   polling, only own lock released): `render.py` → cards
   1950×2700 (4× supersampled, D2 fix) + raw print PDF;
   `tools/webpdf.py svg <scratch>/web-raw.pdf`.
4. Print: `tools/jpeg_passthrough.py <scratch>/print-raw.pdf
   <build> <scratch>/print-jpeg.pdf` then `tools/font_dedup.py
   <scratch>/print-jpeg.pdf Lucerna-VOL11-ja-zh-cn.pdf`.
5. Web: `tools/flate_to_jpeg.py <scratch>/web-raw.pdf
   Lucerna-VOL11-ja-zh-cn-web.pdf --quality 80`.

## Measurements / gates

- freeze.py baseline: 8/8 SVGs byte-identical, core unchanged.
- freeze.py diff --strict-cjk: +0/−0 strings every page, added
  CJK 0, added Latin 0.
- p8.py compare --total 150: CLEAN, 150/150 noted both sides,
  missing=[] extra_count=0 keydiff=[].
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 35 titles, 544 body lines, 0 DEFECT.
- spill_sweep: 35 boxes, 0 SPILL (148 OBSERVE).
- ja-core-checks: golden PHRASE=1 each (8), kinsoku [],
  TO-FILL=7, VOL.11=10, VOL.10=0.
- PDFs 8 pages both, 1462.5×2025 pt; pdftotext print = web
  byte-identical, 51,575 B each (>0).
- Web flate q80 render diff (72 dpi grey mean abs): mean
  0.000069, max page 0.000322 (≤0.0005); text layer unchanged.
- pdffonts print+web: Noto Sans/Serif CJK JP + SC faces embedded
  (dual-layer SC+JP), no TC/KR face.
- P8 answer max baseline y=2514.92 (true SVG text y, footer
  excluded, identical SVG geometry to core), answer minimum
  font size 13.3 px.
- Dates/weekdays verified `TZ=Asia/Tokyo date -d` (Jan 4 Mon,
  5 Tue, 6 Wed, 7 Thu, 9 Sat, 10 Sun, 11 Mon, 16 Sat, 17 Sun).
- All 8 cards viewed: no overflow, overlap, footer intrusion,
  tofu or caption mismatch; badge/footer pairing visible;
  Chinese glosses on vocab entries throughout.
- ABSTRACT.txt: Simplified Chinese single line, no ASCII double
  quotes, VOL.11 / A2至B2 / 练习150题 present.

## Deliverables SHA-256

- `2027-w01-ja-zh-cn.text.md` 38,971 B
  `1848326c40886be3561bbbfce7aaac926a919a437b09ba22e19cbae69d8cc804`
- `Lucerna-VOL11-ja-zh-cn.pdf` 925,848 B
  `085ba2375b2199042f53325413b9ce8b9171e9e65ccb0e8e87390b95f2225298`
- `Lucerna-VOL11-ja-zh-cn-web.pdf` 1,777,114 B
  `9b3c97cbf652ee39bd361fe59dbae3c488b7f632514e78bcab77fea98d0ec591`
- `ABSTRACT.txt` 313 B
  `ee445ebe64802e72a503d0bca20caea51dfe8af8aa488d13414975f9e1e13384`
