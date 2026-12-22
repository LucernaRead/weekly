# WEEKLY-KIT — A Lucerna · 葡萄牙语周报 VOL.10 · 简体中文讲解 (pt-zh-cn)

- Target pt, reader native zh-cn, slug 2026-w53-pt-zh-cn, week
  2026-12-28–2027-01-03, VOL.10, 8 pages, A2–B2, 150 exercises.
  Fan-out of FINAL core `core-pt` (independent proofread round 6,
  FINAL, 0 findings). Build only; not published.
- Core four SHA recomputed at start, all match core KIT:
  text 2a171e7997822e59ec742ca0adf1e23e86430944f2145cd4ff1094a517ddaa91 (52,161 B);
  print e76e468194caca20554f454a088aa3859e19c84e320eac86629447c1166b5780 (880,475 B);
  web 008da2f65459a74bfb7a369ba1682163b584de6a8f222e0573d8e7c93b9dbf4e (382,043 B);
  ABSTRACT 244e9be1cb7442987d0c938e9ffae1dac9b8f21c18a2cbd97a76548c47eb3c40 (448 B).
  Core not modified.
- Reference editions: W53 `2026-w53-it-zh-cn` (Simplified Chinese
  reader layer, kinsoku scanner, Build/Measurements) and W52
  `2026-w52-pt-zh-cn` (furniture: 葡萄牙语周报 VOL.10 / 正文葡萄牙语
  讲解简体中文 / 第N版／共8版 / 译注｜). Excerpt for insert (donor
  pt-en frontmatter, verbatim): "Na quinta, 31, o Brasil vira o ano
  de branco, na areia. Em Copacabana, no Rio, são 13 palcos e mais
  de 70 shows gratuitos pela cidade." exercises=150.
- Portuguese core frozen: exercise stems identical to core (AST,
  141 ex/match calls), registry keys 150/150 (p8 keydiff []), types
  translated only （完成句子 74 / 单选 49 / 词汇配对 12 / 造句 7 /
  判断对错 3 / 改写句子 4 / 写作 1). P8 compare CLEAN, note-set
  equal to core (150/150).
- Explanation layer all Simplified Chinese native-written (never
  converted from Traditional): gloss boxes （译注｜), bridges,
  instr/type labels （填空/把词和释义配对/判断/改写/造句/写作）,
  E VOCÊ? prompts, captions + credits （照片：… — Wikimedia
  Commons, 公共领域/CC0), word-of-the-week, reader-letter label +
  disclosure, P8 answers head, all 150 answer notes, furniture and
  bilingual section bands (VIDA 生活 … AVALIAÇÃO E RESPOSTAS
  练习与答案）. Qualifiers kept （预计约250万人 / 奖金预计超过10亿
  雷亚尔 / 搜索而非预订 in gloss). Match definitions, quotes +
  their glosses, model text and TO-FILL placeholders stay
  Portuguese, as in pt-en. Traditional-only probe {} in .text.md;
  kana/hangul/cyrillic 0; Portuguese explanation residue
  (Nota — / As respostas estão / Leia o texto / Complete com /
  Foto: / Domínio público / Exemplo da redação / E você? /
  Ligue a palavra) 0.
- Fonts: svglib _D5_READER=cjk, Noto Serif/Sans CJK SC faces only
  for the reader layer (han-node face scan: Serif SC 299 + Sans
  SC 278 nodes, non-SC 0), Latin in Newsreader. pdffonts
  print/web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif
  CJK SC embedded subsets only, no TC/JP/KR. CJK↔Latin junctions
  viewed on all 8 cards: no overlap/tofu.
- Images: core PD/CC0 set only, credits as core; captions checked
  against crops (P1 Copacabana, P2 Ipanema/Leblon, P3 Terreiro do
  Paço 1662, P5 Washoe Theater, P7 Copacabana night, P8
  Copacabana 1927–1933).
- Applied via scratch `map.json` (206 literal rules, 442
  replacements) + `apply_map.py` (two-phase count-verified,
  abort-writes-nothing), plus count-asserted kinsoku fixes and
  two collision restores (Q134 key; P5 facts box lines). Build
  sources never edited with muse.write/edit. Scratch:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-pt-zh-cn/`

## Build reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-pt-zh-cn
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text.py
# render under tools/render.lock.d (atomic mkdir + owner.txt verified own,
# memory gate >=500MB; <scratch>/render_driver.sh)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print fat
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <scratch>/web-fat.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-fat> <print-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> A-Lucerna-VOL10.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-fat> 2026-w53-pt-zh-cn.web.pdf
```

## Measurements / gates (final build, 2026-12-22)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE.
  By page {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}, by
  level A2 47 / B1 72 / B2 31, model 90 words.
- Kinsoku visual-line scan of all 8 SVGs (it-zh-cn scanner,
  calibrated 0 on it-zh-cn): 0 flagged lines (line-start closing
  punctuation, line-end opening bracket, punctuation-only line).
- freeze.py baseline: 8/8 SVGs byte-identical, core integrity
  re-hash unchanged. freeze.py diff core→edition: added CJK
  3,031 chars = Simplified Chinese explanation layer; added
  Latin 304 strings adjudicated as run fragments split at CJK
  boundaries (Portuguese headwords quoted in Chinese notes,
  furniture, P8 key rewrap) — stems/keys AST-identical, no new
  Portuguese core text; removed strings are the Portuguese
  explanation layer/captions/furniture only.
- p8.py compare --total 150: CLEAN, noted 150/150 both,
  missing=[], extra_count=0 uncertain=[] keydiff=[] (note-set
  equal to core). P8 min answer font 10.125 pt (both PDFs);
  last answer ink bottom 1915.8 pt, above the footer rule.
- occlusion_audit.py: selftest OK (6 planted classes fired),
  0 flags, NEW vs core 0. boxtitle_check.py: 20 titles, 273 body
  lines, 0 DEFECT / 0 OBSERVE. spill_sweep.py: 31 boxes,
  0 SPILL / 73 OBSERVE.
- .text.md internal-semantics grep: serif/sans standalone lines
  0, hex colours 0, font names 0, saved,/exercises so far/TOTAL
  exercises/MODEL/flow[ 0, SOP/proofread/lint/scratch 0,
  W53/TODO/wrap 0, duplicated long lines none. Cloze/dialogue
  stems, quote source lines, TOC page numbers/badges present
  (full SVG text export).
- Dates/weekdays verified `TZ='America/Sao_Paulo' date -d`:
  28 Dec Mon, 29 Tue, 30 Wed, 31 Thu, 1 Jan Fri, 2 Sat, 3 Sun,
  4 Mon, 5 Tue, 11 Mon, 18 Mon — all match print.
- pdftotext print vs web byte-identical: plain 51,886 B, -layout
  105,954 B (cmp clean), 14 TO-FILL occurrences each (text.md
  also 14). Both PDFs 8 pages, 1462.5×2025 pt.
- Print PDF 1,117,168 B (W52 pt-zh-cn print was 1,183,858 B;
  CJK subsets + q80 images): fat 6,513,088 → flate q80 →
  font_dedup (4 CJK SC families merged) 1,117,168; render
  mean-abs-diff fat vs final worst page 0.000116 (≤0.0005).
- Web PDF 782,900 B: webpdf raw 1,722,110 → flate q80 782,900;
  render diff worst page 0.000469 (≤0.0005).
- 8 cards viewed in full: no overflow/overlap/footer intrusion;
  SC glyph forms correct; badge/footer pairing visible every
  page; images credited as core, captions match crops.
- Render lock: claimed atomically (mkdir + owner.txt
  `w53-pt-zh-cn-fix2`) fix2 render, MemAvailable 958,756 kB
  at claim (≥500 MB gate), released own lock only
  after verifying marker.
- ABSTRACT.txt: Simplified Chinese single line, no ASCII double
  quotes, 498 B.

## Files & SHA256

- 2026-w53-pt-zh-cn.text.md — 51,458 B — 9092087c02023cb6273c78bfc39263d663bd2b0b7f905661b6a97ada1df6f41d
- A-Lucerna-VOL10.pdf — 1,117,168 B — 2318e8ecb3214785ca13f61fa53e5d4459a3a09d7213715a7aeaf3ce6cda9402
- 2026-w53-pt-zh-cn.web.pdf — 782,900 B — e5388ad869719f2c5f852a840dd4be37cd1f34ab68d735986aeddfa8c04bcc6d
- ABSTRACT.txt — 498 B — 2da7facf9e5356e0edd588f9b7dd9c4cf9e19a914768f2847e9ea438c6c06390

## TO-FILL (14 literal markers, carried verbatim from the core, 13 items as core KIT)

1. Mega da Virada drawn numbers/winners — P1 — after 1 Jan 11h.
2. Federal ponto facultativo start time 31/12 — P2.
3. Substitute act for Jorge & Mateus, Salvador — P3.
4. Lisbon metro minimum services / transport plan 31/12 — P3.
5. São Silvestre champions/times — P4 — after 31 Dec.
6. Copinha scores 2–3 Jan — P4.
7. Benfica × Sporting derby result — P4 — after 29 Dec.
8. VOL.9 leftovers: Intercontinental Cup final + Liga Portugal
   21/22/27 Dec (2 markers) — P4.
9. «Angry Birds 3» exact Brazil release date — P5.
10. Minimum-wage decree in Diário Oficial — P6.
11. STF judgment on 42-hour week — P6.
12. Official time/programme of 5 Jan inauguration — P6.
13. P4 note summary of 29/31 Dec and 2/3 Jan results — P4.

Grep-verified: text.md 14, pdftotext print 14, web 14
(occurrences). Nothing invented; reader-letters promise rolled
to VOL.11 with Chinese disclosure, as in the core.

## Proofread

proofread-round1.md: builder self-check (not FINAL). Awaiting
full independent proofread. Not inserted/committed/pushed;
index.json untouched.
