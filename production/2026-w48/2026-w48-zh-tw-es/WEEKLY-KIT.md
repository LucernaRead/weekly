# WEEKLY-KIT — 2026-W48 zh-tw-es (Spanish explanations)

## 1. Identity

- Slug: `2026-w48-zh-tw-es` — Traditional Chinese target text, Spanish
  explanation layer.
- Issue: 2026-11-23..2026-11-29, VOL.5, 8 pages, 150 exercises.
- Levels: A2 44 / B1 74 / B2 32. Pages: 10/18/18/18/18/18/12/38.
- Types: 單選 67, 完成句子 54, 配對 16, 完形單選 12, 寫作 1.
  Model text 136 chars.
- Source: `production/2026-w48/core-zh-tw/` (fourth independent proofread
  round, zero findings). Target-language text frozen; only the
  explanation layer rewritten in Spanish. Core PDFs verified by SHA
  before starting (print `3a360a634e…`, web `f151d1016…`,
  manuscript `7b20e5980e…`).

## 2. Build

- Mechanism: `scratch-fanout-zh-tw/build_map.py` + `apply_zhtw.py` +
  `map-es.json` (246 keys: 132 reused from W47 zh-tw-es, 114 fresh) +
  `gates48_zhtw.py` (11 gates).
- `run.py` exit 0, zero FLOW OVERFLOW / HEAD TOO WIDE, TOTAL 150.
- Render: `render.py` (print PDF) + `tools/webpdf.py` (web PDF), under
  the W48 render lock; lock 05:51:52Z–05:53:39Z, released immediately
  after. Available memory 1,136 MB at acquire, 1,083 MB re-checked
  after the grab.
- Reproduction: copy `core-zh-tw` whole, run `apply_zhtw.py es`, run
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

1. P7 A2 head HEAD TOO WIDE ("A2　聖誕的話　Palabras de Navidad",
   434.1 vs CW 422.5): head size 25→23 via `tweaks-es.json` (399.3).
2. Four explanation strings missing from the key map (extractor gap:
   box titles + list-item notes), found by the de gates run: 2×
   "Practice numbers" notes, "練習例子　Practice example",
   "棒球詞卡　Baseball words". Keys 242→246; 3 of 4 reused from W47,
   only the dates "Practice numbers" note needed a fresh translation.
   Also fixed the gates allowlist: frozen fragments "BETTER, NOT
   PERFECT", "Department of Everyday", "A. 12:00 · B. 11:00 · C. 9:00"
   are not English leaks.
3. Boxtitle 2 DEFECT (Spanish file-box titles overflowing their cream
   boxes): "Ficha de los Golden Horse" +39.5, "Fechas de esports" +38.5
   → overrides-es.json ("Ficha Golden Horse", "Fechas esport");
   0 DEFECT after.
4. Spanish keeps the English page marker (W47 precedent): "p. 1"–"p. 5"
   and "香港本週節目　Hong Kong" are identity translations, allowlisted
   in build_map.py.
5. Applier bugs fixed during this build (see BUILD-LOG.md): AST
   col_offset is UTF-8 BYTE offsets (byte-based spans now); f-string
   Constant parts were visited twice by ast.walk (Constant + JoinedStr)
   and double-replaced — deduped by node id.

## 5. Gates (final run, es-gates-final.log) — ALL OK

- checks PASS (run rc=0, TOTAL 150).
- occlusion 0 flags, selftest OK.
- p8 extract 150/150; p8 compare CLEAN, keydiffs=[].
- freeze repro 8/8 (direct sha256).
- text layers print/web: 8/8 pages, posdiff=0, msdiff=0
  (P1 303, P2 407, P3 498, P4 354, P5 490, P6 368, P7 597, P8 1957
  text items; print 49,438 B, web 49,439 B).
- P8 full-page min font 9.75pt (print + web).
- P8 chips core = edition {A2 8, B1 20, B2 10}.
- §1.1 audit: off-palette {}, no old gold/brick, stroked_rects 0,
  VOL.5 ×10 (core 10), paper 8 pages.
- leftover_simplified: 0 hits (OpenCC s2t-derived set, 2,606 chars;
  6 allowlisted from core).
- leftover_english: 0 map keys remaining, 0 shared ASCII strings.
- boxtitle: 46 titles, 697 body lines, 0 DEFECT.
- Visual: all 8 cards viewed from the render; zero findings after
  fixes 1–3 above. Observation only: P4 word-card title "Palabras de
  béisbol" wraps to two lines ("Palabras de" / "béisbol") — no overlap,
  layout intact.
- Self-read: full `2026-w48-zh-tw-es.text.md` read; frozen Traditional
  Chinese text identical to core (differences are line-wrap artifacts
  only, plus the Spanish explanation layer and the 8 footer page lines).

## 6. Artifacts

- Print PDF `Lucerna-VOL5-ZH-TW-ES.pdf`: 9,889,563 bytes,
  SHA-256 `0b01ae4782cbbc8f51cf0c99a35614a3330b9ff908667f9de090524fb4a10a19`.
- Web PDF `Lucerna-VOL5-ZH-TW-ES-web.pdf`: 1,898,720 bytes,
  SHA-256 `e0d0c781403ffced9ae6290095634bb03ec00477eaf33132fb00e9bef15ad207`.
- Text `2026-w48-zh-tw-es.text.md`: 53,613 bytes,
  SHA-256 `ee9c3c2e668f04f6f485a17ef7344deecb05fad437c3af9b81e20349783d95df`.
- ABSTRACT.txt (Spanish, one line): see file in edition dir.

## 7. Proofread record

- Core-zh-tw: fourth independent round, zero findings.
- This edition: builder self-check zero findings after fixes 1–5 above.
- Independent proofread: pending coordinator assignment.

## 8. Rebuild 2026-11-17 (core D1 fix: 公布→公佈 ×3)

- Core re-settled (print `a6e6fa7336e0`, web `321ac2debb28`, text
  `daf1874a3ea9`); rebuilt from the new core with the same pipeline
  (`apply_zhtw.py es` + `run.py` + render under lock + `webpdf.py` +
  `export_zhtw_textmd.py`).
- Lock 10:23:34Z–10:25:25Z, avail 1065 MB at acquire. run.py rc=0 TOTAL
  150; render rc=0; webpdf rc=0 (1,898,720 B, 49,439 text bytes).
- Gates `es-gates.log` 11/11 ALL PASS; proof48 self-check (frozen CJK
  ok, s2tw 29 FP / 0 true, cards 8/8 differ from core).
- text.md diff vs pre-rebuild: exactly 3 lines (P3 正文、題 35、P3
  小表欄); text.md + 8 SVG + print/web PDF text layers all 公布 0 /
  公佈 3. 150 keys unchanged, p8 150/150 CLEAN.
- New SHA in §6 above. FIX-LOG:
  `hidden_files/w48/scratch-fanout-zh-tw-rebuild/es-FIX-LOG.md`.
- Independent proof round 2 pending (coordinator assigns; this rebuild
  is self-check only, not a pass claim).
