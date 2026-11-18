# WEEKLY-KIT — 2026-W48 zh-tw-en (English explanations)

## 1. Identity

- Slug: `2026-w48-zh-tw-en` — Traditional Chinese target text, English explanation layer.
- Issue: 2026-11-23..2026-11-29, VOL.5, 8 pages, 150 exercises.
- Levels: A2 44 / B1 74 / B2 32. Pages: 10/18/18/18/18/18/12/38.
- Types: 單選 67 · 完成句子 54 · 配對 16 · 完形單選 12 · 寫作 1. Model text 136 characters.
- Source: `production/2026-w48/core-zh-tw/` (fourth-round independent proofread,
  zero findings; core print SHA-256 `3a360a634e…`, web `f151d1016…`,
  text.md `7b20e5980e…` per core KIT). Target-language text frozen; only the
  explanation layer is in English — and this edition IS the core's pairing,
  so the only content change vs the core is the footer page line
  (`第{n}版／共{total}版` → `Page {n} of {total}`, ja-en/it-en W48 precedent).

## 2. Build

- Mechanism: `scratch-fanout-zh-tw/apply_zhtw.py en` (copy core, structural
  edits only: OUT paths, render.py PDF names, bslib4 page line) + `map-en.json`
  (empty map; meta footer/abstract/export title = core values).
- `run.py` exit 0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE.
- Render under the W48 render lock (acquired 2026-11-17T02:34:46Z, released
  after webpdf; available memory 797 MB at acquire, 836 MB at render).
- Reproduction: copy `core-zh-tw` whole, run `apply_zhtw.py en`, run `run.py`,
  render under the lock, export with title
  `VOL.5 · Traditional Chinese text · English explanations`.
- NOTE: re-running `apply_zhtw.py` re-copies core-zh-tw over the edition dir
  and deletes `WEEKLY-KIT.md` — rewrite the KIT after the final apply.

## 3. Contents (same as core-zh-tw)

- P1 lead: 63rd Golden Horse Awards winners preview (ceremony Sun Nov 22,
  18:30, Taipei Music Center; no winner named — full report in VOL.6) +
  Wei Chuan Dragons championship parade (Sun Nov 22, 14:00, Tianmu → Taipei Dome).
  P2 Xiaoxue + Black Friday + New Taipei Christmas market × esports finals.
  P3 winning films in cinemas + deTour 2026 + Charlie musical + steel festival
  closing recap. P4 parade deep report + U-Sport points. P5 Hong Kong Christmas
  (WinterFest, Disneyland, Jazz Festival, esports). P6 deep read Nov 23–29,
  five big dates (timeline chart). P7 language focus + error clinic + frame
  一…就… + readers' corner (editor's example + deferral disclosure, bilingual)
  + phrases of the week + VOL.6 teaser. P8 test + answers + writing
  《我的一天：11月29日》.
- Trend sources, images, captions: unchanged from core-zh-tw (see core KIT §3, §6).

## 4. Findings fixed during this build (self-check)

1. Export title first used the W47 title (`Lucerna Weekly — Traditional
   Chinese, English explanations`); re-exported with the W48 core title
   (`VOL.5 · Traditional Chinese text · English explanations`) so the en
   text.md matches the core except the 8 footer page lines.
2. P5 col-1 last line `打遊戲也要記得休息：看完比賽，就去` reads cut off at
   a glance — verified NOT a defect: the sentence continues at the top of
   column 2 (`市民廣場看主燈秀…`), identical in the core SVG/text.md.

## 5. Gates (final run, en-gates2.log) — ALL OK (11/11)

- checks.py PASS (phrases 2×, Simplified-only scan empty, P4 bars + P6 dots exact).
- occlusion 0 flags, selftest rc=0.
- p8 extract 150/150; p8 compare CLEAN, keydiffs=[].
- freeze repro 8/8 (direct sha256; repro OUT rewritten to repro dir).
- print/web text layers 8/8 pages, posdiff=0 msdiff=0; pdftotext print 46,807 B / web 46,808 B.
- P8 full-page min font 9.75pt (print and web).
- P8 chips core = edition {A2 8, B1 20, B2 10}.
- §1.1 SVG audit: off-palette none, no old gold, stroked_rects 0, VOL.5 10 = core 10, paper fills 8.
- leftover_simplified: 0 hits (OpenCC s2t set 2,606 chars; 6 core-allowlisted).
- leftover_english: 0 map keys remaining (shared mostly-ASCII strings are the
  English explanation layer itself, expected for the en reader).
- boxtitle: 46 titles, 686 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal.
- Frozen diff: edition text.md vs core text.md differs ONLY in the 8 footer
  page lines (`第n版／共8版` → `Page n of 8`) plus the title line (same title
  after re-export); all 8 SVGs differ from core only in the footer line.
- Visual: all 8 cards viewed; zero findings (P1–P8 pass; see §4 items 1–2).

## 6. Artifacts

- Print PDF `Lucerna-VOL5-ZH-TW-EN.pdf`: 9,882,948 bytes,
  SHA-256 `08bbd1994a7fab44342e26a0caf06f7e92c6db8b8aaafb078d2acf8e42f57f7a`.
- Web PDF `Lucerna-VOL5-ZH-TW-EN-web.pdf`: 1,891,506 bytes,
  SHA-256 `ef34140c4bf1d18fecf0d3dc8a2e8731f5247c9c69e94ecccdee50169098749c`.
- Text `2026-w48-zh-tw-en.text.md`: 50,920 bytes,
  SHA-256 `ef4c13af077cf8cc918a98771d29d1319a0eec511baf28d863dc66699e535be3`.
- ABSTRACT.txt (English, one line): core abstract verbatim.

## 7. Proofread record

- Core-zh-tw: fourth-round independent proofread, zero findings.
- This edition: builder self-check zero findings after fixes 1–2 above;
  content identical to core except the footer page line.
- Independent proofread: pending coordinator assignment.

## 8. Rebuild 2026-11-17 (core D1 fix: 公布→公佈 ×3)

- Core re-settled (print `a6e6fa7336e0`, web `321ac2debb28`, text
  `daf1874a3ea9`); rebuilt from the new core with the same pipeline
  (`apply_zhtw.py en` + `run.py` + render under lock + `webpdf.py` +
  `export_zhtw_textmd.py`).
- Lock 10:15:23Z–10:17:50Z, avail 1032 MB at acquire. run.py rc=0 TOTAL
  150; render rc=0; webpdf rc=0 (1,891,506 B, 46,808 text bytes).
- Note: `apply_zhtw.py` rewrites `export-title-en.txt` from meta
  ("Lucerna Weekly — …"); the en text.md title must stay the core
  title ("VOL.5 · Traditional Chinese text · English explanations",
  builder fix in BUILD-LOG) — re-exported with the core title, so the
  text.md diff vs pre-rebuild is exactly the 3 公佈 lines.
- Gates `en-gates.log` 11/11 ALL PASS; proof48 self-check (frozen CJK
  ok, s2tw 29 FP / 0 true, cards 8/8 differ from core).
- text.md + 8 SVG + print/web PDF text layers all 公布 0 / 公佈 3.
  150 keys unchanged, p8 150/150 CLEAN.
- New SHA in §6 above. FIX-LOG:
  `hidden_files/w48/scratch-fanout-zh-tw-rebuild/en-FIX-LOG.md`.
- Independent proof round 2 pending (coordinator assigns; this rebuild
  is self-check only, not a pass claim).
