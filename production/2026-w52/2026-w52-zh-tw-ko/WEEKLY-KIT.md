# WEEKLY-KIT — W52 zh-tw-ko (VOL.9, 2026-12-21–2026-12-27)

## Spec

- Target: Traditional Chinese (`zh-tw`), Taiwan/Hong Kong ecosystem;
  explanation layer natively in Korean (glosses, answer notes,
  ABSTRACT). Core Traditional Chinese frozen from `core-zh-tw` FINAL;
  no Simplified conversion, no Simplified residue (checks.py
  SIMP_ONLY_HITS [] on TC-face nodes).
- 8 pages, 150 exercises (10/18/18/18/18/18/12/38; A2 44 / B1 74 /
  B2 32), keys from registry. P8 min font 9.75 pt (PyMuPDF).
- Dual CJK layering (Method C markers): core on Noto Serif/Sans CJK
  TC, Korean reader layer on Noto Sans CJK KR. pdffonts print+web:
  TC + KR faces only, no SC/JP face.
- Facts carried from core: solstice Dec 22 tangyuan; Taiwan Dec 25
  Constitution Day and Hong Kong Dec 25 Christmas + Dec 27 public
  holiday form the Dec 25–27 three-day break in both places (not
  Dec 26); Christmasland closes Dec 27, 4.8M visits (인次/회, not
  people) by Dec 4; marathon full 9,000 / half 19,000 / about
  28,000; HBL girls end Dec 27 (last day, not a final).

## TO-FILL

19 markers, verbatim parity with core (joined SVG text nodes):
2026-12-20 x8, 2026-12-21 x2, 2026-12-26 x3, 2026-12-27 x6;
per page P2 x2, P3 x1, P4 x13, P5 x3. None invented, none dropped.

## Build reproduction

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Render only under render lock + memory gate (available ≥500 MB).

```bash
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-tw-ko
PY=/home/hatch/workspace/weekly-git/tools/venv/bin/python
$PY run.py                 # TOTAL 150, zero overflow warnings
$PY checks.py
$PY /home/hatch/workspace/weekly-git/tools/occlusion_audit.py svg
$PY /home/hatch/workspace/weekly-git/tools/boxtitle_check.py .
$PY /home/hatch/workspace/weekly-git/tools/spill_sweep.py .
$PY /home/hatch/workspace/weekly-git/tools/p8.py compare --core-p8 /home/hatch/workspace/weekly-git/production/2026-w52/core-zh-tw/svg/p8-test.svg --edition-p8 svg/p8-test.svg --total 150
$PY /home/hatch/workspace/weekly-git/tools/freeze.py diff --core-svg /home/hatch/workspace/weekly-git/production/2026-w52/core-zh-tw/svg --edition-svg svg
$PY export_zhtw_textmd.py svg 2026-w52-zh-tw-ko.text.md "Lucerna — 번체 중국어 주간지 VOL.9: 동지 탕위안·크리스마스 연휴·두 돔 콘서트"
# claim render lock, then:
$PY render.py              # cards/*.png + Lucerna-VOL9-zh-tw-ko.pdf (raw)
$PY /home/hatch/workspace/weekly-git/tools/webpdf.py svg <scratch>/web-raw.pdf
# release lock, then:
$PY /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-jpeg.pdf
$PY /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL9-zh-tw-ko.pdf
$PY /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 85 <scratch>/web-raw.pdf <scratch>/web-jpeg85.pdf
$PY /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/web-jpeg85.pdf Lucerna-VOL9-zh-tw-ko-web.pdf
```

## Measurements (round2 fix rebuild, 2026-12-15)

- Gates: run.py TOTAL 150 zero FLOW OVERFLOW / HEAD TOO WIDE;
  checks PASS (8 golden phrases x2, SIMP_ONLY_HITS [], chart
  geometry exact); occlusion_audit 0 flags (positive control
  fired); boxtitle 77 titles 0 DEFECT / 0 OBSERVE / 0 marginal;
  spill_sweep 0 SPILL (244 OBSERVE); p8 compare CLEAN 150/150,
  missing=[] extra=0 uncertain=[] keydiff=[]; freeze diff added
  CJK 4,335 chars, all Hangul syllables, added Han = 0 (removed
  Han only English-gloss/furniture Han).
- PDFs: 8 pages, 1462.5 x 2025 pts. pdftotext -layout print vs
  web byte-identical, 97,916 bytes each. Slimming: print raw
  8,612,139 -> JPEG q80 6,382,847 -> font_dedup 1,156,966 B.
  Web raw 2,331,232 -> JPEG q85 1,856,912 -> font_dedup
  931,396 B (q85 kept per brief, recorded here).
- 8 cards viewed page by page: badges/footers clear of images
  and box right edges, no overflow/overlap/footer intrusion;
  P7 readers'-corner disclosure intact, VOL.10 unbroken.
- SHA-256 / bytes:
  - `2026-w52-zh-tw-ko.text.md` e09c1b2359c3e43ef520ff35185cab627d38b660fa80453fb7aa4c9bb7d40942, 56,979 B
  - `Lucerna-VOL9-zh-tw-ko.pdf` ed9dba92ed97c8454e1186471252f7619248cd4c6794594460858472edf75dd2, 1,156,966 B
  - `Lucerna-VOL9-zh-tw-ko-web.pdf` fc09b8f3b1285311b8b17a635a6579538134e8225a35db8adeac7bef1d6742ac, 931,396 B
  - `ABSTRACT.txt` c4b84d3b5cb47453b68bca163cacd884edc821d52e26a340855afc3f62a1b128, 559 B
- Note: `Lucerna-VOL9.pdf` / `Lucerna-VOL9-web.pdf` in this
  directory are stale byte-identical copies of the core English
  PDFs left by the predecessor; the final Korean PDFs are the
  `-zh-tw-ko` files above. Not deleted (brief: delete nothing);
  coordinator to disregard/remove at insert.

## Proofread record

Builder self-check rounds in `proofread-round1.md` (incl.
takeover fixes). Independent round2 NOT FINAL (10 items);
all 10 fixed in `FIX-LOG-round2.md`, rebuilt and re-gated.
Not self-certified FINAL; fresh independent proofread to be
assigned by coordinator. Not inserted, not committed, not
pushed.
