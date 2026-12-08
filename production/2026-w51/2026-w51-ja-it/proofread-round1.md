# Proofread — round 1 (self, independent) — 2026-w51-ja-it

- Date: 2026-12-07 (UTC evening). Proofreader: the fan-out builder,
  re-reading the RENDERED product (8 cards + both PDFs + .text.md)
  with fresh eyes after the build gates passed.
- Source of truth: core-ja round-3 FINAL (0 issues). Japanese target
  content must be byte-identical to the core; the Italian explanation
  layer is new work and is what this round checks hardest.
- Method: all 150 keys re-derived from the article text (spot-checked
  in §3, machine-compared in full by the p8 gate); every fact that
  carries a number or a date re-checked against a fresh source (§2);
  all 20 cited weekdays verified with `date -d` in Asia/Tokyo (§2);
  all 8 rendered cards visually inspected (§4); TO-FILL count (§5);
  D2 cross-script junctions adjudicated (§6); Italian layer swept
  for ASCII quotes and internal labels (§7).

## 1. Gate results (all run on the final product)

- run.py: TOTAL 150 (A2 48 / B1 75 / B2 27), 0 FLOW OVERFLOW,
  0 HEAD TOO WIDE, 0 BOX TITLE TOO WIDE.
- checks.py (ja-core-checks): PASS — KINSOKU visual-line-start hits [].
- Freeze repro: 8/8 SVG hashes identical on rebuild.
- Freeze diff adjudicated: TOTAL added CJK 23 = U+3000 ×9 + Japanese
  kana/kanji quoted inside Italian notes (興/収/週/ス/の/ク/げ/れ/
  リ/給/減/語/価/振); zero Simplified-Chinese-only characters.
  Added Latin strings 420 = the Italian explanation layer.
- p8.py extract: 150/150. p8 compare vs core: CLEAN,
  keydiff = [137, 138, 139, 140] (the expected E-section translation
  stems, identical to the P7 quote translations).
- Key distribution: single-letter 64 (A 24 / B 23 / C 17) — matches
  the core. MCQ balance: 51 three-option (A 17 / B 17 / C 17),
  13 two-option (A 7 / B 6). Level chips P8: A2 9 / B1 24 / B2 2,
  identical to the core.
- P8 answer-zone font: min 9.98 pt (floor 9.75 pt). P8 last printed
  key baseline y = 2518.4 (guide 2560) — inside by 41.6 px.
- Occlusion audit: 0 flags (core 0, NEW vs core 0). Boxtitle:
  41 titles, 478 body lines, 0 DEFECT. Spill sweep: 0 SPILL.
- Bandscan: collisions ok ok; chart labels clear of bars
  (VIVANT ink end 221.08, 鬼滅 308.0, bar start 338).
- Print/web text identity: 8/8 pages, posdiff 0, msdiff 0;
  pdftotext plain print = web = 52,557 bytes, byte-identical.
- Print PDF 797,850 bytes (< 1 MB target), 8 pages, real text layer.
  Web PDF 2,374,752 bytes, 8 pages, real text layer.

## 2. Facts re-checked against fresh sources (2026-12-07)

- VIVANT (Real Sound / Natalie / Oricon / eiga.com, 2026-12-07):
  released 12月4日 (Friday), 443 cinemas incl. 65 IMAX; opening
  day 1.18M admissions / ¥1.9B; 3 days (Dec 4–6) 3.58M / ¥5.8B;
  all-time record for Japanese releases (opening day and 3-day).
  Previous record: Demon Slayer 2025, ~¥5.5B in 3 days (edition
  says 55.2億円 — consistent). ✓
- M-1 (M-1 official via note.com reports, Dec 2026): 12,663 entries,
  all-time high; semifinal Dec 3 at NEW PIER HALL; 9 finalists —
  ジョックロック, ヤーレンズ, 豪快キャプテン, 空前メテオ, しんみ,
  ダンビラムーチョ, ミキ, アインシュタイン, 真空ジェシカ — exactly
  the edition's list; final Dec 20 (Sun) 18:30, loser revival same
  day 15:00, 9+1 = 10 groups, ¥10M prize. ✓
- Bank of Japan (Kyodo, 2026-12-06; Reuters, 2026-12-07): meeting
  Dec 17–18; rate 1.25% → 1.5% (+25 bp); ~31-year high (since
  April 1995); third hike of 2026; Ueda's hawkish signal in the
  Nov 30 Nagoya speech. Edition wording matches, including the
  "（共同通信、12月6日の報道）" attribution. ✓
- Chiikawa film (Oricon, 2026-12-07): opened July 24, 2026;
  136 days, 13.26M admissions, ¥19.36B; weekend rank 4th (Dec 4–6);
  all-time #12. Edition matches exactly. ✓
- Weekdays verified with `date -d` (Asia/Tokyo): Dec 14 Mon,
  15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 23 Wed, 24 Thu,
  27 Sun, 31 Thu; Nov 30 Mon; Dec 3 Thu; Dec 9 Wed; Dec 4 Fri;
  Dec 7 Mon; Mar 19 2027 Fri; Jan 9 2027 Sat; Jul 24 2026 Fri;
  Dec 1 2026 Tue. All 20 agree with the edition's （月/火/水/木/
  金/土/日よう日） annotations, including the Mashle film date
  (2027年3月19日, 金よう日) and the Lawson sale (12月1日, 火よう日).
  ✓

## 3. Keys re-derived by hand (tricky ones; full set machine-verified)

- Q13 A — 一律給付は決まっていない ("Il pagamento in contanti
  per tutti non è ancora deciso"). ✓
- Q19 10 — 1等+前後賞 = 10億円. ✓
- Q31 A — 紅白 42組 (20+21+特別企画1). ✓
- Q51 A — J1第20節 10試合. ✓
- Q60 B — 注目カード 神戸対横浜FM. ✓
- Q67 B — 決勝は10組 (9+敗者復活1). ✓
- Q90 2.8 — 58 − 55.2 = 2.8億円. ✓
- Q101 A — 『流星群』= たくさんの流星が流れること. ✓
- Q113 A — 今年の漢字の発表は12月14日（月）. ✓
- Q126 C — M-1優勝賞金 1000万円. ✓
- Q128 B — マッシュル主演 前田真剣佑. ✓
- Q133–136 sentence-order keys re-derived from the P7 phrases;
  Q137–140 translation stems match the P7 quote translations
  word for word. ✓
- Q150 model text: 166 characters (counted from the SVG fragments),
  weekdays inside it all correct (14 Mon, 17 Thu, 19 Sat, 20 Sun). ✓
- No key contradicts its article text anywhere I looked. The full
  150-key set was compared against the core by p8.py (CLEAN).

## 4. Visual inspection — all 8 rendered cards

- P1: masthead, top strip (Settimanale centre), footer, VIVANT
  lead, opera-house image, quiz strip Q7–10. Clean; no overflow.
- P2: money/lottery article, 12月のことば word boxes, Nota gloss
  box, "A te la parola" with Italian prompt. Clean.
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
- P7: language page, error clinic (the い-adjective note now fits
  one line: "Unisci gli aggettivi in い con て."), kanji box
  ("（8面の作文）" renders with clear spacing), F-MAIL Italian
  note, 8 phrase translations all "pag. N". Teaser ends inside
  the guide. Clean.
- P8: test page, answer list in 4 columns ending at "150. ✓ Testo
  modello nella sezione H di questa pagina (166 caratteri)",
  well above the footer; last key baseline y=2518.4. Tokyo Tower
  night image. Clean.
- No card shows overflow, overlap, footer crossing, or a chart
  defect. The P1-geminids flow ends 8 px past its nominal bottom
  in the core too (identical Japanese content) — not a defect.

## 5. TO-FILL count: 5

All boxed and unfilled, as required — nothing invented:
1. P3 — 今年の漢字 (after the Dec 14 announcement).
2. P3 — 紅白の曲目 (after the song list is announced).
3. P4 — 駅伝の優勝校 (after the Dec 20 race).
4. P5 — M-1の優勝者 (after the Dec 20 final).
5. P6 — 日銀の決定の結果 (after the Dec 18 decision).

## 6. D2 cross-script junctions (adjudicated)

- 1904 junctions scanned; COLLAPSED-risk 0.
- Spaced junctions (real inter-word gaps): 188, minimum ink gap
  2.4 px (the "___ " fill-in blanks before Japanese
  continuations — same geometry as the core, stems frozen),
  0 zero-width gaps.
- Negative-mid no-space junctions are model artifacts, not
  overlaps: gloss entries whose next run starts with U+3000 (the
  full-width space is real; the model counts 0 for it), and
  correct Japanese no-space typography identical to the core
  ("（8面", "VIVANT』", "午前10時"). The worst, P7 "（8面"
  mid −10.2, was visually verified on the rendered P7 card:
  clean spacing, no touch. Occlusion audit: 0 flags.

## 7. Italian layer sweep

- 0 ASCII double quotes in text runs; typographic «» / ' (U+2019)
  used throughout. One ASCII apostrophe exists: "B'z" (the band
  name, frozen core content) — correct as-is.
- 0 internal labels/codes/week numbers on reader-facing pages
  (no W51, no 2026-w51, no cover/SOP/proofread strings in text).
- Decimals with comma (1,5 / 5,8 / 19,36), thousands with dot
  (12.663 / 30.000); "Vedi pag. N" unified across P7/P8;
  "Risposte a pagina 8" on every exercise page; footer
  "Lucerna SETTIMANALE GIAPPONESE VOL.8 TESTI IN GIAPPONESE
  SPIEGAZIONI IN ITALIANO", "Pagina N di 8".
- ABSTRACT.txt: Italian, single line, practice framing, no ASCII
  double quotes. 491 bytes.

## 8. Issues found: none

**Verdict: FINAL — 0 issues.**
