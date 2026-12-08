# Self-proofread round 1 — 2026-w51-es-ko (2026-12-08, builder)

Method: full-text read of `2026-w51-es-ko.text.md` (1,383 lines, build 4
sources + re-export after the header fix), checked against the core
(`core-es`, FINAL) and the core KIT. Spanish target text verified
mechanically by the freeze diff (0 Han ideographs added; no long
pure-Latin string removed — the only two long removed fragments are
re-wrap splits, both verified still present in the edition SVGs), so
this round concentrated on the Korean explanation layer: dates/weekdays,
numbers, glosses, keys, and the P7/P8 furniture.

## Checks performed
- Weekdays re-checked with `date -d` (Europe/Madrid): 12-14 Mon, 15 Tue,
  16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 21 Mon, 22 Tue, 23 Wed,
  25 Fri, 31 Thu; 2027-01-15 Fri, 01-20 Wed, 01-26 Tue, 01-28 Thu,
  01-30 Sat, 02-06 Sat — all Korean notes match.
- Numbers cross-checked article/box/exercise/note: 400.000 / 125.000 /
  50.000 / 20 € / 2.870M / +98M / 205 / 100.000 / 1.807 / 104 casetas /
  1786 / 232 / 896 / 18 / 350 / 176 / 174 / 8.6% / 4.1% / 588,365 /
  +9.1% / −4,234 / 2.4M — all consistent between Spanish text and
  Korean notes. No invented numbers.
- TO-FILL: 19 markers, verbatim, same set as the core (P1 RAE director;
  P3 Goya nominations + Forqué winners; P4 J16 + Champions J6 results;
  P6 result box + pensions figure). Nothing pre-filled.
- Golden sentences (P7): 8/8 Spanish sentences verbatim from the core,
  each with one Korean gloss and a single (Página N) attribution
  appended once by the code — no duplicated attribution.
- Model text: 99 words (`len(MODELO.split()) == 99`, run.py).
- Answers 1–150: continuous, no gaps/duplicates (registry + P8 extract
  150/150 + three-way (b) 150/150). Keys 137/138 are Korean sentences
  (A2 번역 items, per pattern); Q150 prints `✓ 모범 답안은 이 면 H
  부분에 있어요(99단어)`.
- P8 separator: `— 제 N 면 —` (8×), Korean form per the W51 ×-ko
  pattern; no `PÁGINA` separator remains in the P8 SVG.
- Footer: `La Lucerna　스페인어 주간지 VOL.8　텍스트는 스페인어　해설은
  한국어`; page line `제 {n} 면 / 총 {total} 면`; gloss prefix
  `해설 — `; kicker `스페인어 주간지　VOL.8　EL GORDO　LA INVESTIDURA
  EL CINE` (spacing 10.0, measured to the core width).
- No CJK remains in the build sources; no Chinese characters in the
  edition SVGs (freeze diff: 0 added Han ideographs).

## Observations accepted without change
- O1 `Cinco claves` gloss condenses the Spanish body: the Korean
  `핵심 5가지, 숫자는 지어내지 않았어요.` drops the `: el resultado
  llega en el VOL.9` clause, which stands in the band text directly
  above (`결과는 VOL.9에`). Same condensation as es-it's O1.
- O2 The two boxtitle OBSERVEs (inherited, empty-space overhang, better
  than the core): P2 `LA NAVIDAD EN LAS CALLES　크리스마스 시장`
  +80.0 px vs core +112.0; P5 `BENIDORM FEST, EN CIFRAS　숫자로 보기`
  +34.7 px vs core +17.7. Overhang into empty column space, no overlap,
  no clip.
- O3 The `BENIDORM O SERIES` box and the `UNA SEMANA, CINCO CITAS` box
  have no Korean gloss — confirmed: none in the core either.
- O4 Registry keydiff [137, 138, 150] explained in the KIT §3 (Korean
  번역 keys + 쓰기 explanation label).
- O5 The P7 letter's full-width parens `（ejemplo, escrito por la
  redacción）` are core Spanish target content, kept verbatim.
- O6 Q23 note renders the tió's «caga» as `«똥»처럼` — faithful to the
  Spanish (`un tronco que «caga» regalos`) and to the tradition the
  article itself states; kept.
- O7 The P2 `¿Y TÚ?` Korean prompt drops the `las mejores salen en la
  página 7` clause (same as es-it); the letters section itself carries
  the promise, and the P7 note states it in Korean.
- O8 P7 quote-6 gloss is a one-line condensation (`크리스마스 휴식 전
  마지막 라운드: 12월 19–20일.`), written short from the start to hold
  the fixed quote cell in one line — same approach as es-it's fix
  (which had to shorten a two-line gloss after the occlusion audit
  flagged it).

## Verdict

**No open findings.** Build 4 is self-proofread clean; ready for the
independent proofread round (dispatched by the coordinator).
