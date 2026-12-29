# WEEKLY-KIT — 2027-w01 Japanese (ja) fan-out, Russian reader edition (ja-ru), VOL.11

- Target Japanese, reader Russian. Week 2027-01-04–01-10, VOL.11,
  8 pages, A2–B2, 150 exercises (A2 48 / B1 75 / B2 27; per page
  10/18/18/18/18/18/12/38; types дополнение 50, выбор ответа 51,
  соответствие 12, составление предложения 8, верно/неверно 11,
  выбор в тексте 13, перевод 4, письменная работа 1). Japanese core
  text byte-identical to core; explanation layer rewritten natively
  in Russian.
- Core: `/home/hatch/workspace/weekly-git/production/2027-w01/core-ja/`
  (independent proofread round 3: zero new findings; NOT FINAL only
  for the 7 by-design TO-FILL bridges). Core four SHA recomputed at
  start, all match dispatch/core KIT: text
  `1848326c40886be3561bbbfce7aaac926a919a437b09ba22e19cbae69d8cc804`
  38,971 B; print
  `9f836cfc347a24a26abe0c82609ad0a4d86085a3a55113f88bfd2ec8574752f9`
  925,848 B; web
  `cc4471b80807503d563a77c7ce00c5a4d5a10f85e5aa5b59f3338155dc229d2d`
  1,777,119 B; ABSTRACT
  `ee445ebe64802e72a503d0bca20caea51dfe8af8aa488d13414975f9e1e13384`
  313 B.
- Reference editions: W53 ja-ru (Russian furniture, badge, gloss
  prefix, font layer, PDF naming) and W01 ja-en (map structure).
  Masthead pairing badge 日本語版 VOL.11 retained; footer
  `Lucerna　ЯПОНСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.11　Текст на японском —
  Пояснения на русском`; page line `Страница {n} из 8`; gloss
  prefix `Пояснение — `; P8 separator `— Страница {n} —`; PDFs
  `Lucerna-VOL11-ja-ru.pdf` / `Lucerna-VOL11-ja-ru.web.pdf`.
  Furniture: Главная тема, В этом номере, Слово недели, Короткие
  новости, Молниеносная викторина, А теперь вы, Упражнения со
  страницы N, Ответы на странице 8…, Клиника ошибок, Модель недели,
  Уголок читателей, Фразы недели (дословно из статей номера),
  Следующий номер, Тест и ответы, Ответы — по страницам; найдите
  свой номер; `единственно верного ответа нет`; Russian date forms
  and 24-hour colon times (8:40, 9:30, 14:00, 17:00–18:00).
- Fonts: Japanese core → Noto Serif/Sans CJK JP face only (no SC
  face); Russian sans → Noto Sans (`_D5_READER=ru`), Russian serif
  (P8 notes, Q137–140 translation keys) → Noto Serif measured with
  the Medium face (core-ru parity, Cyrillic word spacing intact);
  Latin labels Newsreader; masthead UnifrakturMaguntia. Layer
  markers off (identity seg_*/mark_reader) as W53 ja-ru; D2
  trailing-space fix kept from core svglib. pdffonts print+web
  verified: CJK JP faces only, no SC.
- Trend/fact sources: core KIT + `hidden_files/w01/trend-ja.md`
  (researched 2026-12-28); no new facts introduced in the Russian
  layer. Dates/weekdays re-verified `date -d` Asia/Tokyo
  (Jan 4 Mon – Jan 10 Sun, Jan 11 Mon, Jan 16 Sat, Jan 17 Sun,
  Jan 23 Sat, Jan 24 Sun; Dec 31 Thu, Jan 3 Sun).
- Headline `仕事始めの月曜、街が動き出す`; excerpt seed (ja family,
  exercises=150): `1月4日（月よう日）は、仕事始めです。`
  Recorded here only; this builder does not publish.

## Contents (same as core)

P1 shigoto-hajime lead + turning-twenty secondary + quiz; P2 first
working day, Daihakai, first market, Shōkan, nanakusa-gayu, kagami-
biraki; P3 turning-twenty ceremonies, Tōka Ebisu, Kōhaku bridge;
P4 Spring High volleyball, Hanazono rugby, high-school soccer,
university rugby, Hakone bridge; P5 twenty-year-olds and Common
Test candidates; P6 adult at 18, celebrated at 20, 10-municipality
chart; P7 three-level language focus, error clinic, pattern
〜までに〜てください, editor's example letter, 8 golden phrases,
VOL.12 preview; P8 test + 150 answers with Russian notes.

## TO-FILL (7, carried verbatim, Japanese bridges unchanged)

1. P1 Daihakai day share-price movement — after Jan 4 trading.
2. P3 turning-twenty ceremony scenes — after Jan 10–11 ceremonies.
3. P3 Kōhaku result — after Dec 31 broadcast.
4. P4 Spring High volleyball champions — after Jan 10 finals.
5. P4 Hanazono champion — after Jan 7 final.
6. P4 university rugby champion — after Jan 10 final.
7. P4 Hakone Ekiden overall winner — after Jan 3 return leg.

No result pre-written; no exercise answer depends on a TO-FILL.

## Build reproduction

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-ja-ru/`
(map.json 217 entries / 468 replacements, replacements.py,
apply_map.py two-phase count-verified, patch_libs.py, registry.tsv,
run/gate/render logs). Python
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`.

1. Copy core sources/assets to edition dir; apply_map.py replaces
   only the Chinese explanation layer with Russian; patch_libs.py
   ports the W53 ja-ru svglib Cyrillic serif routing
   (`_D5_READER=ru`), count-asserted. Build sources never edited
   with muse.write/edit.
2. `run.py` in a scratch copy (OUT repointed there by construction),
   SVG copied back to the edition dir: TOTAL 150, zero warnings.
3. Render under atomic lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d` (mkdir,
   owner.txt verified mine before rendering and before release,
   only own lock released; MemAvailable 2,680 MB at claim,
   2,939 MB before webpdf): `render.py` → cards 1950×2700
   (4× supersample, D2 fix) + raw print PDF;
   `tools/webpdf.py svg <scratch>/web-raw.pdf`.
4. Print: `tools/jpeg_passthrough.py` + `tools/font_dedup.py`.
   Web: `tools/flate_to_jpeg.py --quality 80`.
5. Text: `textmd.py . 2027-w01-ja-ru 2027-w01-ja-ru.text.md
   'Lucerna Японский еженедельник VOL.11 — 仕事始めの月曜、街が動き出す・二十歳のつどい・七草'`
   exported from source literals.

## Measurements / gates

- run.py TOTAL 150, zero FLOW/HEAD/BOX/OPTION warnings (one initial
  P4 FLOW OVERFLOW fixed by shortening the P4 gloss to two lines;
  連覇 is explained in the side box and answer note #57).
- freeze baseline (core): 8/8 SVG byte-identical, core unchanged.
- freeze diff vs core `--strict-cjk`: added CJK 0. Added Latin
  strings 20 (Latin/digit fragments inside Russian notes/furniture,
  adjudicated; no Japanese core string added).
- p8.py compare: CLEAN, 150/150 noted both sides, keydiff
  [137, 138, 139, 140] (translation keys in Russian, expected).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 0 DEFECT (35 titles, 487 body lines).
- spill_sweep: 0 SPILL (124 OBSERVE).
- ja-core-checks: golden PHRASE=1 each (8), kinsoku [], TO-FILL=7,
  VOL.11=10, VOL.10=0.
- pdftotext print = web byte-identical, 61,222 B each (>0);
  8 pages both, 1462.5×2025 pt.
- Web flate q80 render diff (72 dpi mean abs) 0.000070 ≤ 0.0005
  (worst page 0.000324).
- pdffonts: print CJK JP + Noto Sans/Serif + Newsreader (no SC);
  web Lucerna-prefixed JP likewise.
- P8 answer max baseline y=2515.05 (true SVG text y, footer
  excluded), answer min font 13.3 px.
- All 8 cards viewed full-size; no overflow, overlap, footer
  intrusion, or Cyrillic spacing collapse.

## Deliverables SHA-256

- `2027-w01-ja-ru.text.md` 40,653 B
  `ea8e0bb36781b5b3823ccaba7b9d0d15036f283c11da8870b9c8304db9432071`
- `Lucerna-VOL11-ja-ru.pdf` 901,833 B
  `aaab735fee2e388e68e21062fdfca6befb6a52d60bc0a113e66a6e5b16554155`
- `Lucerna-VOL11-ja-ru.web.pdf` 1,527,877 B
  `e914811bb2804edbcb71394e0db04f27ac268d93fefa7db483565b0c7a780382`
- `ABSTRACT.txt` 809 B (Russian single line, no ASCII double quotes)
  `9ccb34e41fbcd4b3c4cf2140ff68d454a8de7614c988d62ce92f77990b74d8ec`

## Proofread record

Builder self-proofread round 1 complete; see `proofread-round1.md`.
Not FINAL — independent proofread required (SOP §8), and the 7
TO-FILL bridges must be filled after their events with a full
re-proofread before publication. No insert, commit, push, or
index.json change by this builder.
