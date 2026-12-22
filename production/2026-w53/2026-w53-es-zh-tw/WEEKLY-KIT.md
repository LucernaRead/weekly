# WEEKLY-KIT — 2026-w53-es-zh-tw (VOL.10, Spanish target x Traditional Chinese reader)

## Core
- Core: production/2026-w53/core-es, independent proofread round6 FINAL (zero issues), 11 designed TO-FILL.
- Core SHA-256: text 51241 B d4e937a0a0d109f972ad16dbed5f4562b83ccd6772f33c363b5b2b6a3cb8d58f; print 2087228 B 27a784aaa089b18b1f5bc589abf5a64b8174de3803c0899ca9fa7722c671d361; web 675636 B aef7041d6d0e9ff646b8a7f5885e02b9e8e43cdbfb518fb2dc1e8b08e5de13cd; ABSTRACT 270 B 14518432373d90e7f7579b2b70b1462fc87e3d977d214b808955f297cd6361ac.
- References: W53 es-zh-cn slots; W52 es-zh-tw furniture; donor es-en excerpt verbatim: "El jueves 31 de diciembre, España come doce uvas a medianoche. Una uva por cada campanada, un deseo por cada mes." exercises=150.

## Edition rules applied
- Spanish frozen; explanation natively Traditional (Taiwan), never converted from Simplified.
- P8 note 148 "Puerta del Sol 太陽門" (core plaza error not carried in).
- Qualifiers preserved （往年慣例、待國會追認、農民個人說法不是官方平均價、12月20日的價格、上限、預估不是定版、每張décimo).
- TC faces only (svglib _tc_index=3, _D5_READER=cjk).

## Build / repro
- /home/hatch/workspace/weekly-git/tools/venv/bin/python run.py (in edition dir)
- export_text.py (scratch) -> 2026-w53-es-zh-tw.text.md (exporter reproduces core text byte-identically)
- render.py under atomic render lock (mkdir tools/render.lock.d + owner.txt, own lock only; available memory 1399 MB >= 500 MB)

## Measurements (2026-12-22)
- run: TOTAL 150, A2 43/B1 79/B2 28, pages 10/18/18/18/18/18/12/38, MODELO 83 words, zero FLOW OVERFLOW/HEAD TOO WIDE/BOX TITLE TOO WIDE.
- freeze baseline 8/8 byte-identical; diff added CJK 948 (all Traditional), added Latin adjudicated fragments/décimo/Puerta del Sol.
- p8 extract note-set 150/150; compare CLEAN, keydiff=[137,138] (Traditional translation keys, expected).
- occlusion: positive control OK, 0 flags, NEW vs core 0. boxtitle: 48 titles, 0 DEFECT/0 OBSERVE. spill: 0 SPILL, 172 OBSERVE.
- style: 8 pages, P8 min font 10.12 pt, badges 141 no mismatch, CJK visible 459. edge: 0 TOUCH, 0 NEAR.
- pdftotext print=web byte-identical 52104 B each; fat=final text identical both.
- pdffonts: Newsreader + UnifrakturMaguntia + Noto Serif/Sans CJK TC (web Lucerna*TC subsets); no SC/JP/KR. 8 pages, 1462.5x2025 pt.
- kinsoku CJK line-start 0 (2 frozen Spanish "· B./· C." option separators remain, as in core).
- simplified-only probe {} (shared 判都哪部里只 adjudicated valid Traditional).
- compression render diff (72dpi gray mean-abs): print worst 0.000138, web worst 0.000142, both <= 0.0005.
- P8 last answer baseline y=2535.64 px, footer rule y=2596 (same as core).
- 8 cards viewed in full, clean. Dates verified with date -d.
- text.md internal-semantics grep 0; TOC/golden/sources complete; TO-FILL 11.

## TO-FILL (11, verbatim from core, not pre-filled)
P1 x1 campanadas audience (data 2027-01-01/02). P3 x2 Puerta Santa opening live (after 2026-12-31 11:30) + New Year film first-weekend box office (after 2027-01-03). P4 x6 San Silvestre results + LaLiga jornada 18 Jan 2-3 scores. P6 x2 December IPC flash estimate (INE 2026-12-30 09:00; estimate, final 2027-01-14).

## Edition SHA-256
- 2026-w53-es-zh-tw.text.md 51444 B 251e4de29c2db3b021612bfb48b1a25cf054b8e1802d128cb57f177cd7670e65
- La-Lucerna-VOL10-es-zh-tw.pdf 2549114 B 9829d1f194913e7c3db316a66b8fb91277fad93433967aceb1099e49965b7feb
- La-Lucerna-VOL10-es-zh-tw-web.pdf 815746 B 5fcc8a0693941b4f2991ac3ba4c19b6984046e8d19d9c77044d3e126f1836dc6
- ABSTRACT.txt 378 B a4453991e9b8a2a01c7fc9d7abc98e9010d03d046b995df12c10523488abe00c

## Status
Built + builder self-check complete. NOT published (no insert/commit/push, index.json untouched). Awaiting independent proofread; builder does not self-certify FINAL.
