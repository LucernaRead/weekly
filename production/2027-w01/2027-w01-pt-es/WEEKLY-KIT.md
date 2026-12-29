# WEEKLY-KIT — 2027-w01-pt-es (VOL.11)

## Spec
- Target pt, explanation layer Spanish (native-written, pt core untouched).
- Issue week 2027-01-04 to 2027-01-10, VOL.11. 8 pages, A2–B2, 150 exercises.
- Registry: TOTAL 150; by level A2 47 / B1 72 / B2 31; by page 10/18/18/18/18/18/12/38; zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- Core: /home/hatch/workspace/weekly-git/production/2027-w01/core-pt/ (proofread-round3-independent FINAL).
- Core SHA256 re-hashed 2026-12-28, all match core KIT: text 4cbf72c8a973addb6939018d2a0f506623b87ab11188a99a2b562dc56597f71d (50 685 B); print e8bfd112f87f5a9dbe1fc58533572ec46da63e26f56045adb68b8086aa6ef150 (686 802 B); web 83ddf9c547d16491ef0d706ce1f511cf0002072e2ffca27bb72957614f29da86 (356 901 B); ABSTRACT 424b01513088e90c2ab5f167f46efabd2d00b66aee11dcff753dc0e39a36c3e5 (446 B).

## Contents
- Core content identical to core-pt (see core WEEKLY-KIT.md): P1 recomeço (aulas + mercado + posse), P2 vida/saldos, P3 Reis/bolo-rei/Folia, P4 Taça da Liga/Copinha/mercado, P5 BBB 27/ENEM, P6 posse e números, P7 língua, P8 avaliação + respostas. Only the explanation layer (glosses, word lists, exercise instructions, answer notes, captions, furniture, footer/page line, badge) is Spanish; Portuguese core text, stems and keys byte-unchanged (AST check: bodies 150/150 identical, paras 0 diffs; keys 149/150 identical, ex. 150 writing note translated).
- Translation via map.json + apply_map.py in scratch (189 entries, 309 literal replacements, count-checked two-phase), then shorten.py for P4 gloss / P8 notes and instr "Relaciona" (occlusion fix); three substring hits inside core facts/reading reverted line-wise (fix1–fix3 in scratch).

## Trend & fact sources
- Trend file: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/trend-pt.md; full sources in core-pt WEEKLY-KIT.md.
- Weekday/date pairs re-verified date -d: 2027-01-04 Monday, 2027-01-10 Sunday.

## Image licences
- Same 6 assets as core (terreiro.jpg, ipanema.jpg, folia.jpg, cinema.jpg, copacabana-noite.jpg, copacabana-antiga.jpg; lucerna-moth.svg house asset) — credits printed in Spanish on each photo; see core KIT.

## TO-FILL (14 literal markers, same as core)
- Core KIT items 1–14 unchanged, printed on P1 (items 1–4), P3 (5), P4 (6–11), P5 (12), P6 (13–14). Count 14 in text.md.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-pt-es
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
# text export: SVG text nodes in document order -> 2027-w01-pt-es.text.md (scratch export_text.py)
# render under render.lock.d + memory gate (available >= 500 MB):
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg 2027-w01-pt-es.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py A-Lucerna-VOL11.pdf <out> --quality 80
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py 2027-w01-pt-es.web.pdf <out> --quality 80
```
- Scratch (maps, logs, gate outputs, pre-compression PDFs): /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-pt-es/
- Render lock claimed 2026-12-28T17:54:23Z (avail 2707 MB), released 17:55:19Z; only own lock removed.

## Measurements
- freeze.py baseline: 8/8 core SVGs byte-identical. freeze diff: added CJK 1 (U+3000 fullwidth separator in Spanish furniture); added Latin strings 395 = Spanish explanation layer.
- p8.py compare: CLEAN, core 150 noted = edition 150 noted, missing=[] extra=0 uncertain=[] keydiff=[].
- occlusion_audit.py: selftest OK, svg 0 flags. boxtitle_check.py: 20 titles, 232 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep.py: 31 boxes, 67 candidates, 0 SPILL, 67 OBSERVE.
- pdftotext print vs web byte-identical, 51 935 bytes; text layer byte-identical before/after JPEG passthrough on both PDFs.
- JPEG passthrough q80 both: print 3 774 887 → 686 582 B; web 1 265 874 → 356 694 B. 6 images swapped each.
- P8 answers min font 10.12 pt; 8 pages, 1462.5×2025 pt. pdffonts: Newsreader, UnifrakturMaguntia, Noto Sans/Serif CJK SC subsets (fullwidth separators), all embedded.
- 8 cards viewed page by page: no overflow, overlap, footer intrusion; Spanish explanation layer throughout, Portuguese core intact.

## Proofread record
- proofread-round1.md — builder self-check only, NOT FINAL. Awaiting independent round; not self-certified FINAL.

## Files & SHA256
- 2027-w01-pt-es.text.md — 50 922 B — a86f1711d631ff076c9cea6c9f6d08f4eb508fb88c86ed3412df08d8d3096cdc
- A-Lucerna-VOL11.pdf — 686 582 B — 7e7a0bfb958a28004187209363ffd78fca283e3a44812bf3fad4e53b82165684
- 2027-w01-pt-es.web.pdf — 356 694 B — 4d332c61e43c7cd2808432bae14322b368e4ca58613158fbe449a455d5b5bee5
- ABSTRACT.txt — 545 B — 858cfe333a0497d790413874e13741952dfd2f504e2912c138c708657b0aee93 (Spanish, single line, no ASCII double quote)
