# WEEKLY-KIT — 2026-W48 zh-tw-nl (Dutch explanations)

## 1. Identity

- Slug: `2026-w48-zh-tw-nl` — Traditional Chinese target text, Dutch
  explanation layer.
- Issue: 2026-11-23..2026-11-29, VOL.5, 8 pages, 150 exercises.
- Levels: A2 44 / B1 74 / B2 32. Pages: 10/18/18/18/18/18/12/38.
- Types: 單選 67, 完成句子 54, 配對 16, 完形單選 12, 寫作 1.
  Model text 136 chars.
- Source: `production/2026-w48/core-zh-tw/` (fourth independent proofread
  round, zero findings). Target-language text frozen; only the
  explanation layer rewritten in Dutch. Core PDFs verified by SHA
  before starting (print `3a360a634e…`, web `f151d1016…`,
  manuscript `7b20e5980e…`).

## 2. Build

- Mechanism: `scratch-fanout-zh-tw/build_map.py` + `apply_zhtw.py` +
  `map-nl.json` (246 keys: remainder harvested from W47 zh-tw-nl with
  0 conflicts, 115 fresh in `miss-nl.json`) + `gates48_zhtw.py`
  (11 gates).
- Meta (Dutch): gloss prefix `Notities｜`, page line
  `Pagina {n} van {total}`, footer
  `Lucerna　繁體中文週報 VOL.5　繁體中文正文　荷蘭語講解`.
  Identity strings kept from core: `p. 1`–`p. 5`,
  `B1　金馬與設計　Film & design`.
- `run.py` exit 0, zero FLOW OVERFLOW / HEAD TOO WIDE, TOTAL 150.
  P7 geometry: A2 flow ends 1444, B1 1543, B2 1476 (bottom 1560);
  col3 ends 1823.52; teaser ends 2561.52 (footer rule 2596, clear by
  34.48px).
- run1 clean — no fixes needed before render.
- Render: `render.py` (print PDF) + `tools/webpdf.py` (web PDF) under
  the W48 render lock; lock 07:58:34Z–~07:59:40Z, available memory
  1144 MB at acquire, 1091 MB re-checked before render, 1107 MB before
  webpdf. Render rc=0, webpdf rc=0 (47,773 text bytes).
- Reproduction: copy `core-zh-tw` whole, run `apply_zhtw.py nl`, run
  `run.py`, render under the lock, export `export_zhtw_textmd.py`.
- NOTE: re-running `apply_zhtw.py` re-copies core-zh-tw over the edition
  dir and deletes `WEEKLY-KIT.md` — rewrite the KIT after the final apply.
- NOTE: the `cards/` PNGs on disk before this render were byte-identical
  copies of the core cards (stale placeholders, predating the run1 SVGs);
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

1. None. run1 was clean (TOTAL 150, CHECKS PASS, occlusion 0,
   boxtitle 0 DEFECT with no overrides), and the first render passed
   all 11 gates with no fixes.

## 5. Gates (final run, nl-gates-final.log) — ALL OK

- checks PASS (run rc=0, TOTAL 150).
- occlusion 0 flags, selftest OK.
- p8 extract 150/150; p8 compare CLEAN, keydiffs=[].
- freeze repro 8/8 (direct sha256).
- text layers print/web: 8/8 pages, posdiff=0, msdiff=0
  (P1 277, P2 376, P3 457, P4 320, P5 433, P6 344, P7 524, P8 1768
  text items; print 47,772 B, web 47,773 B).
- P8 full-page min font 9.75pt (print + web).
- P8 chips core = edition {A2 8, B1 20, B2 10}.
- §1.1 audit: off-palette {}, no old gold/brick, stroked_rects 0,
  VOL.5 ×10 (core 10), paper 8 pages.
- leftover_simplified: 0 hits (OpenCC s2t-derived set, 2,606 chars;
  6 allowlisted from core). Frozen Traditional Chinese text identical
  to core (freeze 8/8 + text-layer match).
- leftover_english: 0 map keys remaining, 0 shared ASCII strings.
- boxtitle: 46 titles, 691 body lines, 0 DEFECT.
- Visual: all 8 cards viewed (contact sheet + P7 full-res); zero
  findings. P7 verified in full: three level columns, error clinic,
  sentence frame, readers' corner with the editor's example letter and
  the deferral disclosure in Traditional Chinese AND Dutch,
  phrases strip, VOL.6 teaser ending clear of the footer.
- Self-read: `2026-w48-zh-tw-nl.text.md` spot-checked against core;
  differences are the Dutch explanation layer, the footer/page lines,
  and line-wrap artifacts only.

## 6. Artifacts

- Print PDF `Lucerna-VOL5-ZH-TW-NL.pdf`: 9,885,989 bytes,
  SHA-256 `5145f8d904c578783aabdddfec04318ba935250689a0180a9846e2b22d45b64d`.
- Web PDF `Lucerna-VOL5-ZH-TW-NL-web.pdf`: 1,895,815 bytes,
  SHA-256 `d9de8ddc7fdb2efe256186ac2284b7abe8c1212818908b1c9d1d6763e49a27f2`.
- Text `2026-w48-zh-tw-nl.text.md`: 51,887 bytes,
  SHA-256 `6abd83b60f45d64d47c7351383e06ffab3498c157d09d47338ce66ec94b5147e`.
- ABSTRACT.txt (Dutch, one line): see file in edition dir.

## 7. Proofread record

- Core-zh-tw: fourth independent round, zero findings.
- This edition: builder self-check zero findings; no fixes needed.
- Independent proofread: pending coordinator assignment.

## 8. Rebuild 2026-11-17 (core D1 fix: 公布→公佈 ×3)

- Core re-settled (print `a6e6fa7336e0`, web `321ac2debb28`, text
  `daf1874a3ea9`); rebuilt from the new core with the same pipeline
  (`apply_zhtw.py nl` + `run.py` + render under lock + `webpdf.py` +
  `export_zhtw_textmd.py`).
- Lock 10:54:53Z–10:56:51Z, avail 1173 MB at acquire. run.py rc=0 TOTAL
  150; render rc=0; webpdf rc=0 (1,895,815 B, 47,773 text bytes).
- Gates `nl-gates.log` 11/11 ALL PASS; proof48 self-check (frozen CJK
  ok, s2tw 29 FP / 0 true, cards 8/8 differ from core).
- text.md diff vs pre-rebuild: exactly 3 lines (P3 正文、題 35、P3
  小表欄); text.md + 8 SVG + print/web PDF text layers all 公布 0 /
  公佈 3. 150 keys unchanged, p8 150/150 CLEAN.
- New SHA in §6 above. FIX-LOG:
  `hidden_files/w48/scratch-fanout-zh-tw-rebuild/nl-FIX-LOG.md`.
- Independent proof round 2 pending (coordinator assigns; this rebuild
  is self-check only, not a pass claim).
