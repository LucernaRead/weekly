# WEEKLY-KIT — 2027-w01-de-en (VOL.11)

German target × English reader edition, issue dates 2027-01-04–01-10.
Fan-out of core-de FINAL (independent round 3 zero findings); core
German layer untouched, explanation layer fully English. Trend/facts:
core KIT + `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/trend-de.md`.
Contents, exercise stats, image licences, TO-FILL list (12 items /
18 markers) and W53 promise fulfilment: identical to core-de KIT
§2/§4/§5/§6; TO-FILL markers retained verbatim.

Core four SHA-256: text
1da8cb8ec410f05b2cb570114b047eb148cfd18da2f470ed91324ae9fb4e0b90
(44,951 B), print f4eb55d859211334d94acd662ed7ba4c1d2ea422296da7b0930b61beb44e42a8
(638,947 B), web 6a8c17f5b3b367e3b67c6457ef79594c3e0e71b2e02cce97a5ae8c1ca7458ad9
(352,228 B), ABSTRACT 71c1aab40b8de41a877f3b1d557e3ca8460a0dad325c37d6757380332c9306e4
(374 B).

## Build reproduction

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`;
tools in `/home/hatch/workspace/weekly-git/tools/`. In this directory:

```
<venv> run.py            # 8 SVGs, TOTAL 150, no overflow warnings
<venv> dump_reg.py       # reg.json + 2027-w01-de-en.text.md
<venv> verify.py         # style/verbatim/headline/MUSTER/TO-FILL audit
<venv> <tools>/freeze.py diff --core-svg ../core-de/svg --edition-svg svg
<venv> <tools>/occlusion_audit.py svg/ --json gates/occlusion.json
<venv> <tools>/boxtitle_check.py .
<venv> <tools>/spill_sweep.py .
<venv> <tools>/p8.py compare --core-dir ../core-de --edition-dir . --target de --total 150
# render under the shared render lock (tools/render.lock.d), memory gate
# available >= 500 MB:
<venv> render.py         # cards/*.png + print PDF (raw, Flate images)
<venv> <tools>/webpdf.py svg/ <scratch>/raw-web.pdf
<venv> <tools>/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf Die-Lucerna-VOL11-de-en.pdf
<venv> <tools>/flate_to_jpeg.py --quality 80 <scratch>/raw-web.pdf Die-Lucerna-VOL11-de-en-web.pdf
```

Translation applied via scratch map.json + apply_map.py (count-asserted,
two-phase); fix1 restored 17 core strings, fix2 photo credits + one
answer note (see proofread-round1.md).

## Measurements (2026-12-28)

- run.py: TOTAL 150; zero FLOW OVERFLOW / HEAD TOO WIDE warnings.
- verify.py rc=0; weekdays 2027-01-04…10 ok; TO-FILL markers 18;
  min fonts P8 13.0 SVG = 9.75 pt floor, others 11.625–12.75 pt.
- freeze baseline (predecessor): 8/8 core SVGs byte-identical.
  freeze diff vs core: added CJK = 6 ideographic spaces only.
- occlusion_audit rc=0: selftest OK, `svg/: 0 flags`.
- boxtitle_check rc=0: 28 titles, 228 body lines, 0 DEFECT/OBSERVE.
- spill_sweep rc=0: 32 boxes, 82 candidates, 0 SPILL, 82 OBSERVE.
- p8 compare CLEAN: core 150 = edition 150, missing=[], extra=0,
  keydiff=[150] (note translation only). p8 extract 150/150.
- Print PDF 640,707 B (<1 MB); web PDF 354,004 B; both 8 pages
  1462.5×2025 pt; pdftotext print = web byte-identical (45,411 B);
  flate_to_jpeg q80 text-identical on both. pdffonts: all embedded,
  subset, unicode.
- P8 last answer baseline y=2553.86 (footer 2624); answer min 9.75 pt.
- 8 cards viewed: no overflow/overlap/footer intrusion.
- SHA-256 / bytes:
  - 2027-w01-de-en.text.md — 410a08c222cc6fdadff27ed60bd52f09e27b59ee83767ca9761a0047d0686044 — 44,352 B
  - Die-Lucerna-VOL11-de-en.pdf — dd7d36baed64ffd9c69b76f5d819f4f801bdb49230bfcc8e10ddf686df86f756 — 640,707 B
  - Die-Lucerna-VOL11-de-en-web.pdf — 9a4a5cf921ba33e9fd298b9058339a990e0f627ceb95c8bfe1fccd7a1dc4876a — 354,004 B
  - ABSTRACT.txt — 71d37cbdcc1fef38f7c1659684925bb272c5520a4309c46fb3bebacead9a3e12 — 469 B

## Proofread record

Builder self-proofread round 1: `proofread-round1.md` (fix1 17 core
restores by predecessor; fix2 photo credits + answer note; rebuilt,
gates re-run, re-rendered under lock, 8 cards viewed).
**Not FINAL** — independent proofreading round required before insert.
TO-FILL fills each need re-proof of touched pages.

Independent round 2 NOT FINAL (2 explanation-layer findings:
P7 lead-in, answer 141 note) fixed 2026-12-28; see FIX-LOG.md.
Rebuilt, all gates re-run green, re-rendered under lock, P7/P8
cards viewed. Awaiting independent full re-proofread.
