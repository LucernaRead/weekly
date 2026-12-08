# Proofread — round 2 (independent, fresh) — 2026-w51-ja-it

- Date: 2026-12-07 (UTC evening). Proofreader: fresh independent
  proofreader — did not build this edition. Worked from the rendered
  product (8 shipped cards + both PDFs + .text.md) and from a scratch
  rebuild in
  `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ja-it-r2-dec07/`.
  No edition files were modified except this report.
- Source of truth: core-ja round-3 FINAL (0 issues). Japanese target
  content must match the core; the Italian explanation layer is the
  new work and is what this round checks hardest.
- Method: all four claimed SHAs verified on disk first; run.py
  re-run from a scratch copy; the full gate suite re-run with
  `tools/venv/bin/python` only; every image region of the slimmed
  print PDF rendered and inspected at 100% against the core print
  PDF; all 8 shipped cards visually inspected; the worst D2 junction
  verified by ink-column analysis on the rendered card; facts
  re-checked against fresh sources (2026-12-07 reporting); weekdays
  re-verified with `date -d` in Asia/Tokyo.

## 0. Claimed SHAs — all four verified on disk before any other work

| File | Bytes | SHA-256 | Claimed |
|---|---|---|---|
| `Lucerna-VOL8-JA-IT.pdf` (print) | 797,850 | `6da2f055498f447cfa612f6d213ca18679ed49e321cca18661b4d35263d5e270` | match |
| `Lucerna-VOL8-JA-IT-web.pdf` (web) | 2,374,752 | `6cbbd76eefdb9aa674f0ce2c0f743eaa411dc8010cb7d62b3a23ed13db95e0d5` | match |
| `2026-w51-ja-it.text.md` | 54,646 | `7e47bef5e9bdd31fa17dd4155880965c0da32c4ff2a10a80468e74340dd762ce` | match |
| `ABSTRACT.txt` | 491 | `25dabf62f50e72ba75c791ad35b296c7d1c6c4708d351acebaec6789a65379e7` | match |

No mismatch. (KIT §1 carries the same table; the task's "KIT §5"
reference is a slip — §5 is the proofread record, the hashes live
in §1. Verified against §1.)

## 1. Build-process deviation (manual copy) — VERIFIED, no defect

The first `run_build.py` run aborted at its post-run integrity
check. The run-build log confirms the cause and the timing:

- `[20:58:11] ABORT: PRODUCTION FILES CHANGED during the run:
  added: FIX-LOG.md` — the file was written into the edition dir
  mid-run, between run_build's before/after snapshots.
- The abort happened AFTER the render had succeeded: the log shows
  the slimmed PDF at `797850 B (8.3% of input)` and font-dedup
  `exit 0` before the abort line. The render itself was complete.

Independent re-verification of the manually copied artifacts
(three-way, all byte hashes):

- Builder's `build/svg` vs shipped `svg`: **8/8 identical**.
- run_build's `build-copy/svg` vs shipped `svg`: **8/8 identical**.
- My own scratch rebuild (`run.py` from a copy of the edition
  sources, never touching the edition dir): **8/8 identical** to
  the shipped SVGs. TOTAL 150 (A2 48 / B1 75 / B2 27), 0 FLOW
  OVERFLOW / 0 HEAD TOO WIDE / 0 BOX TITLE TOO WIDE.
- Build-copy slimmed print PDF SHA-256 =
  `6da2f055…5e270` = shipped print PDF SHA exactly.
- All 8 build-copy cards byte-identical to the shipped cards.

The manual copy is therefore verified, not merely claimed. No
difference anywhere in the chain.

## 2. Print-PDF slimming — VERIFIED, no visible degradation

- 14,896,081 B raw → 797,850 B slimmed (18.7×), via
  `run_build.py` JPEG passthrough + A4×150 q80 + font-dedup.
  8 pages, 1462.5 × 2025 pts, real text layer.
- All 4 images present on the correct pages (P1 opera, P3
  Kiyomizu, P5 microphone, P8 Tokyo Tower), all JPEG/DCTDecode
  passthrough. Display sizes measured from the PDF: P1 654.8 pt,
  P3/P8 316.9 pt, P5 328.3 pt wide on the design canvas — every
  image lands at exactly 150 ppi at A4 print size.
- All 8 pages of the print PDF rendered at 100 dpi and inspected;
  the 4 image regions cropped at 100% and compared side by side
  with the same regions from the core print PDF (15,070,745 B):
  opera-house façade (mosaic, window reflections), Kiyomizu
  vermilion woodwork and roof tiles, night skyline / Tokyo Tower
  lights — crisp in both, no JPEG blocking, no banding, no
  visible degradation at 100% or at reading distance. The P8
  tower crop is effectively indistinguishable from the core's.
- Text layer: print vs web `pdftotext` plain 52,557 B both,
  byte-identical; `pdftotext -layout` byte-identical; PyMuPDF
  position-sorted token diff 8/8 pages, posdiff 0, msdiff 0.
  Text layer complete and byte-identical to web.

## 3. Gate results (all re-run by me, fresh)

- run.py: TOTAL 150 (A2 48 / B1 75 / B2 27; per page
  10/18/18/18/18/18/12/38), 0 FLOW OVERFLOW, 0 HEAD TOO WIDE,
  0 BOX TITLE TOO WIDE. `flow[P8-keys]` ends y=2444 (bottom
  2540); `flow[P1-geminids]` ends y=2298 vs bottom 2290 — same
  8 px overage as the core (identical Japanese content), not a
  defect.
- checks.py (ja-core-checks): PASS — all 8 quoted phrases present
  exactly once; KINSOKU visual-line-start hits [].
- Bandscan: top strip collisions ok ok; chart labels clear of
  bars (VIVANT ink end 221.08, 鬼滅 308.0, bar start 338).
- Freeze repro: 8/8 SVG hashes identical on rebuild (see §1).
- Freeze diff adjudicated: TOTAL added CJK 23 = U+3000 ×9 +
  興/収/週/ス/の/ク/げ/れ/リ/給/減/語/価/振 (1 each); every one
  of the 14 non-space characters occurs in the core text (quoted
  inside Italian notes) — no new Japanese content, zero
  Simplified-Chinese-only characters. Added Latin strings 420 =
  the Italian explanation layer.
- p8.py extract: 150/150. p8.py compare vs core: CLEAN,
  keydiff=[137, 138, 139, 140] — the genuine baseline: the
  E-section translation stems, identical to the P7 quote
  translations word for word (verified line by line, §5).
- Key distribution: single-letter 64 (A 24 / B 23 / C 17) =
  core. MCQ balance 51 three-option (A 17 / B 17 / C 17),
  13 two-option (A 7 / B 6). Level chips P8: A2 9 / B1 24 /
  B2 2 = core.
- P8 answer-zone font: min 9.98 pt (floor 9.75 pt), median
  9.98 pt, 290 spans.
- P8 last key baseline — TRUE value measured by me: **y=2514.9**
  (SVG `<text y>` of the last key lines, confirmed independently
  by PDF span origin on print p8: 1886.2 pt × 4/3 = 2514.9).
  Inside the 2560 guide by 45.1 px. NOTE (not an issue): the
  claimed 2518.4 is the builder gates script's figure, which
  takes the max span bbox *bottom* — exactly the method the
  brief warns against (overstates by the 3.5 px descender
  depth). The conclusion is unchanged under the correct method.
- §1.1 SVG audit: off-palette {}, stroked rects 0, VOL.8 = 10
  (= core), paper fills 8, footer dot 0.
- Spill sweep: 0 SPILL (35 boxes, 112 candidates).
- Occlusion audit: 0 flags (core 0, NEW vs core 0).
- Boxtitle: 41 titles, 478 body lines, 0 DEFECT.
- TO-FILL: 5, all boxed and unfilled (P3 kanji, P3 Kōhaku songs,
  P4 ekiden winner, P5 M-1 winner, P6 BOJ decision) — same 5 as
  the core. Nothing invented.
- ABSTRACT.txt: Italian, single line (491 bytes, one trailing
  newline), practice framing ("150 esercizi di giapponese A2–B2
  sui temi di questa settimana con spiegazioni in italiano"),
  0 ASCII double quotes.
- Italian layer sweep: 0 ASCII double quotes in SVG text; the
  only ASCII apostrophe is "B'z" (frozen core band name);
  typographic «» / ' (U+2019) throughout; decimals with comma,
  thousands with dot; "Risposte a pagina 8" on every exercise
  page; footer "Lucerna SETTIMANALE GIAPPONESE VOL.8 TESTI IN
  GIAPPONESE SPIEGAZIONI IN ITALIANO", "Pagina N di 8".
  0 internal labels/codes/week numbers on reader-facing pages
  (no W51, 2026-w51, SOP, proofread, cover strings in SVG text;
  TO-FILL ×5 is the deliberate product marker, same as core).
  `.text.md`: 3,838 lines, source-exported (never from the PDF),
  0 ASCII double quotes, no week codes.
- No international politics: 0 hits for Ucraina/Russia/guerra/
  Palestina/Israele/Trump/Putin in the edition text; all content
  is domestic Japanese news.

## 4. Builder's fixes — each verified on the rendered cards

- 15 P8 notes shortened: re-measured wrap in my rebuild — all
  15 now 1 line; the only remaining 2-line entries are the six
  deliberately kept ones: #133/#135/#136 (long frozen Japanese
  keys) and #137/#139/#140 (E-section keys, identical to the P7
  quote translations). `flow[P8-keys]` ends 2444, zero overflow.
- P7 い-adjective note: "Unisci gli aggettivi in い con て."
  renders on one line (P7 card, Clinica box). P7 col3 ends
  1793.94 and teaser ends 2553.94 in my rebuild log — exactly
  the core values.
- "Vedi pagina 3" → "Vedi pag. 3": all four P8 cross-refs
  verified on the rendered P8 card and in the SVG (baseline-
  joined): Q137 "— Vedi pag. 1" (split over two lines),
  Q138 "— Vedi pag. 3" (one line), Q139 "— Vedi pag. 4",
  Q140 "— Vedi pag. 7". Zero "Vedi pagina" occurrences in any
  SVG. All four stems match the P7 phrase translations word
  for word (P7: "VIVANT ha incassato oltre 5,8 miliardi di yen
  in 3 giorni. (pag. 1)", "Il kanji dell'anno è annunciato il
  14 dicembre. (pag. 3)", "L'ekiden delle superiori si corre a
  Kyoto il 20 dicembre. (pag. 4)", "La Banca del Giappone si
  riunisce il 17 e 18 dicembre. (pag. 7)").

## 5. D2 cross-script junctions — re-scanned and visually verified

- Re-ran the junction scan myself in my scratch: 1904 junctions,
  0 COLLAPSED-risk, flag counts {'': 1295, AT-RISK: 554,
  TOUCHING: 55}.
- Spaced junctions (real inter-word gaps): 188, minimum ink gap
  2.4 px — the "___ " fill-in blanks before Japanese
  continuations, same geometry as the core, stems frozen;
  0 zero-width gaps, 0 spaced mid < 0.
- Worst case P7 "（8面" mid −10.2: verified on the rendered P7
  card by ink-column analysis of the exact line (y=1292.5):
  。 ink 1161–1171, （ ink 1179–1184, 8 ink 1198–1222 — a clear
  14 px gap between （ and 8, no touch. The negative mid is a
  model artifact (the model mispredicts the （ advance). The
  same card region is pixel-identical to the round-3 FINAL
  core's P7 card. The other negative-mid junctions are the same
  pattern: gloss runs whose next run starts with U+3000 (real
  full-width space present) and correct Japanese no-space
  typography identical to the core ("VIVANT』", "午前10時").
  Occlusion audit: 0 flags.

## 6. Facts re-checked against fresh sources (2026-12-07)

- VIVANT (Real Sound / Oricon / eiga.com, 2026-12-07): released
  12月4日, 443 cinemas incl. 65 IMAX; opening day 1.18M / ¥1.9B;
  3 days (Dec 4–6) 3.58M / ¥5.8B; all-time record for Japanese
  releases (opening day and 3-day). Previous record: Demon
  Slayer 2025, ¥5.52B in 3 days (edition says 55.2億円). ✓
- M-1 (Oricon / note.com reports, Dec 2026): 12,663 entries,
  all-time high; semifinal Dec 3 at NEW PIER HALL; 9 finalists —
  ジョックロック, ヤーレンズ, 豪快キャプテン, 空前メテオ,
  しんみ, ダンビラムーチョ, ミキ, アインシュタイン,
  真空ジェシカ — exactly the edition's list; final Dec 20 (Sun)
  18:30, loser revival same day 15:00, 9+1 = 10 groups, ¥10M
  prize; しんみ formed ~4 months ago. ✓
- Bank of Japan (Kyodo, 2026-12-06; Reuters, 2026-12-07):
  meeting Dec 17–18; rate 1.25% → 1.5% (+25 bp); ~31-year high
  (since 1995); third hike of 2026; Ueda's hawkish signal in the
  Nov 30 Nagoya speech. Edition wording matches, including the
  "（共同通信、12月6日の報道）" attribution. ✓
- Chiikawa film (Oricon, 2026-12-07): opened July 24, 2026;
  136 days, 13.26M admissions, ¥19.36B; weekend rank 4th
  (Dec 4–6); all-time #12. Edition matches exactly. ✓
- Weekdays verified with `date -d` (Asia/Tokyo): Dec 14 Mon,
  15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 23 Wed,
  24 Thu, 27 Sun, 31 Thu; Nov 30 Mon; Dec 3 Thu; Dec 9 Wed;
  Dec 4 Fri; Dec 7 Mon; Mar 19 2027 Fri; Jan 9 2027 Sat;
  Jul 24 2026 Fri; Dec 1 2026 Tue. All 20 agree with the
  edition's （月/火/水/木/金/土/日よう日） annotations.
  Japanese content is frozen identical to the round-3 FINAL
  core, so weekday correctness is inherited, not re-derived. ✓

## 7. Keys re-derived by hand (independent spot-check; full set machine-verified)

- Q13 A — 一律給付は決まっていない (P2 article: 決まっていません). ✓
- Q19 10 — 1等+前後賞 = 10億円 (P2). ✓
- Q31 A — 紅白 42組 (20+21+特別企画1, P3). ✓
- Q51 A — J1第20節 10試合 (P4). ✓
- Q67 B — 決勝は10組 (9+敗者復活1, P5). ✓
- Q90 2.8 — 58 − 55.2 = 2.8億円 (P6 chart). ✓
- Q113 A — 今年の漢字の発表は12月14日（月） (P3). ✓
- Q126 C — M-1優勝賞金 1000万円 (P5). ✓
- Q150 model text: 166 characters, counted from the SVG
  fragments; weekdays inside all correct (14 Mon, 17 Thu,
  19 Sat, 20 Sun). ✓
- No key contradicts its article text anywhere I looked. The
  full 150-key set was compared against the core by p8.py
  (CLEAN, §3).

## 8. Visual inspection — all 8 rendered cards

- P1: masthead, top strip (Settimanale centre), footer, VIVANT
  lead, opera-house image, quiz strip Q7–10. Clean; no overflow.
- P2: money/lottery article, 12月のことば word boxes, Nota gloss
  boxes, "A te la parola" with Italian prompt. Clean.
- P3: kanji/Kōhaku article, Kiyomizu image, culture calendar
  (weekdays all correct), two TO-FILL boxes unfilled. "CUTIE
  STREET" breaks between words (as in the core). Clean.
- P4: ekiden/J1 article, table-tennis result box, TO-FILL box
  unfilled, "20日（日）は、駅伝とM-1" band. Clean.
- P5: M-1 article, microphone image, TO-FILL box unfilled.
  Q68 key C (Mashle 2027年3月19日) consistent with the article.
  Clean.
- P6: BOJ article, TO-FILL box unfilled, chart (VIVANT 58 >
  鬼滅 55.2, labels clear of bars), fixed paragraph keeps
  『VIVANT』 whole on one line. Clean.
- P7: language page, error clinic (the い-adjective note fits
  one line), kanji box ("（8面の作文）" — ink analysis §5:
  clean spacing, no touch), F-MAIL Italian note, 8 phrase
  translations all "(pag. N)". Teaser ends inside the guide.
  Clean.
- P8: test page, answer list in 4 columns ending at "150. ✓
  Testo modello nella sezione H di questa pagina (166 caratteri)",
  well above the footer; last key baselines y=2513.4/2514.9.
  Tokyo Tower night image. Clean.
- No card shows overflow, overlap, footer crossing, or a chart
  defect. The P1-geminids flow ends 8 px past its nominal bottom
  in the core too (identical Japanese content) — not a defect.

## 9. Process notes (for the record, not issues)

- Render lock was held by another agent (ja-ko-w51) for the
  whole of this round; I did not touch it and did not re-render
  cards (visual inspection used the shipped cards; PDF renders
  were made with `pdftoppm` from the shipped PDFs, which does
  not use the shared render pipeline).
- My scratch copy's `ja-core-checks.py` needed two path fixes to
  run outside the builder's scratch (dump path pointed at the
  builder's directory and one level too shallow) — scratch-only
  changes, no edition files touched.
- The claimed P8 last baseline 2518.4 is a bbox-bottom figure
  (§3 note); the true baseline is 2514.9. Both are inside the
  2560 guide; no gate changes.

## 10. Issues found: none

**Verdict: FINAL — 0 issues.**
