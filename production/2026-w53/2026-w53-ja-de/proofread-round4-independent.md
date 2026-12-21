FINAL

# Proofread round 4 (independent) — W53 ja-de VOL.10

Fresh skeptical full round per `brief-proofreader.md` after the
round-3 fix: SOP read in full; ja-de KIT + core-ja KIT + round 1 +
independent round 2 (NOT FINAL, 3 findings) + FIX-LOG-round3 +
round 3 self-check read. All visible text read page by page
(text.md in full + every added German string from the freeze diff
+ 8 rendered cards viewed 8/8); all 150 answers re-derived against
stems/articles/chart; dates/weekdays re-checked with `date -d`
Asia/Tokyo; mechanical gates re-run by me; edition rebuilt in a
scratch copy (never in the edition dir). No source file modified
except this report; no git, nothing published. The 6 by-design
TO-FILL bridges do not by themselves make the verdict NOT FINAL
(core round-4 basis); publication still requires the post-event
fill sweep + a full re-proofread, as the KIT states.

## Round-2 findings 1–3: verified fixed

1. P8 wording — printed (card + pdftotext, wraps over two lines
   in section H, no overflow):
   `Schreibaufgabe (keine einzige richtige Lösung); Mustertext
   (150 Zeichen) unten.` Meaning now "no single correct solution".
2. KIT freeze counts — my own `freeze.py diff --strict-cjk` run:
   added CJK = 7 × U+3000 (P1–P5/P7/P8 +1 each, P6 net 0) +
   予 ×1 + 測 ×1; Latin added 405 (per page
   22/37/30/23/33/29/48/183). KIT now states 7 and 405 — matches.
3. P7 typography — printed `Muster: Bitte … bis (spätestens) ….`
   with no space before the full stop (card, text.md line 857,
   pdftotext all agree).

## Four SHA-256 recomputed — all match dispatch/KIT exactly

- text 37,385 B `538f850b8b541bda8fbde5f2ed18134b5cd514339fca34346ba6be8406ad1b9d`
- print 735,851 B `a69fe7dcf90ea464160c3abaf6424f0040c915bd7467446e5a0ce74f69c19646`
- web 1,369,199 B `20f3abb7d4ee5510ce65388a1b33164f49c31ad74733e8cb029d0aac8ee6d3f8`
- ABSTRACT 383 B `7e321129c79589db54d09242f1e8d29fe52346eb6f18711be737724bb45e8af8`

Core-ja four SHA also re-verified against its KIT (text 37,106 B
`17b32f17…0701`, print 916,662 B `bbc51212…ef8`, web 1,764,869 B
`9ca82918…719`, ABSTRACT 302 B `64f5c5a1…295`).

## Verified clean (full round, zero findings)

- **Freeze**: `freeze.py baseline` core 8/8 byte-identical, core
  untouched; edition rebuilt in scratch → 8/8 SVGs byte-identical
  to shipped, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE / OPTION TOO WIDE. Japanese body/stems/keys
  frozen: added CJK only the 7 × U+3000 furniture separators +
  予/測 ×1 — the Japanese term 予測 cited in P8 match note 143
  (`143. a — 予測＝Prognose a`), where the core note's right side
  was simplified 预测; adjudicated correct, in JP face. Remaining
  added CJK strings are run-segmentation splits of frozen Japanese
  (往路/区間/みそか etc.), net char accounting as above.
- **Fonts**: pdffonts print + web = Noto Serif/Sans CJK JP +
  Newsreader + UnifrakturMaguntia only, **no SC face**; SVG
  font-family census likewise (Newsreader 1974 / Noto Serif CJK JP
  1482 / Noto Sans CJK JP 300 / UnifrakturMaguntia 1). No
  simplified-glyph residue; Chinese furniture words
  （译注/头条/快讯/目录/本週/本周/答案/练习） 0 occurrences in
  pdftotext. Band titles スポーツ　体育 / 若者・エンタメ　青年
  retained byte-identical to core (W52 ja-de precedent) — retained,
  not a finding.
- **P8 note-set equality**: `p8.py compare --total 150` CLEAN,
  150/150 noted both sides, missing=[] extra=0 uncertain=[],
  keydiff=[137,138,139,140] — only the E-section translation keys,
  whose German renderings I verified against the quoted core
  sentences (all four correct, matching the P7 golden-phrase
  translations).
- **Answers 150/150 re-derived, all keys correct**, incl. match
  sets 25–28 c/d/a/b, 43–46 c/d/a/b, 141–144 d/c/a/b; chart fills
  88–93 (69.9/64.7/61.7/49.5/39.9/68.5, German notes with decimal
  comma 69,9 % etc.); weekday cloze 113–120 Mon–Mon; dialogue
  145–149; writing model 150 chars (registry `model chars: 150`)
  vs printed 150–200 prompt. Numbering continuous P1 1–10 …
  P8 113–150; level badges per item; registry A2 48 / B1 75 /
  B2 27, pages 10/18/18/18/18/18/12/38, types sum 150.
  German notes agree with stems/articles on every number/date
  (Hakone 21/336, Kohaku 42/Dec 18/19.20, bell 108, Ø 24.039 Yen,
  JTB 38,89 Mio. Prognose, Klasse 1–3 for 小学校低学年).
- **German layer**: furniture, glosses, type labels
  (Ausfüllen/Auswahl/Zuordnen/Satz bilden/Richtig/Falsch/
  Übersetzen/Schreiben/Grafik lesen), clinic/frame/letter notes,
  golden-phrase translations and all 150 answer notes read in
  full; gloss adjective agreement correct throughout
  (reservierter Sitz, erster Auftritt, irdische Begierden,
  übliche Beträge, tatsächliches Ergebnis, Glückstüte mit
  unbekanntem Inhalt); no Chinese explanation residue; glossed
  words all occur in the Japanese text.
- **Badge/footer**: footer on all 8 pages
  `Lucerna　JAPANISCHE WOCHENZEITUNG VOL.10　Japanischer Text　Deutsche Erklärungen`
  + `Seite n von 8` (n=1–8, all present); masthead pairing badge
  日本語版 VOL.10 retained as in KIT. ABSTRACT.txt German, single
  line, no ASCII double quotes, contains Lucerna / Japanische
  Wochenzeitung VOL.10 / A2–B2 / 150 Übungen and real topic words.
- **Dates/weekdays** (`date -d` Asia/Tokyo): Dec 28 Mon, 29 Tue,
  30 Wed, 31 Thu, Jan 1 Fri, 2 Sat, 3 Sun, 4 Mon, 7 Thu, 10 Sun,
  11 Mon — every printed weekday agrees.
- **Mechanical gates re-run by me**: occlusion_audit selftest OK,
  0 flags, NEW vs core 0; boxtitle_check 35 titles / 472 body
  lines / 0 DEFECT; spill_sweep 35 boxes, 0 SPILL (112 OBSERVE);
  ja-core-checks kinsoku 0 hits, golden PHRASE=1 each (8),
  TO-FILL=6, VOL.10=10, VOL.9=0; pdftotext print = web
  byte-identical, 50,267 B each (>0); both PDFs 8 pages,
  1462.5×2025 pt. CJK↔Latin junctions on cards: no overlap or
  collapsed space (gloss boxes P1–P7, JTBは/NHK紅白/M!LKの/Adoは
  intact).
- **TO-FILL**: 6 markers, same positions as core (P1×1, P3×2,
  P4×3; 6 occurrences in both core and edition SVGs), Japanese
  bridge sentences frozen, none pre-filled.
- **Cards viewed 8/8**: no overflow, overlap, footer intrusion or
  clipped German line; images/captions/credits match (microphone/
  Kelly Sikkema, osechi/Ocdp, Kiyomizu-dera/HAGAT hOMSZE,
  Tokyo Tower/Syced 2024); no internal-structure semantics on the
  printed pages (no SOP/proofread/cover/slug wording; TO-FILL is
  the by-design bridge marker).

## Retained / notes

- 6 TO-FILL bridges by design: fill from official/mainstream
  sources after Dec 30 / Dec 31 / Jan 1 / Jan 2 / Jan 3, then a
  fresh full independent proofread before publication.
