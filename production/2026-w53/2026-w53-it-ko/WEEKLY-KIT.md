# WEEKLY-KIT — 2026-w53-it-ko

## 1. Identity

- Edition: 2026-w53-it-ko — Italian target, Korean reader native.
- Issue: La Lucerna VOL.10, week 2026-12-28–2027-01-03, 8 pages.
- Built 2026-12-22 as a fan-out of core-it; builder self-checked,
  ready for independent proofread. NOT published (no
  insert/commit/push/index.json).
- Insert seed (verbatim from published it-de frontmatter):
  exercises = 150;
  excerpt = `Giovedì 31 dicembre l'Italia festeggia il Capodanno in piazza. A Palermo la Rai trasmette in diretta «L'anno che verrà», con Marco Liorni.`

## 2. Core (frozen)

Core: `production/2026-w53/core-it/`, independent proofread round 6
FINAL, zero findings. Core four SHA-256 recomputed before building
and matched core KIT §8:

- `2026-w53-it.text.md` 50,453 B
  `b1adebf286e73c7941daf43cd43a25237f9f4505dafe6c67d6769141dba2ff9a`
- `La-Lucerna-VOL10.pdf` 449,679 B
  `854822534111efea99811dcf87cfaf24dbffeb030595db6f3b42a2dbf24486bc`
- `La-Lucerna-VOL10-web.pdf` 371,943 B
  `a8111222f5dac4db590551f308f1c39c2d9691c3a6e25d3927216ee009282ec7`
- `ABSTRACT.txt` 314 B
  `f1ca415808d47b46749ebb68d26fcada3d843e2e0fd42e718ad0897d6f7c656f`

Italian core text frozen verbatim. Only the explanation layer was
translated (native Korean, 해요체): furniture, badges, footers,
glosses, bridges, instructions, type labels, photo captions/credits,
chart label/caption, P8 answer notes, ABSTRACT.

## 3. Counts

- Exercises 150: by page 10/18/18/18/18/18/12/38; levels
  A2 46, B1 71, B2 33; model text 88 words.
- Types: 문장을 완성하세요 62, 객관식 61, 단어 짝짓기 12 (registry),
  문장 만들기 7, 참 거짓 판단 3, 오류 찾기 4, 쓰기 1.
- Registry keys identical to core 150/150 except #150 open-task
  label translated; exercise bodies/options identical (AST diff 0).
- TO-FILL: 11 printed occurrences (8 items), exactly as core,
  nothing pre-written. Reader-letter disclosure + VOL.11 rollover
  preserved in Korean.

## 4. Korean furniture

No established `ko` furniture column in tools/tables.py (checked;
error returned), so furniture follows W52 it-ko + W53 de-ko
precedent: top strip `OGNI SETTIMANA IN ITALIANO　매주 이탈리아어로`,
edition line `이탈리아어 주간지　VOL.10　CAPODANNO　CENONE　SERIE A`,
badge `본문은 이탈리아어　해설은 한국어 — 한국인 독자를 위한 판`,
footer `La Lucerna　이탈리아어 주간지 VOL.10　텍스트는 이탈리아어　해설은 한국어`,
page line `제 {n} 면 / 총 {total} 면`, gloss prefix `해설 — `,
answers pointer `정답은 8면에 있어요 · 번호로 찾으세요`.
`svglib.py` copied verbatim from W53 de-ko (KR face only,
`_D5_READER="cjk"`, kern-off CJK measurement, D2d junction guard).
All core gloss terms retained with Korean meanings (short enough
to fit, unlike it-de).

## 5. Deliverable four SHA-256

- `2026-w53-it-ko.text.md` 54,267 B
  `e08599f7d93a9303e0fd745f61fcb140839442af8c7843674773457ded9947a2`
- `La-Lucerna-VOL10-it-ko.pdf` 518,303 B
  `037e3397fbb3433b2a8282ed126c41d390ee3aa60811b194d9360d63cab265fd`
- `La-Lucerna-VOL10-it-ko-web.pdf` 789,221 B
  `86aa8a6bb1c4cc7f9e5850716ed2ffe6ed960130db3c0b06cc07efca51d3a33d`
- `ABSTRACT.txt` 425 B
  `a8792a9fb1b096f53678d00318d9ce6cbd77b2afb8959484923294b2dcfce141`

Plus sources, assets (7 images + CREDITS.md + moth), 8 SVG,
8 cards 1950×2700, checks.py.

## 6. Gates (builder self-check, 2026-12-22)

- run.py: TOTAL 150, levels/pages/types as §3, model 88 words,
  zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE / NOSPACE.
- checks.py PASS: golden frasi, footer ×8, badge ×1, TO-FILL 11,
  forbidden week-code/TODO/cover 0, page lines 1–8.
- freeze baseline: core self-reproduction 8/8 byte-identical.
- freeze diff core→edition: added CJK 3,937 chars, all Hangul +
  U+3000, zero Han ideographs; removed strings all explanation
  layer (longest 97-char photo caption); added Latin = quoted
  Italian headwords/fragments from Korean notes. No Italian
  article text removed. Changed source lines = intended
  explanation lines only (verified vs core/it-en/it-de line sets);
  map.json re-applied to fresh core copies reproduces edition
  sources byte-identical (269 entries, 512 replacements).
- p8 compare: CLEAN, noted 150/150, missing=[], extra_count=0,
  uncertain=[], keydiff=[].
- occlusion_audit: selftest fired, 0 flags.
- boxtitle_check: 33 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep: 0 SPILL (178 OBSERVE, adjudicated box-adjacent
  run fragments, no spill).
- Seam scan (bidirectional, PDF char origins + true-ink
  bearings): 770 Hangul↔Latin/digit/punct junctions, min gap
  0.807 pt, none below 0.5 pt, none negative. P8 answer-note
  crop inspected full coverage (notes 1–150, no footer intrusion).
- Render under atomic lock (mkdir render.lock.d, owner.txt,
  MemAvailable ≥500 MB, own lock released): 8 cards, print PDF,
  web PDF. Compression: flate_to_jpeg q80 both + font_dedup
  print; text layer byte-identical pre/post and print vs web
  (plain 55,002 B, layout 113,590 B); 72-dpi mean-abs-diff worst
  page print 0.000102, web 0.000267 (gate ≤0.0005).
- PDFs: 8 pages, 1462.5×2025 pt both; TO-FILL 11 in text.md,
  print and web pdftotext; pdffonts both: KR CJK faces only
  (Noto Serif/Sans CJK KR) + Newsreader/UnifrakturMaguntia,
  every font emb/sub/uni = yes/yes/yes, no SC/TC/JP.
- P8: minimum answer font 9.75 pt; last answer baseline 1902.3 pt
  (footer 1968 pt), measured from real spans, both PDFs.
- .text.md internal-semantics grep: all classes 0 (week code,
  TODO, cover, SOP/proofread/lint/scratch/registry, font names,
  colour codes, build log, svg/html, standalone serif/sans).
- Dates verified with `date -d` Europe/Rome: 28 Mon, 29 Tue,
  30 Wed, 31 Thu Dec 2026; 1 Fri, 2 Sat, 3 Sun, 5 Tue, 6 Wed
  Jan 2027; 16 Tue, 20 Sat Feb 2027 — all match print.
- Visual: all 8 cards inspected full-page; badge/edition line,
  chart, letters/frasi, P8 notes clean; no overflow/overlap.

## 7. Reproduce

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-it-ko
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python checks.py
# render under tools/render.lock.d (atomic mkdir + owner.txt,
# MemAvailable >= 500 MB), then:
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-fat> <print-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> La-Lucerna-VOL10-it-ko.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> La-Lucerna-VOL10-it-ko-web.pdf
```

Scratch (map, logs, fat PDFs, QC crop):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-it-ko/`

## 8. Status

Builder self-proofread only (proofread-round1.md), NOT FINAL.
Next: fresh full independent proofread. Nothing published.
