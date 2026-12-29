# WEEKLY-KIT — 2027-w01-pt-de (VOL.11)

## Spec
- Target pt, explanation layer German (native-written, pt core untouched).
- Issue week 2027-01-04 to 2027-01-10, VOL.11. 8 pages, A2–B2, 150 exercises.
- Registry: TOTAL 150; by level A2 47 / B1 72 / B2 31; by page 10/18/18/18/18/18/12/38; zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- Core: /home/hatch/workspace/weekly-git/production/2027-w01/core-pt/ (proofread rounds 1–3 in core dir; round 2 NOT FINAL, fixes in FIX-LOG.md, awaiting new independent round per core KIT — fan-out built on the shipped core as dispatched).
- Core SHA256 re-hashed 2026-12-28, all match core KIT: text 4cbf72c8a973addb6939018d2a0f506623b87ab11188a99a2b562dc56597f71d (50 685 B); print e8bfd112f87f5a9dbe1fc58533572ec46da63e26f56045adb68b8086aa6ef150 (686 802 B); web 83ddf9c547d16491ef0d706ce1f511cf0002072e2ffca27bb72957614f29da86 (356 901 B); ABSTRACT 424b01513088e90c2ab5f167f46efabd2d00b66aee11dcff753dc0e39a36c3e5 (446 B).

## Contents
- Core content identical to core-pt (see core WEEKLY-KIT.md): P1 recomeço (aulas + mercado + posse), P2 vida/saldos, P3 Reis/bolo-rei/Folia, P4 Taça da Liga/Copinha/mercado, P5 BBB 27/ENEM, P6 posse e números, P7 língua, P8 avaliação + respostas. Only the explanation layer (glosses, word lists, exercise instructions, answer notes, captions, furniture, footer/page line, badge) is German; Portuguese core text, stems and keys byte-unchanged (AST check: bodies 150/150 identical; keys 149/150 identical, ex. 150 writing note translated).
- Translation via map.json + apply_map.py in scratch (literal replacements, count-checked two-phase; maps 1–5). Predecessor builder was killed by a restart drain after translation + gates, before render; successor re-ran run.py + all gates, fixed ex. 150 note direction (Mustertext oben), rendered under own lock.

## Trend & fact sources
- Trend file: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/trend-pt.md; full sources in core-pt WEEKLY-KIT.md.
- Weekday/date pairs re-verified date -d: 2027-01-04 Monday, 2027-01-10 Sunday.

## Image licences
- Same 6 assets as core (terreiro.jpg, ipanema.jpg, folia.jpg, cinema.jpg, copacabana-noite.jpg, copacabana-antiga.jpg; lucerna-moth.svg house asset) — credits printed in German on each photo; see core KIT.

## TO-FILL (14 literal markers, same as core)
- Core KIT items 1–14 unchanged, printed on P1 (items 1–4), P3 (5), P4 (6–11), P5 (12), P6 (13–14). Count 14 in text.md.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-pt-de
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
# text export: SVG text nodes in document order -> 2027-w01-pt-de.text.md (scratch export_text.py)
# render under render.lock.d + memory gate (available >= 500 MB):
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg 2027-w01-pt-de.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py A-Lucerna-VOL11.pdf <out> --quality 80
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py 2027-w01-pt-de.web.pdf <out> --quality 80
```
- Scratch (maps, logs, gate outputs, pre-compression PDFs): /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-pt-de/
- Render lock claimed 2026-12-28T15:51:04Z (avail 1401 MB), released 15:52:22Z; only own lock removed.

## Measurements
- freeze.py baseline: 8/8 core SVGs byte-identical. freeze diff (after round-2 fix): added CJK 1 (U+3000 fullwidth separator in German furniture); added Latin strings 418 = German explanation layer.
- p8.py compare: CLEAN, core 150 noted = edition 150 noted, missing=[] extra=0 uncertain=[] keydiff=[].
- occlusion_audit.py: selftest OK, svg 0 flags. boxtitle_check.py: 20 titles, 231 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep.py: 31 boxes, 68 candidates, 0 SPILL, 68 OBSERVE.
- pdftotext print vs web byte-identical, 51 464 bytes (after round-2 fix); text layer byte-identical before/after JPEG passthrough on both PDFs.
- JPEG passthrough q80 both (after round-2 fix): print 3 777 541 → 689 236 B; web 1 268 538 → 359 358 B. 6 images swapped each.
- P8 answers min font 10.12 pt; 8 pages, 1462.5×2025 pt. pdffonts: Newsreader, UnifrakturMaguntia, Noto Sans/Serif CJK SC subsets (fullwidth separators), all embedded.
- 8 cards viewed page by page: no overflow, overlap, footer intrusion; German explanation layer throughout, Portuguese core intact.

## Proofread record
- proofread-round1.md — builder self-check only, NOT FINAL.
- proofread-round2-independent.md — NOT FINAL, 2 German-layer problems; both fixed 2026-12-28, see FIX-LOG.md. Awaiting new independent round; not self-certified FINAL.

## Files & SHA256
- 2027-w01-pt-de.text.md — 50 457 B — 1edc01274eab30101f90e3f5ca9358b44fe8dc6087ff43c67a448c0b3737fb41
- A-Lucerna-VOL11.pdf — 689 236 B — 6e5c052c5045756c3d0eb22aa368f3fd3fa0a7a7c6413f5680e5ebb05f574a82
- 2027-w01-pt-de.web.pdf — 359 358 B — ae29c71da480e7834063471adb7a0e87345dd7e85e51d93a1135c3f014707fbf
- ABSTRACT.txt — 508 B — 06c5619aadfd2f54e06db21ebc1eced7ccdd9e6a9f01b5189e344de58cc548be (German, single line, no ASCII double quote)
