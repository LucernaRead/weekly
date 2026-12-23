# FIX LOG — 2026-w49-es-en (proof FAIL fix round, 2026-12-23)

Source report: `hidden_files/w49/proof-es-en.md` (FAIL, 2 findings).
No insert, no commit, no push. Whole issue re-rendered after source fixes.

## Fixes

- F-01 (P8 answer 135 note): `content8.py:65` note
  "Subject + verb + object" → "Time first, verb second"
  (same wording as 133; `El viernes` is a time adverbial,
  `la jornada 15` is the subject, no object). Key unchanged:
  "El viernes empieza la jornada 15."
  Note: answer 43 "Subject + verb + object" is a true SVO sentence
  (El Teatro Real ganó el premio…) and was left as is.
- F-02 (P7 Marta example letter): `content7.py:99`
  full-width parentheses （ejemplo, escrito por la redacción）
  → half-width (ejemplo, escrito por la redacción).
  Spanish wording unchanged. Full-width paren count is now 0 in
  content sources, SVG, text.md, print and web text layers.

## Rebuild

Render lock `hidden_files/w49/render.lock.d/owner.txt` acquired
atomically (5 s foreground polling; stale/dead owners not touched
while alive), held through build + render + text.md export, released
by owner only. Available memory 809 MB at build, 756 MB before
render (≥500 MB gate). Single process, single edition:
`run.py` (8 SVG, registry 150) then `render.py` (cards PNG +
print PDF + web PDF via tools/webpdf.py), then text.md re-exported
from production SVG sources (scratch-es-en/extract_text.py).
Logs: `hidden_files/w49/scratch-es-en/*-fix1.log`.

## Gates (all re-run 2026-12-23)

- Build: exit 0, zero FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150
  (A2 47 / B1 75 / B2 28; pages 10/18/18/18/18/18/12/38).
- occlusion_audit.py: self-test OK, **0 flags**.
- p8.py extract: noted set **150/150**. p8.py compare vs core-es:
  **CLEAN**, missing=[], extra=0, keydiff=[137, 138] only
  (es→en translation keys, as before).
- Print/web text layers: pdftotext both 103,845 bytes / 8,191 words,
  word-multiset diff **0 both ways**; TO-FILL 0, CJK chars 0 in
  print, web and text.md; full-width parens 0 in all three.
- P8 minimum font **10.12pt** (PyMuPDF, print and web, 400 spans;
  ≥9.75pt floor). Both PDFs 8 pages, 1462.5×2025pt.
- Fix strings verified in text.md, print and web text layers:
  "135. El viernes empieza la jornada 15. — Time first, verb second";
  "— Marta (ejemplo, escrito…" (half-width).
- All 8 rendered pages inspected visually (cards/*.png, plus P7/P8
  crops): no overflow, overlap, footer intrusion or tofu; P7 Marta
  half-width parens and P8 answers 133–135 read correctly on page.

## Deliverables (measured after fix)

- `La-Lucerna-VOL6-es-en.pdf` (print, 8 pages): 1,549,211 bytes,
  SHA-256 fbdbc2fdc0453bc3456c0d7c610aaf347e6afb9f05f738626b1c3701d9e0f529
- `La-Lucerna-VOL6-es-en-web.pdf` (web, text layer): 417,904 bytes,
  SHA-256 b60ae7579cfe9c6cbeb9d791a9a5483213b91fc6cc8dd91159cdad4e6786d452
- `2026-w49-es-en.text.md`: 44,455 bytes, 1,473 lines,
  SHA-256 503d2368494849f10f3b587ed792f91dbe8463c2ee6d3693ff35e5f928648113
- `ABSTRACT.txt`: 405 bytes (unchanged),
  SHA-256 e45723a255e09e182f82bb2521d65847c80a5a458cf2320b1936efadb030ef0b
- 8 SVG: p1 4a7da2be…, p2 87deb14d…, p3 a2f1394c…, p4 053135c1…,
  p5 aed62fa9…, p6 dc347475…, p7 67284dd7…, p8 c3262441…
  (only p7/p8 changed, as expected).

WEEKLY-KIT.md hashes/sizes updated to the measured values above.
Awaiting a fresh independent full proofread round (SOP §8.4);
the FAIL is not lifted by this fix round alone.
