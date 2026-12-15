# FIX-round3 — 2026-w52-nl-es

Fix of independent proofread round 2 (`PROOFREAD-round2.md`, NOT
FINAL, 1 finding / 2 places). Not published: no insert/commit/push,
index.json untouched, weekly-direct untouched. NOT certified FINAL —
a fresh full independent proofreading round is still required.

## Fix
- P6「VUURWERK: WAT MAG NOG?」box, `content56.py:176-177`:
  - `(bengalas, petardos)— mag wel` → `(bengalas, petardos) — mag wel`
  - `(cohetes y baterías)— verboden` → `(cohetes y baterías) — verboden`
- Applied by count-verified script
  (`scratch-fix-nl-es-r3/apply_fix.py`, each old string exactly 1).
- Same-class sweep whole edition: `)—` zero hits in `content*.py`,
  `.text.md`, `svg/`, and pdftotext output; unspaced em-dash
  (`\S—` / `—\S`) zero hits in `.text.md`; in `content*.py` only the
  intentional leading dialogue `— Waar…` (P8 model dialogue, space
  after dash) and `— PÁGINA {pg} —` separator. No other same-class
  places.
- Dutch core layer otherwise byte-identical; TO-FILL 9 markers
  verbatim (T1×1, T2×2, T3×2, T4/T5/T6/T7×1).

## Rebuild
- `run.py` TOTAL 150, zero warnings (A2 47 / B1 71 / B2 32; by page
  10/18/18/18/18/18/12/38; model essay 92 words); `dump_reg.py` 150;
  text export 51,617 B / 1,959 lines. P6 col3 ends 1487.6 (unchanged
  wrap; box height unchanged).
- Render under `tools/render.lock.d` (atomic mkdir + owner.txt, own
  lock only; claimed after 339,376 tight-poll tries over several
  earlier killed/timed-out waits, MemAvailable 914 MB ≥ 500 MB gate;
  lock released after). `render.py` 8 cards + print raw 3,991,168 B;
  `webpdf.py` web raw 1,826,818 B.
- `flate_to_jpeg.py --quality 80`: print 845,942 B, web 506,307 B.
  Render diff raw vs q80 (72 dpi mean abs): print 0.000083,
  web 0.000140 (gate ≤ 0.0005; q80 sufficient, no q85 needed).
- P6 card re-viewed full-page: both lines now `) —`, text inside the
  cream box, no overflow/overlap/footer intrusion.

## Gates (re-run, tools/venv)
- freeze diff core-nl/svg → edition svg: rc=0, added CJK 16, all
  U+3000 (2/page), no Han added.
- p8 compare total 150: `CLEAN missing=[] extra_count=0
  uncertain=[] keydiff=[137, 138]`, note-set equal 150/150.
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 25 titles, 232 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep: 26 boxes, 67 candidates, 0 SPILL, 67 OBSERVE
  (unchanged from round 1/2).
- pdftotext print == web byte-identical, 52,715 B each; q80 == raw
  both; text layer present; no `)—` in extracted text.
- Both PDFs 8 pages, 1462.5×2025 pts; web pdffonts Newsreader /
  UnifrakturMaguntia + Noto CJK SC subsets (TO-FILL brackets/U+3000
  only, no Han text).
- ABSTRACT: Spanish single line, no ASCII double quotes, unchanged.

## Four SHA (new)
- text `2026-w52-nl-es.text.md` 51,617 B
  `1451fdd7a2f4075650031fa3d9d9d4854dd97d12ac4d32d2aff5be7c79ba644e`
- print `Lucerna-VOL9.pdf` 845,942 B
  `b7abac856f2e852d08f670ddb8cbc6bfbadc35d4e4b5beaef34a688d85e7a688`
- web `Lucerna-VOL9.web.pdf` 506,307 B
  `c283ec26dfeeca4d3ff8288c5af6273ffc6770909cbd3bfe90e53e9bec3990a1`
- ABSTRACT `ABSTRACT.txt` 486 B (unchanged)
  `94cd5b06f8b35c04c6c8cb0ab7a1e707e8211a4ad7620f88ef782a4a4e2169ae`

Pre-fix four SHA were text 51,615 B `1fbdf460…bef8a`, print
845,939 B `0352d0ef…55c4`, web 506,310 B `be76de92…342a8`,
ABSTRACT 486 B `94cd5b06…169ae` (verified before editing, matching
dispatch/KIT). WEEKLY-KIT.md updated with the new four SHA.
Scratch/logs: `hidden_files/w52/scratch-fix-nl-es-r3/`.
