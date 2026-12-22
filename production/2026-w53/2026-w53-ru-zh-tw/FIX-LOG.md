# FIX-LOG — 2026-w53-ru-zh-tw

## 2026-12-22 — proofread round 2 finding (1): P8 Q121 measure word

- Finding: `proofread-round2-independent.md` NOT FINAL — Q121 answer
  note 「十一次」 counts occurrences; the stem asks how many time
  zones, so the note must be 「十一個時區」.
- Fix: one source string, `content8.py:33`
  (`f.ex("A2", "選擇題", "A", "十一次", …)` → `"十一個時區"`),
  count-verified single replacement. Q1/Q7 「十一次」 (midnight
  arriving eleven times) untouched. No hand-edit of .text.md/PDF.
- Rebuilt: `run.py` TOTAL 150, zero warnings (by page
  10/18/18/18/18/18/12/38, model 89 words); `dump_reg.py` Q121
  `A 十一個時區`; `ru_textmd.py` re-exported (68,743 B, Q121 stem
  line and Answers line 121 both 「十一個時區」).
- Re-rendered print/web under render lock (atomic mkdir
  `tools/render.lock.d`, owner `w53-ru-zh-tw-q121-fix`,
  MemAvailable 1,579,368 kB ≥ 500 MB at claim; released own lock
  only after marker check): render.py → jpeg_passthrough
  (edition dir `.`, 4 images swapped, 0 skipped) → font_dedup →
  webpdf → flate_to_jpeg q80. Note: the builder's scratch
  render_all.sh passed the scratch dir to jpeg_passthrough, which
  found 0 source JPEGs this time (4 skipped, print 3.48 MB); reran
  passthrough+dedup with the edition dir as the KIT reproduction
  specifies — final print 860,648 B.
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fix-ru-zh-tw-q121/`
  (logs, qc/crop-p8-q121.png, no f-prefixed frames).

## Gates re-run by fixer (self-check, not FINAL)

- freeze baseline: 8/8 SVGs byte-identical, core integrity
  unchanged. freeze diff core→edition: added CJK 2,262 chars
  (was 2,260; +2 = 個區 net on P8), added Latin 124 (unchanged).
- p8.py compare --total 150: CLEAN, noted 150/150 both,
  missing=[] extra_count=0 uncertain=[] keydiff=[].
- occlusion_audit.py: selftest OK, 0 flags, 0 NEW vs core.
- boxtitle_check.py: 81 titles, 881 body lines, 0 DEFECT /
  0 OBSERVE. spill_sweep.py: 37 boxes, 216 candidates, 0 SPILL.
- Seam scan (PyMuPDF char geometry, both PDFs): 1,809 lines,
  21,217 Cyrillic chars, 381 seams, 0 negative, 0 overlap /
  double-space / space-after-opening / punct-nospace;
  space-before-closing 3 (frozen, identical in core).
  Kinsoku visual-line scan: 0. P8 min font 9.75 pt, #150 bbox
  bottom 1622.6 pt.
- .text.md internal-semantics grep = 0 (serif/sans standalone,
  hex colours, saved,/exercises so far/TOTAL/MODEL/FLOW OVERFLOW,
  flow labels, SOP/proofread/lint/scratch/2026-w53/W53/TODO);
  no Russian explanation residue.
- pdftotext print vs web byte-identical, 63,558 B each;
  TO-FILL 10 / 10 / 10 (text/print/web); both PDFs 8 pages,
  1462.5×2025 pt; CJK faces TC only (pdffonts).
- 8 cards viewed in full + amplified P8 answers crop: no
  overflow/overlap/footer intrusion; Q121 prints
  「121. A — 十一個時區」; badge/footer pairing every page.

## New four SHA256

- 2026-w53-ru-zh-tw.text.md — 68,743 B — 8c28b63ff2cbad00d28e41f8a9bcc0f82f2045b63ac8ef55f93587b0c358cc6d
- Lucerna-VOL10-ru-zh-tw.pdf — 860,648 B — 49abf3cf31f8c93d961b8382f0de02085f58c2dd40334b3e7834da6bf1fa7529
- Lucerna-VOL10-ru-zh-tw.web.pdf — 1,035,085 B — ea9e31dc583574faa36d9f9725ef16ab72800e7b5b0577f3543f28a4fc059007
- ABSTRACT.txt — 533 B — 6977be7c6ef96bcae2e3e4dcd699a6d3ad26d2df36637b2a613be75764a823ff (unchanged)

Not inserted/committed/pushed; index.json untouched. Awaiting a
fresh full independent proofread round (SOP §8.4).
