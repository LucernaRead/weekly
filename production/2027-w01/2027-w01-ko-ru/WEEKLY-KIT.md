# WEEKLY KIT — 2027-w01-ko-ru (fan-out from core-ko, VOL.11), 2027-01-04 – 2027-01-10

**Status:** built, rendered, all gates green; builder self-proofread round 1
complete (`proofread-round1.md`); **not final** — independent proofreading
follows. No insert/commit/push/index.json change.

Core-ko four SHA recomputed and matched dispatch (text 39,915 B
`18286ecc5904a2b7f6edbe825c0f2ff114c18d8870d73f722b91c210ac00362b`;
print 788,312 B `71892fa6…`; web 1,502,737 B `296d4a5d…`; ABSTRACT 350 B
`2ecbed05…`). Only explanation layer translated to Russian (native);
Korean core byte-identical except sanctioned Q137–139 translation keys,
Q140 reverse stem (RU→KO), masthead/footer pairing badge:
`Lucerna　КОРЕЙСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.11　Текст на корейском　Пояснения на русском`,
page line `Страница {n} из 8`, gloss prefix `Пояснение — `.
Reference: 2027-w01-ko-en (scope/build) + 2027-w01-ja-ru (Russian furniture/fonts).
Trend: core `hidden_files/w01/trend-ko.md`.

## Spec / contents
8 pages, 1950×2700, SOP §1.1 colours; Noto Serif/Sans CJK KR (Korean core),
Noto Sans (Russian sans, `_D5_READER="ru"`), Noto Serif (Russian serif,
Q140 stem; Medium-face measurement, ja-ru parity), Newsreader Latin labels,
UnifrakturMaguntia masthead. pdffonts print+web: KR faces only, **no SC face**.
150 exercises (10/18/18/18/18/18/12/38; A2 50/B1 73/B2 27), model 154 chars.
Contents identical to core-ko (ice festivals, Sohan, Golden Disc Hanoi,
KBL/V-League, jeongsi/CES, car-tax chart, P7 -에/-부터-까지/-회-팀, P8 test).

## Build / repro
Scratch: `hidden_files/w01/scratch-fanout-ko-ru/` (translations.py 273 entries /
489 replacements count-verified two-phase via apply_map.py, map.json).
Build ran in scratch copy (`build/`, OUT/BASE/ED rewritten there), never
run.py in the edition dir; outputs copied back.
```
python run.py            # TOTAL 150, zero FLOW OVERFLOW/HEAD/BOX warnings
python dump_reg.py <scratch>/reg.json
python textmd.py . 2027-w01-ko-ru 2027-w01-ko-ru.text.md "Lucerna Корейский еженедельник VOL.11 — фестивали льда · Сохан · Golden Disc"
sh <scratch>/render_driver.sh   # render.lock.d atomic + MemAvailable>=500MB gate
python tools/flate_to_jpeg.py --quality 80 print-raw.pdf print-jpeg.pdf
python tools/font_dedup.py print-jpeg.pdf Lucerna-VOL11.pdf
python tools/flate_to_jpeg.py --quality 80 web-raw.pdf Lucerna-VOL11-web.pdf
```

## Measurements / gates (final build, 2026-12-28)
- text.md 43,414 B, 562 items, sha256 `a1d098ad18d30a2161543278d38a969b06ef7e20571b536de086b28c321f587e`
- print PDF 838,254 B (<1MB), sha256 `ad4142a9c50eef8d264cba84f93d0f0e29369e0d97baa64cd6f3ed0d52223b5a`
- web PDF 1,382,018 B, sha256 `87a6813a9388de6139c7f0ef4f1002834a4e6c8dc8c973b1d6be64598940a452`
- ABSTRACT.txt 802 B (Russian, single line, no ASCII quotes), sha256 `c151c73d521067ab447c600b4829d3fb553e349fb93413a22f50c3aad8360313`
- pdftotext print = web byte-identical, 59,817 B. Raster raw-vs-slim max
  mean-abs diff print 0.000081, web 0.000303 (≤0.0005).
- freeze baseline 8/8 byte-identical, core SVGs unchanged; freeze diff
  added CJK = 5 (날/에/기/팀/전 quoted in P7 clinic/pattern notes, as ko-en).
- p8 extract 150/150; compare CLEAN, keydiff=[137,138,139].
- occlusion_audit 0 flags (selftest fired), NEW vs core 0; boxtitle 97
  titles 0 DEFECT; spill 53 boxes 0 SPILL (426 OBSERVE).
- check_core gloss fails 0, P7 phrases verbatim, orphan 0; check_gloss 0.
- Leakage scan print text: Han 0, U+FFFD 0, 译注/VOL.10/ko-zh-cn/TODO/SOP 0.
- P8 last answer baseline 1898.98 pt (footer 1968 pt), answer min 9.975 pt.
- Flow ends: P6-feature 1130/1180, P8-keys 2473/2540, others within bottoms.
- Visual: 8/8 cards inspected, no overflow/overlap/truncation/footer intrusion.
Fixes during build: P6 glosses shortened (FLOW OVERFLOW), 4 box titles +
P2 date lines shortened (boxtitle/spill/occlusion flags) — all Russian layer only.

## TO-FILL (11 markers / 10 items, verbatim from core, no answer depends on them)
Inje festival 01-04; Samsung 01-05; LG 01-06; weekend forecast 01-08;
Golden Disc channel 01-09; Golden Disc order/categories 01-09;
Seollal train dates 01-10 (×2); Golden Disc winners 01-10;
KBL times/results 01-10; V-League schedule 01-10.

## Fix after proofread round 2 (2026-12-28)
P7 quote page refs: en-space (U+2002) before 면 in all 8 refs
(content7.py pg strings) — Cyrillic-line width under-measurement had
면 overlapping/touching the digit. Same-class scan: other pages'
page refs are Korean-serif or space-buffered, no overlap. Rebuilt in
scratch, all gates rerun green (occlusion 0 flags/NEW 0, boxtitle 0,
spill 0, p8 CLEAN keydiff=[137,138,139], freeze added CJK=5,
check_core/check_gloss 0, pdftotext print=web 59,817 B, no SC face);
P7 quotes crop visually verified, digits clear of 면. See FIX-LOG.md.
Not final — independent re-proofread follows. Not published, no git.
