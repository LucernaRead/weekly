# WEEKLY-KIT — Le Lucerna · 法语周报 VOL.10 · 简体中文讲解 (fr-zh-cn)

- Target fr, reader native zh-cn, slug fr-zh-cn, week 2026-12-28–2027-01-03, VOL.10, 8 pages, A2–B2.
- Fan-out of core-fr (FINAL, proofread-round4-independent.md). Core four SHA recomputed
  at takeover, all match core KIT: text d1243f2e91b09d1c981810554ce904aa7ec36a276fac10fcf2fe9a05970404a6
  (48,087 B); print 6092964d8e5e6deeb47148f3914c51ff611f54a2ee28fbd3cff1c7c8c5f00531 (567,417 B);
  web f91386495526311f1b1fa70b65477f73e8aab96a9d634bc5e0b656fc94226da3 (314,477 B);
  ABSTRACT a212249aca562a8650af3daa9760bcdc61c0ad46a5c647c0548e015abdabec60 (376 B).
- Takeover: predecessor builder errored after translation + gates (no PDFs/ABSTRACT/KIT).
  This builder verified the half-product (content*.py/bslib4/run/dump_reg byte-identical
  to core by cmp; only expl.py, svglib.py CJK kern-off/kinsoku/junction-pad, render.py
  PDF name differ), re-ran build and all gates, rendered, compressed, viewed 8 cards.
  No re-translation; explanation layer read in full against core (309 keys, 296 changed,
  13 unchanged by design: frozen reformulation stems e1–e5, conjugation notes, match keys).
- Furniture (W52 fr-zh-cn frame, VOL.9→10): badge 法语正文　简体中文讲解 — 给简体中文读者的版本;
  footer Le Lucerna　法语周报 VOL.10　正文法语　讲解简体中文; page line 第{n}版／共{total}版;
  gloss prefix 译注｜; P8 separator — 第{pg}版 —. tables.py has no zh-cn furniture column.
- Exercises 150 (10/15/18/18/17/18/12/42; A2 51 B1 76 B2 23). Registry vs core: only
  note fields (143) and #150 writing key differ; all answer keys/stems identical (150/150).
- Excerpt for insert (verbatim from published donor fr-de/fr-en frontmatter, space before
  colon kept): "Cette année, la Saint-Sylvestre tombe un jeudi. Le lendemain, vendredi
  1er janvier, est un jour férié : le week-end dure donc trois jours, jusqu'au dimanche
  3 janvier." exercises=150.
- Images as core, licences as core KIT (Arc CC0, galette CC0, Lens–PSG archive Sept 2020
  CC0, Serre Chevalier public domain). Captions remain French (core layer, SOP §6).
- Weekday/date pairs verified TZ='Europe/Paris' date -d: 28 Dec Mon, 31 Dec Thu,
  1 Jan Fri, 2 Jan Sat, 3 Jan Sun, 4 Jan Mon, 6 Jan Wed, 15 Jan Fri, 28 Jan Thu,
  1 Feb Mon, 18 Apr 2027 Sun.
- TO-FILL: 14 literal markers preserved verbatim (11 items, core KIT table). Grep:
  text.md 14, pdftotext print 14. None filled.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-fr-zh-cn
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL10-fr-zh-cn.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print> <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> La-Lucerna-VOL10-fr-zh-cn.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web> <out>
```
text.md exported from SVG text runs in document order (re-export byte-identical);
header Simplified Chinese. ABSTRACT.txt single line, no ASCII double quotes.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
- freeze.py diff core→edition: removed strings are the French explanation layer only;
  added CJK = explanation layer; content*.py byte-identical to core (cmp) = zero drift.
- p8.py compare: CLEAN, noted 121/150 both, missing=[] extra_count=0 uncertain=[],
  keydiff=[150] (translated writing label). P8 answer min font 11.25 pt; max content
  bbox bottom y=1971.67 pt (page 1462.5×2025 pt, footer included).
- occlusion_audit: 0 flags (selftest 6 classes fired, NEW vs core 0). boxtitle_check:
  49 titles, 393 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep: 33 boxes,
  0 SPILL / 119 OBSERVE.
- pdftotext print vs web byte-identical (47,978 B), unchanged by JPEG passthrough q80
  (4 images swapped in each PDF) and font_dedup (print). Render mean-abs-diff
  (72 dpi grey) worst page: print 9.22e-05, web 2.40e-04, both ≤0.0005.
  Print PDF 773,675 B (<1 MB), web 692,110 B.
- pdffonts: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC + DejaVu Sans
  subsets embedded; no TC/JP/KR face. Both PDFs 8 pages, 1462.5×2025 pt.
- text.md internal-semantics grep (serif/sans lines, hex colours, font names, build-log
  strings, SOP/proofread/lint/scratch): 0 hits. Traditional-only character scan: 0.
- 8 cards viewed: no overflow/overlap/footer intrusion/tofu; badge pairing visible P1,
  footer pairing every page.
- Render lock claimed/released once by this builder only (atomic mkdir, owner.txt
  read back before rendering, own lock released, available 1,362 MB at claim).

## Files & SHA256
- 2026-w53-fr-zh-cn.text.md — 47,856 B — a1befbaaa6ebeeef8b8858cd0e49eacd695099403537ec84682f08d1e191557e
- La-Lucerna-VOL10-fr-zh-cn.pdf — 773,675 B — 2619dd3e55bf0011a91faaa3b1f5b0e2afcfcead13dec24ec3237c11d4a681d1
- La-Lucerna-VOL10-fr-zh-cn.web.pdf — 692,110 B — 86b5cf83379bbdd534a3001bb05e40fd253c6cd2c04ff77901885679f8c315e5
- ABSTRACT.txt — 307 B — 47de5ed868eab2d56d3ae9bdf048b8137324d83a8ef2821bd41c32e2b66238a1

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
