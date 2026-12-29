# WEEKLY-KIT — La Lucerna · Semanário Italiano VOL.11 · Explicações em Português (pt)

- Target it, reader native pt, slug it-pt, week 2027-01-04–2027-01-10, VOL.11,
  8 pages, A2–B2. Fan-out of core-it (FINAL). Core four SHA recomputed:
  text 575fa8f75f267a6ce8988241d8f33d84426c72351a03288a77dac60560ce266b (49,869 B);
  print c5901722efd92e69d566779d5cf0ceeb2af6675762c435895c5bea0bb3c1c6d9 (454,004 B);
  web ba5d545a18028941c9ac2281ab36ded46e343dfe1dd10cf80e669022e0ff47ab (351,490 B);
  ABSTRACT 9c540c9c53fd41f6c2a8d0e5f1e30d720ba9ff8e03da6766eb8538111d5571ce (331 B).
  Italian core layer unchanged; explanation layer European Portuguese.
- Trend: core trend file hidden_files/w01/trend-it.md; no new trend research
  for the fan-out. Weekdays re-verified date -d Europe/Rome: 4 Mon–10 Sun.
- Translation via count-verified map (scratch-fanout-it-pt/map.json, 270
  entries / 517 replacements, two-phase apply_map.py; it-en map as source
  reference, es-pt for Portuguese furniture) plus layout shortenings
  (P4 byline/gloss, P3 gloss, P1/P3/P5 titles, answers line).
- Exercises 150 (P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38;
  A2 46, B1 71, B2 33; model 89 words). Images/licences as core.
- TO-FILL: 8 literal markers preserved (core KIT §7): Lotteria tickets (P1);
  cinema box office (P3); Serie A results (P4); sci results (P4); SuperLega
  (P4); manovra Senate/Gazzetta (P6). Grep text/print/web = 8/8/8. None filled.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-it-pt
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # render.lock.d + mem gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL11-it-pt.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print|web> <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
```

## Measurements
- run.py TOTAL 150, zero FLOW OVERFLOW/HEAD TOO WIDE/NOSPACE.
- freeze baseline 8/8 core SVGs identical; freeze diff added CJK 43 (all
  U+3000 separators), added Latin 496 (Portuguese explanation layer).
- p8 compare --target it --total 150: CLEAN, noted 150/150, missing=[]
  extra=0 keydiff=[]. P8 min answer font 9.75 pt.
- occlusion 0 flags; boxtitle 26 titles/206 lines 0 DEFECT/OBSERVE;
  spill 29 boxes 0 SPILL/91 OBSERVE.
- pdftotext -layout print=web byte-identical 114,765 B; q80 diff worst
  print 0.000024, web 0.000207 (≤0.0005); print 464,802 B, web 362,315 B,
  8 pp 1462.5×2025 pt. pdffonts: Newsreader+UnifrakturMaguntia+CJK SC
  subsets (separators only), embedded.
- Render lock claimed try=636 avail=2585MB 2026-12-28T16:13:54Z, released
  16:14:27Z. 8 cards viewed clean.

## Files & SHA256
- 2027-w01-it-pt.text.md — 51,094 B — 4bb5ffc86626b0c0489173210b3f9e473fbdb143d427b9988ea6b639f4ad9139
- La-Lucerna-VOL11-it-pt.pdf — 464,802 B — b0a0f33eb1559b8c756e363d9b2082d9304acc52dbd134e366a7596b24e27fd5
- La-Lucerna-VOL11-it-pt.web.pdf — 362,315 B — d2fcb3dfd3797b3a247a1b6351e05877060cb8d117d690704a8477329c6eb950
- ABSTRACT.txt — 389 B — be376f8faf2d080dbfb236896f3b25e11b3bbc3780be22eb968b06a268b00cef

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
Not published: no insert/commit/push, index.json untouched.
