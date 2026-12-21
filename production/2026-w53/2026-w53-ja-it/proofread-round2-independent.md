FINAL

# Proofread round 2 (independent) — W53 ja-it (VOL.10)

Fresh skeptical full round per `brief-proofreader.md`: SOP read in
full; ja-it KIT + core-ja KIT + builder round 1 read. All visible
text read line by line (text.md 1,031 lines + P8 answer block from
pdftotext + 8 rendered cards viewed 8/8); all 150 answers
re-derived against stems/articles/chart; dates/weekdays re-checked
with `date -d` Asia/Tokyo; mechanical gates re-run by me (scratch
`hidden_files/w53/scratch-proof-ja-it-ind/`). No source modified,
no git, nothing published; only this report written. The 6
by-design TO-FILL bridges do not by themselves make the verdict
NOT FINAL; publication still requires the post-event fill sweep +
a full re-proofread (core KIT).

## Four SHA (start and end, identical, match dispatch/KIT)

- `2026-w53-ja-it.text.md` 37,517 B
  `d5f1e8db63d26e3e23b7002e6249a440b80fd250def42dd0232129823ab77443`
- `Lucerna-VOL10-ja-it.pdf` 726,425 B
  `3edfb9dd2dc6ed063641c6de43d09c44da0514cc07ecd2e02adedb7b241a2965`
- `Lucerna-VOL10-ja-it.web.pdf` 1,387,541 B
  `90d01f592fcc93fd1e93257626b29ab949bf585c75979b976efaa5f26c20b1df`
- `ABSTRACT.txt` 394 B
  `33f73dae35133d24d90beb4c2a999ebc5997ae7a9b61550227139c62c115fcfa`

## Mechanical gates (re-run)

- freeze diff --strict-cjk: added CJK = 8, each adjudicated —
  6 × U+3000 ideographic space (Italian furniture separators:
  P1 ×2, P4/P5/P6/P8 ×1) + 予測 quoted as the term in the P8 match
  note (143). No Simplified-Chinese character added; Japanese core
  frozen. Added Latin 409 strings (Italian layer).
- p8 compare: CLEAN, noted set 150/150 both sides, missing=[],
  extra=0, keydiff [137, 138, 139, 140] — translation keys,
  verified one by one as correct Italian (below).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 35 titles, 480 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. spill_sweep: 35 boxes, 0 SPILL (111 OBSERVE).
- style_check rc=0: 8 pages, P8 min font 9.98 pt, badge mismatches
  none (141 badges). Non-palette fills are the core-inherited
  chart/moth colours.
- pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical, 51,358 B each (>0);
  both PDFs 8 pages, 1462.5 × 2025 pts.
- pdffonts print and web: Noto Serif/Sans CJK JP faces +
  Newsreader + UnifrakturMaguntia only, no SC face, every font
  embedded/subset/unicode.
- ja-core-checks: kinsoku 0 line-start hits; golden phrases
  PHRASE=1 each (8/8 verbatim from this issue's articles);
  TO-FILL=6; VOL.10=10, VOL.9=0.

## Content (full)

- text.md vs core text.md: 981/1,031 lines byte-identical; the 50
  changed lines are exactly the explanation layer (title, slug,
  glosses, band subtitles, clinic/frame/letter notes, golden-phrase
  translations + page refs). Explanation layer is fully Italian,
  no Chinese/French residue; glossed words all occur in the
  articles; romaji for Japanese terms, Japanese quoted in grammar
  notes (までに/だ/です/て/ので), までに = entro. Italian numerals
  thousands-dot/decimal-comma in the layer (24.039, 38,89 milioni,
  69,9%, 100,0 km); frozen core formats kept in stems/keys.
- All 150 keys re-derived and correct, including match sets
  (25–28, 43–46, 141–144), true/false (61–64, 75–78, 98–100),
  sentence building (39–42, 133–136), dialogue (145–149), writing
  model (150), and translation keys 137–140 in correct Italian
  (Hakone andata 2 gennaio; prima alba Tokyo 6.50 del 1º gennaio;
  2027 anno della Pecora; JTB previsioni 3 dicembre). Numbering
  continuous 1–150, page/level badges and cross-refs (3面/4面,
  pagina refs, contents) all match.
- Arithmetic: 21 = 10 + 10 + 1; 336 = 21 × 16; Kōhaku 42 = 21 + 21;
  3,808 + 81 = 3,889 （万人）; chart order 69.9 > 64.7 > 61.7 >
  49.5 > 39.9 with 68.5 (1998) correct; exercises 10+18×5+12+38 =
  150.
- Dates/weekdays `date -d` Asia/Tokyo: Dec 28 Mon, 29 Tue, 30 Wed,
  31 Thu, Jan 1 Fri, 2 Sat, 3 Sun, 4 Mon, 7 Thu, 10 Sun, 11 Mon —
  every printed weekday matches, incl. P8 chronicle keys 113–120
  and the P3 calendar.
- TO-FILL: 6 markers, byte-identical to core, same order and
  positions (P1, P3 ×2, P4 ×3), nothing filled or pre-written.
- ABSTRACT.txt: Italian single line, no ASCII double quotes,
  names Hakone/Kōhaku/hatsumōde/108 rintocchi/anno della Pecora/
  furusato, 150 esercizi A2–B2, spiegazioni in italiano — facts
  all from this issue.
- No internal semantics on the reader surface (no week/language
  codes, SOP/proofread wording); footer pairing
  `SETTIMANALE GIAPPONESE VOL.10 / TESTI IN GIAPPONESE /
  SPIEGAZIONI IN ITALIANO` + `Pagina N di 8` on all 8 pages;
  masthead badge 日本語版 VOL.10.
- Images/captions/credits match: microphone (Kelly Sikkema CC0,
  P1), osechi nishime (Ocdp CC0, P2), Kiyomizu-dera (HAGAT hOMSZE
  CC0, P3), Tokyo Tower illumination (Syced CC0, P8).

## Cards 8/8 viewed

No overflow, overlap, footer intrusion, or CJK↔Latin space-eating.
Builder's P1/P6 gloss-split fixes verified on the rendered cards:
P1 区間 headword intact on one line, P6 決済 intact. P8 notes
137/138 wrap after "vedi pag." — readable, no overlap, retained.
Band titles スポーツ　体育 / 若者・エンタメ　青年 as core.

## Findings

None. Zero problems in this full independent round. Publication
gate unchanged: fill the 6 TO-FILL bridges from official sources
after their events, then a full re-proofread (core KIT).
