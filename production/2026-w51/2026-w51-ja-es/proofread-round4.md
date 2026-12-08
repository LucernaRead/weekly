# Proofread round 4 — 2026-w51-ja-es (independent, 2026-12-07)

Independent proofread of the ja-es cascade from fixed core-ja (r5 render;
core round-7 independent proofread FINAL, 0 issues). I did not build, fix,
or cascade this edition. All checks below were re-run or re-read by me;
nothing is taken on trust from rounds 1–3.

## 1. Artifact SHAs / sizes — all match the claim

| File | Size | SHA-256 (verified on disk) |
|---|---|---|
| `Lucerna-VOL8-JA-ES.pdf` (print) | 803,507 B | `0951b269e2d2d5d74dff15ffc5bd8a1c9299f5575d0aff701b025e6a9d161d69` |
| `Lucerna-VOL8-JA-ES-web.pdf` (web) | 2,368,996 B | `cbfdba6a8a62f36224a4ff7093951d4e789ba891750bef8e845f411ea52e7a09` |
| `2026-w51-ja-es.text.md` | 54,940 B | `ded60d50a7363d3da98e07f2f2f579975bac1ff9af76478f46901b765e622f28` |
| `ABSTRACT.txt` | 308 B, 1 line | `209cd40fc181dd5ecb7b6f8ef403d2d3bcf992c1193f543a64f578b30c699d71` (unchanged) |

Both PDFs are 8 pages. Print/web `pdftotext` output is byte-identical
(52,801 B each).

## 2. P1 caption fix — FIXED, verified on the rendered card

- P1 card viewed: the caption under the cinema facade photo reads
  「映画館の外観。『VIVANT』は、全国443館で公開されました。（1面）」.
  The photo is plainly the building exterior (arched windows, balconies,
  ornate pink facade — Reims Opéra, Renhour48, CC0 per `assets/CREDITS.md`).
  Caption matches the image.
- `客席` = 0 in all 8 SVGs, both PDF text layers, `.text.md`, and all
  `.py` sources. Remaining `客席` hits in the edition dir are the
  historical record in `proofread-round2.md` (describing the old caption),
  `FIX-LOG.md`, and `WEEKLY-KIT.md` (describing the fix) — no live use.
- `映画館の外観` = 1× in `svg/p1-hyoushi.svg` and 1× in each PDF text layer.
- `content12.py:122` reads
  「映画館の外観。『VIVANT』は、全国443館で公開されました。（1面）」.
- P1 SVG SHA `43ee9138…` matches the claim.

## 3. Kiyomizu watermark — GONE, verified on the rendered card at 2×

- Placed asset `assets/kiyomizu-red-house.jpg` is the cropped version:
  960×668, SHA-256
  `4c0b0aced0fc008934e85a0247b26436d5964127341d8da27adcbc0d7266b7e6`.
- P3 SVG embeds exactly that asset: the base64 JPEG decoded from
  `svg/p3-bunka.svg` hashes to the identical SHA; placement unchanged
  (x=1439.5 y=200 w=422.5 h=290). P3 SVG SHA `8c36bc7f…` matches the claim.
- P3 photo viewed at 2× on the rendered card, plus a 2× bottom strip:
  no "REDMI NOTE 13 PRO", no "2026.06.18 06:49", no watermark remnant in
  any corner. Temple composition intact (roof, pillars, gate interior all
  present); the crop cuts only the bottom 52 px of foreground.
  (Crops saved in the scratch dir: `p3-photo-2x.png`,
  `p3-photo-bottom-strip-2x.png`.)
- P3 caption unchanged and correct:
  「清水寺の朝の風景。今年の漢字の発表は、12月14日です。」
  Credit 「写真：HAGAT hOMSZE — CC0（Wikimedia Commons）」 matches
  `assets/CREDITS.md` (Kiyomizu-dera, 18 Jun 2026, CC0).

## 4. All 8 rendered cards viewed — no defects

- **P1:** masthead, lead, gloss box, numbers box, quiz Q7–Q10, footer
  `Lucerna　SEMANARIO JAPONÉS VOL.8　Texto en japonés　Explicaciones en español`,
  `Página 1 de 8`. No overflow, no overlap.
- **P2:** feature, Nota glosses, numbers/words boxes, exercises Q11–Q28.
- **P3:** feature, Kiyomizu photo (see §3), culture calendar, Q29–Q46.
- **P4:** ekiden + J1 feature, table-tennis result box, Q47–Q64.
- **P5:** M-1 feature, microphone photo with correct caption
  「マイク。M-1の決勝は、12月20日です。」, Q65–Q82.
- **P6:** BOJ feature, chart bars correct (VIVANT 58 > 鬼滅 55.2),
  Q83–Q100.
- **P7:** A2/B1/B2 language columns, error clinic, reader letter,
  8 golden phrases with Spanish translations and page cites, Q101–Q112.
  「今日12月14日」 in the kanji feature box is consistent with the issue
  dates (Mon 14 – Sun 20 Dec 2026).
- **P8:** test Q113–Q150, Tokyo Tower photo with correct caption, all
  150 answer keys with Spanish notes.
- No overflow, overlap, clipped text, orphans, or wrong images on any page.
- **P8 true last baseline: SVG y = 2530.35** (max `<text y>` excluding the
  footer at y=2624; independently confirmed via PDF span origin
  1897.76 pt ÷ 0.75 = 2530.3). Guide 2560 — **29.7 px inside**. Measured
  via SVG `<text y>` and PDF span origins, not flow cursor or bbox bottom.
  P8 answer-zone min font 9.98 pt (≥ 9.75).

## 5. Fresh fact check against core-ja r5

- **78 claim checks run against `core-ja/content*.py`** (every number,
  date, name and rate in the articles and answers: VIVANT 58億/443館/
  19億/358万人, 鬼滅 55.2億, ちいかわ 193.6億/1326万人/136日/7月24日,
  紅白 42組/19:20–23:45/7組初出場/タッチ, ekiden 12月20日/10:20/
  21.0975 km/42.195 km/58校/29年連続/2年ぶり王座奪還, J1 12月16日/
  20節10試合, 卓球 1-8/中国4連覇/2028 LA新種目, M-1 12月20日/
  18:30/15時/1万2663組/10組/12月3日/1000万円/しんみ約4カ月,
  Mashle 2027年3月19日/16名/前田真剣佑, Lawson 2160円/12月1日/
  100万インプレッション, BOJ 12月17・18日/1.25%→1.5%/約31年/
  今年3回目/37年ぶりハイペース/12月6日報道/植田11月30日, 天皇杯
  12月23日, 全日本フィギュア 12月24日, 流星群 23時ごろ/1時間に60個,
  りくりゅう/言語化/酷暑日, 年賀状 85円/12月27日/受付12月20日,
  年末ジャンボ 11月24日, 国会会期末 12月12日, 御堂筋/OSAKA光/南座/
  鹿寄せ dates). **0 misses.**
- **All 150 P8 answer keys read and checked** (extracted to scratch
  `answers-extract.txt`): every Spanish restatement matches the core
  fact, including the computed ones (Q90: 58 − 55.2 = 2.8億円;
  Q31: 20 + 21 + 特別企画1 = 42組; Q21: 3万〜6万円; Q23: 1.5倍).
  True/false keys verified against the articles (Q61 ×, Q62 ○, Q63 ○,
  Q64 ×, Q76 ×, Q77 ○, Q78 ×, Q98 ×, Q99 ○, Q100 ○). Translation
  keys Q137–140 are correct Spanish renderings of the Japanese sentences.
  Q129–132 weekday logic matches Yu's diary (月よう日 14日, 木よう日
  17日, 土よう日 19日, 日よう日 20日). Q145–149 grammar keys correct.
  Q150 model text is 166 characters, as stated on the card.
- **Weekday/date pairings — all verified with `date -d`** (Asia/Tokyo):
  12/1 火 Tue, 12/4 金 Fri, 12/9 水 Wed, 12/12 土 Sat, 12/13 日 Sun,
  12/14 月 Mon, 12/15 火 Tue, 12/16 水 Wed, 12/17 木 Thu, 12/18 金 Fri,
  12/19 土 Sat, 12/20 日 Sun, 12/23 水 Wed, 12/25 金 Fri, 12/31 木 Thu,
  2027-03-19 金 Fri. Spanish weekday mentions in the answers
  (14 de diciembre lunes, 19 de diciembre sábado, 20 de diciembre
  domingo) also correct. The one "19日（金）" string found by a naive
  scan is the tail of "2027年3月19日（金よう日）", not a December error.
- **Spanish layer:** full ASCII-word inventory of all 8 SVGs reviewed.
  All Spanish; the only non-Spanish tokens are proper names
  (VIVANT, B'z, EBiDAN, CUTIE STREET, IMAX, TBS, ABC, ITTF, FC/FM,
  Mackenyu Maeda, Kiyomizu-dera, Midosuji), photo credits
  (Renhour48, HAGAT hOMSZE, Kelly Sikkema, Syced, Wikimedia Commons,
  CC0), and the 5 adjudicated TO-FILL boxes (see Notes). No English
  prose leaks in Nota glosses or answer notes; no residual Chinese
  (0 hits for 日语/本期/闪电/即学/读头/答案见 and simplified-only
  characters in `.text.md`). Japanese characters in Spanish notes occur
  only as quoted headwords (興行収入, 利上げ, 給付金, etc.) — the week's
  vocabulary being glossed, as in the core.
- **Freeze diff CJK accounting:** added CJK 21 = U+3000 ×8 (segmentation
  spacing) + 13 quoted Japanese headwords in Spanish notes
  (興行収入, 週, and P8 answer-note terms 流星群/利上げ/給付金/
  減税/宝くじ/敗者復活/紅白歌合戦/物価の上振れリスク/酷暑日/風物詩/
  言語化 fragments). All are terms present in the core article text,
  re-segmented as quoted glosses — no new Japanese article content.
  Latin added 424 (translation, expected).

## 6. Gates re-run by me (tools/venv/bin/python)

- **run.py:** TOTAL 150, 0 warnings (0 HEAD TOO WIDE / 0 FLOW OVERFLOW /
  0 BOX TITLE TOO WIDE). Levels A2 48 / B1 75 / B2 27. By page
  {1: 10, 2: 18, 3: 18, 4: 18, 5: 18, 6: 18, 7: 12, 8: 38}. By type
  {completa 50, opción múltiple 51, relacionar 12, construye una frase 8,
  verdadero o falso 11, cloze 13, Traduce 4, Redacción 1}. Model chars 166.
  Re-running `run.py` reproduced all 8 SVGs byte-identically (hashes
  unchanged before/after).
- **Freeze baseline (core-ja):** 8/8 reproduced; shipped core SVGs unchanged.
- **Freeze diff (core vs edition):** CJK added 21 / Latin added 424 —
  exactly as claimed; exit 0.
- **p8 extract:** 150/150 noted. **p8 compare:** CLEAN, missing=[],
  extra=0, keydiff=[137, 138, 139, 140] (E-section translation keys,
  expected per W50 precedent).
- **Occlusion audit:** selftest OK; edition 0 flags; core 0 flags;
  NEW vs core 0.
- **Boxtitle check:** 41 titles, 479 body lines, 0 DEFECT, 0 OBSERVE.
- **Spill sweep:** 35 boxes, 114 candidates, 0 SPILL (114 OBSERVE only).
- **ja-core-checks:** 8 golden phrases ×1, KINSOKU [], P6 chart rects
  `[('1540','1276')]`. **Bandscan:** collisions ok ok; chart labels
  『VIVANT』 ink end 221.08 < bar 338, 『鬼滅の刃』無限城編 ink end
  308.0 < bar 338.
- **Print/web text:** byte-identical (52,801 B each), 8 pages each.
- **P8 answer-zone min font:** 9.98 pt (≥ 9.75).
- No re-render was needed (cards/PDFs already built); no render lock
  was claimed.

## 7. Reader-facing checks

- **150 exercises:** stems 1–150 all present; answer keys 1–150 all
  present, each exactly once, in `.text.md` and on P8.
- **Answers distinct in `.text.md`:** 150 keys, 0 duplicates, 0 missing.
- **ABSTRACT.txt:** single Spanish line, no masthead-name title issue;
  reads as a Spanish summary of the issue.
- **Title:** P1 headline 『VIVANT』、公開3日で58億円 contains no
  masthead name. `Lucerna` appears only as the masthead/footer brand.
- **No internal labels / week numbers / language codes** on
  reader-facing pages: 0 hits for `2026-w51`, `ja-es`, `W51`, `w51` in
  SVGs, `.text.md`, and `ABSTRACT.txt`. `VOL.8` ×10 is the printed
  volume (masthead + footers), not a week number.
- **Pairing badge visible:** every page footer reads
  `Lucerna　SEMANARIO JAPONÉS VOL.8　Texto en japonés　Explicaciones en español`;
  P1 masthead carries 「日本語版」. Explanations fully in Spanish
  (Nota glosses, answer notes, section furniture).

## Notes (not defects)

- The 5 TO-FILL boxes (kanji result, Kōhaku songs, ekiden winners,
  M-1 winner, BOJ decision) remain boxed and unfilled — they depend on
  events on/after Dec 14 and are filled by the fill round, per KIT §6.
  This was adjudicated in rounds 1–3 and in core-ja r7 FINAL; the boxes
  are in the core itself, so the cascade faithfully reproduces them.
  Not re-litigated here.
- P3 "CUTIE / STREET" line break falls between the two words of the
  group name (normal line breaking, already adjudicated).
- P6 『VIVANT』 whole mid-line (core round-2 fix) holds; P7 frame title
  「今週のフレーム　Estructura」 fits (round-4 boxtitle fix holds).

## Issues

None.

**Verdict: FINAL — 0 issues.**
