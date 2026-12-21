FINAL

# Proofread round 2 (independent) — W53 ja-en VOL.10

Fresh skeptical full round per `brief-proofreader.md`: SOP read in
full; ja-en KIT + builder round 1 + core-ja KIT (round 4 FINAL) +
trend-ja read. All visible text read page by page (text.md in full,
8 rendered cards viewed 8/8, P8 answer layer read on card); source
diff vs core read line by line; registry dumped from scratch copies
(never run in the edition dir) and compared item by item; dates
re-checked with `date -d` Asia/Tokyo; mechanical gates re-run by me.
No source modified, no git, nothing published; only this report
written. The 6 by-design TO-FILL bridges, carried verbatim from
core, do not by themselves block FINAL (same basis as core round 4);
publication still requires the post-event fill sweep + a fresh full
re-proofread, as the KIT states.

## Four SHA-256 recomputed — all match dispatch/KIT exactly

- `2026-w53-ja-en.text.md` 37,296 B
  `c0358aaa98b59b92676b2c187bb648bf5468aa1f023b8f4af092933ec54a52aa`
- `Lucerna-VOL10-JA-EN.pdf` 726,881 B
  `0ef56a743427ec6615afe54aeb77e3352d927d71c2fd23c93f91360a687a864e`
- `Lucerna-VOL10-JA-EN-web.pdf` 1,387,205 B
  `2736e2047f20d3a7cf35a8a2820e1b094c443b11a2c6d49dc6ada18a9b31898c`
- `ABSTRACT.txt` 325 B
  `b9118bcae2ff71356aeba93e1d27fa2d69c19627028e1392f79f3e1cbb5b83d1`

## Freeze / fan-out gates (re-run by me)

- freeze diff vs core-ja `--strict-cjk`: rc 0, **added CJK 0** on
  every page; added Latin strings 397 (the English explanation
  layer). Source diff (content12/34/56/7/8, bslib4) touches only
  the Chinese explanation layer, furniture and the 4 translation
  keys; Japanese stems in changed lines are byte-identical.
  text.md diff vs core likewise changes only explanation lines.
- Scratch rebuild of both edition and core: all 8+8 SVGs
  byte-identical to shipped SVGs; TOTAL 150, zero overflow
  warnings; levels A2 48 / B1 75 / B2 27; per page
  10/18/18/18/18/18/12/38.
- Registry comparison core vs edition, 150/150: number, page and
  level identical for every item; **keys identical except
  137–140** (translation keys re-aimed at English, verified
  correct against the Japanese stems and P7 golden phrases) and
  the 150 writing-task label. All 150 English notes present,
  none empty, each consistent with its key/stem/article.
- p8.py compare: **CLEAN**, 150/150 noted both sides,
  keydiff=[137, 138, 139, 140] only.
- occlusion_audit: selftest OK, **0 flags**, NEW vs core 0.
- boxtitle_check: 0 DEFECT (35 titles, 483 body lines).
- spill_sweep: 0 SPILL (115 OBSERVE).
- ja-core-checks: golden PHRASE=1 each (8/8 verbatim, page
  attributions right), kinsoku line-start hits [], TO-FILL=6,
  VOL.10=10, VOL.9=0.
- pdftotext print = web byte-identical, 50,632 B each (>0);
  both PDFs 8 pages, 1462.5×2025 pt.
- pdffonts print and web: Noto Sans/Serif CJK **JP** +
  Newsreader (+ UnifrakturMaguntia masthead) only — **no SC
  face** either file. CJK↔Latin junctions intact in extracted
  text (JTBは, NHK紅白, M!LKの, Adoは, TBS系); no overlap or
  collapse at junctions on the cards; kinsoku clean.

## Explanation layer / furniture

- All glosses, band subtitles, instructions, exercise types,
  error-clinic and pattern notes, reader-letter disclosure,
  golden-phrase translations and 150 answer notes are in
  English; no Chinese explanation residue (simplified-only
  character scan clean — only shared kanji 起/国/与 in Japanese
  text; スポーツ　体育 / 若者・エンタメ　青年 are frozen core
  Japanese band furniture, not residue).
- Every gloss headword actually occurs in its article
  (往路…割合, 33/33 verified against text.md); English glosses
  are accurate (outbound/return leg, qualifying race, reserved
  seat, worshipper, first sale, lucky bag, song list, host,
  first appearance, worldly desires, monk, candidate,
  substitute, corporate team, opening, quarter-/semi-final,
  going rate, rough guide, unlucky number, saving, use/purpose,
  favourite person or thing, forecast, actual result, donation,
  settlement/payment, share/proportion).
- Furniture visible in English on all 8 pages: footer
  `Lucerna　JAPANESE WEEKLY VOL.10　Japanese text — English
  explanations` (×8 in text layer), `Page {n} of 8`, `Note — `
  gloss prefix, `— Page {N} —` answer separators, level badges
  A2/B1/B2 per item, contents listing matches pages/levels.
- ABSTRACT.txt: English, single line, no ASCII double quotes,
  contains Lucerna / Japanese Weekly VOL.10 / A2–B2 / 150
  exercises and real topic words (Hakone Ekiden, Kōhaku,
  hatsumode, year of the sheep, furusato nozei, university
  rugby semi-finals); no fact beyond the issue.
- No internal-structure semantics on the printed pages beyond
  the by-design TO-FILL bridges (below) and VOL.10 itself.

## Answers, dates, facts

- 150/150 answers re-derived against stems/articles/chart
  (keys frozen from core except 137–140, above); match sets
  P2 25–28 c/d/a/b, P3 43–46 c/d/a/b, P8 141–144 d/c/a/b;
  chart fills 88–93 (69.9/64.7/61.7/49.5/39.9/68.5); weekday
  cloze 113–120; dialogue 145–149; writing model 150 chars vs
  printed 150–200 prompt. Numbering continuous 1–150.
- Arithmetic: 21×16=336; 21+21=42; JTB 3,808+81=3,889万;
  9連休 Dec 26–Jan 3 = 9 days.
- Dates/weekdays (`date -d` Asia/Tokyo): Dec 18 Fri, 25 Fri,
  28 Mon, 29 Tue, 30 Wed, 31 Thu, Jan 1 Fri, 2 Sat, 3 Sun,
  4 Mon, 5 Tue, 7 Thu, 10 Sun, 11 Mon — every printed weekday
  agrees, incl. P3 calendar and P8 cloze.
- Facts are the core's (round 4 FINAL, fresh-checked there
  against trend-ja and web sources); the English layer adds no
  new fact — every English note/gloss/abstract claim traces to
  the frozen Japanese text. Forecasts/approximations remain
  labelled (JTB 予測/forecast, Meiji Jingu ~3M と言われます).
- Images: 4 CC0 photos carried from core, captions match
  pictures and credits (microphone/Kelly Sikkema P1, osechi/
  Ocdp P2, Kiyomizu-dera/HAGAT hOMSZE P3, Tokyo Tower/Syced
  2024 P8); no same-week-shot claims.
- Cards viewed 8/8: no overflow, overlap, footer intrusion or
  clipped text. Gloss wraps split 初売り (P2) and 準々決勝
  (P4) across lines — legal Japanese line-breaking, kinsoku
  clean, retained. P1 `今すぐ練習 Quick practice` heading sits
  beside the 詳しく column line with a clear gap (crop-checked),
  core geometry, retained. Large white space is core template
  geometry, unchanged.

## TO-FILL (by design, 6)

Count verified 6 in SVG text and 6 in text.md (P1×1 Hakone
winners; P3×2 Kōhaku order/result, Record Taisho winner;
P4×3 Hakone overall/seed, New Year Ekiden winner, university
rugby semi-final results), Japanese bridges verbatim from core,
matching the KIT list item for item, each with its post-event
due condition printed. No result invented or pre-written.

## Verdict

Zero findings this round. FINAL on the same basis as core
round 4; the 6 TO-FILL bridges must still be filled after
their events (Dec 30 / Dec 31 / Jan 1 / Jan 2 / Jan 3) with a
fresh full independent re-proofread before publication.
