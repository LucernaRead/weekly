# WEEKLY-KIT — 2026-w51-ja-es (VOL.8, Dec 14–20, 2026)

Japanese-target edition for SPANISH readers. Fan-out of `core-ja`
(round-3 independent proofread FINAL, 0 issues), re-fanned-out
2026-12-07 from the FIXED core-ja (round-7 FINAL, r5 render) —
cascade fixes: P1 caption `映画館の外観。` + Kiyomizu watermark crop;
see FIX-LOG §5. Target-language content (Japanese articles, headlines,
exercises) byte-identical to the core; explanation layer (glosses,
exercise instructions, P8 answer notes, F-MAIL) fully in Spanish.

## 1. Files

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-JA-ES.pdf` (print) | 803507 | `0951b269e2d2d5d74dff15ffc5bd8a1c9299f5575d0aff701b025e6a9d161d69` |
| `Lucerna-VOL8-JA-ES-web.pdf` (web) | 2368996 | `cbfdba6a8a62f36224a4ff7093951d4e789ba891750bef8e845f411ea52e7a09` |
| `2026-w51-ja-es.text.md` | 54940 | `ded60d50a7363d3da98e07f2f2f579975bac1ff9af76478f46901b765e622f28` |
| `ABSTRACT.txt` | 308 | `209cd40fc181dd5ecb7b6f8ef403d2d3bcf992c1193f543a64f578b30c699d71` |

Print PDF: render via `tools/run_build.py` (run+render in scratch copy) —
CairoSVG fat PDF → `jpeg_passthrough.py` (A4×150 PPI, q80)
→ `font_dedup.py` 803,507 B (< 1 MB target ✓; cascade render
2026-12-07, no extra slimming needed).
Web PDF: `tools/webpdf.py`, real text layer; print/web `pdftotext` plain +
layout byte-identical (52,801 B each). Both PDFs 8 pages.

SVG SHAs (edition `svg/`):

| Page | SHA-256 |
|---|---|
| p1-hyoushi.svg | `43ee91382eea2e724c6affffc9d6ba06b957eb0da90724d672269ab49e2ac11b` |
| p2-kurashi.svg | `d5ae083330f63d9dfa817d935f1dbb8fe4258d3092a7d3471099d4656e5c2dc3` |
| p3-bunka.svg | `8c36bc7fc88d18d9c4dfb0b6b60b4aebdb491977ef11ecd1497fff6348ad3ca5` |
| p4-supotsu.svg | `a60cf7a78c0941ecb189bcf131924de72482c0bc2b7e2b19c612af9e56dc5fc3` |
| p5-wakamono.svg | `3f1719554c9d6ca1b1b86e31ac4d827eb2282205a79e4c93bfe4964b8f188010` |
| p6-fukayomi.svg | `1176eb7fb2ec1c0f203c3a8689e9aa415ee5fb58d6af40e2f905db742066b523` |
| p7-kotoba.svg | `e4b914dc8367a73f50c66ce83d66e4821c35bad92c24a2e49aa6dcb5b239a8d9` |
| p8-tesuto.svg | `8d4a517cc20589d1c8a48f73bab21f328fb50d3d94a7e44af1291edbde961985` |

## 2. Edition facts (from core-ja KIT §2, verified fresh in round 1)

- Lead 『VIVANT』 ¥5.8B in 3 days (Dec 4 Fri release, 443 cinemas; day 1: 1.18M /
  ¥1.9B; 3-day 3.58M / ¥5.8B+; per 興行通信社調べ; beat 2025 『鬼滅の刃 無限城編』
  ¥5.52B; drama S2 finale 21.8% Kanto, Video Research).
- Geminids peak ~23:00 Mon Dec 14, moon sets ~21:00, 35–40/hr ~21:00,
  ~60/hr 00:00–02:00 Tue Dec 15 (NAOJ).
- BOJ meeting Thu Dec 17–Fri Dec 18, rate 1.25% → 1.5% policy communicated
  to government (Kyodo Dec 6); Gov. Ueda Nov 30 Nagoya speech.
- Kanji of the Year Mon Dec 14, Kiyomizu-dera, since 1995.
- Kōhaku Thu Dec 31 19:20–23:45, 41 groups + 1 special = 42, 7 debuts,
  special Inaba Hiroshi (B'z) singing 「タッチ」.
- M-1 final Sun Dec 20 18:30, 12,663 entries, 9 finalists + 1 revival = 10,
  prize ¥10M.
- Ekiden Sun Dec 20, Kyoto, 58 schools, women 10:20 (5 legs, 21.0975 km),
  men 12:30 (7 legs, 42.195 km).
- Table tennis mixed team World Cup Nov 29–Dec 6 Chengdu,
  final Japan 1–8 China.
- Year-end jumbo Nov 24–Dec 25, ¥300/ticket, ¥1B incl. front/back,
  ¥1M prizes 1.5× last year, draw Thu Dec 31.
- Chiikawa: 136 days, 13.26M viewers, ¥19.36B cumulative, 4th weekend ranking.
- Lawson fukubukuro: Dec 1 (Tue) 7:00, ¥2,160 tax incl., official X preview
  1M impressions.
- Mashle live-action: Mackenyu Maeda lead, Fukuda Yuichi director,
  16 additional cast, release Fri Mar 19, 2027.

## 3. Exercises

TOTAL 150 (P1 10 / P2 18 / P3 18 / P4 18 / P5 18 / P6 18 / P7 12 / P8 38).
Levels A2 48 / B1 75 / B2 27. Types: completa 50, opción múltiple 51,
relacionar 12, construye una frase 8, verdadero o falso 11, cloze 13,
Traduce 4, Redacción 1. Model text 166 chars.
MCQ key balance: 51 three-option A17/B17/C17 + 13 two-option A7/B6;
single-letter keys 64 (A24/B23/C17).

## 4. Gates (all pass, `gates/gates-ja-es.json`, 2026-12-07 cascade re-run)

- run.py log: TOTAL 150, 0 HEAD TOO WIDE / 0 FLOW OVERFLOW / 0 BOX TITLE TOO WIDE.
- p8.py extract 150/150; compare CLEAN, keydiff=[137, 138, 139, 140]
  (E-section translation keys — Spanish sentences vs core Chinese sentences;
  same as W50 precedent, expected).
- Freeze repro 8/8 (SVG hashes match a clean rebuild).
- Freeze diff vs core: CJK added 21 chars — U+3000 ×10 (footer/band separators
  + re-wrap artifacts of unchanged Japanese text) + 11 Japanese headwords
  quoted inside Spanish explanation notes (p1 興/収; p7 週; p8 流星群/利上げ/
  減税/給付金/物価の上振れリスク/言語化/酷暑日/風物詩/紅白歌合戦/興行収入/
  今年の漢字/値引き/初出場/宝くじ/敗者復活/ます/「見に行く」 — same classes
  as W50's adjudicated 13). Latin added 424 strings (Spanish layer).
  No residual Chinese explanation strings remain.
- Print/web text: PyMuPDF position-sorted token diff 0, pdftotext identical.
- P8 answer-zone min font 9.98 pt (≥ 9.75); **P8 last-baseline y = 2530.3**
  (true baseline: SVG `<text y>` 2530.348 = PDF span-origin 2530.3;
  guide 2560, 29.7 px margin); P8 level chips match core (A2 9 / B1 24 / B2 2).
- §1.1 SVG audit: VOL.8 ×10, paper fills 8, off-palette none.
- Spill sweep: 0 SPILL. Occlusion audit: 0 flags (core 0, NEW 0).
  Boxtitle: 0 DEFECT (41 titles, 479 body lines).
- ja-core-checks: 8 golden phrases ×1, KINSOKU line-start hits [],
  P6 chart rects `[('1540','1276')]`; bandscan: collisions ok ok,
  chart labels 『VIVANT』 ink end 221.08 < bar 338,
  『鬼滅の刃』無限城編 ink end 308.0 < bar 338.
- D2 junctions: 1915 junctions, 188 spaced, **minimum spaced ink gap 2.4 px**
  (P5 y=1771.5 `___` → `時に始まります。`; P8 y=1870.4 `impuestos se llama` →
  `減税`); 0 zero-width gaps. Negative-mid rows are unspaced run-splits whose
  following run begins with U+3000 (verified in SVG); same classes in core.

## 5. Furniture (Spanish)

- Footer: `Lucerna　SEMANARIO JAPONÉS VOL.8　Texto en japonés　Explicaciones en español`
- Page: `Página {n} de {total}` — Gloss prefix: `Nota — `
- P8 separator: `— Página {N} —`
- Bandscan center: `Semanal`

## 6. TO-FILL (5, boxed and unfilled — never invent results)

1. P3 — 今年の漢字 winning kanji (announced Mon Dec 14).
2. P3 — 紅白曲目発表.
3. P4 — 高校駅伝 winners, men + women (races Sun Dec 20).
4. P5 — M-1 winner (final Sun Dec 20, 18:30).
5. P6 — 日銀 decision result (meeting Dec 17–18).

## 7. Proofread

- Round 1 (builder self-proofread, 2026-12-07): `proofread-round1.md` —
  **FINAL — 0 issues.** All 8 cards visually inspected; all 150 keys checked;
  all dates verified with `date -d` (Asia/Tokyo).
- Round 2 (independent proofread, 2026-12-07): `proofread-round2.md` —
  **NOT FINAL — 1 issue** (P1 caption `映画館の客席` misdescribes the
  facade photo). Fixed by the cascade (§5 of FIX-LOG).
- Round 3 (cascade self-proofread, 2026-12-07): `proofread-round3.md` —
  **FINAL — 0 issues.** Both cascade fixes verified on the cards
  (P1 caption `映画館の外観。`; P3 watermark gone at 2×); all 8 cards
  re-read visually; gates re-run ALL PASS.
- FIX-LOG: `FIX-LOG.md` (P8 overflow round 1 + round 2 shortenings,
  P1 gloss occlusion fix, P7 frame-title boxtitle fix).

## 8. Build notes

- Fan-out pipeline: `hidden_files/w51/scratch-fanout-ja-es-dec07/`
  (translations built from W50 `scratch-ja-fanout-C/translations.json` es values
  + 155 new Spanish strings; 253 unmapped = Japanese-only target text).
- Render lock claimed 21:11:25Z, released 21:15:52Z (run_build + webpdf).
- Cascade re-fan-out: `hidden_files/w51/scratch-cascade-ja-es-dec07/`
  (scripts copied from the fan-out scratch, paths repointed; candidates
  re-dumped from the fixed core: 730/730 unchanged; translations.json
  semantically identical to the original build). Only p1 + p3 SVGs
  changed vs the original build. Render lock claimed 22:24:05Z,
  released 22:27:13Z (run_build + webpdf), 1,194 MB available.
- No git operations performed (commit/push forbidden for this task).
