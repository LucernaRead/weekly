# WEEKLY-KIT — 2026-W48 zh-tw-pt (Portuguese explanations)

## 1. Identity

- Slug: `2026-w48-zh-tw-pt` — Traditional Chinese target text, Portuguese
  explanation layer (Brazilian Portuguese, você register, per the W47
  harvest).
- Issue: 2026-11-23..2026-11-29, VOL.5, 8 pages, 150 exercises.
- Levels: A2 44 / B1 74 / B2 32. Pages: 10/18/18/18/18/18/12/38.
- Types: 單選 67, 完成句子 54, 配對 16, 完形單選 12, 寫作 1.
  Model text 136 chars.
- Source: `production/2026-w48/core-zh-tw/` (fourth independent proofread
  round, zero findings). Target-language text frozen; only the
  explanation layer rewritten in Portuguese. Core PDFs verified by SHA
  before starting (print `3a360a634e…`, web `f151d1016…`,
  manuscript `7b20e5980e…`).

## 2. Build

- Mechanism: `scratch-fanout-zh-tw/build_map.py` + `apply_zhtw.py` +
  `map-pt.json` (246 keys: remainder harvested from W47 zh-tw-pt with
  0 conflicts, 114 fresh in `miss-pt.json`) + `gates48_zhtw.py`
  (11 gates).
- Meta (Portuguese): gloss prefix `Notas｜`, page line
  `Página {n} de {total}`, footer
  `Lucerna　繁體中文週報 VOL.5　繁體中文正文　葡萄牙語講解`.
- `run.py` exit 0, zero FLOW OVERFLOW / HEAD TOO WIDE, TOTAL 150.
  P7 geometry: A2 flow ends 1378, B1 1543, B2 1510 (bottom 1560);
  col3 ends 1823.52; teaser ends 2561.52 (footer rule 2596, clear by
  34.48px).
- run1 clean except boxtitle; run2 (post-override) clean.
- Render: `render.py` (print PDF) + `tools/webpdf.py` (web PDF) under
  the W48 render lock; lock 07:53:52Z–~07:55:30Z, available memory
  1008 MB at acquire, 948 MB re-checked before render, 918 MB before
  webpdf. Render rc=0, webpdf rc=0 (48,904 text bytes).
- Reproduction: copy `core-zh-tw` whole, run `apply_zhtw.py pt`, run
  `run.py`, render under the lock, export `export_zhtw_textmd.py`.
- NOTE: re-running `apply_zhtw.py` re-copies core-zh-tw over the edition
  dir and deletes `WEEKLY-KIT.md` — rewrite the KIT after the final apply.
- NOTE: the `cards/` PNGs on disk before this render were byte-identical
  copies of the core cards (stale placeholders, predating the run2 SVGs);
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

1. Boxtitle 2 DEFECT (run1): "Ficha dos Golden Horse" +12.5,
   "Datas de esports" +25.5 → overrides-pt.json ("Ficha Golden Horse",
   "Datas esports"); 0 DEFECT after (run2).
2. No other defects: no FLOW OVERFLOW, no HEAD TOO WIDE, occlusion 0,
   P7 flows inside their bottoms, teaser clear of the footer rule.

## 5. Gates (final run, pt-gates-final.log) — ALL OK

- checks PASS (run rc=0, TOTAL 150).
- occlusion 0 flags, selftest OK.
- p8 extract 150/150; p8 compare CLEAN, keydiffs=[].
- freeze repro 8/8 (direct sha256).
- text layers print/web: 8/8 pages, posdiff=0, msdiff=0
  (P1 292, P2 413, P3 501, P4 352, P5 503, P6 367, P7 586, P8 1943
  text items; print 48,903 B, web 48,904 B).
- P8 full-page min font 9.75pt (print + web).
- P8 chips core = edition {A2 8, B1 20, B2 10}.
- §1.1 audit: off-palette {}, no old gold/brick, stroked_rects 0,
  VOL.5 ×10 (core 10), paper 8 pages.
- leftover_simplified: 0 hits (OpenCC s2t-derived set, 2,606 chars;
  6 allowlisted from core). Frozen Traditional Chinese text identical
  to core (freeze 8/8 + text-layer match).
- leftover_english: 0 map keys remaining, 0 shared ASCII strings.
- boxtitle: 46 titles, 694 body lines, 0 DEFECT.
- Visual: all 8 cards viewed (contact sheet + P7 full-res); zero
  findings. P7 verified in full: three level columns, error clinic,
  sentence frame, readers' corner with the editor's example letter and
  the deferral disclosure in Traditional Chinese AND Portuguese,
  phrases strip, VOL.6 teaser ending clear of the footer.
- Self-read: `2026-w48-zh-tw-pt.text.md` spot-checked against core;
  differences are the Portuguese explanation layer, the footer/page
  lines, and line-wrap artifacts only.

## 6. Artifacts

- Print PDF `Lucerna-VOL5-ZH-TW-PT.pdf`: 9,893,898 bytes,
  SHA-256 `40c347e6456674aa605e2001ac11362762f407fadaccc37e808a4ea3036447e2`.
- Web PDF `Lucerna-VOL5-ZH-TW-PT-web.pdf`: 1,903,327 bytes,
  SHA-256 `333212aab40bc633334d622bb8c68a53f64e84c0e9284f68dc0eb44cbbd32d17`.
- Text `2026-w48-zh-tw-pt.text.md`: 53,059 bytes,
  SHA-256 `0278ad94e269423b51da735511b1cc6deba39f0db3ca581bd703a349f76583ab`.
- ABSTRACT.txt (Portuguese, one line): see file in edition dir.

## 7. Proofread record

- Core-zh-tw: fourth independent round, zero findings.
- This edition: builder self-check zero findings after the fix in §4.
- Independent proofread: pending coordinator assignment.

## 8. Rebuild 2026-11-17 (core D1 fix: 公布→公佈 ×3)

- Core re-settled (print `a6e6fa7336e0`, web `321ac2debb28`, text
  `daf1874a3ea9`); rebuilt from the new core with the same pipeline
  (`apply_zhtw.py pt` + `run.py` + render under lock + `webpdf.py` +
  `export_zhtw_textmd.py`).
- Lock 10:48:18Z–10:50:33Z, avail 1078 MB at acquire. run.py rc=0 TOTAL
  150; render rc=0; webpdf rc=0 (1,903,327 B, 48,904 text bytes).
- Gates `pt-gates.log` 11/11 ALL PASS; proof48 self-check (frozen CJK
  ok, s2tw 29 FP / 0 true, cards 8/8 differ from core).
- text.md diff vs pre-rebuild: exactly 3 lines (P3 正文、題 35、P3
  小表欄); text.md + 8 SVG + print/web PDF text layers all 公布 0 /
  公佈 3. 150 keys unchanged, p8 150/150 CLEAN.
- New SHA in §6 above. FIX-LOG:
  `hidden_files/w48/scratch-fanout-zh-tw-rebuild/pt-FIX-LOG.md`.
- Independent proof round 2 pending (coordinator assigns; this rebuild
  is self-check only, not a pass claim).
