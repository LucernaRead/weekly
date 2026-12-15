FINAL

# Proofread round 2 (independent) — W52 ja-de VOL.9

Independent proofreader (fresh, sceptical), 2026-12-14. Full round,
zero findings. Read-only except this report; no insert/commit/push;
`/home/hatch/workspace/weekly-direct` not touched beyond reading
SOP.md as dispatched. Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-proof-ja-de-r2/`.

## SHA re-verification (all match dispatch/KIT)

Core (`/home/hatch/workspace/weekly-git/production/2026-w52/core-ja/`):
text `2350bdcd0d3aa54d62913e34a9150b75a0d6d4b07fa8a289d05dedca8e7aa81c`
38,325 B; print
`26867896ba1cbe5fbf8a0ebc583ac11838c712b0cf0c7c6c3916e5dca46b8bf2`
916,947 B; web
`74f12d2b6470b1806214cad2eec2482df1b70fbe3bceaa2da9f18bb1a4c8736d`
1,732,763 B; ABSTRACT
`6552c7689405203926f2ff3e0e9648a0593b07e67f5855da3c39225191a63b87` 357 B.

Edition: text
`a057f0b6a50aec7e6447a804de70f6eeca7e9dd7fae43e5ddd7c00c17ecf0402`
38,672 B; print
`61508e6fcc738804b55ec107ffbddef23182f8dd5f41043964310cf56fc9d7ee`
708,946 B; web
`22655571f743d53acb992c7ff0464533de359129109fefc661c13ef25532742c`
1,354,114 B; ABSTRACT
`bd68518e8c8acbb0aee4be278e4edde44a1cfbff657d2b2a76e946fbe6075d35` 471 B.

## Scope covered

- SOP.md and brief-proofreader.md read in full; WEEKLY-KIT.md,
  proofread-round1.md, SYNC-LOG.md, trend-ja.md read.
- `2026-w52-ja-de.text.md` read in full (P1–P8) and diffed against
  core text.md: 50 changed lines, every one explanation/furniture
  (title, glosses, band subtitles, clinic/frame/reader notes, P7
  sentence translations, P8 band). No Japanese core sentence changed.
- Source diff core vs edition (`content12/34/56/7/8.py`, `bslib4.py`,
  `svglib.py`) read line by line: only reader-layer strings, exercise
  type names, furniture (footer/page line/`Anm. — `) and the SC-face
  routing disabled (`if False and …` in both serif/sans branches).
  Japanese stems, keys and TO-FILL strings untouched.
- All 8 rendered cards visually inspected page by page (overflow,
  overlap, footer intrusion, images/captions/credits, German layer).
  Photos match captions; credits CC0 (Kelly Sikkema, Ocdp,
  HAGAT hOMSZE, Syced) as in assets/CREDITS.md.
- All 150 answers re-checked item by item against stems, articles
  and the P6 chart (P8 layout extraction + registry dump from a
  scratch build copy). Numbering 1–150 continuous; levels
  A2 48 / B1 75 / B2 27; pages 10/18/18/18/18/18/12/38; types
  Ausfüllen 50, Auswahl 51, Zuordnen 12, Satz bilden 8,
  Richtig/Falsch 11, Lückentext 13, Übersetzen 4, Schreiben 1.
  Matching sets 25–28 (c/a/b/d), 43–46 (c/b/a/d), 141–144
  (d/c/a/b) verified against printed options. Arithmetic verified:
  45,473/218,570 = 20.8 %, 45,473/17,076 ≈ 2.7×, 193.8億 =
  19,38 Mrd., 1,328万 = 13,28 Mio., 5.6億 ≈ 560 Mio., model text
  152 characters. Keys identical to core except 137–140 (German
  translation keys, correct: „Das Kanji des Jahres ist „嵐“.“,
  „Am 22. Dezember ist Wintersonnenwende.“, „Bondoro-Sticker sind
  bei jungen Leuten beliebt.“, „Im Dezember steigen 167 Artikel
  im Preis.“).
- German layer read in full (freeze added-string inventory, 415
  Latin strings, incl. all 150 P8 notes): native German throughout,
  no Simplified-Chinese explanation residue (SVG census: 译注/日语周报/
  答案见/中文 = 0; families only Newsreader, Noto Serif/Sans CJK JP,
  UnifrakturMaguntia). Glosses checked against the Japanese they
  annotate (決勝/敗者復活 die Hoffnungsrunde/賞金/頂点/平日, P2–P7
  gloss lines, clinic notes on までに/だ+です/て-form/ので, frame
  „Bitte … bis zum … tun.“). First-time/order/deadline semantics
  accurate: 7 Debüts bei Kōhaku (36), モナキ初めて (42, Adverb),
  Karten bis 27. Dez. abschicken (19), Bis April 2027 (96),
  Sieger bevorzugt zur WM 2027 (58), 42 Acts (21+21) plus
  2 Specials (31, specials not counted as acts, as core).
  German number formats in notes (45.473, 20,8 %, 21,0975 km)
  correct; frozen Japanese keys keep core formats.
- Dates/weekdays re-verified with `date -d` Asia/Tokyo:
  2026-12-14 Mon, 20 Sun, 21 Mon, 22 Tue, 23 Wed, 24 Thu, 25 Fri,
  26 Sat, 27 Sun, 28 Mon, 29 Tue, 31 Thu; 2027-01-02 Sat, 03 Sun,
  04 Mon, 10 Sun — all match Japanese text and German notes
  113–120 (So./Di./Mi./Do./Fr./Sa./So./Do.).
- TO-FILL: 5 lines, byte-identical to core (`cmp` clean, same
  SHA-256 for the extracted set), at P1, P3, P4×3 as KIT lists.

## Mechanical gates (re-run independently)

- freeze.py diff --strict-cjk: added CJK = 5 × U+3000 ideographic
  space only (P2×2, P5, P7, P8 furniture separators), zero added
  kanji/kana; Latin added 415 strings. (Tool exit 1 is the
  strict-CJK flag on those five spaces, as dispatched/expected.)
- p8.py compare: CLEAN, 150/150 noted both sides, missing=[],
  extra=0, keydiff=[137, 138, 139, 140] only.
- occlusion_audit.py (selftest OK): 0 flags, NEW vs core 0.
- boxtitle_check.py: 35 titles, 444 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal.
- spill_sweep.py: 0 SPILL (116 OBSERVE).
- ja-core-checks.py: kinsoku hits [], golden PHRASE=1 each (8),
  TO-FILL=5, VOL.9=10, VOL.8=0.
- Scratch rebuild (sources copied to scratch, never run in the
  edition dir): TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE / OPTION TOO WIDE / MATCH RIGHT WRAPS
  warnings, 8/8 SVGs byte-identical to the shipped SVGs.
- pdffonts print + web: JP faces only (NotoSerif/SansCJKjp) +
  Newsreader + UnifrakturMaguntia, no SC face.
- pdfinfo: print and web both 8 pages. pdftotext print vs web
  byte-identical, 51,692 B each (`cmp` clean).
- CJK↔Latin boundary ink measurement (own script, PIL getmask
  true ink, 1,645 adjacent cross-script run pairs): every
  space-bearing boundary (465 pairs, ASCII or ideographic space)
  has ink gap ≥ +3.0 px — no space collapse. Sub-pixel negative
  horizontal gaps occur only at non-space glyph-overhang
  boundaries (worst −1.60 px, `___`+`」`, identical in core;
  62 such pairs vs 103 in core), with occlusion TEXTX = 0 and no
  visible ink contact on any card.
- ABSTRACT.txt: German, single line, 471 B, no ASCII double
  quotes; names paper, target, A2–B2, 150 exercises and this
  week's real topics.

## Retained as-is (not findings)

- Band titles スポーツ　体育 / 若者・エンタメ　青年: Japanese
  section names as in core and W51 ja-de precedent (per dispatch).
- Terse German note register (e.g. 58 „Sieger bevorzugt zur
  WM 2027“, 106 „Antwort auf den Witzigen“, 110 „Artikelzahl“,
  111 „Haushaltsbudget“): accurate against the Japanese stems.
- P1 trend-box source line „Quellen: siehe Artikel.“ condenses
  the core reader gloss; the Japanese line above it carries the
  dates, nothing is misstated.

## Verdict

FINAL — one complete independent round, zero findings.
