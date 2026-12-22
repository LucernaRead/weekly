# WEEKLY-KIT — 2026-w53-ko-pt (VOL.10)

Korean target, European Portuguese reader explanations. Issue week
2026-12-28 (Mon) – 2027-01-03 (Sun), weekdays verified with `date -d`
(Asia/Seoul). Fan-out of core-ko (round-4 independent FINAL,
2026-12-21). Builder self-proofread only (proofread-round1.md) — NOT
FINAL; a fresh full independent proofread is required before insert.
No insert/commit/push; index.json untouched.

- Core four SHA recomputed at start, matching core KIT:
  text 6ee08fe7d62c35ad77ddd6a69b4185527940c48c894ae0b77aa03a5eee18ff54 / 40,171 B;
  print 6f74232f6a40a259f2ed7e39e80bcb2229153a43d6da9ed774e4cddc6c2bfade / 790,098 B;
  web a16e7957f5c6e0576fabd6e87054134ed94ec2f77a062d3d96c350361e5b5596 / 1,538,824 B;
  ABSTRACT c8322f52cd1fca4cc66a6b6c632c7efc97225c8ebd1298ac1d65b9cf13c9f846 / 348 B.
- Reference: W53 de-pt (Portuguese furniture/ABSTRACT frame), W52
  ko-pt (VOL.9→10 furniture), W53 ko-en (explanation-layer scope).
- Excerpt for insert, verbatim from published donor ko-en/ko-it
  frontmatter (exercises 150): "12월 31일 목요일 밤, 보신각 종이
  울려요. 자정에 서른세 번 울려요. 1월 1일 금요일 아침에는 첫 해가
  떠요."
- 8 pages, 150 exercises (10/18/18/18/18/18/12/38; A2 50/B1 73/B2 27),
  model 161 chars. Korean core frozen; only explanation layer in
  European Portuguese (glosses with Nota — prefix, type/instr labels,
  box/band tails, And-you prompts, P7 clinic/pattern/quotes/
  disclosure, all 150 P8 notes, Q137–139 Portuguese keys, Q140
  Portuguese prompt). Qualifiers kept (estimativa oficial, esperados,
  perspetiva dos autores, podem diferir). Portuguese numbers in the
  pt layer (10.700, 48,6, 20h50); Korean core numbers unchanged.
- Footer: Lucerna　SEMANÁRIO COREANO VOL.10　TEXTO EM COREANO
  EXPLICAÇÕES EM PORTUGUÊS; Página {n} de 8.
- Fonts: Hangul Noto Serif/Sans CJK KR, Latin Newsreader, masthead
  UnifrakturMaguntia; no SC face (pdffonts print+web).
- Scratch: hidden_files/w53/scratch-fanout-ko-pt/ (map_pt.py 239
  rules / 481 replacements, count-verified apply; gate logs; qc/).

## Build / reproduction
```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-ko-pt
python run.py            # TOTAL 150, zero warnings
python dump_reg.py <scratch>/reg.json
python textmd.py . 2026-w53-ko-pt 2026-w53-ko-pt.text.md "Lucerna Semanário coreano VOL.10 — 제야의 종 · 첫 해 · 사흘 연휴"
python render.py         # under render.lock.d, MemAvailable >=500MB (621,056 kB at claim)
python tools/webpdf.py svg <scratch>/web-raw.pdf
python tools/flate_to_jpeg.py --quality 80 <print-raw> <print-jpeg>
python tools/font_dedup.py <print-jpeg> Lucerna-VOL10.pdf
python tools/flate_to_jpeg.py --quality 80 <web-raw> Lucerna-VOL10-web.pdf
```

## Gates (final build, 2026-12-22)
- run.py TOTAL 150, zero FLOW OVERFLOW/HEAD TOO WIDE/BOX warnings
  (P5 feature shortened glosses after 1703>1560; final 1550/1560;
  two box titles shortened after occlusion TEXTX 2 → 0).
- freeze baseline 8/8 byte-identical, core unchanged; freeze diff
  rc=0, added CJK 5 (날/에/기/번/전 quoted in P7 pt notes, legitimate),
  added Latin 475 explanation strings, Han 0.
- p8 extract noted 150/150; compare CLEAN, missing=[], extra=0,
  keydiff=[137,138,139] (pt translation keys); note-set equal.
- occlusion 0 flags (selftest fired); boxtitle 77 titles 0 DEFECT/
  0 OBSERVE; spill 53 boxes 0 SPILL / 386 OBSERVE.
- check_core gloss fails 0, P7 quotes 8/8 verbatim, orphan 0, dates
  verified; check_gloss fails 0.
- .text.md internal-semantics grep (serif/sans lines, colour codes,
  font names, saved,/exercises so far/TOTAL/MODEL/flow, duplicate
  wrap lines, SOP/proofread/lint/scratch): all 0. 562 items, 14 TO-FILL.
- pdftotext print=web byte-identical 52,285 B; both 8 pages
  1462.5x2025 pt; raster diff raw vs slim max print 0.000081,
  web 0.000289 (<=0.0005). P8 min font 9.975 pt; last baseline
  ~1897.8 pt (footer 1968 pt).
- 8 cards viewed: no overflow/overlap/footer intrusion.

## Final files (SHA-256 / bytes)
- 2026-w53-ko-pt.text.md — eaf0e228e430a8aeb884da5e7dd099d8ae84cc7bdc382b19b88dc3194166fda2 / 41,026
- Lucerna-VOL10.pdf (print) — 2f3bdeb6a2cd87778109c2c7599346daa777654db969a4a6bbbf9ddef00e03ef / 661,139
- Lucerna-VOL10-web.pdf (web) — 8671c4d404a689f141aad96bd93fd5fdc8e6664e3cbbe73c78918f83bd7fa96d / 1,236,180
- ABSTRACT.txt — 3a9ff18b36f2c3fc6d61e0612f9f4d3b29d9785ed4e60e44dc0784b6a2385118 / 570

## TO-FILL (14, carried verbatim from core)
P2 sunrise table 2026-12-31; P2 DDP start 2026-12-31; P2 forecast
2026-12-29; P3 winners 2026-12-31; P3 SBS entertainment start
2026-12-30; P3 SBS drama start 2026-12-31; P3 MBC stage order
2026-12-31; P3 SBS Gayo results 2026-12-25; P3 KBS MC 2026-12-26;
P4 basketball result 2026-12-31; P4 V-League 2027-01-01; P5 BTS
seats 2026-12-29; P6 rent-credit promulgation 2026-12-31; P6 flu
week 51 2026-12-24.
