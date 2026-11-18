# WEEKLY-KIT — 2026-W48 zh-tw-it (Italian explanations)

## 1. Identity

- Slug: `2026-w48-zh-tw-it` — Traditional Chinese target text, Italian
  explanation layer.
- Issue: 2026-11-23..2026-11-29, VOL.5, 8 pages, 150 exercises.
- Levels: A2 44 / B1 74 / B2 32. Pages: 10/18/18/18/18/18/12/38.
- Types: 單選 67, 完成句子 54, 配對 16, 完形單選 12, 寫作 1.
  Model text 136 chars.
- Source: `production/2026-w48/core-zh-tw/` (fourth independent proofread
  round, zero findings). Target-language text frozen; only the
  explanation layer rewritten in Italian. Core PDFs verified by SHA
  before starting (print `3a360a634e…`, web `f151d1016…`,
  manuscript `7b20e5980e…`).

## 2. Build

- Mechanism: `scratch-fanout-zh-tw/build_map.py` + `apply_zhtw.py` +
  `map-it.json` (246 keys: remainder harvested from W47 zh-tw-it with
  0 conflicts, 114 fresh in `miss-it.json`) + `gates48_zhtw.py`
  (11 gates).
- Meta (Italian): gloss prefix `Note｜`, page line
  `Pagina {n} di {total}`, footer
  `Lucerna　繁體中文週報 VOL.5　繁體中文正文　義大利語講解`.
- `run.py` exit 0, zero FLOW OVERFLOW / HEAD TOO WIDE, TOTAL 150.
  P7 geometry: A2 flow ends 1411, B1/B2 1510 (bottom 1560); col3 ends
  1823.52; teaser ends 2561.52 (footer rule 2596, clear by 34.48px).
- run1 clean; run2 after a 4-string fix (the same extractor-gap
  strings as de: two "Practice numbers" notes, "練習例子　Practice
  example", "棒球詞卡　Baseball words"; only the dates note needed a
  fresh Italian translation, `miss-it-c.json`).
- Render: `render.py` (print PDF) + `tools/webpdf.py` (web PDF),
  2026-11-17 ~07:45–07:46 UTC (print PDF 9,883,956 B; web PDF
  1,892,353 B, 48,799 text bytes). No re-render was needed for
  verification: the PDFs on disk are the ones the final gates ran on.
- Reproduction: copy `core-zh-tw` whole, run `apply_zhtw.py it`, run
  `run.py`, render under the lock, export `export_zhtw_textmd.py`.
- NOTE: re-running `apply_zhtw.py` re-copies core-zh-tw over the edition
  dir and deletes `WEEKLY-KIT.md` — rewrite the KIT after the final apply.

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

1. Four explanation strings missing from the key map (extractor gap,
   same as de — see §2). Fixed before run2; run2 clean, boxtitle
   0 DEFECT with no overrides needed (no `overrides-it.json`).
2. No layout defects found in any run: no FLOW OVERFLOW, no HEAD TOO
   WIDE, occlusion 0, P7 flows inside their bottoms, teaser clear of
   the footer rule.

## 5. Gates (final run, it-gates-final.log; re-run as it-gates-verify.log — ALL OK, identical numbers)

- checks PASS (run rc=0, TOTAL 150).
- occlusion 0 flags, selftest OK.
- p8 extract 150/150; p8 compare CLEAN, keydiffs=[].
- freeze repro 8/8 (direct sha256).
- text layers print/web: 8/8 pages, posdiff=0, msdiff=0
  (P1 286, P2 389, P3 485, P4 343, P5 463, P6 355, P7 559, P8 1865
  text items; print 48,798 B, web 48,799 B).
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
  the deferral disclosure in Traditional Chinese AND Italian, phrases
  strip, VOL.6 teaser ending clear of the footer.
- Self-read: `2026-w48-zh-tw-it.text.md` spot-checked against core;
  differences are the Italian explanation layer, the footer/page lines,
  and line-wrap artifacts only.

## 6. Artifacts

- Print PDF `Lucerna-VOL5-ZH-TW-IT.pdf`: 9,884,708 bytes,
  SHA-256 `52a447b5e58a190a2419e9eca4f3469830d41d0429e3c0d13ee92ff12756a0b4`.
- Web PDF `Lucerna-VOL5-ZH-TW-IT-web.pdf`: 1,893,419 bytes,
  SHA-256 `ed6754f6641e726bf5960656326a841f27c630ffbbed62a333516a9a60773a6a`.
- Text `2026-w48-zh-tw-it.text.md`: 52,937 bytes,
  SHA-256 `98997dbb7837920eee9227ca4b0f2f85a0a6d0c3d98a0dd1d6c5ad5ebdddf408`.
- ABSTRACT.txt (Italian, one line): see file in edition dir.

## 7. Proofread record

- Core-zh-tw: fourth independent round, zero findings.
- This edition: builder self-check zero findings after the fix in §4.
  Verified (not rebuilt) by the continuation builder: SHA-256 of all
  three artifacts re-checked, gates re-run 11/11 ALL PASS, 8 pages
  visually checked.
- Independent proofread: pending coordinator assignment.

## 8. Fix record — D2 (2026-11-17, fix-fanout-zh-tw-it-ja)

- D2: P1 badge + 8 page footers 「意大利語」→「義大利語」. Root cause:
  `bslib4.py:67` footer string + `content12.py:28` badge string.
  Both fixed; `map-it.json` (builder map) synced the same 2 strings.
  Rebuilt under the render lock 09:17–09:18Z (run.py RC=0 TOTAL 150,
  render.py RC=0, webpdf RC=0, export RC=0, freeze 8/8).
- Verified: text.md + SVG + print/web PDF text layer all
  意大利 0 / 義大利 9. Gates re-run (proof48.py): checks PASS,
  occlusion 0, p8 150/150 CLEAN keydiff [], print/web text 8/8
  posdiff 0 msdiff 0, P8 min 9.75pt, boxtitle 0 DEFECT, 8 pages
  visually clean. Only remaining frozen diff vs core is D1
  (公布×3, core-side) — see below.
- 待核心 D1 重建：core-zh-tw 已改 公布→公佈（core text.md 公佈×3），
  核心重定稿后本版须随 9 版 fan-out 统一重建一次（D1 不属本次修复）。
  **已完成（2026-11-17，见 §9）：本版已随 9 版统一重建，D1 全清，
  D2（義大利 9 处）保留在位。**

## 9. Rebuild 2026-11-17 (core D1 fix: 公布→公佈 ×3)

- Core re-settled (print `a6e6fa7336e0`, web `321ac2debb28`, text
  `daf1874a3ea9`); rebuilt from the new core with the same pipeline
  (`apply_zhtw.py it` + `run.py` + render under lock + `webpdf.py` +
  `export_zhtw_textmd.py`).
- D2 preserved by the map: `map-it.json` carries 義大利 (2 strings);
  after apply, `bslib4.py:67` + `content12.py:28` both 義大利語,
  .py files 意大利 0 / 義大利 2 — no re-fix needed.
- Lock 10:42:01Z–10:44:20Z, avail 1121 MB at acquire. run.py rc=0 TOTAL
  150; render rc=0; webpdf rc=0 (1,893,419 B, 48,799 text bytes).
- Gates `it-gates.log` 11/11 ALL PASS; proof48 self-check (frozen CJK
  ok, s2tw 29 FP / 0 true, cards 8/8 differ from core).
- text.md diff vs pre-rebuild: exactly 3 lines (P3 正文、題 35、P3
  小表欄); text.md + 8 SVG + print/web PDF text layers all 公布 0 /
  公佈 3, 意大利 0 / 義大利 9. 150 keys unchanged, p8 150/150 CLEAN.
- New SHA in §6 above. FIX-LOG:
  `hidden_files/w48/scratch-fanout-zh-tw-rebuild/it-FIX-LOG.md`.
- Independent proof round 2 pending (coordinator assigns; this rebuild
  is self-check only, not a pass claim).
