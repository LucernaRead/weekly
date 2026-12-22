# WEEKLY-KIT — W53 zh-tw-fr (VOL.10, 2026-12-28–2027-01-03)

## Spec

- Target: Traditional Chinese (`zh-tw`), reader language French (`fr`).
  Fan-out of core-zh-tw (independent FINAL, proofread round 4); core
  layer frozen verbatim (TC face, no Simplified residue), explanation
  layer rewritten natively in French. Matching/cloze stems stay frozen
  Traditional Chinese; only the French notes translate. No
  Simplified↔Traditional conversion.
- Headline: 「一個午夜，兩座城市，三天連假」 (as core).
- 8 pages: P1 front / P2 life / P3 culture / P4 sport / P5 youth /
  P6 deep read + chart / P7 language focus / P8 assessment + keys.
- 150 exercises, continuous 1–150, keys from registry. By page:
  10/18/18/18/18/18/12/38. By level: A2 44 / B1 74 / B2 32. By type:
  單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1. MCQ key
  balance A 27 / B 29 / C 23. P8 writing model 136 chars (120–180).
- CJK font layering: Noto Serif/Sans CJK TC faces for the core layer,
  Newsreader for the French layer; pdffonts verified
  (NotoSerifCJKtc / NotoSansCJKtc in print, LucernaNoto*TC subsets in
  web; no SC/JP face; all embedded/subset/unicode). Han characters
  appear only in the Chinese core text and frozen quotations; the
  French layer carries no Han residue.
- Furniture (tables.py `furniture fr --target zh-tw --week 2026-w53`
  checked; W52 zh-tw-fr shipped structure): P1 subline
  繁體中文正文　法語講解　Texte en chinois traditionnel, notes en
  français; footer Lucerna　繁體中文週報 VOL.10　繁體中文正文　法語講解;
  page line `Page {n} sur 8`; gloss prefix `Notes｜` (W52 precedent);
  P8 separators `— Page {n} —`; instruction labels Compléter /
  Associer / Écriture.
- French decisions: tu address throughout; dates "31 déc." /
  "1er janv.", times "20 h 27", thousands with space "30 900 NT$",
  decimal comma "4,745 %", "Nouveau Taipei" for 新北， pinyin kept in
  word notes; 本薪 = "base" in the payslip gloss vs 最低工資 =
  "salaire minimum" (基本工資 = "salaire de base"); photo-credit
  source qualifiers kept (file photo / archive wording in the TC
  captions untouched, credit line in French); writing key label
  translated "(tâche ouverte, modèle ci-dessous)" — p8 compare still
  keydiff=[].
- zh-tw excerpt seed (donor zh-tw-de frontmatter, verbatim, publisher
  use, exercises=150):
  「12月31日星期四午夜，台北101放360秒煙火，香港維港放15分鐘。一個午夜，兩座城市用兩種煙火迎接2027年；倒數結束，台灣和香港一起放三天連假。」

## Core four SHA (recomputed at start and end, match core KIT)

- `2026-w53-zh-tw-en.text.md` c9fc505a4c7303d3599d828a5f2ef2307297a435b465e65ce39e65f1a599fea8, 48,810 B
- `Lucerna-VOL10.pdf` ff50ce7906e163a23c01415dcf8ee6d4ae875179d2c8eba3bcc2e2ff564f680a, 1,193,368 B
- `Lucerna-VOL10-web.pdf` 778530007bce05ddeaee061ce3b11fdbb491359927cae93bbc1d1a3304fcb43e, 957,561 B
- `ABSTRACT.txt` c087605bec285e5a7542188d95471aba0b1f78a67ef43cc9d9c52422285f691b, 494 B

## Contents

Identical to core-zh-tw (see its KIT for the full contents, trend and
fact sources, image licences and promise fulfilment). Explanation
layer (glosses, furniture, captions, answer notes, ABSTRACT) in
French; conventions in SYNC-LOG.md.

## TO-FILL (literal `[TO-FILL YYYY-MM-DD]` markers; never invented)

24 markers in print, exactly as core (SVG count 24 = core 24):
P1×2, P2×2, P3×1 (`[TO-FILL 2027-01-01]`); P4×13
(`[TO-FILL 2027-01-03]` weekend scores, `[TO-FILL 2026-12-27]` W52
follow-ups); P5×6 (`[TO-FILL 2027-01-01]` awards winners,
`[TO-FILL 2027-01-03]` film figures). Items as core KIT list 1–6,
same order, none pre-filled.

## Exceptions

- freeze.py diff --strict-cjk reports 18 added CJK chars, all 法/語：
  furniture 法語講解 in the 8 page footers + P1 subline, replacing
  core 英文講解 (reader-language name in target script). Removed CJK
  is only that furniture plus footer 第/版/共 (→ Page N sur 8). No
  core text added, removed or altered; adjudicated acceptable, not a
  freeze breach (same class as shipped zh-tw-de/zh-tw-it).
- Print PDF >1 MB on CJK font subsets, as core/W52.

## Build reproduction

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Render under render lock + memory gate (available ≥500 MB) only;
scratch = `hidden_files/w53/scratch-fanout-zh-tw-fr/` (pairs.py +
apply_map.py + map.json, gate logs, qc/ crops).

```bash
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-tw-fr
PY=/home/hatch/workspace/weekly-git/tools/venv/bin/python
$PY run.py                 # content*.py -> svg/, TOTAL 150, zero warnings
$PY checks.py              # quotes 2x, simplified scan, chart geometry
$PY dump_reg.py > reg.json
$PY /home/hatch/workspace/weekly-git/tools/freeze.py baseline --build ../core-zh-tw --core-svg ../core-zh-tw/svg --out <scratch>/freeze-audit
$PY /home/hatch/workspace/weekly-git/tools/freeze.py diff --core-svg ../core-zh-tw/svg --edition-svg svg --strict-cjk
$PY /home/hatch/workspace/weekly-git/tools/p8.py compare --core-p8 ../core-zh-tw/svg/p8-test.svg --edition-p8 svg/p8-test.svg --total 150
$PY /home/hatch/workspace/weekly-git/tools/occlusion_audit.py svg
$PY /home/hatch/workspace/weekly-git/tools/boxtitle_check.py .
$PY /home/hatch/workspace/weekly-git/tools/spill_sweep.py .
$PY /home/hatch/workspace/weekly-git/tools/style_check.py Lucerna-VOL10-zh-tw-fr.pdf svg
$PY /home/hatch/workspace/weekly-git/tools/pdf_edge_scan.py .
# claim render lock (atomic mkdir + owner.txt, memory gate), then:
$PY render.py              # cards/*.png + Lucerna-VOL10-zh-tw-fr.pdf (raw print)
cp Lucerna-VOL10-zh-tw-fr.pdf <scratch>/print-raw.pdf
$PY /home/hatch/workspace/weekly-git/tools/webpdf.py svg <scratch>/web-raw.pdf
# release own lock, then JPEG passthrough + font dedup (print AND web):
$PY /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-jpeg.pdf
$PY /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL10-zh-tw-fr.pdf
$PY /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf <scratch>/web-jpeg.pdf
$PY /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/web-jpeg.pdf Lucerna-VOL10-zh-tw-fr-web.pdf
$PY export_zhtw_textmd.py svg 2026-w53-zh-tw-fr.text.md "Lucerna — Hebdomadaire en chinois traditionnel, VOL.10"
```

## Measurements

- Gates: run.py TOTAL 150 zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE; checks.py PASS (8 quotes exactly 2x, SIMP_ONLY_HITS [],
  chart geometry exact); freeze baseline 8/8 byte-identical, diff
  added CJK = 法語 furniture only (exception above); p8 compare
  CLEAN 150/150 keydiff=[]; occlusion 0 flags (positive control
  fired); boxtitle 46 titles 0 DEFECT / 0 OBSERVE / 0 marginal;
  spill 0 SPILL (143 OBSERVE); style_check rc=0, badges 138 no
  mismatch; pdf_edge_scan 8 pages 0 TOUCH / 0 NEAR.
- PDFs: 8 pages, 1462.5×2025 pts. pdftotext -layout print = web =
  raw stages byte-identical, 108,119 B each. Slimming: print raw
  7,049,279 B → JPEG q80 4,665,137 B → final below; web raw
  2,161,774 B → JPEG q80 1,638,360 B → final below. Render diff vs
  raw (72 dpi grey mean abs): print mean 0.000051 max 0.000145;
  web mean 0.000057 max 0.000106 (gate ≤0.0005).
- P8 answer minimum 13.0 px = 9.75 pt; last answer baseline
  y=2542.16 (footer band 2580, margin 37.84 px, SVG text nodes).
- `.text.md` internal-semantics grep = 0 (no standalone serif/sans,
  colour values, font names, build-log fragments); exercise stems,
  golden-quote sources (p. 1–6) and `## Page N` headings complete.
- Dates/weekdays verified `date -d` Asia/Taipei (Dec 25 Fri,
  Dec 28 Mon, Dec 30 Wed, Dec 31 Thu, Jan 1 Fri, Jan 2 Sat,
  Jan 3 Sun, Jan 5 Tue, Jan 22 Fri, Jan 24 Sun); arithmetic
  re-checked (999-360=639, 13:14=794 s, 30,900-29,500=1,400,
  30,900-20,008=10,892, 1,400/29,500=4.745%, 360 s=6 min,
  106 min=1 h 46, 10-3=7, Dec 28→Jan 22=25 days).
- 8 cards viewed page by page; no overflow/overlap/footer
  intrusion; captions match images (sunrise file photo, c.1920
  harbour archive, horse basketball, notes, old books).
- SHA-256 / bytes:
  - `2026-w53-zh-tw-fr.text.md` 8ad339ce43239681cd55ed11fa1997e86745b61acfc364dc31290ee35a7f5c19, 50,713 B
  - `Lucerna-VOL10-zh-tw-fr.pdf` d1a1a359c195edc731569e10188cad0d223285f9e7a984f0363527b7bb11c4d2, 1,196,572 B
  - `Lucerna-VOL10-zh-tw-fr-web.pdf` 6b819a198a3ef1ea94b0469a02f3525ae00646534601ce31ad7f22237fd91ee2, 960,770 B
  - `ABSTRACT.txt` 5ebe5a1a6973b1ed953a9d4c1aa51d07f7bd61054f1df7c2ba9e12fa5ba0b03c, 593 B

## Proofread record

Builder self-proofread round 1 complete (full French layer + all
150 keys/notes + dates/arithmetic + 8 cards), 1 finding fixed with
whole-issue re-render (P7 B1 head width); see
`proofread-round1.md`. Not self-certified FINAL; a fresh full
independent round is required before FINAL (SOP §8), after the
TO-FILL fill. No insert/commit/push performed.
