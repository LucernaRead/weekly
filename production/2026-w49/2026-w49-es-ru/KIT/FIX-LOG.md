# FIX LOG — 2026-w49-es-ru (proof FAIL fix round, 2026-12-23)

Source report: `hidden_files/w49/proof-es-ru.md` (FAIL, 3 findings;
observation items O1–O5 not touched).
No insert, no commit, no push, core and Spanish body and answer keys
unchanged. Whole issue re-rendered after source fixes.

## Fixes

- D1 (P8 answer 135 note): `content8.py:65` note
  «подлежащее + глагол» → «время в начале, глагол второй»
  (`El viernes` is a time adverbial, `empieza` the verb in second
  place, `la jornada 15` the subject after it; same reading as
  133/134 and the core's «时间在前，动词第二»). Key unchanged:
  "El viernes empieza la jornada 15."
- D2 (P7 Marta example letter): `content7.py:99`
  full-width parentheses （ejemplo, escrito por la redacción）
  → half-width (ejemplo, escrito por la redacción).
  Spanish wording unchanged. Full-width paren count is now 0 in
  content sources, SVG, text.md, print and web text layers.
- D3 (P5 TIKTOK EN CIFRAS box, two glued spaces): `content56.py:29-30`
  (comment at :24-26). Root cause measured on the card: PIL measures
  the long Newsreader run narrower than CairoSVG/Pango renders it, so
  the rendered Latin ink ate the single space before the Cyrillic run
  (ink gap ≈4 px vs 7–9 px normal word gaps: «264 200видео»,
  «172,4млн»; the shorter runs «748,6 млн» / «38 млн» kept theirs).
  Fix: deliberate double space before видео and before млн in those
  two strings (numbers unchanged, wrap unchanged); rendered ink gap
  now 9 px at both spots, matching the box's other word gaps.
  Verified on an enlarged crop of the box, all four lines.

## Rebuild

Render lock `hidden_files/w49/render.lock.d/owner.txt` acquired
atomically (own pid written and read back), held through build +
render + text.md export, released by owner only. Available memory
851 MB at build, 893 MB before render (≥500 MB gate). Single
process, single edition: `run.py` (8 SVG, registry 150) then
`render.py` (cards PNG + print PDF + web PDF via tools/webpdf.py),
then text.md re-exported from production SVG sources
(scratch-es-ru/extract_text.py).
Logs: `hidden_files/w49/scratch-es-ru/*-fix.log`
(run/render/extract/occlusion/p8extract/p8compare/freeze/gates),
crops in `scratch-es-ru/qc-fix/`.

## Gates (all re-run 2026-12-23)

- Build: exit 0, zero FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150
  (A2 47 / B1 75 / B2 28; pages 10/18/18/18/18/18/12/38).
- occlusion_audit.py (--core es-zh-cn): self-test OK, **0 flags**,
  core 0, NEW 0.
- p8.py extract: noted set **150/150**. p8.py compare vs core
  es-zh-cn: **CLEAN**, missing=[], extra=0, keydiff=[137, 138] only
  (es→ru translation keys, as before).
- freeze.py diff vs core es-zh-cn: added CJK **only U+3000 ×7**
  (one per page p2–p8), no other added CJK.
- Print/web text layers: pdftotext both 112,713 bytes / 8,107 words,
  word-multiset diff **0 both ways**; TO-FILL 0, CJK chars 0,
  full-width parens 0 in print, web and text.md.
- P8 minimum font **10.125pt** (PyMuPDF, print and web, 773 spans;
  ≥9.75pt floor). Both PDFs 8 pages.
- Fix strings verified in text.md, print and web text layers:
  "135. El viernes empieza la jornada 15. — время в начале, глагол
  второй" (wraps after глагол); "— Marta (ejemplo, escrito…"
  (half-width); "264 200 видео)" and "172,4 млн" with visible space.
- All 8 rendered pages inspected visually (cards/*.png, plus P5 box /
  P7 Marta / P8 answers 130–140 crops): no overflow, overlap,
  footer intrusion or tofu; P5 both spaces, P7 half-width parens and
  P8 answer 135 read correctly on page.

## Deliverables (measured after fix)

- `La-Lucerna-VOL6-es-ru.pdf` (print, 8 pages): 1,827,553 bytes,
  SHA-256 35a301b6b76e1aca0471e949ff7041dfd7b65248979fd15c77553c3afb975b24
- `La-Lucerna-VOL6-es-ru-web.pdf` (web, text layer): 670,921 bytes,
  SHA-256 0108ab8fcedd0abc623a8b9911365094b5e519491b1664d19dd5ae831499ffb3
- `2026-w49-es-ru.text.md`: 52,726 bytes, 1,493 lines,
  SHA-256 325385aa2f153a60eb50f6a2988623f018b0839159b98bd9a2c3062512609ef4
- `ABSTRACT.txt`: unchanged, 753 bytes,
  SHA-256 55e99bb275bbcb21a57d603328b138794044602e7d60916f65f45f907e59aac5
