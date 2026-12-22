# FIX log — 2026-w53-it-pt — round-2 independent finding (1)

Date: 2026-12-22. Fixer self-check only, not FINAL; fresh independent
round still required. Not published (no insert/commit/push).

## Finding closed

P7 B1 column Nota dropped the second trigger «è bello che».
- Before: `Nota — depois de «spero che», usa-se o conjuntivo
  presente: sia, faccia, vinca.`
- After (adjudicated wording, both core triggers kept):
  `Nota — depois de «spero che», «è bello che» usa-se o conjuntivo
  presente: sia, faccia, vinca.`
- Source: `content7.py:33`, exec Python replace with count assertion
  (old count 1, new count 0 before; 1/0 after). Explanation layer only;
  Italian frozen text untouched.
- Space recovery (no text change): the restored trigger adds one wrap
  line; at gap=10 the B1 flow ended y=1180.91 and the Manzoni image
  slot (y0=1196.91) tripped `P7 MANZONI NOSPACE`, dropping image +
  caption. The four B1 exercise gaps in that column went 10 -> 5
  (layout only), flow ends y=1160.91, slot y0=1176.91, image and
  caption retained, zero warnings.

## Whole-book same-class sweep (qualifier/trigger narrowing)

Line-by-line core-it vs edition across content12/34/56/7/8:
- «» trigger-count changes: only content7.py:33 (2 -> 1, this finding).
  All other changed lines keep «» count.
- Digit-set changes: only furniture additions (EXERCÍCIOS PÁGINA N,
  Página 8 band) — additions, no narrowing.
- Long changed lines shrinking below 75% of core length: none.
- All 22 bridge/Nota lines compared pairwise: only this Nota narrowed;
  P6 print-date Nota, P1/P2 glosses, P7 A2/B2 Notas keep all qualifiers.
Conclusion: no other same-class narrowing in the book.

## Re-render

Whole edition: run.py (TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE /
NOSPACE) -> dump_reg.py (text 1,857 lines) -> render.py under
tools/render.lock.d (atomic mkdir + owner.txt, claimed try 1,
available 929 MB >= 500 MB gate; only own lock released) ->
flate_to_jpeg q80 both PDFs (7 image streams swapped each).
Print fat 1,862,343 B -> 459,970 B; web fat 1,397,779 B -> 382,274 B.

## Gates (all rerun; logs in hidden_files/w53/scratch-fix-it-pt/)

- freeze baseline: 8/8 core SVGs byte-identical, core unchanged.
- freeze diff rc=0: added CJK 36 (all U+3000), added Latin 421
  (was 420; +1 = Nota extra wrap line). P7 added strings include
  `Nota — depois de «spero che», «è bello che»` +
  `usa-se o conjuntivo presente: sia, faccia,`; removed are the core
  Italian Nota lines. No frozen Italian removed/altered.
- occlusion_audit: selftest OK, 0 flags.
- p8.py compare: CLEAN, 150/150 noted both sides, missing=[],
  extra_count=0, uncertain=[], keydiff=[] (note-set equality).
- boxtitle_check: 24 titles, 201 body lines, 0/0/0.
- spill_sweep: 29 boxes, 99 candidates, 0 SPILL, 99 OBSERVE.
- pdftotext print = web byte-identical: plain 53,016 B, layout
  112,611 B; slim = fat both PDFs. Both 8 pages, 1462.5x2025 pt.
  Printed Nota verified in pdftotext: both triggers present.
- .text.md internal-semantics grep, all classes 0: `saved,`,
  `exercises so far`, standalone serif/sans, hex codes, font names
  (Newsreader/Unifraktur/Noto/CairoSVG), SOP/proofread/lint/scratch/
  freeze/occlusion/fan-out/registry/placeholder, `wrap`, `cover`,
  slug/core-it, NOSPACE/OVERFLOW. Adjacent duplicates only the
  by-design `E TU?` pairs x4; no wrap duplicate lines.
- 8 cards viewed: no overflow/overlap/footer intrusion; P7 Nota shows
  both «spero che» and «è bello che», Manzoni image + caption present,
  B1 exercise spacing even. P1-P6/P8 card hashes unchanged from KIT;
  only P7 changed (4c21cd71...).

## New four SHA

- text `2026-w53-it-pt.text.md` 51,812 B
  `a819aa3429110c7e3811c0ee35d69d3a43686a6a562c43768987ced9ab529d03`
- print `Lucerna-VOL10-it-pt.pdf` 459,970 B
  `a338529d12c42fdbca5ba34f508fec2e703a03be7e3cd6042a41b4384d94d55c`
- web `Lucerna-VOL10-it-pt.web.pdf` 382,274 B
  `d5883a0caaa6b6a5d6c7994df07233d6b42bee6be9f810ad1ef01de48ea81d50`
- `ABSTRACT.txt` 316 B (unchanged)
  `9881e9348a9f2fb8ab42b2dc15c1585ea20df8e5b6d9933b0ee12b7cfab4a1ed`
