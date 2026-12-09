# FIX-LOG — W51 ko-ru fan-out (VOL.8), build 1 → build 4

Date: 2026-12-08. Builder: fanout-ko-ru-dec08. Core: `core-ko` FINAL (round 3,
0 issues). No commit/push (builder never commits).

## Build 1 → fix round F1–F4 (build 2)

Build 1 (`run.py`): TOTAL 150, levels/pages match core. One defect class:
**P8-keys FLOW OVERFLOW ×15, ends y=2585 vs bottom 2540 (45 px over)**.
Gates on build-1 SVGs: boxtitle **6 DEFECT**, spill **3 SPILL** (all P2 date-strip
labels wrapping, +8.76 px). P7 col3 ended 1889.8 (teaser 2631.8, intruding into
the footer band).

Root causes (all measured with `wrap()` / `text_w()`, not guessed):
- P8 keys: 44 two-line keys; corrected height model
  (`size + nlines×size×lh + gap` per para) totals 5309 px vs 4848 px capacity
  → 461 px over.
- Box titles: `Flow.box` draws the title on ONE line (`p.text`, no wrap), so
  the whole line (Korean + Russian) must fit the 404.5 px inner width.
- P2 date strip: Russian labels wrap at 19 pt / 378.5 px.
- P7 col3: err2 note +27 px, lcn +29 px, lcn2 +116 px vs core.

Fixes (count-verified `fix_layout_ru.py`, 42 replacements; map updated in
parallel via `update_map_f4.py` + regenerated `map.json`, 232 entries):
- 6 box titles shortened: "Неделя в цифрах"→"Цифры недели",
  "Содержание номера"→"Содержание", "Как защититься от гриппа"→"Защита от гриппа",
  "Культурный календарь декабря"→"Культурный календарь",
  "Молодёжь в цифрах: декабрь"→"Цифры молодёжи",
  "Экономика недели в цифрах"→"Цифры экономики".
- P2 date strip (3): "конец предварительного расчёта налогов"→"конец расчёта
  налогов"; "праздник Тонджи в Унхёнгун"→"Тонджи в Унхёнгун";
  "Тонджи (зимнее солнцестояние)"→"Тонджи". All verified 1 line at 19 pt.
- P7 col3 (3): err2 →"Каток «открывается»: «열리다»."; lcn →"Пример письма от
  редакции."; lcn2 →"Примечание: настоящих писем не поступило — печатаем пример;
  переносится в VOL.9." (6→3 lines; saves 143 px; col3_end 1889.8→1747.3,
  teaser 2631.8→2489.3).
- P8 notes (30 strings, 34 keys → 1 line each; saves ~525 px ≥ 461 px needed):
  e.g. "Показатель заболеваемости гриппом — 48,2 на 1000 человек."→"Заболеваемость
  гриппом — 48,2."; verb-form notes →"X → Y" form ("이기다 → 이겼어요");
  "Чон Доён получила приз…"→"Чон Доён — лучшая актриса («Голубой дракон»).";
  Q150 note →"Образец текста — в разделе H (151 знак).". 10 keys stay 2-line by
  design (Q79–82, Q133–136, Q140, Q150) — within budget. All shortened strings
  are NOTES, not registry keys — p8 compare stays clean except Q137–139.

Build 2: **0 overflows**; P8-keys ends 2487; P7 teaser 2489.3.
Boxtitle re-run: **2 DEFECT** remain (P3 +47.8, P6 +32.6); spill 0.

## Build 2 → fix round F5 (build 3)

P3/P6 titles still overhung by the same amounts: shortening the Russian tail
alone did not help because the title is ONE unwrapped line — the Korean head
counts too. Measured full lines with `text_w()` (23 pt bold):
"12월 문화 달력　Культурный календарь" = 437.1 px vs 404.5 px budget.
Fix (`fix_layout2_ru.py`, 2 replacements; map entry 89/156 updated):
- "12월 문화 달력　Культурный календарь"→"12월 문화 달력　Календарь" (300.1 px).
- "이번 주의 경제 숫자　Цифры экономики"→"이번 주의 경제 숫자　Экономика"
  (345.2 px).
Build 3: 0 overflows; boxtitle **0 DEFECT**; spill 0.

## Build 3 → fix round F6 (build 4, final)

Occlusion audit on build 3: **4 TEXTX flags on P8** — the F match_set instruction
"Подберите слово к определению" (323.7 px at 19.5 pt) is drawn unwrapped from
x+196 in a 422.5 px column (budget 226.5 px), spilling ~97 px into column 3 and
colliding with the H model-example line ("예: 12월 18…"): overlaps 10–25 px on
'예', '월', ': 12', '18'. Visible on the P8 card (instr cut off mid-word:
"Подберите слово к опреде…").
Fix (`fix_occlusion_ru.py`, 1 replacement; map entry 22 updated): instr →
**"Слова и определения"** (211.0 px, fits). Siblings all use a short noun-phrase
instr here (en "Match word to definition", de "Wörter zuordnen", nl "Woord en
betekenis", pt "Ligar as palavras", it "Abbina le parole", es "Palabra y
significado").
Build 4: 0 overflows; occlusion **0 flags**; boxtitle 0; spill 0; all gates
re-run green (see KIT Measurements).

## Render notes

- Render lock contention: driver window 1 (21:02–21:43 UTC) expired after 480
  attempts without winning the lock (5 holders in between); driver window 2 was
  killed by a runtime restart at ~22:03; driver window 3 claimed the lock at
  22:04:23 and rendered build 3 (print 53,750,179 B, web 2,349,466 B). Build 4
  rendered in driver window 4 (lock claimed 22:44:50, released 22:49:50).
  No other holder's lock was touched at any point.
- Memory gate: available 521 MB at window 1 start, 596 MB at window 2,
  1094 MB at window 3, 1732 MB at window 4 (≥500 MB each time).
- Print PDF 53,750,175 B: CairoSVG FlateDecode raw pixels, same as core
  (55,071,970 B) — not a defect.

## Final artifacts (build 4)

- Print PDF `Lucerna-VOL8.pdf`: 53,750,175 bytes,
  SHA-256 `038a98e38ac2deca537313ce761096207db107e4d757bde740657f7d3186b952`
- Web PDF `Lucerna-VOL8-web.pdf`: 2,349,465 bytes,
  SHA-256 `4ca69a940888d2781435cbf41b0d1107bfbfc18eb30533009860f4ff1c57bbd6`
- Text `2026-w51-ko-ru.text.md`: 65,236 bytes, 150 exercises,
  SHA-256 `8a30755ad2d31b5d79d86d1a324cfc33cd379ecbf7948df130ac82cb31fa9511`
- `ABSTRACT.txt`: 607 bytes,
  SHA-256 `67f5817b6c1f924462bed40ebd0f5df34f79e5d54c04184237beebf56b932ee6`

## Not fixed / carried over

- None in this edition. TO-FILL items are the core's (relegation playoff result;
  VOL.9 carry-overs) — see KIT.
- Freeze-diff U+3000 delta: core 134 → edition 125 (−9). Nine strings whose
  Korean head + U+3000 separator became pure Russian in translation; not a
  defect (en-ru precedent was +9; direction depends on which strings keep a
  Korean head).
