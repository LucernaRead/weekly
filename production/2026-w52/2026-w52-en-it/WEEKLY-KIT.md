# WEEKLY KIT — W52 en-it (VOL.9)

## Spec
- Target: English (frozen core-en). Reader/explanation language: Italian (native, tu form throughout).
- Week 2026-12-21–2026-12-27, VOL.9. 8 pages, A2–B2, 150 exercises (P1 10, P2 17, P3 18, P4 18, P5 18, P6 18, P7 12, P8 39), MODEL 90 words.
- Core-en FINAL round 3, four SHA recomputed matching dispatch: text 0702756b7cf4418dfeab9ecb0c56eaefc08895d8bf378987cf8bc659cd68b92b 55,236 B; print cdeebdc794403d52300f8b0656f23dc3b3ef601694216250f323bf26bd1196de 802,322 B; web 90f8080cc02392cb4fd13b3d2f36fd5057a5e6d59241170b0b2a6353d803af8c 352,405 B; ABSTRACT 73979a9c80d230695a3e69ac2bb3b2b5415763cab523e45122f11e238a434ff3 439 B. Core not modified.
- Boxing Day UK/AU/NZ/CA, no US lead, no Ashes in 2026 (Melbourne Test Australia v New Zealand).

## Build reproduction
- Build SVG: cd production/2026-w52/2026-w52-en-it && /home/hatch/workspace/weekly-git/tools/venv/bin/python run.py (TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE; P1-headline ends 1828/1828, P8-keys 2532/2560).
- Text export: scratch-fanout-en-it/export_text.py (Italian header stubs: Pagina/Risposte/ESERCIZIO/ABBINAMENTO).
- Render under shared lock tools/render.lock.d (atomic mkdir + owner.txt, takeover render avail 1529 MB at claim 2026-12-15T18:33:52Z, released 18:35:30Z; original builder's queued driver then claimed avail 1155 MB 18:42:02Z, released 18:43:08Z and re-rendered identical sources): render.py -> cards/*.png (8) + print raw 4,402,943 B; tools/webpdf.py svg/ -> web raw 1,272,847 B; tools/flate_to_jpeg.py --quality 80 on both (q80, no q85 needed) -> print 806,103 B, web 356,205 B. Raw PDFs in scratch-fanout-en-it/.

## Measurements / gates (final build, takeover re-run)
- freeze.py baseline 8/8 byte-identical; freeze diff rc=0, added CJK only U+3000 x9, added Latin strings 285 (Italian layer), removed strings audited: furniture/gloss/instruction/Readers' Corner/answer-note fragments only, no frozen article/headline/stem/key/caption/model text.
- p8.py compare CLEAN: core noted 75/150, edition noted 75/150, sets equal, missing=[], extra_count=0, keydiff=[150] (Q150 open-question label translated).
- occlusion_audit: selftest OK, 0 flags. boxtitle: 22 titles, 201 body lines, 0 DEFECT/OBSERVE/marginal. spill: 36 boxes, 155 candidates, 0 SPILL.
- pdfinfo: print 8 pages, web 8 pages, 1462.5 x 2025 pts. P8 answers min font 11.25pt (per-page minima P1-P5/P7 11.62, P6 12.75); P8 max answer baseline SVG y=2558.8, footer rule 2596. pdftotext print=web=raw byte-identical, 45,666 B. Raster diff raw vs q80: print worst 0.000203, web worst 0.000294 (<=0.0005).
- All 8 cards visually inspected (contact sheet): no overflow/overlap, badge/footer clear of images, VOL.9/VOL.10 unbroken.
- TO-FILL 7 markers byte-identical: T1 x2, T2 x2, T3/T4, T5, T6. No answer depends on a TO-FILL result.
- Golden sentences 8/8 occur twice in text export. ABSTRACT single line Italian, 0 ASCII double quotes.
- Italian checks: tu throughout (instructions/boxes/ABSTRACT/golden), no preposition+partitive (no con dei/delle/degli), deadline/first semantics kept, dates Italian form, Wham! erano, 24,9 milioni, 75o/100o ordinals (printed as degree sign).

## Proofread record
Builder self-proofread proofread-round1.md (NOT FINAL). Takeover 2026-12-15: predecessor died waiting on render lock (no cards/PDF, KIT was core copy, self-proof written prematurely); takeover re-read full Italian layer vs core, fixed text.md English header stubs to Italian, rendered, re-ran all gates, rewrote this KIT + SYNC-LOG. Independent proofreading still required.

## Final files (SHA-256 / bytes)
- 2026-w52-en-it.text.md — bdfe9ea4c3df8c25c175a2ffdab85c206ec9fadc18995a8094d8aed712d30136 — 56,368 B
- The-Lucerna-VOL9-en-it.pdf — d6215672beabbf75923bbcf9a4827b1e5818f0d19abd3d5f2dcbdf911c531ff0 — 806,103 B
- The-Lucerna-VOL9-en-it.web.pdf — c9db32b6868546d565088841c5903270d05b80cb121b6c124daa25e635c8a6d8 — 356,205 B
- ABSTRACT.txt — 2a36b325ddc444e48a8e20e780ea61e9120163130d6fb8caf80e7c2c259b1faa — 472 B

## Not done (by design)
No insert, no commit, no push, no git operation, no index.json change.
