# WEEKLY KIT — 2026-w51-it-ru

## §1 Edition

- **Edition:** 2026-w51-it-ru
- **VOL.:** VOL.8
- **Issue week:** 2026-12-14 – 2026-12-20
- **Target language:** Italian (it)
- **Reader language:** Russian (ru)
- **Source core:** `production/2026-w51/core-it/` (FINAL)
- **Fan-out scratch:** `hidden_files/w51/scratch-fanout-it-ru-dec08/`
  (`apply_fanout.py`, `render_driver.sh`, `build2.log`, gate logs)

## §2 Build

- **Build:** build 2 (final). Build 1 had two defects, fixed in source:
  P7 Manzoni NOSPACE (B1 bridge shortened) and P8-keys FLOW OVERFLOW
  (keys gap 0.5 → 0). See `FIX-LOG.md`.
- **run.py:** TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE, 0 NOSPACE.
- **checks.py:** PASS.
- **Pages:** 8. **Exercises:** 150.
- **By page:** P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38.
- **By level:** A2 46 / B1 71 / B2 33.
- **Model text:** 87 words (P8 H, ex. 150).
- **By type:** Дополните предложение 62 / Выберите ответ 61 /
  Соотнесите слова 12 / Составьте предложения 7 / Верно или неверно 3 /
  Найдите ошибку 4 / Письмо 1.
- **P8 answer font floor:** 9.75 pt (13 px).
- **P8 last key baseline (measured):** 1905.69 pt = 2540.92 SVG units,
  inside the 2560 guide (margin 14.31 pt / 19.08 units). Last key:
  73. tesoretti. SVG measurement agrees: 2540.90. Flow-cursor value
  NOT used.
- **TO-FILL spots (5, verbatim/boxed/unfilled):** Sanremo 2027 23 Big +
  Giovani winner (P3); Serie A MD14 Monday 7 Dec games (P4);
  Champions League MD6 8–9 Dec (P4); Serie A MD15 results 11–14 Dec
  (P4); manovra commission votes 16 Dec (P6).
- **Render:** `render.py` rc=0, 2026-12-08T08:55:26Z. Fat print PDF
  11,150,542 B → jpeg_passthrough slim 504,506 B (4.5%). Cards
  8/8 rendered. Lock claimed 08:51:52Z, released 08:55:45Z.

## §3 Files

| File | Bytes | SHA-256 |
|---|---|---|
| `La-Lucerna-VOL8-it-ru.pdf` (print, slim) | 504506 | f9c7b9c54b2efe52c986259e3270d5bc9dde2051dae32762abb5a6dafaf50373 |
| `La-Lucerna-VOL8-it-ru-web.pdf` (web) | 1107557 | 8ca4429eb883a7829c8b695789718011f283ae0a851e9802d4b9964869583ef2 |
| `2026-w51-it-ru.text.md` | 57745 | 7c994a7bb4c85be6096b95a156a3ce42d42bea5eaf9c6cf878a8fef32bf5a7ea |
| `ABSTRACT.txt` | 407 | 1f4d2255759c76ebf8fef7118ffc54f1d214d2e4f7ccc90f54553e73910cfd7d |

ABSTRACT (Russian, single line): `La Lucerna, еженедельник на
итальянском для изучающих итальянский язык: Dunesday в кино, дорогое
Рождество, состав Санремо-2027, Серия А, Алекс Фонтана выигрывает
X Factor и проект бюджета — 8 страниц, уровни A2–B2, 150 упражнений
с ответами.`

## §4 Gates (all PASS)

| Gate | Result |
|---|---|
| `run.py` TOTAL / OVERFLOW / HEAD TOO WIDE | 150 / 0 / 0 |
| `checks.py` | PASS |
| Freeze baseline (core vs edition SVG) | 8/8 byte-identical |
| Freeze diff | added CJK 36 (all U+3000), added Latin 199 — adjudicated, explanation-layer only; target text unchanged |
| Registry three-way check | core 150, edition 150, sets equal; only mismatch ex. 150 (parenthetical key translated, never printed as a key); notes identical 38 / translated 112 |
| `p8.py` extract | 150/150 |
| `p8.py` compare vs core | CLEAN, keydiff=[] |
| Occlusion audit | 0 flags (selftest OK) |
| Boxtitle check | 0 DEFECT, 0 OBSERVE, 0 marginal (32 titles, 334 body lines) |
| Spill sweep | 0 SPILL (29 boxes, 133 candidates, 133 OBSERVE) |
| Head check | PASS, 0 defects |
| Text layers | print == web (plain + layout), slim == fat (plain + layout), all byte-identical |
| Self-proofread round 1 | 0 issues (all 8 pages read from SVG dumps) |
| Card visual inspection | 8/8 cards viewed, 0 defects (P1 kicker, P7 Manzoni image, P8 keys bottom verified) |

## §5 Per-page SVG SHAs (build 2, re-verified after render — unchanged)

| Page | SHA-256 |
|---|---|
| p1-prima | 462b027671a9020e0e94d3790fc0666c51d7b2051ee7e5ffbd0a1dc814ebbdd0 |
| p2-vita | 2262b71690afd46d4ecefc131f30abf5c4b1fe1ed9e7edb6ca5d2092e484a913 |
| p3-cultura | 1f715c6d588a3f3d4791e2357cc2f06721b737af30d4895a88164f74debd3a1b |
| p4-sport | 24cd0515524c4e806badb790d41903ed9b5ac8974c294aa934b012f899c9e682 |
| p5-giovani | e69f1ead2a48977b8d9559365ec4a2a8fcf51b53274c2cac69b2f239a70a894f |
| p6-approfondimento | 180b688cc0e02adcd04619ac8d195c4b178404810a016ff05d3bb68a68be0338 |
| p7-lingua | 490bb399b4c461f793a8cfbe495ac035607315d6d5d739bb4ad3ca1602664a72 |
| p8-valutazione | 2b98336a4f0c7e2cb4f0eca48ef389c8a83afee1e836eb132fcb2b590dfff9dd |

## §6 Cards

| Card | SHA-256 (first 16) |
|---|---|
| p1-prima.png | 18e3a936600ee41b |
| p2-vita.png | ee8578afb716ff49 |
| p3-cultura.png | cf2c0c1c931983ba |
| p4-sport.png | eb7ae4dba0702245 |
| p5-giovani.png | f18f069b2b80398e |
| p6-approfondimento.png | ea85551f018c4f7b |
| p7-lingua.png | d1abb646e74d3165 |
| p8-valutazione.png | 66a19acedd839a67 |

## §7 Notes

- Explanation layer translated to Russian per W50 it-ru precedent;
  Italian target content byte-identical to core-it (freeze diff
  adjudicated, §4).
- `svglib.py` byte-identical to W50 it-ru `svglib.py` (`_D5_READER =
  "ru"`, `_run_w` unkerned advances); `bslib4.py` ported from W50
  it-ru (P8-keys lh clamp 1.08, `match_set` instr wrapping), differs
  only in the VOL.8 footer.
- `etvous` uniformly `Напишите…` (formal -te) in all 4 boxes.
- P8 `Scrittura` check changed to `== "Письмо"`; key 150 prints the
  ✓ form.
- Grammar-formula notes stay Italian; 38/150 notes identical to core,
  112 translated.
- No commit/push/git actions taken (forbidden by task). Independent
  proofread to follow.
