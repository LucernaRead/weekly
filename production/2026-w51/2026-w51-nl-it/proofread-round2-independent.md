# Independent proofread round 2 — 2026-w51-nl-it (R2)

Date: 2026-12-09 (UTC). Proofreader: independent (round 2). Scope: full read of
`2026-w51-nl-it.text.md` (1355 lines) + all 8 rendered cards viewed + all 150
registry keys checked + all mechanical gates re-run from scratch on the shipped
artifacts. Self-proofread (round 1) claims were NOT taken on trust; every item
below was re-verified independently.

## 1. SHA verification — all four match exactly

| File | Size | SHA-256 | Match |
|---|---|---|---|
| `2026-w51-nl-it.text.md` | 56,548 B | `883674f12f21a9940056d93deb89ee218d74c8e1b2c022438caaf1089f64dad1` | ✓ |
| `De-Lucerna-VOL8-nl-it.pdf` (print) | 20,270,796 B | `ec36881e620c0d17b5be4307b4d63c4e2e85eaa75e04efaa2af0d40ec415e354` | ✓ |
| `De-Lucerna-VOL8-nl-it-web.pdf` (slimmed q80) | 430,772 B | `64110da280115054fde732cadb2a201634e3745c093ce71b352404302f465e21` | ✓ |
| `ABSTRACT.txt` | 530 B | `8b1990b4acc2d9019f653d0ee8dd08f381b2900717bca6e77a633ecdfc0875ae` | ✓ |

Web PDF: all 8 images DCTDecode (verified via PDF xref Filter). pdftotext
print vs web: byte-identical, 54,134 bytes each.

## 2. FIX-5 verified from scratch — "José Marquês" → "José Marques"

- `content34.py:126` reads `… Michael van Gerwen tegen José Marques (vrijdag 18
  december, avondsessie)`. Counts: `José Marques` exactly 1× in text.md,
  content34.py, P4 SVG, and in each PDF text layer; `Marquês` 0× in all of
  those. Core-nl still carries `Marquês` (1× in `core-nl/content34.py:126`) —
  correct for an in-map fix; core SHAs unchanged (print
  `d6ae1870…`, web `85b62728…`, text `aca27485…`, ABSTRACT `ecbe357b…`, all
  matching the values recorded in FIX-LOG).
- Independent check against the PDC official 2026/27 round-one schedule
  (pdc.tv, 2026-12-01, re-fetched 2026-12-09): `(6) Michael van Gerwen v Jose
  Marques`, Friday 18 December, evening session ✓; Van Barneveld v Gemma
  Hayter, Wednesday 16 December, evening session ✓; Dirk van Duijvenbode v
  Rudie van Staden, Thursday 17 December, afternoon session ✓; Littler v
  Christian Kist opener Friday 11 December ✓; tournament 11 December –
  3 January ✓. Accent form `José Marques` confirmed by accent-preserving
  outlets (dartsuk.co.uk schedule lists `José Marques`). "18 Nederlanders"
  confirmed as a record 18 Dutch players (dartsnews/pubdartsmanager field
  lists).
- SVG diff pre/post FIX-5 (builder hash lists, re-checked): ONLY `p4-sport.svg`
  changed (`bcb06e22…` → `711f2d0b…`); the other 7 SVGs byte-identical. Current
  8 SVGs equal the post-FIX-5 state. Freeze diff P4: the single non-Italian
  added string is `tegen José Marques (vrijdag 18`, replacing removed
  `tegen José Marquês (vrijdag 18` — the only Dutch-text divergence from core
  in the whole edition.
- run6.log vs run7.log: byte-identical (builder claim confirmed by `cmp`).
  My own re-run (`scratch-proof-nl-it-r2-dec08/run-r2.log`) is byte-identical
  to run7.log: zero reflow, P4-feature still ends 1511.

## 3. FIX-1 (dead builder) verified from scratch — all 5 items present in source

1. `content12.py` P1 box: `(15 gennaio circa: arriva il parere)` ✓ and
   `(20 novembre: la richiesta a Buma)` ✓ (shortened Italian strings).
2. `content56.py` P6 gloss: `de cyberaanval cyberattacco`, no `leverancier`
   in the gloss ✓; `leverancier` still taught in P6-ex §C word box + key
   `leverancier = fornitore` ✓.
3. `content8.py` P8 keys `lh 1.08` (line 141) ✓; run.py: P8-keys ends 2531
   (bottom 2560), 0 overflow.
4. `content8.py` P8 writing bridge: `Scrittura: vedi il testo modello.` ✓;
   P8 photo placed, ends 1253.8 (above the 1264 rule) ✓.
5. `content34.py` Q39–Q42 notes normalised to `Il passato prossimo: <form>`
   ✓; `content56.py:76` + `content8.py:43` both read `… in streaming in
   Olanda` ✓.
6. FIX-4 footer: `De Lucerna　SETTIMANALE OLANDESE VOL.8　TESTI IN OLANDESE ·
   SPIEGAZIONI IN ITALIANO` — third separator is ` · ` ✓; freeze diff added
   CJK 0 (see §5).
7. Resume-2 delta check: pre-resume artifacts per coordinator 02:23 check
   (text 56,549 B / `0b52f71d…`, print 20,270,849 B / `bd40494d…`, web
   1,557,398 B / `5ce63d97…`) vs shipped (text 56,548 B, print −53 B, web
   slimmed to 430,772 B). The −1 B text / −53 B print deltas are exactly the
   one-word FIX-5 change (`Marquês` ê = 2 bytes UTF-8 → `e` = 1 byte, plus
   PDF stream knock-on); freeze diff confirms no other Dutch string changed.

## 4. Gates re-run from scratch (all on shipped artifacts)

- `run.py` (no render lock held, per brief): rc 0, TOTAL 150, 0 `!!` warnings.
  By level A2 47 / B1 71 / B2 32; by page 1:10, 2:18, 3:18, 4:18, 5:18, 6:18,
  7:12, 8:38. SVGs reproduced byte-identically (hash-compared before/after).
- `freeze.py baseline`: 8/8 byte-identical, rc 0; shipped core SVGs unchanged
  by the run (re-hashed before/after).
- `freeze.py diff --strict-cjk`: rc 0, TOTAL added CJK characters 0.
  Total added Latin strings 458 (builder's pre-FIX-5 count was 457; +1 is
  exactly the P4 `Marques` paragraph string, which matched core before the
  fix and differs after — see §2). All other added strings are the Italian
  explanation layer (spot-checked per-page lists).
- `p8.py extract`: 150/150 noted. `p8.py compare`: CLEAN, missing=[] ,
  extra_count=0, keydiff=[137, 138] (Italian translation keys, adjudicated).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent); real run 0 flags; NEW vs core 0.
- `boxtitle_check.py`: 23 titles, 239 body lines, 0 DEFECT, 1 OBSERVE —
  P4 `SPEELRONDE 16: NOG ONBEKEND` +40.5 px (right), inherited from core
  (+40.5 px).
- `spill_sweep.py`: 26 boxes, 77 candidates, 1 SPILL, 76 OBSERVE — the SPILL
  is P2 `lijnnummers IC, ICD en S.` +7.77 px past its rail-box bottom,
  byte-identical in the core, sitting in the gap before the next box (seen on
  the P2 card, no collision).
- `pdftotext` print vs web: identical (54,134 B each). `Marquês` 0 / `José
  Marques` 1 in each text layer.
- D2: rendered Han 0 on all 8 pages (P1 raw SVG has exactly 3 Han chars
  三色蛾 in the moth logo's non-rendered `<title>` only); 0 mixed CJK↔Latin
  text nodes; `svglib.py` diff vs core is only the 16-line D2 insertion.
  P8 true last keys baseline 2555.16 (footer hline 2596, gap 40.84 px);
  P8 min font 13.5 SVG units = 10.125 pt.
- `style_check.py` on print PDF: rc 0. P1–P7 min font 11.62 pt, P8 10.12 pt;
  paper `#fbfaf6` present; VOL.4/VOL.5 count 0; CJK chars in visible text 0;
  badges 144 total (A2 44 / B1 71 / B2 29), no mismatches; "fills outside
  palette" list is chart/photo colours only.
- `pdf_edge_scan.py`: 8 pages clean, 0 TOUCH, 0 NEAR.
- TO-FILL: none in text.md or any SVG. The 5 TO-FILL items in WEEKLY-KIT.md
  (Top 2000 top 10; full list 14 Dec; Belastingplan vote 15 Dec; Speelronde
  16 results; reader letters + best P8 texts) are all carried to VOL.9
  unfilled, with no invented numbers; P4 box states results are not yet
  known; P7 letter is explicitly the editor's example + disclosure.

## 5. Full 150-key check (own, token-aware)

- Read all of text.md (1355 lines) and re-verified every key against its
  stem and the article prose. Registry (fresh in-process run) vs text.md
  Answers: 150/150 key+note exact, no mismatches; answer numbers 1–150 all
  present, none missing or extra.
- Token-aware key-in-article check (68 fill-in/matching keys): 15 apparent
  misses, each adjudicated as a check artifact, not a defect:
  - Q25/Q27/Q28: keys are matching LETTERS (b/d/c) pointing at definitions;
    the matched words (kerstvakantie/dienstregeling/staking) are in the
    article; mappings verified (b=vacation time, d=schedule, c=strike).
  - Q39–Q42 (`heeft geschreven/gewerkt/gestaan`, `hebben meegezongen`),
    Q59 (`scoorde`), Q76–Q79 (`winnen/kijken/maken/delen`): grammar
    productions — the base verb is in the stem/article and the key is its
    correct perfect/past/infinitive form; keys are not literal quotes.
  - Q43 (`28`), Q45 (`34`): article writes `28e`/`34e editie` — tokeniser
    artifact, numbers present.
  - Q46 (`1981`): derived arithmetic 2000−19=1981 ✓; Q85 (`70`): 41+29=70 ✓.
- Chart sums: 41+29+18+12=100 ✓, 41+29=70 ✓. Model text 98 words (within
  the asked 80–100) ✓. Q105 `wij + zullen: zullen horen` — ASCII colon with
  a space; fullwidth colon count 0 in text.md and all SVGs ✓.
- Weekdays verified with `date -d` (Europe/Amsterdam): 1 Dec Tue, 2 Dec Wed,
  4 Dec Fri, 6 Dec Sun, 7 Dec Mon, 8 Dec Tue, 11 Dec Fri, 12 Dec Sat,
  13 Dec Sun, 14 Dec Mon, 15 Dec Tue, 16 Dec Wed, 17 Dec Thu, 18 Dec Fri,
  19 Dec Sat, 20 Dec Sun, 24 Dec Thu, 3 Jan 2027 Sun, 4 Jan 2027 Mon,
  30 Nov Mon, Advent Sundays 29 Nov / 6 / 13 / 20 Dec (20 Dec is the fourth
  Sunday of Advent) — all match the text.
- P7 golden sentences: 8/8 present, each verbatim from this issue's articles
  with correct page references (P1, P1, P2, P2 / P3, P4, P5, P6).
- Spot-checked external facts independently: Oxford Word of the Year 2026 is
  `slopaganda`, announced Tuesday 1 December 2026 ✓ (Q104). Remaining Dutch
  article facts are byte-identical to core-nl (freeze diff proves the only
  Dutch divergence is the FIX-5 name) and were covered by the core's own
  three proofread rounds.

## 6. Cards viewed — 8/8

- P1: clean. Binnenhof 1934 photo + caption correct. HET WOORD gloss
  ("Gabinetto di minoranza…") sits tight against the rule above IN HET KORT
  but does not touch it (occlusion 0 flags) — observe, not a defect.
- P2: clean. Inherited spill line sits at the WIST JE DAT? box edge, in the
  gap before the next box — no collision. Header `QUATTRO PAROLE CHIAVE` →
  `Wat hoort bij…` gap is tight but present, no touch.
- P3: clean. Canal-boat photo + caption correct; word box wraps cleanly.
- P4: clean. "José Marques" reads correctly in the darts paragraph.
  `SPEELRONDE 16: NOG ONBEKEND` overhangs its beige box to the right
  (+40.5 px) — inherited from the core, 0 DEFECT.
- P5: clean. Island photo (blue bay, palms) correct. "Qual è la tua numero 1
  del 2026" is the standard elliptical Italian form for "la tua [canzone]
  numero 1" in music usage — left as is, not a defect.
- P6: clean. Chart bars 41/29/18/12 correct, OEFENDATA label present;
  cyclists photo correct. "september 2027." sits at the bottom edge of the
  fatbike-traits box (spill OBSERVE, +26.8 px) — fully visible, nothing below
  it in the column, no collision — observe, not a defect.
- P7: clean. Three levels, PAS OP box, HET WOORD, letters with disclosure,
  bookshop photo, 8 golden sentences, VOLGENDE WEEK band — all present.
- P8: clean. All 150 keys in the Answers appendix, ordered per page; photo
  placed; Q150 ✓ (98 parole); keys end well above the footer.

## 7. Inherited adjudications — confirmed, not overturned

- P2 SPILL (+7.77 px): byte-identical in core, visually benign (gap, no
  collision). Kept.
- P4 boxtitle OBSERVE (+40.5 px): byte-identical in core. Kept.
- keydiff=[137, 138]: Q137/Q138 are the Italian translation keys; core notes
  are Chinese, edition notes Italian — expected fan-out difference. Kept.
- 5 TO-FILL: all carried to VOL.9 unfilled (see §4). Kept.

## 8. Issues

None. 0 issues found in this round.

**Verdict: FINAL — 0 issues.**
