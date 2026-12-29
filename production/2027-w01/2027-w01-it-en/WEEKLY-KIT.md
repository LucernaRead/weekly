# WEEKLY-KIT — La Lucerna · Italian Weekly VOL.11 · English (en) explanations

- Target it, reader native en, slug it-en, week 2027-01-04–2027-01-10, VOL.11, 8 pages, A2–B2.
- Fan-out of core-it (FINAL; dispatch text SHA verified on disk). Core four SHA
  recomputed: text 575fa8f75f267a6ce8988241d8f33d84426c72351a03288a77dac60560ce266b
  (49,869 B); print c5901722efd92e69d566779d5cf0ceeb2af6675762c435895c5bea0bb3c1c6d9
  (454,004 B); web ba5d545a18028941c9ac2281ab36ded46e343dfe1dd10cf80e669022e0ff47ab
  (351,490 B); ABSTRACT 9c540c9c53fd41f6c2a8d0e5f1e30d720ba9ff8e03da6766eb8538111d5571ce
  (331 B). Italian core layer unchanged; explanation layer English throughout.
- Trend: core trend file hidden_files/w01/trend-it.md (Epifania/Befana Wed 6 Jan,
  saldi from Tue 5 Jan, Lotteria Italia, Serie A 18ª/19ª, Val di Fassa skiing,
  January exams, Sanremo 2027, manovra 2027); no new trend research for the
  fan-out, explanation layer only. Weekdays re-verified with date -d Europe/Rome:
  4 Mon – 10 Sun Jan 2027.
- Translation via count-verified map (scratch-fanout-it-en/map.json, 269 entries /
  516 replacements, two-phase apply_map.py) plus 3 layout fixes (two box titles
  reverted to Italian-only, P3 gloss shortened). render.py print name set to
  La-Lucerna-VOL11-it-en.pdf. All 128 unique answer notes in English (grammar
  examples keep the Italian example with English framing).
- Exercises 150 (P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38;
  A2 46, B1 71, B2 33; Complete 62, Multiple choice 61, Match 12, Order 7,
  True/false 3, Find the mistake 4, Writing 1, model 89 words).
- Images as core, licences as core KIT/assets/CREDITS.md (Duomo CC0, Trieste shop
  PD, Pinelli Befana CC0, Sailer 1956 PD, Mina 1960 PD, Manzoni/Hayez PD,
  Vermeer PD); captions and credits in English.
- TO-FILL: 8 literal markers preserved verbatim (core KIT §7 list): Lotteria
  Italia winning tickets (P1, due 6 Jan night); cinema box-office ranking (P3,
  after 10 Jan); Serie A 18ª/19ª results + standings (P4, after 7/10 Jan);
  sci Val di Fassa/Adelboden results (P4, after 9–10 Jan); SuperLega 14ª
  results (P4 programme, after 10 Jan); manovra Senate final vote + Gazzetta
  Ufficiale date (P6, by 31 Dec 2026). Grep: text.md 8, pdftotext print 8,
  web 8. None filled.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-it-en
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL11-it-en.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print> <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web> <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py  # registry + text.md export
```
ABSTRACT.txt single line, no ASCII double quotes.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE. P8-keys ends
  y=2516/2552; P6-ex 2515/2580; P1-quiz 2491/2540.
- freeze.py baseline: 8/8 core SVGs byte-identical. freeze.py diff core→edition:
  added CJK = 43 chars, all U+3000 fullwidth furniture separators, no CJK glyphs;
  removed strings are the Italian explanation layer only.
- p8.py compare --target it: CLEAN, noted 150/150 both, missing=[] extra=0
  keydiff=[]. P8 answer min font 9.75 pt (PyMuPDF, web PDF).
- occlusion_audit: 0 flags (selftest 6 classes fired). boxtitle_check: 26 titles,
  208 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep: 29 boxes,
  0 SPILL / 90 OBSERVE.
- pdftotext -layout print vs web byte-identical (110,491 B each), unchanged by
  JPEG passthrough q80 (7 images swapped in each PDF). Render mean-abs-diff
  (72 dpi grey) worst page: print 0.000024, web 0.000207, both ≤0.0005.
  Print PDF 461,315 B (<1 MB), web 358,781 B, both 8 pages 1462.5×2025 pt.
- pdffonts web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC subsets
  embedded (fullwidth separators only); reader layer Latin, no tofu on cards.
- 8 cards viewed: no overflow/overlap/footer intrusion; badge pairing and
  EXPLANATIONS IN ENGLISH footer on every page; images credited, PD/CC0 retained.
- Render lock claimed by this builder (atomic mkdir, owner.txt, own lock
  released): final render try=400 avail=2629MB 2026-12-28T15:33:16Z, released
  15:34:12Z. An earlier render (15:04:59Z) produced a 10.9 MB print PDF with
  6,514 Newsreader subsets (transient fontconfig state; single-page test of
  core and edition SVGs both gave 4 fonts); full re-render under lock gave the
  normal 26-font 461,315 B print PDF above. Memory gate ≥500 MB held throughout.

## Files & SHA256
- 2027-w01-it-en.text.md — 50,357 B — d4a7371999144afd83e81555a56e375ae8014ee35dc267a5ade3c72345944d84
- La-Lucerna-VOL11-it-en.pdf — 461,315 B — 531ab8c1ad874d6a08cfb38e3ee8910271169a6983160e2cd30c8926523a20db
- La-Lucerna-VOL11-it-en.web.pdf — 358,781 B — fde41974a2966ea4cf50b1fd8ce5b16587fb394366a36b4d56bf6a48f212f083
- ABSTRACT.txt — 357 B — 677f1cf13600dfed9f837019094877021c4b77b8c70faed6fee27fc2dbb5e122

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
