# WEEKLY-KIT — 2026-W48 zh-tw-ru (Russian explanations)

## 1. Identity

- Slug: `2026-w48-zh-tw-ru` — Traditional Chinese target text, Russian
  explanation layer.
- Issue: 2026-11-23..2026-11-29, VOL.5, 8 pages, 150 exercises.
- Levels: A2 44 / B1 74 / B2 32. Pages: 10/18/18/18/18/18/12/38.
- Types: 單選 67, 完成句子 54, 配對 16, 完形單選 12, 寫作 1.
  Model text 136 chars.
- Source: `production/2026-w48/core-zh-tw/` (fourth independent proofread
  round, zero findings). Target-language text frozen; only the
  explanation layer rewritten in Russian. Core PDFs verified by SHA
  before starting (print `3a360a634e…`, web `f151d1016…`,
  manuscript `7b20e5980e…`).

## 2. Build

- Mechanism: `scratch-fanout-zh-tw/build_map.py` + `apply_zhtw.py` +
  `map-ru.json` (246 keys: remainder harvested from W47 zh-tw-ru with
  0 conflicts, 109 fresh in `miss-ru.json`) + `gates48_zhtw.py`
  (11 gates).
- Meta (Russian): gloss prefix `Примечания｜`, page line
  `Страница {n} из {total}`, footer
  `Lucerna　繁體中文週報 VOL.5　繁體中文正文　俄語講解`.
- `run.py` exit 0, zero FLOW OVERFLOW / HEAD TOO WIDE, TOTAL 150.
  P7 geometry: A2 flow ends 1411, B1/B2 1543 (bottom 1560); col3 ends
  1823.52; teaser ends 2561.52 (footer rule 2596, clear by 34.48px).
- run1 → run3 (see §4); run3 clean.
- Render: `render.py` (print PDF) + `tools/webpdf.py` (web PDF) under
  the W48 render lock; lock 08:03:36Z–~08:04:50Z, available memory
  1309 MB at acquire, 1290 MB re-checked before render, 1216 MB before
  webpdf. Render rc=0, webpdf rc=0 (59,333 text bytes).
- Reproduction: copy `core-zh-tw` whole, run `apply_zhtw.py ru`, run
  `run.py`, render under the lock, export `export_zhtw_textmd.py`.
- NOTE: re-running `apply_zhtw.py` re-copies core-zh-tw over the edition
  dir and deletes `WEEKLY-KIT.md` — rewrite the KIT after the final apply.
- NOTE: the `cards/` PNGs on disk before this render were byte-identical
  copies of the core cards (stale placeholders, predating the run3 SVGs);
  this render regenerated all 8 cards from the final SVGs.

## 3. Contents (same as core-zh-tw)

- P1 lead: 63rd Golden Horse Awards preview (ceremony Sun Nov 22,
  18:30, Taipei Music Center; NO winner named — full report in VOL.6)
  + Wei Chuan Dragons championship parade. P2 Xiaoxue + Black Friday +
  New Taipei Christmas market. P3 winning films + deTour + musical +
  Kaohsiung steel sculpture festival closing. P4 Dragons parade +
  U-Sport points chart. P5 Hong Kong Christmas + Disneyland + esports
  finals. P6 deep read: one week, five big dates (timeline chart).
  P7 language focus (3 levels, 3 themes) + error clinic + readers'
  corner (editor's sample letter + bilingual deferral disclosure; no
  real letters had arrived). P8 test + answers, writing topic
  『我的一天：11月29日』.
- Trend sources, images, captions: unchanged from core-zh-tw (see core
  KIT §3, §6). No international politics; no Chinese domestic politics
  (target is Chinese).

## 4. Findings fixed during this build (self-check)

1. run1 HEAD TOO WIDE [P7-a2]: "Рождественские слова" (482.0; even at
   size 22 still 424.2 > 422.5 column width) → the head text itself was
   shortened to "Слова Рождества" (407.7). P7 teaser 2589.92 (only
   6px margin) → readers'-corner disclosure 6→5 lines.
2. run2 occlusion EDGE: P3 title "«Золотая лошадь»: коротко" crossed
   the page edge (x2 1952.75 > 1950) → fixed in the P3 title layout.
3. run2 boxtitle 3 DEFECT → overrides-ru.json ("«Золотая лошадь»",
   "Дисней", "Киберспорт"); 0 DEFECT after (run3).
4. run3 clean: TOTAL 150, CHECKS PASS, occlusion 0, boxtitle 0 DEFECT.

## 5. Gates (final run, ru-gates-final.log) — ALL OK

- checks PASS (run rc=0, TOTAL 150).
- occlusion 0 flags, selftest OK.
- p8 extract 150/150; p8 compare CLEAN, keydiffs=[].
- freeze repro 8/8 (direct sha256).
- text layers print/web: 8/8 pages, posdiff=0, msdiff=0
  (P1 255, P2 361, P3 424, P4 309, P5 421, P6 328, P7 500, P8 1640
  text items; print 59,332 B, web 59,333 B).
- P8 full-page min font 9.75pt (print + web).
- P8 chips core = edition {A2 8, B1 20, B2 10}.
- §1.1 audit: off-palette {}, no old gold/brick, stroked_rects 0,
  VOL.5 ×10 (core 10), paper 8 pages.
- leftover_simplified: 0 hits (OpenCC s2t-derived set, 2,606 chars;
  6 allowlisted from core). Frozen Traditional Chinese text identical
  to core (freeze 8/8 + text-layer match).
- leftover_english: 0 map keys remaining, 0 shared ASCII strings.
- boxtitle: 46 titles, 725 body lines, 0 DEFECT.
- Visual: all 8 cards viewed (contact sheet + P3 and P7 full-res);
  zero findings. P3 verified in full: the Golden Horse title no longer
  crosses the page edge, the "«Золотая лошадь»" file box fits, band
  line fits. P7 verified in full: "Слова Рождества" on one line, three
  level columns, error clinic, sentence frame, readers' corner with
  the editor's example letter and the deferral disclosure in
  Traditional Chinese AND Russian, phrases strip, VOL.6 teaser ending
  clear of the footer.
- Self-read: `2026-w48-zh-tw-ru.text.md` spot-checked against core;
  differences are the Russian explanation layer, the footer/page lines,
  and line-wrap artifacts only.

## 6. Artifacts

- Print PDF `Lucerna-VOL5-ZH-TW-RU.pdf`: 10,080,816 bytes,
  SHA-256 `3932bbb0535897eaced5dbb0b65029c73bf07d79f3f3fbd67ad0d8a59d453f1a`.
- Web PDF `Lucerna-VOL5-ZH-TW-RU-web.pdf`: 2,086,563 bytes,
  SHA-256 `13687db4b2e6ee2ac12701bf203202e585308247b67f81753cf0970ae963e2d1`.
- Text `2026-w48-zh-tw-ru.text.md`: 63,741 bytes,
  SHA-256 `a6b764ec2975725f121c2a18016fa552c65320f61698911e2003a4587240267d`.
- ABSTRACT.txt (Russian, one line): see file in edition dir.

## 7. Proofread record

- Core-zh-tw: fourth independent round, zero findings.
- This edition: builder self-check zero findings after the fixes in §4.
- Independent proofread: pending coordinator assignment.

## 8. Rebuild 2026-11-17 (core D1 fix: 公布→公佈 ×3)

- Core re-settled (print `a6e6fa7336e0`, web `321ac2debb28`, text
  `daf1874a3ea9`); rebuilt from the new core with the same pipeline
  (`apply_zhtw.py ru` + `run.py` + render under lock + `webpdf.py` +
  `export_zhtw_textmd.py`).
- Lock 11:04:42Z–11:07:36Z, avail 576 MB at acquire. run.py rc=0 TOTAL
  150. Render note: the service restarted mid-render — the render
  itself had finished (log shows all 8 cards + print PDF line,
  10,080,816 B, pdfinfo 8 pages) but the shell was killed before the
  webpdf step; webpdf was re-run under the same still-held lock
  (rc=0, 2,086,563 B, 59,333 text bytes). Lock released only after.
- Gates `ru-gates.log` 11/11 ALL PASS; proof48 self-check (frozen CJK
  ok, s2tw 29 FP / 0 true, cards 8/8 differ from core).
- text.md diff vs pre-rebuild: exactly 3 lines (P3 正文、題 35、P3
  小表欄); text.md + 8 SVG + print/web PDF text layers all 公布 0 /
  公佈 3. 150 keys unchanged, p8 150/150 CLEAN.
- New SHA in §6 above. FIX-LOG:
  `hidden_files/w48/scratch-fanout-zh-tw-rebuild/ru-FIX-LOG.md`.
- Independent proof round 2 pending (coordinator assigns; this rebuild
  is self-check only, not a pass claim).
