# WEEKLY-KIT — 2026-w52-ko-es (VOL.9, Korean target × Spanish reader)

Edition built 2026-12-14 by fan-out builder from core-ko (FINAL round 3). Korean core frozen byte-for-byte; explanation layer rewritten natively in Spanish. Self-proofread round 1 done (proofread-round1.md, clean after 1 fix round); NOT FINAL — independent proofread still required. No insert/commit/push performed.

## Identity
- Slug 2026-w52-ko-es; VOL.9; issue week 2026-12-21–2026-12-27; 8 pages; 150 exercises (A2 50 / B1 73 / B2 27).
- Badge (masthead, split around the moth): TEXTOS EN COREANO　EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA LOS LECTORES HISPANOHABLANTES
- Footer: Lucerna　SEMANARIO COREANO VOL.9　TEXTO EN COREANO　EXPLICACIONES EN ESPAÑOL; page line "Página {n} de 8".
- Font layering: _D5_READER="latin" — Spanish/Latin in Newsreader, Hangul in Noto Serif/Sans CJK KR, masthead UnifrakturMaguntia; no SC face anywhere (pdffonts verified).

## Core (read-only, four SHA re-verified at start and end, unchanged)
- text cd5d874757e20fedde99efbab9fa42847d0923f518ef88490987cc37b962f1ef 39,888 B
- print 13fff154091eda55fbbd9ada58011da399c8a573bb76b862c12d28349d8db958 725,160 B
- web ac66fdc60cffc3306ece7fa757b86e25b67e755af794c26f333e48b7c02f68e6 1,494,217 B
- ABSTRACT 491789d0e15820131185c8e086c2ac6e005faadc0554f2aa454f3810d5565dd1 320 B

## Edition four SHA-256 / bytes
Updated 2026-12-15 after proofread-round2 + round3 fixes (see FIX-LOG.md; pre-fix hashes a6fbc6c1… / a0aa706f… / 7e584201… / e7036d65… and round2 hashes 3b7e6d4a… / 2a90063d… / dc703f1f… superseded). Fresh independent proofread still required before FINAL.
- 2026-w52-ko-es.text.md ed2c2dcc763c85ecb8f311ea9b593be5d8d41e033887f8e54e43d1a66f4ae2dd 40,744 B (560 items, pages 1–8, 0 Han, 7 TO-FILL)
- Lucerna-VOL9.pdf (print) 50956c8d20832217008259ab62956a7f4a4f336a8517fa8f9edeb009669ae569 595,787 B, 8 pages
- Lucerna-VOL9-web.pdf 26f41aa83fafb58c2fa0ad51351c0d45c1867c153d0526d14c709ab6823401c4 1,201,521 B, 8 pages, text layer
- ABSTRACT.txt 903b77142cfa1aeb8267cee13f862c4cdbc16716132ab78d8cda08e7a0b73e16 530 B, Spanish, single line, no ASCII double quotes

## Build method
- Copied core-ko; translation map (scratch map.json, 240 rows / 466 quoted-literal occurrences) + two-phase apply_map.py (all counts verified before any write, then applied) + 9 special edits (badge, footer, page line, Nota prefix, PÁGINA separator, OUT paths, _D5_READER, render BASE, check scripts).
- Korean headlines/articles/stems/options/P7 phrases/keys/captions/dates unchanged. Korean exercise instruction glosslines kept in Korean (W51 ko-es precedent).
- Spanish notes quote Korean original forms for names/titles/particles (안유진, 지수, 아이데일, 하은, 광주FC, 무주덕유산, KBS 연예대상, «천천히 강렬하게», «에밀리, 파리에 가다», «기프트»); 가요대전 = Gayo Daejeon (W51 precedent). Spanish-layer numbers in Spanish format (1.738; 54,1; 68,4 %; 1.000 wones), Korean core stems/prose/chart keep core format (1,738; 54.1; 68.4%); flu suspected-case rate always with denominator in Spanish notes: 54,1/1.000 pacientes ambulatorios (Q89/Q95/Q127), 125,9/1.000 pacientes ambulatorios (Q90). text.md title line exported via textmd.py title argument «Lucerna Semanario coreano VOL.9 — Navidad · Gayo Daejeon · Dongji» (560 items).
- Two box headings shortened after boxtitle DEFECT: "Agenda cultural" (P3), "Estructura semanal" (P7).
- Badge split into two halves around the masthead moth after card inspection showed the moth covering the centred line.
- Render under render.lock.d (atomic claim + owner.txt, released own lock only; waits ~18 min and ~63 min in queue), memory gate passed (avail 1,394 MB / 2,261 MB ≥ 500 MB). Print: render.py → flate_to_jpeg q80 → font_dedup. Web: webpdf.py → flate_to_jpeg q80. q85 not needed.

## Gates (all on final SVGs/PDFs)
- run.py: TOTAL 150; pages {1:10,2:18,3:18,4:18,5:18,6:18,7:12,8:38}; levels A2 50/B1 73/B2 27; model 158 chars; zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE; P8 keys flow col 3/3 y=2502 (bottom 2540).
- p8.py: extract 150/150 noted; compare vs core CLEAN, missing=[] extra=0 uncertain=[], keydiff=[137,138,139] (Spanish translation keys, expected; Q140 key Korean unchanged; Q150 open writing).
- occlusion_audit.py --selftest ./svg: exit 0, selftest fired all 6 planted classes, zero flags. (Tool wrote no --json file; log retained in scratch.)
- boxtitle_check.py: 102 titles, 974 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal.
- spill_sweep.py: 52 boxes, 373 candidates, 0 SPILL, 373 OBSERVE (neighbouring-column candidates, adjudicated not spills).
- freeze.py baseline: 8/8 SVGs byte-identical on rebuild; shipped SVGs unchanged.
- freeze.py diff core vs edition: added Han ideographs 0; added Latin strings 483 (Spanish layer); "added CJK" 139 = Hangul syllables quoted inside Spanish notes (P7 21, P8 118), intentional original-form quotations.
- check_core.py: gloss fails 0; P7 phrases 8/8 verbatim; orphan issues 0; all dates/weekdays verified (2026-12-21 Mon … 2026-12-27 Sun; 12-25 Fri).
- check_gloss.py: 11 fails, all adjudicated false positives (Korean instruction glosslines kept by design; particle headwords -부터/-까지/-이래 occur attached in prose). Same classes as W51 ko-es.
- SVG text Han census: 0 on all 8 pages.
- pdftotext print vs web: byte-identical, 52,717 B each, 7 TO-FILL markers present.
- Raster mean-abs diff at 100 dpi gray, raw vs q80: print mean 0.000002 max 0.000014, web mean 0.000067 max 0.000197 — both ≤ 0.0005, q85 not needed.
- P8 min font 9.975 pt; last answer bottom y=1901.6 pt of 2025 (footer clear).
- Cards p1–p8 visually inspected individually (see proofread-round1.md).

## TO-FILL (7 markers, 6 items, byte-for-byte from core)
1. P3 Gayo Daejeon stage results/broadcast times [TO-FILL 2026-12-25]
2. P6 KDCA week-50 flu figures [TO-FILL 2026-12-18]
3. P4 Christmas-day V리그/KBL matchups and times [TO-FILL 2026-12-25]
4. P4 ski temporary-closure reopening dates [TO-FILL 2026-12-20]
5. P3 KBS 연예대상 MCs [TO-FILL 2026-12-26]
6. Film/OTT dates: P3 film [TO-FILL 2026-12-25], P5 OTT [TO-FILL 2026-12-25]
SVG distribution: P3 3, P4 2, P5 1, P6 1.

## Assets
Six core photos reused (christmas.jpg, flu.jpg, ddp.jpg, soccer.jpg, rink1893.jpg, ski.jpg), PD/CC0 per core KIT and assets/CREDITS.md; all six credits printed.

## Adjudication items for independent proofread / coordinator
- Freeze "added CJK 139" and check_gloss 11: adjudicated above, not defects.
- Spill OBSERVE 373: no SPILL; visual card check confirms no overflow.
- Occlusion tool produced no JSON artifact (log only).
- Spanish style choices to confirm: Gayo Daejeon transliteration; Korean original forms in notes; Spanish number formats in Spanish layer; badge split around moth.
