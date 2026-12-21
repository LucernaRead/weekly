# FIX-LOG round 3 — W53 ja-de (VOL.10)

Fix round for independent proofread round 2 (NOT FINAL, 3 findings).
Pre-fix four SHA verified identical to dispatch/KIT before touching
anything (text 37,386 B `3045dd52…`, print 735,845 B `091db87a…`,
web 1,369,181 B `648204e8…`, ABSTRACT 383 B `7e321129…`).

## Changes (explanation layer only; Japanese core frozen)

1. P8 German error (`content8.py:107`):
   `Schreibaufgabe (keine einzige Lösung);` →
   `Schreibaufgabe (keine einzige richtige Lösung);`
2. KIT freeze counts corrected to measured values (see gates):
   added CJK = 7 × U+3000 + 予/測 ×1 (was 6), Latin added 405
   (was 407).
3. P7 typography (`content7.py:76`):
   `Muster: Bitte … bis (spätestens) … .` →
   `Muster: Bitte … bis (spätestens) ….`

Source edits via exec Python replace script (count-asserted, 1 hit
each); no append_answers.py. text.md re-exported with textmd.py
(only the P7 line differs; the P8 bridge line is not part of the
text export, before or after).

## Rebuild

- `run.py`: TOTAL 150 (A2 48 / B1 75 / B2 27; pages
  10/18/18/18/18/18/12/38), zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE / OPTION TOO WIDE.
- Full re-render under atomic lock
  `/home/hatch/workspace/weekly-git/tools/render.lock.d`
  (mkdir claim after 237 tries, owner.txt verified own,
  MemAvailable 1,816 MB ≥ 500; before webpdf 1,931 MB; own lock
  released, no other lock touched): `render.py` → 8 cards
  1950×2700 + print raw; `tools/webpdf.py svg` → web raw.
- Print: `tools/jpeg_passthrough.py` + `tools/font_dedup.py` →
  735,851 B. Web: `tools/flate_to_jpeg.py --quality 80` →
  1,369,199 B.
- Cards P1–P6 byte-size identical to pre-fix (deterministic);
  P7/P8 changed as expected. P7/P8 cards visually inspected:
  new P8 line wraps cleanly in section H, P7 Muster line clean,
  no overflow/overlap/footer intrusion.

## Gates re-run (all)

- freeze.py diff --strict-cjk: added CJK = 7 × U+3000 (P1–P5/P7/P8
  +1 each, P6 net 0) + 予/測 ×1 (P8 note 143 citation of 予測);
  Latin added 405 (22/37/30/23/33/29/48/183). STRICT-CJK exit 1
  is the adjudicated furniture/citation additions only, same
  class as round 2.
- p8.py compare --total 150: CLEAN, 150/150 noted both sides,
  missing=[] extra=0 uncertain=[], keydiff=[137,138,139,140].
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 35 titles, 472 body lines, 0 DEFECT.
- spill_sweep: 35 boxes, 0 SPILL, 112 OBSERVE.
- ja-core-checks: kinsoku 0, golden PHRASE=1 each (8), TO-FILL=6,
  VOL.10=10, VOL.9=0.
- pdffonts print + web: Noto Serif/Sans CJK JP + Newsreader +
  UnifrakturMaguntia only, no SC face.
- pdftotext print vs web byte-identical, 50,267 B each (>0);
  both PDFs 8 pages, 1462.5×2025 pt.
- Dates/weekdays re-checked `date -d` Asia/Tokyo: Dec 28 Mon …
  Jan 11 Mon, all agree with print.

## New four SHA-256

- `2026-w53-ja-de.text.md` 37,385 B
  `538f850b8b541bda8fbde5f2ed18134b5cd514339fca34346ba6be8406ad1b9d`
- `Lucerna-VOL10-ja-de.pdf` 735,851 B
  `a69fe7dcf90ea464160c3abaf6424f0040c915bd7467446e5a0ce74f69c19646`
- `Lucerna-VOL10-ja-de.web.pdf` 1,369,199 B
  `20f3abb7d4ee5510ce65388a1b33164f49c31ad74733e8cb029d0aac8ee6d3f8`
- `ABSTRACT.txt` 383 B (unchanged)
  `7e321129c79589db54d09242f1e8d29fe52346eb6f18711be737724bb45e8af8`

WEEKLY-KIT.md updated with new sizes/SHA/counts and proofread
record. Not self-certified FINAL; no git, nothing published.
6 TO-FILL bridges unchanged, fill + fresh full independent
proofread still required before publication.
