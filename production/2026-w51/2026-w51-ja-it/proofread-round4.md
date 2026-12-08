# Proofread — 2026-w51-ja-it, round 4 (independent)

Independent proofreader, 2026-12-07. I did not build, fix, or cascade this
edition. Full fresh round on the rebuilt artifacts after the cascade from
fixed core-ja round-7 FINAL (P1 caption fix + Kiyomizu watermark crop).
Round 2 (independent) was FINAL but carried the caption defect, so this
round re-verifies everything from the rendered product, not from the
cascade agent's claims.

Scope: SHA/size verification; caption fix in card/SVG/both PDF text
layers/.text.md; watermark gone on the rendered P3 photo at 2×; all 8
rendered cards inspected visually; P8 true last baseline measured from
SVG `<text y>` and PDF span origins; print-PDF image quality at A4/150
PPI vs the core-ja print PDF; fresh fact check against core-ja (Japanese
facts + Italian restatements); all weekday/date pairings with `date -d`
(Asia/Tokyo); full gate suite re-run by me under the render lock; 150
exercises + answer keys; ABSTRACT/title/labels/badge/Italian layer.

## §1 SHAs and sizes — all match the claim

| File | Size | SHA-256 | Claim |
|---|---|---|---|
| `Lucerna-VOL8-JA-IT.pdf` (print) | 796,152 B | `e00354c2a1b644fee8e3761e48df5dcc4839c6656643f7d34d5dfdaceb7071cb` | match |
| `Lucerna-VOL8-JA-IT-web.pdf` (web) | 2,361,859 B | `6e655941f48cc43b1a7c42336704ba8986dafd7f256297202586ba56892461e3` | match |
| `2026-w51-ja-it.text.md` | 54,646 B | `1a76caacc4d6717f404c6d45889837e7b8e3328cb2a252707fa1caa4d5995eec` | match |
| `ABSTRACT.txt` | 491 B | `25dabf62f50e72ba75c791ad35b296c7d1c6c4708d351acebaec6789a65379e7` | unchanged |

Both PDFs are 8 pages, 1462.5 × 2025 pts, real text layer.

## §2 The two cascade fixes — verified independently

### 1. P1 cinema caption

- Seen on the rendered P1 card (and at 2×): under the Opéra facade
  photo, `映画館の外観。『VIVANT』は、全国443館で公開されました。（1面）`
  with credit `写真：Renhour48 – CC0 (Wikimedia Commons)`. The photo is
  the exterior facade (ornate arched windows, stonework); the caption
  now says so.
- Counts (my own greps): `外観` ×1 / `客席` ×0 in `content12.py:122`,
  `p1-hyoushi.svg`, `.text.md:339`, and BOTH PDF text layers.
- `assets/CREDITS.md`: `cinema-opera.jpg` — "Cinema facade (exterior),
  Reims, France".
- No reflow: only p1/p3 SVGs differ from the shipped build (per the
  cascade diff, confirmed by my own inspection of the render).

### 2. Kiyomizu watermark — gone

- Placed asset `assets/kiyomizu-red-house.jpg` is the cropped version:
  960×668, SHA-256
  `4c0b0aced0fc008934e85a0247b26436d5964127341d8da27adcbc0d7266b7e6`.
- Embedded JPEG in the rebuilt `p3-bunka.svg` is byte-identical to the
  placed asset (189,926 B, same SHA); placement unchanged (x=1439.5
  y=200 w=422.5 h=290).
- Viewed the rendered P3 photo at 2× (full photo + bottom strip where
  the watermark was): clean red temple gate — roof, pillars, gate
  interior, trees all intact; no "REDMI NOTE 13 PRO", no
  "2026.06.18 06:49", no text of any kind in the image. The crop
  removed exactly the watermark band.
- P3 caption unchanged: `清水寺の朝の風景。今年の漢字の発表は、12月14日です。`
  + credit HAGAT hOMSZE – CC0.

## §3 Cards — all 8 inspected visually

- **P1**: masthead `VOL.8 第8号`, dates 12月14日（月）〜12月20日（日）,
  VIVANT lead, trend box (1–4), contents box (2面–8面), word box,
  quiz 7–10. Clean. The P1-geminids flow ending past its nominal bottom
  is the core-identical geometry adjudicated in round 1; visually clean.
- **P2**: year-end money/lottery, notes, word boxes, 「あなたは？」
  prompt, exercises 11–28. Clean.
- **P3**: kanji/Kōhaku, culture calendar, 「あなたは？」, exercises
  29–46. Clean. TO-FILL ×2 (kanji, Kōhaku songs) — see §6.
- **P4**: ekiden/J1/table-tennis, exercises 47–64. Clean. Q50 key C
  (1–8) matches the article; Q63/Q64 vero/falso consistent (China
  4連覇; Japan lost the final).
- **P5**: M-1 final, microphone photo + caption, exercises 65–82.
  Clean. Q66 A (12,663組), Q68 C (2027年3月19日), Q70 key 3 (12月3日
  準決勝), Q74 key 100 (100万インプレッション) all match the article.
- **P6**: BOJ deep read, VIVANT/鬼滅 chart (bars 58億円 / 55.2億円,
  labels clear of bars — bandscan ok), exercises 83–100. Clean. Q83 B
  (17日・18日), Q87 C (原油高と円安による物価の上振れリスク) match
  the article. The P6 『VIVANT』 mid-word break fixed in core r3 is
  intact.
- **P7**: three level columns, error clinic, kanji box, 8 golden
  sentences + Italian translations, reader letter, next-week box.
  Clean. The い-adjective clinic note reads "Unisci gli aggettivi in
  い con て." on one line. The kanji-box sentence form ("今年の漢字は、
  発表の後に、ここに入れます") is the designed form of slot 1 per core
  KIT §10 (confirmed in core-ja round 5, observation 2).
- **P8**: test 113–150 + all 150 keys, Tokyo Tower night photo +
  caption. Clean, dense but legible. Last printed key baseline
  y=2514.92 (see §4). Q113 A （月）, Q115 A （木）, Q137–140 all
  "Vedi pag. N", Q149 A (Prego), Q150 model text exactly 166
  characters (counted). No overflow, overlap, clipped text, orphans,
  or wrong images on any page.

## §4 P8 true last baseline

- SVG `<text y>`: last CONTENT baseline 2514.92 ("38. 1326 — 13,26
  milioni di spettatori per il film di Chiikawa" / "115. A — Riunione
  della Banca del Giappone: giovedì 17 dicembre"). Inside the 2560
  guide with 45 px to spare.
- PDF span origins (`pdftotext -bbox`, page 8): max non-footer yMax
  1888.83 pt = 2518.45 in SVG units — that is the bbox bottom
  (baseline + descent), consistent with 2514.92; the gate script's
  2518.4 figure is this bbox bottom, not the baseline.
- The only `<text y>` above 2514.92 is the footer strip at y=2624
  ("Lucerna / SETTIMANALE GIAPPONESE VOL.8 / TESTI IN GIAPPONESE /
  SPIEGAZIONI IN ITALIANO / Pagina 8 di 8") — identical on all 8
  pages, by design, not content overflow.

## §5 Print-PDF images at A4/150 PPI vs core-ja

Rendered P1 and P3 of this edition's slim print PDF and of the core-ja
print PDF (`Lucerna-VOL8.pdf`, 930,374 B) at 150 dpi and compared the
photo regions pixel by pixel: P1 cinema photo and P3 Kiyomizu photo
are **pixel-identical** (max abs diff 0) between the two PDFs. No
visible degradation from the slimming pass.

## §6 Facts and weekdays

- Weekdays re-verified with `date -d` (Asia/Tokyo): 12月3日 Thursday,
  12月4日 Friday, 12月9日 Wednesday, 12月12日 Saturday, 12月13日
  Sunday, 12月14日 Monday, 12月16日 Wednesday, 12月17日 Thursday,
  12月18日 Friday, 12月19日 Saturday, 12月20日 Sunday, 12月23日
  Wednesday, 12月24日 Thursday, 12月25日 Friday, 12月31日 Thursday,
  2027年1月9日 Saturday, 2027年3月19日 Friday, 2025年10月20日 Monday
  — all match the printed weekdays, including the P8 weekday keys
  113–120 (113 A 月, 114 B 水, 115 A 木, 116 B 金, 117 A 土,
  118 B 日, 119 A 水, 120 B 木).
- Japanese facts checked against the core-ja PDF text (same
  extraction on both sides): VIVANT 58億円/443館/初日19億円/118万人/
  358万人, 鬼滅 55.2億円, Chiikawa 193.6億円/1326万人/136日間,
  Geminids 14日 23時ごろ 35〜40個→60個, BOJ 17–18日 1.25%→1.5%
  約31年ぶり/今年3回目/37年ぶりハイペース/植田11月30日名古屋,
  kanji 12月14日清水寺/1995年〜/締切12月9日18時, Kōhaku 12月31日
  19時20分〜23時45分/42組/初出場7組, ekiden 12月20日/77回/38回/
  58校/21.0975km/42.195km/10時20分/12時30分/佐久長聖29年連続,
  M-1 12,663組/1000万円/準決勝12月3日, J1 延期分12月16日/20節
  12月19日, 卓球 1-8/4連覇/11-6/11月29日〜12月6日成都/2028年
  ロサンゼルス, 年末ジャンボ 11月24日〜12月25日/300円/10億円/
  1.5倍/抽せん12月31日, 年賀状 12月20日受付/12月27日締切/85円,
  支援金 年最大2万5000円, イルミネーション/紅葉 dates, MASHLE
  2027年3月19日（金）/TVアニメ2027年1月9日, ローソン福袋
  12月1日/2160円/100万インプレッション, 流行語「りくりゅう」,
  天皇杯準々決勝12月23日, 全日本フィギュア12月24日 — all present
  and identical to the core. (Two apparent string-match misses,
  "23時45分" and "2万5000円", are pdftotext line-wrap artifacts:
  raw grep shows "時45分までです" and "年最大2万5000" at the same
  lines in both PDFs, and both read correctly on the rendered cards.)
- Italian restatements spot-checked (20+ facts in the PDF text layer
  and on the cards): "5,8 miliardi di yen in 3 giorni", "443 cinema",
  "19,36 miliardi", "13,26 milioni", "17 e 18 dicembre", "1,5%",
  "Kiyomizu-dera", "42 artisti", "58 scuole", "12.663", "10 milioni
  di yen", "1-8", "Los Angeles 2028", "300 yen", "1 miliardo di yen",
  "25.000 yen", "2.160 yen" — all present and matching the Japanese
  facts. P8 answer notes 113–150 all Italian and fact-consistent
  (e.g. 115. "Riunione della Banca del Giappone: giovedì 17
  dicembre", 122. "Il picco delle Geminidi è intorno alle 23:00").
- Italian layer: Nota glosses, "E tu?" prompts, section subtitles,
  P7 clinic notes, and P8 answer notes are in Italian. Japanese
  appears in the Italian layer only as quoted exercise stems/sentences
  (e.g. P8 E-section "39. 今年の漢字は12月14日です。 — Soggetto +
  tempo") and as bilingual furniture (section titles, Nota term
  glosses) — the established format, same as the core. No
  Chinese in this edition's text (0 occurrences of 的/是/读/语/观);
  the core-ja P8 notes are in Chinese and this edition correctly
  carries the Italian translations instead.
- TO-FILL ×5 (P3 kanji, P3 Kōhaku songs, P4 ekiden winner, P5 M-1
  winner, P6 BOJ decision) — observed, not an issue: the core-ja
  WEEKLY-KIT §10 documents them as the deliberate W50-pattern
  product marker ("facts landing after the Dec 7 build date …
  filled by later fix rounds after the events — NEVER invent
  results", "print visibly in this core state by design"), core-ja
  round 7 is FINAL with them present, and this edition's rounds 1–3
  counted and accepted them. Flagging them would contradict the
  settled core design.

## §7 Gates — re-run by me (17/17 PASS)

Ran `gates_w51_it.py` (copied to my scratch dir, repointed at it) with
`tools/venv/bin/python` under the render lock
(`tools/render.lock.d`, owner `proof-ja-it-r4-dec07`, claimed
22:52Z, released after the run; memory available 1019 MB ≥ 500 MB).
Full output in `gates/gates-ja-it.json` in my scratch dir.

| Gate | Result |
|---|---|
| run_log_clean (HEAD/FLOW/BOXTITLE 0, TOTAL 150) | PASS |
| p8_extract (150/150) | PASS |
| p8_compare (CLEAN, keydiff=[137,138,139,140]) | PASS |
| p8_keydist (64 single-letter, A24/B23/C17) | PASS |
| freeze_repro (8/8 SVG match) | PASS |
| freeze_diff (CJK added 23, Latin added 420) | PASS |
| print_web_text (8/8 pages, posdiff 0, msdiff 0) | PASS |
| pdftotext_identical (52,557 B both, byte-identical) | PASS |
| p8_fontsize (answer-zone min 9.98 pt, floor 9.75) | PASS |
| p8_last_baseline (2518.4 bbox-bottom; true baseline 2514.92, guide 2560) | PASS |
| p8_chips (A2 9 / B1 24 / B2 2 = core) | PASS |
| s11_svg (§1.1 audit, VOL.8=10) | PASS |
| spill_sweep (0 SPILL) | PASS |
| occlusion (0 flags, core 0, NEW vs core 0) | PASS |
| boxtitle (41 titles, 478 lines, 0 DEFECT) | PASS |
| ja_core_checks (PASS, KINSOKU []) | PASS |
| ja_core_bandscan (collisions ok ok) | PASS |

Notes: the `spill_sweep` "[observe]" lines (e.g. P1 headings sitting
below boxes) are the sweep's heuristic notes, not spills — 0 SPILL,
and the rendered cards confirm clean spacing. The p8_compare
keydiff [137,138,139,140] is the known E-section stem form ("Vedi
pag. N" vs the core's Chinese notes) — expected, verdict CLEAN.
Freeze diff is identical to the original build's (CJK 23 / Latin 420).

## §8 Other checks

- 150 exercises: `run.py` TOTAL 150 (A2 48 / B1 75 / B2 27); P8
  answer area has 150 key lines, 150 distinct numbers, none missing;
  `.text.md` has 150 distinct numbered items (1–150).
- Answers distinct: each of the 150 has its own key entry in the P8
  key list and in `.text.md`; single-choice distribution A24/B23/C17.
- ABSTRACT.txt: single line, Italian, correct summary (VIVANT record,
  Geminids peak, BOJ meeting, kanji, M-1 final, ekiden, Kōhaku,
  year-end money, 150 exercises with Italian explanations).
- Title: `.text.md` is the body export (no frontmatter); the P1
  masthead reads "Lucerna / 日本語版 VOL.8" — the paper's own name,
  not a title carrying the masthead. No week numbers / language codes
  in reader text: "2026-w51" 0×, "zh-cn" 0×, "core-ja" 0×, "W51" 0×
  in the print PDF text layer.
- Pairing badge visible: P1 masthead "日本語版 VOL.8" with subtitle
  "毎週、日本語で — Settimanale — 日本人が読んでいる日本語を読む"
  and "日本語を学ぶ人のための週刊新聞"; level badges (A2/B1/B2) on
  every exercise; footer "TESTI IN GIAPPONESE / SPIEGAZIONI IN
  ITALIANO" on all 8 pages.

## Issues

None.

**Verdict: FINAL — 0 issues.**
