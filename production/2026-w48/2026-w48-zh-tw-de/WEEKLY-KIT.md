# WEEKLY-KIT — 2026-W48 zh-tw-de (German explanations)

## 1. Identity

- Slug: `2026-w48-zh-tw-de` — Traditional Chinese target text, German
  explanation layer.
- Issue: 2026-11-23..2026-11-29, VOL.5, 8 pages, 150 exercises.
- Levels: A2 44 / B1 74 / B2 32. Pages: 10/18/18/18/18/18/12/38.
- Types: 單選 67, 完成句子 54, 配對 16, 完形單選 12, 寫作 1.
  Model text 136 chars.
- Source: `production/2026-w48/core-zh-tw/` (fourth independent proofread
  round, zero findings). Target-language text frozen; only the
  explanation layer rewritten in German. Core PDFs verified by SHA
  before starting (print `3a360a634e…`, web `f151d1016…`,
  manuscript `7b20e5980e…`).

## 2. Build

- Mechanism: `scratch-fanout-zh-tw/build_map.py` + `apply_zhtw.py` +
  `map-de.json` (246 keys: 136 reused from W47 zh-tw-de, 110 fresh) +
  `gates48_zhtw.py` (11 gates).
- `run.py` exit 0, zero FLOW OVERFLOW / HEAD TOO WIDE, TOTAL 150.
- Render: `render.py` (print PDF) + `tools/webpdf.py` (web PDF), under
  the W48 render lock; lock 04:23:58Z–04:24:58Z, released immediately
  after. Available memory 871 MB at acquire, 1001 MB re-checked after
  the grab. (First render 03:16:48Z predated the §4 fixes and was
  discarded; the final render below is the post-fix one.)
- Reproduction: copy `core-zh-tw` whole, run `apply_zhtw.py de`, run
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

1. P7 B1 flow ended y=1577 (>1560 bottom): B1 para 1 shortened by one
   line ("… Gruppiere die Wörter: Film … und Design …", dropped
   "dann bleiben sie hängen"); B1 now ends y=1543.
2. P7 teaser ended y=2677.22, past the footer rule (2596): P7 col3
   shortened — readers' corner disclosure 8→5 lines, clinic note 3
   3→2 lines ("12-mal von 17:30 bis 23:00 Uhr"), frame wt 6→5 lines
   ("der Rahmen … bedeutet" → "heißt"). Col3 now ends 1823.52,
   teaser 2561.52.
3. P6 Timeline TEXTX overlap: the German timeline caption ran into the
   right-column "Three questions" box. Shortened to "Zeitachse:
   MegaBox 23. Nov., Jazz 24. Nov., Black Friday 27. Nov., Finals
   28. Nov., deTour 29. Nov." (ends x=986.5, clear of the box at 1439.5).
4. P8 D head HEAD TOO WIDE ("Lesen und antworten" at size 21):
   head size 21→20 via `tweaks-de.json` (W47 de precedent).
5. Four explanation strings missing from the key map (extractor gap:
   box titles + list-item notes): 2× "Practice numbers" notes,
   "練習例子　Practice example", "棒球詞卡　Baseball words". Keys
   242→246; 3 of 4 reused from W47, only the dates "Practice numbers"
   note needed a fresh translation. Also fixed the gates allowlist:
   frozen fragments "BETTER, NOT PERFECT", "Department of Everyday",
   "A. 12:00 · B. 11:00 · C. 9:00" are not English leaks.
6. Boxtitle 3 DEFECT (German file-box titles overflowing their cream
   boxes): "Golden-Horse-Steckbrief" +35.5, "Disney-Steckbrief" +24.5,
   "Esports-Termine" +30.5 → overrides-de.json ("Golden-Horse-Profil",
   "Disney-Profil", "Esports-Plan"); 0 DEFECT after.
7. Applier bugs fixed during this build (see BUILD-LOG.md): AST
   col_offset is UTF-8 BYTE offsets (byte-based spans now); f-string
   Constant parts were visited twice by ast.walk (Constant + JoinedStr)
   and double-replaced — deduped by node id.

## 5. Gates (final run, de-gates-final2.log) — ALL OK

- checks PASS (run rc=0, TOTAL 150).
- occlusion 0 flags, selftest OK.
- p8 extract 150/150; p8 compare CLEAN, keydiffs=[].
- freeze repro 8/8 (direct sha256).
- text layers print/web: 8/8 pages, posdiff=0, msdiff=0
  (P1 262, P2 365, P3 432, P4 304, P5 430, P6 348, P7 526, P8 1746
  text items; print 48,903 B, web 48,904 B).
- P8 full-page min font 9.75pt (print + web).
- P8 chips core = edition {A2 8, B1 20, B2 10}.
- §1.1 audit: off-palette {}, no old gold/brick, stroked_rects 0,
  VOL.5 ×10 (core 10), paper 8 pages.
- leftover_simplified: 0 hits (OpenCC s2t-derived set, 2,606 chars;
  6 allowlisted from core).
- leftover_english: 0 map keys remaining, 0 shared ASCII strings.
- boxtitle: 46 titles, 699 body lines, 0 DEFECT.
- Visual: all 8 cards viewed from the render; zero findings after
  fixes 1–6 above (P6 timeline caption, P7 clinic/letters/teaser,
  P8 D head and answer key all re-verified on the card).
- Self-read: full `2026-w48-zh-tw-de.text.md` read; frozen Traditional
  Chinese text identical to core (differences are line-wrap artifacts
  only, plus the German explanation layer and the 8 footer page lines).

## 6. Artifacts

- Print PDF `Lucerna-VOL5-ZH-TW-DE.pdf`: 9,891,597 bytes,
  SHA-256 `2f852331511b3d627b809b528719e0b861b6ad79072553919dd9b6112553efba`.
- Web PDF `Lucerna-VOL5-ZH-TW-DE-web.pdf`: 1,900,476 bytes,
  SHA-256 `e44eb12691418ffbc0a819fe49dac8ceeac9b97c88081e3d10e4f4d89754ddea`.
- Text `2026-w48-zh-tw-de.text.md`: 53,068 bytes,
  SHA-256 `415ca8410a0724be4c1de30622780c239ba7c892d942776c797f2cd72f0d45b0`.
- ABSTRACT.txt (German, one line): see file in edition dir.

## 7. Proofread record

- Core-zh-tw: fourth independent round, zero findings.
- This edition: builder self-check zero findings after fixes 1–7 above.
- Independent proofread: pending coordinator assignment.

## 8. Rebuild 2026-11-17 (core D1 fix: 公布→公佈 ×3)

- Core re-settled (print `a6e6fa7336e0`, web `321ac2debb28`, text
  `daf1874a3ea9`); this edition rebuilt from the new core with the same
  pipeline (`apply_zhtw.py de` + `run.py` + render under lock +
  `webpdf.py` + `export_zhtw_textmd.py`).
- Lock 09:55:35Z–09:58:32Z, avail 840 MB at acquire. run.py rc=0 TOTAL
  150; render rc=0; webpdf rc=0 (1,900,476 B, 48,904 text bytes).
- Gates `de-gates.log` 11/11 ALL PASS; proof48 self-check (frozen CJK
  ok, s2tw diffs 29 FP / 0 true, cards 8/8 differ from core).
- text.md diff vs pre-rebuild: exactly 3 lines, 公布→公佈 (P3 正文、
  題 35、P3 小表欄); text.md + 8 SVG + print/web PDF text layers all
  公布 0 / 公佈 3. 150 keys unchanged, p8 150/150 CLEAN.
- New SHA in §6 above. FIX-LOG:
  `hidden_files/w48/scratch-fanout-zh-tw-rebuild/de-FIX-LOG.md`.
- Independent proof round 2 pending (coordinator assigns; this rebuild
  is self-check only, not a pass claim).
