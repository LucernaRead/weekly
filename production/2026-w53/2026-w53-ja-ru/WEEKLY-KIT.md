# WEEKLY-KIT — W53 ja-ru (VOL.10)

## Spec

- Target: Japanese (`ja`); reader native: Russian (`ru`). Issue week
  2026-12-28–2027-01-03, VOL.10. 8 pages, A2–B2, 150 exercises
  (A2 48 / B1 75 / B2 27; pages 10/18/18/18/18/18/12/38; types
  дополнение 50, выбор ответа 51, соответствие 12,
  составление предложения 8, верно/неверно 11, выбор в тексте 13,
  перевод 4, письменная работа 1). P8 writing model 150 chars
  (prompt 150–200).
- Source core: `/home/hatch/workspace/weekly-git/production/2026-w53/core-ja/`
  (independent proofread round 4 FINAL per ja-en KIT; core KIT notes
  6 TO-FILL bridges by design). Core four SHA recomputed at start,
  all match core KIT: text
  `17b32f17aab3fdff7792466963a08eab3c0025c7eef63e0936b54eb2a3140701`
  37,106 B; print
  `bbc51212cd92290ca406e315e809fdd52aea350394525c78904099c343df4ef8`
  916,662 B; web
  `9ca82918d7c2fa790ce0a1f1c3e5dce612ab1307377d2cac7413dd8410ab4719`
  1,764,869 B; ABSTRACT
  `64f5c5a1a2726015afcf57cacb1c1bc36a182a7e37857ea254573dab33051295`
  302 B.
- Japanese core text frozen byte-identical; explanation layer
  (Simplified Chinese in core) rewritten natively in Russian,
  including kanji/reading explanations re-aimed at Russian readers
  (no Chinese explanation residue). Masthead pairing badge 日本語版
  VOL.10 retained; footer `Lucerna　ЯПОНСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.10　Текст
  на японском — Пояснения на русском` (third separator an em dash,
  freeze --strict-cjk added CJK = 0); page line `Страница {n} из 8`;
  gloss prefix `Пояснение — `; P8 separator `— Страница {n} —`.
  Furniture inherited verbatim from W52 ja-ru (VOL.9→VOL.10):
  Главная тема, В этом номере, Слово недели, Короткие новости,
  Молниеносная викторина, А теперь вы, Упражнения со страницы N,
  Ответы на странице 8…, Клиника ошибок, Модель недели, Уголок
  читателей, Фразы недели (дословно из статей номера), Следующий
  номер, Тест и ответы, Ответы — по страницам; найдите свой номер.
  `tools/tables.py` has no `ru` furniture column (known); W53 en-ru /
  de-ru settled forms followed where applicable, incl.
  `единственно верного ответа нет`, Russian date forms (31 декабря),
  24-hour colon times (6:50, 9:15, 19:20), inclusive deadlines
  `по 31 декабря включительно` / `по 5 января включительно`.
- Fonts: Japanese core → Noto Serif/Sans CJK JP face only (no SC
  face); Russian sans → Noto Sans (`_D5_READER=ru`), Russian serif
  (P8 notes, Q137–140 translation keys) → Noto Serif measured with
  the Medium face (core-ru parity, Cyrillic word spacing intact);
  Latin labels Newsreader; masthead UnifrakturMaguntia. Layer
  markers off (identity seg_*/mark_reader) as W52 ja-ru; W53 core
  wrap-layer fix in svglib kept. pdffonts print+web verified:
  CJK JP faces only, no SC.
- Band titles スポーツ　体育 / 若者・エンタメ　青年 retained as in
  core and W52 ja-ru precedent (Japanese section names).
- Excerpt seed (ja family, fixed, exercises=150):
  `箱根駅伝の往路は、1月2日に行われます。朝8時に東京の大手町を出て、箱根の芦ノ湖まで走ります。`
  Recorded here only; this builder does not publish.

## Contents (same as core)

P1 Hakone Ekiden lead + Kōhaku song list + quiz; P2 going home,
hatsumode, first sales; P3 Kōhaku, Record Taisho, joya no kane;
P4 Hakone, New Year Ekiden, high-school soccer/rugby, university
rugby semi-finals; P5 otoshidama rates, year of the sheep;
P6 JTB travel forecast chart, furusato nozei, customs chart;
P7 three-level language focus, error clinic, pattern
〜までに〜てください, editor's example letter, 8 golden phrases,
VOL.11 preview; P8 test + 150 answers with Russian notes.
Headline `たすきをつなぐ正月、箱根駅伝`.

## TO-FILL (printed bridges, 6, byte-identical to core, same order)

1. P1 Hakone outbound/return/overall winners — after Jan 2–3.
2. P3 Kōhaku running order + result — after NHK announcement / Dec 31.
3. P3 Record Taisho winning work — after Dec 30 broadcast.
4. P4 Hakone overall winner + seed rights — after Jan 3 return leg.
5. P4 New Year Ekiden winner — after Jan 1 race.
6. P4 University rugby semi-final results — after Jan 2 matches.

No result pre-written; no exercise answer depends on a TO-FILL.

## Build reproduction

Explicit absolute paths; python
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Edition dir `/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-ja-ru`.
Scratch `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-ja-ru`
(map.json 226 entries / 462 replacements, make_map.py, apply_map.py
two-phase count-verified, patch_libs.py, fix1.py, render_driver.sh,
run/gate/render logs, russian-layer.txt, qc/).

1. Copy core sources/assets to edition dir; apply_map.py replaces
   only the Chinese explanation layer with Russian; patch_libs.py
   (bslib footer/gloss/markers-off, svglib `_D5_READER=ru` + serif
   Cyrillic routing, render BASE/PDF name), all count-asserted.
   Build sources never edited with muse.write/edit.
2. `run.py` → 8 SVG, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
   BOX TITLE TOO WIDE / OPTION TOO WIDE.
3. Render under atomic lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d` (mkdir,
   owner.txt verified mine before rendering and before release,
   only own lock released; final render waits=2, MemAvailable
   1,960 MB at claim, 1,777 MB before webpdf):
   `render.py` → `cards/*.png` 1950×2700 (4× supersample, D2 fix) +
   raw print PDF; `tools/webpdf.py svg <scratch>/web-raw.pdf`.
4. Print: `tools/jpeg_passthrough.py <raw> <edition>
   <scratch>/print-jpeg.pdf` then `tools/font_dedup.py
   <scratch>/print-jpeg.pdf Lucerna-VOL10-ja-ru.pdf`.
5. Web: `tools/flate_to_jpeg.py <scratch>/web-raw.pdf
   Lucerna-VOL10-ja-ru.web.pdf --quality 80`.
6. Text: `textmd.py . 2026-w53-ja-ru 2026-w53-ja-ru.text.md
   'Lucerna Японский еженедельник VOL.10 — 箱根駅伝・紅白歌合戦・初詣'`
   exported from source literals.

## Measurements / gates (final build)

- Print PDF 894,984 B (<1 MB); web PDF 1,552,745 B; text.md
  38,634 B; ABSTRACT.txt 676 B (Russian single line, no ASCII
  double quotes, practice frame: 150 упражнений по темам этой
  недели).
- pdftotext print vs web byte-identical, 59,447 B each (>0).
  Both PDFs 8 pages, 1462.5×2025 pt.
- Web flate q80 render diff (72 dpi mean abs): mean 0.000076,
  max page 0.000213 (≤0.0005). Print raw vs slim mean 0.000162,
  max page 0.000522 (font-dedup hinting class, as W52 ja-ru;
  text layer identical, cards visually clean).
- freeze.py baseline: core 8/8 SVG byte-identical, core integrity
  intact. freeze diff `--strict-cjk`: added CJK = 0; added Latin
  strings 29 (Latin/digit fragments inside Russian notes and
  furniture, adjudicated; no Japanese core string added).
- p8.py compare: CLEAN, 150/150 noted both sides, keydiff
  [137, 138, 139, 140] (P8 translation keys in Russian, expected).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 35 titles, 490 body lines, 0 DEFECT/0 OBSERVE.
- spill_sweep: 0 SPILL (112 OBSERVE).
- ja-core-checks: kinsoku [], golden PHRASE=1 each (8),
  TO-FILL=6, VOL.10=10, VOL.9=0.
- P8 answer max baseline y=2530.48 (true SVG text y, footer
  excluded), answer min font 13.3 px; P8-keys flow ends 2442/2540.
- Dates/weekdays verified `date -d` Asia/Tokyo: Dec 28 Mon,
  29 Tue, 30 Wed, 31 Thu, Jan 1 Fri, 2 Sat, 3 Sun, 4 Mon,
  7 Thu, 10 Sun — all match Russian notes.
- All 150 answer keys checked against core (identical except the
  4 translation keys, re-aimed at Russian); every gloss headword
  occurs in the body text; Russian layer read in full; all 8 cards
  viewed full-size (P8 re-viewed after final render): no overflow,
  overlap, footer intrusion, or Cyrillic spacing collapse.

## SHA-256

- `2026-w53-ja-ru.text.md` 38,634 B
  `a5987fbbf8e83ef0743dbe5383bb76d44fd15fc683ce8526dcb40f6367c68487`
- `Lucerna-VOL10-ja-ru.pdf` 894,984 B
  `2d3545737529e49cc9ba35342a71cf7b383a9146e15618c5bd63891a3b7c293e`
- `Lucerna-VOL10-ja-ru.web.pdf` 1,552,745 B
  `0d98ac4297edf6fbb7d577d4057660cdbb2dce215b194c77c7914fc178a73a05`
- `ABSTRACT.txt` 676 B
  `fd35d22b651d5ae541458b599991aa3350ba51d2333e9f9342e728077f5a7646`

## Proofread record

Builder self-proofread round 1 complete; see `proofread-round1.md`
(defects found and fixed: P8 keys overflow, P1 word-gloss LINEX,
P2 lucky-bag spill, footer U+3000, P7 otoshidama note; whole issue
rebuilt, re-rendered, all gates re-run green). Not FINAL —
independent proofreading required (SOP §8), and the 6 TO-FILL
bridges must be filled after their events with a full
re-proofread before publication. No insert, commit, push, or
index.json change by this builder.
