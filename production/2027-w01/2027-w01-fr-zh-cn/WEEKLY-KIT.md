# WEEKLY-KIT — Le Lucerna · 法语周报 VOL.11 · 简体中文讲解 (fr-zh-cn)

- Target fr, reader native zh-cn, slug fr-zh-cn, week 2027-01-04–2027-01-10, VOL.11, 8 pages, A2–B2.
- Fan-out of core-fr (FINAL, proofread-round3-independent zero findings). Core four SHA
  recomputed at start and end, all match KIT/dispatch: text
  6eb8493913524116ccc57fabbe1cb657e86cc1b7fa3c4f67c5a034a3d42fdd11 (48,680 B); print
  5bec136b64c9dce1351b05314d74de9782f3bed73c7cfd5dbaf8f24f7d011097 (642,056 B); web
  d7a7541ae9730b755bdd2e22803f231223a51cf5687484eb5f5191f50dfba78a (364,929 B); ABSTRACT
  ac3da384158ef8a936cb29698e84cb953857d8813ef9e8a7d31a1131c8327f79 (435 B).
- Reference editions: 2026-w53-fr-zh-cn (same pair furniture/badge/gloss prefix 译注｜,
  PDF naming) and 2027-w01-fr-en (build/gates). Trend: core trend-fr.md, no new research.
- Only expl.py differs in content (309 keys, Simplified Chinese native-written; every
  vocab entry carries a Chinese gloss; stem_e1–e5 frozen French reformulation stems
  byte-identical; chart_note keeps [TO-FILL 2027-01-21]), plus render.py print PDF name.
  content*.py, bslib4.py, svglib.py (_D5_READER cjk, SC faces), run.py, dump_reg.py
  byte-identical to core (cmp). Translation map: scratch-fanout-fr-zh-cn/map.json
  (296 literal entries, 318 occurrences, two-phase apply_map.py count-verified;
  14 values unchanged by design). Simplified/Traditional independent, zh-tw not consulted;
  traditional-sample character scan 0.
- Badge pairing visible P1: 法语正文　简体中文讲解 — 给简体中文读者的版本;
  footer every page: Le Lucerna　法语周报 VOL.11　正文法语　讲解简体中文; page line 第{n}版／共8版.
- Exercises 150 (10/15/18/18/17/18/12/42; A2 50 B1 76 B2 24). Registry vs core: only
  note fields (142) and #150 writing key differ; all answer keys/stems identical.
- Images/licences as core KIT (Galeries Lafayette CC0 Joe deSousa, Serre Chevalier PD,
  galette CC0 Syced, Concarneau port PD Paul Géniaux). Captions remain French (core, SOP §6).
- TO-FILL: 9 literal markers preserved verbatim (core KIT list): P2 Dry January bilan
  2027-02-01; P3 cinema entries 2027-01-11; P4 Clermont/Red Star place 2027-01-08,
  weekend results 2027-01-10, Ligue 1/Top 14 results 2027-01-03 (P8 cloze repeats);
  P5 Clermont/Red Star place 2027-01-08; P6 budget decision 2027-01-21 ×2.
  Grep: text.md 9, pdftotext print 9, web 9. None filled.
- Weekday/date pairs verified TZ='Europe/Paris' date -d: 4 Jan Mon … 10 Jan Sun,
  21 Jan Thu, 9 Feb Tue, 11/25 Apr 2027 Sun.

## Build reproduction
Build in scratch copy (not in edition dir): scratch-fanout-fr-zh-cn/build
```
tools/venv/bin/python run.py            # TOTAL 150, zero warnings
tools/venv/bin/python dump_reg.py       # registry compare vs core
export_text.py                          # core byte-exact check, then edition text.md
render_locked.sh                        # render.lock.d atomic mkdir+owner, avail 1984MB
tools/venv/bin/python render.py
tools/venv/bin/python tools/webpdf.py svg La-Lucerna-VOL11-fr-zh-cn.web.pdf
tools/venv/bin/python tools/flate_to_jpeg.py --quality 80 <print> <out>
tools/venv/bin/python tools/font_dedup.py <print-q80> La-Lucerna-VOL11-fr-zh-cn.pdf
tools/venv/bin/python tools/flate_to_jpeg.py --quality 90 <web> <out>   # adjudicated q90
```
ABSTRACT.txt single line Simplified Chinese, no ASCII double quotes.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hash unchanged.
- freeze.py diff core→edition: removed = French explanation layer; added CJK 2,733 chars
  = Chinese explanation layer; added Latin strings are re-wrapped answer keys/terms.
- p8.py compare: CLEAN, noted 121/150 both (PRINT_NOTES design, adjudicated),
  missing=[] extra=0, keydiff=[150] (translated writing label). P8 answer min font
  11.25 pt; max content bbox bottom 1971.67 pt / 2025 pt (footer included, clear).
- occlusion_audit: 0 flags (selftest 6 classes fired). boxtitle_check: 49 titles,
  390 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep: 33 boxes, 0 SPILL /
  111 OBSERVE.
- pdftotext print vs web byte-identical (48,451 B), unchanged by JPEG passthrough +
  font_dedup. Render mean-abs-diff (72 dpi grey) worst page: print q80+dedup 0.000345,
  web q90 0.000307 (q80 measured 0.000469), both ≤0.0005. Print 837,672 B (<1 MB),
  web 738,224 B.
- pdffonts print+web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC +
  DejaVu Sans subsets embedded; no TC/JP/KR face. Both PDFs 8 pages, 1462.5×2025 pt.
- 8 cards viewed: no overflow/overlap/footer intrusion/tofu; badge P1, footer pairing
  every page; gloss entries all carry Chinese glosses.
- Render lock claimed once by this builder (atomic mkdir, owner.txt read back, own lock
  released; avail 1,984 MB at claim and render, foreground 1 s polling, gate ≥500 MB).

## Files & SHA256
- 2027-w01-fr-zh-cn.text.md — 48,400 B — 4b06556a536924eef00d4e5ab4b83f588e83a8a61afcb8688b9976cca358b68a
- La-Lucerna-VOL11-fr-zh-cn.pdf — 837,672 B — 532968d02f275816a48d037b83991ee933cdfc7f0cf5592c99bf47a2ba3a6956
- La-Lucerna-VOL11-fr-zh-cn.web.pdf — 738,224 B — 77f7f37f1d78ea04c20f6d58ee9225e8801253d689aeac0233b2c6fbf529e4a9
- ABSTRACT.txt — 370 B — 5e87a8609e04fc7b7bf53dae17279c39abe547545e152f8dba8a287261a9f7b1

## Proofread
proofread-round1.md: builder self-check (not FINAL). proofread-round2.md: 2 kinsoku
findings, fixed (see FIX-LOG.md) + same-class sweep. Awaiting round3 independent
proofread (not FINAL).
Not published, no git operations.
