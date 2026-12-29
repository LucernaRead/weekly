# WEEKLY-KIT — La Lucerna · 意大利语周报 VOL.11 · 简体中文讲解 (it-zh-cn)

- Target it, reader native zh-cn, slug 2027-w01-it-zh-cn, week
  2027-01-04–01-10, VOL.11, 8 pages, A2–B2, 150 exercises.
  Fan-out of core-it; build only, not published, no git, not FINAL.
- Core four SHA verified before/after, core untouched: text
  575fa8f75f267a6ce8988241d8f33d84426c72351a03288a77dac60560ce266b
  (49,869 B); print c5901722efd92e69d566779d5cf0ceeb2af6675762c435895c5bea0bb3c1c6d9
  (454,004 B); web ba5d545a18028941c9ac2281ab36ded46e343dfe1dd10cf80e669022e0ff47ab
  (351,490 B); ABSTRACT 9c540c9c53fd41f6c2a8d0e5f1e30d720ba9ff8e03da6766eb8538111d5571ce
  (331 B). Weekdays date -d Europe/Rome: 4 Mon – 10 Sun Jan 2027.
- Trend: core trend file hidden_files/w01/trend-it.md reused
  (Epifania/Befana Wed 6 Jan, saldi from Tue 5 Jan, Lotteria Italia,
  Serie A 18ª/19ª, Val di Fassa skiing, January exams, Sanremo 2027,
  manovra 2027); explanation layer only, no new trend research.
- Italian core layer byte-identical; explanation layer all Simplified
  Chinese native-written (never converted from Traditional, zh-tw not
  consulted): masthead pairing badge 意大利语正文　简体中文讲解 —
  给简体中文读者的版本, footer 正文意大利语　讲解简体中文 + 第N版／共8版,
  译注｜ bridges, vocab boxes with Chinese glosses for every term
  (incl. il super-G 超级大回转）, instr/type labels 填空/完成句子/单选/
  词汇配对/把词和释义配对/排序成句/判断对错/找错误/改正/写作， captions +
  photo credits （照片：… — Wikimedia Commons，公共领域/CC0), E TU?
  prompts (Italian question kept, instruction Chinese), P7 Nota boxes,
  errori tipici notes, frasi glosses （第N版）, chart labels, all 150
  answer notes. Section bands Italian + Chinese （生活/文化/体育/青年/
  深读/语言/练习与答案）. Match definitions Chinese; grammar examples
  keep the Italian example with Chinese framing.
- Registry vs core: n/page/level/key identical 150/150 except no. 150
  open-task label translated （开放题，范文在下面）; types translated only
  （完成句子 62 / 单选 61 / 词汇配对 12 / 排序成句 7 / 判断对错 3 /
  找错误 4 / 写作 1). P8 compare CLEAN, keydiff [].
- Fonts: svglib _D5_READER=cjk, Noto Serif/Sans CJK SC faces only for
  the reader layer, Latin in Newsreader. pdffonts print/web:
  Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC embedded
  subsets only, no TC/JP/KR. CJK↔Latin junctions viewed on all 8
  cards: no overlap/tofu.
- Images as core, licences as core assets/CREDITS.md (Duomo CC0,
  Trieste shop PD, Pinelli Befana CC0, Sailer 1956 PD, Mina 1960 PD,
  Manzoni/Hayez PD, Vermeer PD); captions in Simplified Chinese.
- TO-FILL: 8 literal markers in 6 groups preserved verbatim (core KIT
  §7): Lotteria Italia winning tickets (P1, due 6 Jan night); cinema
  box-office ranking (P3, after 10 Jan); Serie A 18ª/19ª results +
  standings (P4, after 7/10 Jan); sci Val di Fassa/Adelboden results
  (P4, after 9–10 Jan); SuperLega 14ª results (P4 programme, after
  10 Jan); manovra Senate final vote + Gazzetta Ufficiale date (P6,
  by 31 Dec 2026). Grep: text.md 8, pdftotext print 8, web 8.
- Applied via scratch map.json (270 literal rules, 517 replacements)
  + apply_map.py (two-phase count-verified, abort-writes-nothing);
  3 layout shortenings after gate flags (P3 vocab gloss, P4 E TU?,
  P5 box title). Build sources never edited with muse.write/edit.
  Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-it-zh-cn/
  (stale core PDFs/text/KIT/proofreads moved there, not deleted).

## Build reproduction

Scratch-copy build (run.py not run in the edition dir):
scratch-fanout-it-zh-cn/build, then outputs synced back.

```
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # registry + 2027-w01-it-zh-cn.text.md
# render under render.lock.d + memory gate (available >= 500 MB, foreground poll)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print PDF
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL11-it-zh-cn.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print> <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> La-Lucerna-VOL11-it-zh-cn.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web> La-Lucerna-VOL11-it-zh-cn.web.pdf
```

## Measurements / gates (final build, 2026-12-28)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE.
  By page {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}, by level
  A2 46 / B1 71 / B2 33, model 89 words. P8-keys ends y=2484 (bottom 2552).
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged. freeze.py diff core→edition: added CJK 3,166
  chars = Simplified Chinese explanation layer; added Latin strings
  345 adjudicated run fragments split at CJK boundaries (Italian
  headwords quoted in Chinese notes, numbers, furniture, P8 key
  rewrap) — no new Italian core text; removed strings are the
  Italian explanation layer/captions/furniture only.
- p8.py compare --target it --total 150: CLEAN, noted 150/150 both,
  missing=[] extra_count=0 uncertain=[] keydiff=[]. P8 min answer
  font 9.75 pt (PyMuPDF).
- occlusion_audit.py: selftest OK (6 planted classes fired),
  0 flags. boxtitle_check.py: 28 titles, 331 body lines, 0 DEFECT /
  0 OBSERVE. spill_sweep.py: 29 boxes, 124 candidates, 0 SPILL /
  124 OBSERVE (adjudicated: head/band texts near box edges or
  geometry identical to the core).
- pdftotext -layout print vs web byte-identical (108,691 B each),
  unchanged by JPEG passthrough q80 + font_dedup. Render
  mean-abs-diff (72 dpi grey) worst page: print 0.000024,
  web 0.000207, both ≤0.0005. Print PDF 700,999 B (<1 MB),
  web 814,282 B, both 8 pages 1462.5×2025 pt.
- Italian explanation residue grep in text.md: Nota — / SPIEGAZIONI /
  Le risposte sono / dominio pubblico / Foto: / Completa con /
  Leggi la pagina / Testo modello / Livello: / Pagina N all 0.
- 8 cards viewed: no overflow/overlap/footer intrusion/tofu; badge
  pairing on P1 masthead, 正文意大利语　讲解简体中文 footer every page.
- Render lock claimed by this builder (atomic mkdir, owner.txt, own
  lock released): try=99 avail=2647MB 2026-12-28T20:24:27Z, released
  20:25:06Z. Memory gate ≥500 MB held throughout.

## Files & SHA256

- 2027-w01-it-zh-cn.text.md — 50,327 B — 27ec16c11ef4c4be48369b6ea60c5c814eccc57c0b972565cfa0e9d40031ca30
- La-Lucerna-VOL11-it-zh-cn.pdf — 700,999 B — e2e5e5898a747f5f0272da3d5bcd465123fedda9cdf4a95d13931fdac2411783
- La-Lucerna-VOL11-it-zh-cn.web.pdf — 814,282 B — f12533baeae948a08b5fbb08c1d2f51a9e05ee9228c9fa09999f0cae60752996
- ABSTRACT.txt — 414 B — fa50aa5e40b8603bc2e6f9ed95a9028f32e39dd9407659e917273773756b1979

## Proofread

proofread-round1.md: builder self-check (not FINAL). Awaiting
independent proofread. No insert/commit/push/index change.
