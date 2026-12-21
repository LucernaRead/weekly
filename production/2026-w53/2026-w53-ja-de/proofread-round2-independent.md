NOT FINAL

# Proofread round 2 (independent) — W53 ja-de VOL.10

Fresh skeptical full round per `brief-proofreader.md`: SOP read in
full; ja-de KIT + builder round 1 + core-ja KIT + core independent
round 4 (FINAL) read. All visible text read page by page (text.md +
8 rendered cards viewed 8/8 + every added German string from the
freeze diff); all 150 answers re-derived against stems/articles/
chart; dates/weekdays re-checked with `date -d` Asia/Tokyo;
mechanical gates re-run by me; edition rebuilt in a scratch copy
(never in the edition dir). No source file modified except this
report; no git, nothing published. The 6 by-design TO-FILL bridges
do not by themselves make the verdict NOT FINAL (core round-4
basis); publication still requires the post-event fill sweep + a
full re-proofread, as the KIT states.

## Findings (3)

1. **P8 German wording error** — printed
   `Schreibaufgabe (keine einzige Lösung); Mustertext (150 Zeichen) unten.`
   „keine einzige Lösung“ literally means "not a single solution"
   (i.e. none exists); the intended meaning is "no single correct
   solution / open task". Should read e.g.
   `Schreibaufgabe (keine einzige richtige Lösung);` (W50/W51 ja-de
   precedent) or `Schreibaufgabe (offen);` (W52 ja-de precedent).
   Evidence: P8 card, section H header; freeze added-string list.
2. **KIT freeze counts do not match the tool** (documentation only,
   no product defect): KIT/builder claim added CJK =
   6 × U+3000 + 予/測 ×1 and "Latin added 407 strings".
   My `freeze.py diff --strict-cjk` run gives
   `cjk_added_total {'\u3000': 7, '予': 1, '測': 1}` and
   `latin_added_total 405` (per page 22/37/30/23/33/29/48/183).
   All 7 net U+3000 are furniture separators (standalone U+3000 runs
   31 in edition vs 24 in core, +1 on each of P1–P5/P7/P8, P6 net 0;
   footer `Lucerna　JAPANISCHE WOCHENZEITUNG VOL.10　Japanischer
   Text　Deutsche Erklärungen` etc.) — adjudicated harmless, but
   the KIT numbers must be corrected to 7 and 405.
3. **P7 minor German typography** — `Muster: Bitte … bis
   (spätestens) … .` has a space before the final full stop.
   Should be `… .` → `….` (or drop the final stop). Visible on the
   P7 card, Satzmuster box.

## Four SHA-256 recomputed — all match dispatch/KIT exactly

- text 37,386 B `3045dd525c73ec8f5e2c7940d8b82da2750aecddd91ab2b66def5ebbaf1b1ea7`
- print 735,845 B `091db87a466402d1f253e2fd59b18fe3db494282ca5bf6f6d5aaeb88b721688f`
- web 1,369,181 B `648204e896b3217e6153e6e79f5c5598dc5eb3f24a736763d2fcc11b8353a473`
- ABSTRACT 383 B `7e321129c79589db54d09242f1e8d29fe52346eb6f18711be737724bb45e8af8`

Core-ja four SHA also re-verified against its KIT (text 37,106 B
`17b32f17…0701`, print 916,662 B `bbc51212…ef8`, web 1,764,869 B
`9ca82918…719`, ABSTRACT 302 B `64f5c5a1…295`).

## Verified clean

- **Freeze**: `freeze.py baseline` core 8/8 byte-identical, core
  untouched; edition rebuilt in scratch → 8/8 SVGs byte-identical
  to shipped, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE / OPTION TOO WIDE. Japanese body/stems/keys
  frozen: removed strings are the Chinese explanation layer plus
  run-segmentation splits (e.g. 大/みそか, 初/売り) and clinic
  quoted forms replaced by German romaji notes; added CJK only
  the 7 × U+3000 separators (finding 2) + 予/測 ×1 — the Japanese
  term 予測 cited in P8 match note 143 (`143. a — 予測＝Prognose a`),
  where the core note's right side was simplified 预测. Adjudicated
  correct: it is the target term itself, in JP face.
- **Fonts**: pdffonts print + web = Noto Serif/Sans CJK JP +
  Newsreader + UnifrakturMaguntia only, **no SC face**; SVG
  font-family census likewise (Newsreader / Noto Serif CJK JP /
  Noto Sans CJK JP / UnifrakturMaguntia). No simplified-glyph
  residue; Chinese furniture words （译注/头条/快讯/本週/目录 etc.)
  0 occurrences. Band titles スポーツ　体育 / 若者・エンタメ　青年
  retained byte-identical to core (W52 ja-de precedent; 体育/青年
  are ordinary Japanese kanji words) — retained, not a finding.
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
  JTB 38,89 Mio. Prognose, Klasse 1–3 for 小学校低学年 matches
  the Intage survey's 1–3/4–6 split).
- **German layer**: furniture, glosses, type labels
  (Ausfüllen/Auswahl/Zuordnen/Satz bilden/Richtig/Falsch/
  Übersetzen/Schreiben/Grafik lesen), clinic/frame/letter notes,
  golden-phrase translations and all 150 answer notes read in
  full; gloss adjective agreement correct throughout
  (reservierter Sitz, erster Auftritt, irdische Begierden,
  übliche Beträge, tatsächliches Ergebnis, Glückstüte mit
  unbekanntem Inhalt); no Chinese explanation residue; glossed
  words all occur in the Japanese text. Only findings 1 and 3.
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
  lines / 0 DEFECT; spill_sweep 0 SPILL (112 OBSERVE);
  ja-core-checks kinsoku 0 hits, golden PHRASE=1 each (8),
  TO-FILL=6, VOL.10=10, VOL.9=0; pdftotext print = web
  byte-identical, 50,259 B each (>0); both PDFs 8 pages,
  1462.5×2025 pt. CJK↔Latin junctions on cards: no overlap or
  collapsed space (gloss boxes P1–P7, JTBは/NHK紅白/M!LKの/Adoは
  intact).
- **TO-FILL**: 6 markers, same positions as core (P1×1, P3×2,
  P4×3), Japanese bridge sentences frozen, none pre-filled.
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
- Fixing finding 1 (and 3) changes the P8 (P7) SVG and therefore
  the print/web/text SHA; KIT counts (finding 2) and SHA must be
  updated in the same fix round, then re-proofread in full.
