FINAL — 0 issues

# Independent proofread round 2 — 2027-w01 ja-it (VOL.11)

Full independent round per SOP §8 and brief-proofreader.md: all
visible text read page by page (Japanese core + Italian explanation
layer), all 150 answer keys/notes re-checked against questions and
articles, dates/weekdays re-verified with `date -d` (Asia/Tokyo:
Jan 4 Mon – Jan 11 Mon, Jan 16 Sat, 17 Sun, 23 Sat, 24 Sun — all
as printed), facts checked against trend-ja.md, 8 cards viewed
page by page, mechanical gates re-run by the proofreader. No files
modified except this report; run.py not run in the edition dir.

## Findings

None. Zero issues in the Italian layer (no German/Chinese
explanation remnants; furniture, exercise types, notes, glosses all
Italian; glossed Japanese terms all occur in the articles), zero
in the frozen Japanese core, zero answer-key errors (incl. chart
7+2+1=10, names 8+2=10, 52+52=104; numbering 1–150 continuous,
page/level badges correct), zero visual defects (no overflow,
overlap, footer intrusion; 4 CC0 photos with credits match
captions: Tokyo Tower P1, osechi P2, Kiyomizu P3, microphone P8).

## Adjudicated items (per coordinator rulings, not defects)

- 7 TO-FILL bridges present, marked, byte-identical to core, no
  answer depends on them: P1 大発会 share prices; P3 二十歳のつどい
  scenes; P3 紅白 result; P4 春高 men's/women's champions; P4 花園
  champion; P4 大学ラグビー champion; P4 箱根 overall winner.
- freeze diff --strict-cjk added CJK = 8 × U+3000 + 節/目/範/囲/齢
  ×1 each (節目/範囲/成年年齢 cited in P8 notes) — legal per ruling;
  no other added kanji/kana. Latin added 416 strings.
- CJK-subset print PDF size (739,614 B) recorded in KIT, not a defect.

## Promises (W53 → VOL.11, ja)

仕事始め Mon Jan 4 lead — delivered P1/P2. Reader letter + best P8
『私の今年の漢字』: no real letter arrived; P7 prints a disclosed
editorial example and defers both to VOL.12, theme kept — as
required, nothing fabricated. 紅白/箱根 results carried as marked
TO-FILL bridges.

## Mechanical gates (re-run by proofreader)

- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 35 titles, 497 body lines, 0 DEFECT.
- spill_sweep: 0 SPILL (122 OBSERVE).
- p8.py compare --total 150: CLEAN, 150/150 noted both sides,
  keydiff [36, 137, 138, 139, 140] only (translation keys + #36
  thousands separator 4.000, expected).
- freeze.py diff --strict-cjk: added CJK exactly as adjudicated
  above (rc=1 from the strict flag on those legal additions).
- ja-core-checks: kinsoku 0, golden PHRASE=1 each (8), TO-FILL=7,
  VOL.11=10, VOL.10=0.
- pdftotext print = web, byte-identical, 53,131 B each (>0);
  both PDFs 8 pages.
- pdffonts print+web: Noto Serif/Sans CJK JP faces + Newsreader +
  UnifrakturMaguntia only, no SC face (no wrong-glyph forms seen
  on the cards).

## SHA-256 re-verification (all match KIT and dispatch)

- Core ja text `1848326c40886be3561bbbfce7aaac926a919a437b09ba22e19cbae69d8cc804` ✓
- `2027-w01-ja-it.text.md` 39,330 B
  `ea2b8c33bcb8e69d3c5cea82909aa57018ce480bc95e67866e1677f5b3b9e850` ✓
- `Lucerna-VOL11-ja-it.pdf` 739,614 B
  `3a79fe89ac89ed445bc771b297b3f5e1fa0662d6f387554be35879c966157d34` ✓
- `Lucerna-VOL11-ja-it.web.pdf` 1,395,515 B
  `cbc92a345fc15edd42cd1b4db28a4719b99416ee6c7d80778d77edc1e5ca9f05` ✓
- `ABSTRACT.txt` 536 B
  `ef56fc199836f4b48b86f027a824105a0b90d75294c84c26de500db23aa9ab76` ✓
  (Italian single line, no ASCII double quotes, facts match issue.)
