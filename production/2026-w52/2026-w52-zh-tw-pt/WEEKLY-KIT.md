# WEEKLY-KIT — W52 zh-tw-pt (builder)

Edition: Traditional Chinese text, Portuguese (European) notes.
VOL.9, 2026-12-21–2026-12-27, 8 pages, 150 exercises
(A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38;
MCQ A27/B29/C23), TO-FILL 19 (P2 x2 2026-12-21, P3 x1 2026-12-27,
P4 x13: 8x 2026-12-20 + 5x 2026-12-27, P5 x3 2026-12-26),
same order/dates as core.

Core: production/2026-w52/core-zh-tw, FINAL round 4; four SHA-256
recomputed before build and matched task (text be28c8dc 49,446 B;
print 392ed9bb 1,137,577 B; web cbd34458 905,689 B;
ABSTRACT b866c129 465 B).

Method: copied core sources; identified explanation-layer lines via
core vs zh-tw-es source diff (layout reference only); Portuguese
written natively (European: bilhetes, comboios, telemóvel, prendas),
applied as count-verified map (252 pairs, 340 replacements,
longest-first). Changed source lines vs core: content12 67,
content34 79, content56 80, content7 44, content8 60, bslib4 2,
others 0. Badge: 繁體中文正文　葡萄牙語講解　Texto em chinês
tradicional, notas em português. Gloss prefix Notas｜;
instructions Completar / Relacionar; P7 B1 head Bilhetes/prova
(covers 訂票+考試, 414.4px ≤ 422.5 column), B2 Dois vocabulários.
Export page headings localized to Portuguese in export script.

Build: run.py (TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE);
render.py + tools/webpdf.py under render.lock.d (claimed
2026-12-14T22:44:58Z, avail 1673MB, own lock released).
Slim q80 both: print raw 7,986,164 -> JPEG q80 5,756,872 ->
font dedup 1,145,285 B; web raw 2,156,327 (48,841 text bytes) ->
JPEG q80 1,675,733 -> font dedup 913,401 B. q80 render diff vs
raw at 72dpi measured on this build chain: print max 0.00014,
web max 0.000204 (≤0.0005, q80 stands, no q85).

Gates (rerun on final SVG/PDFs):
- checks.py PASS (8 quotes 2x, SIMP_ONLY_HITS [], chart geometry)
- occlusion_audit 0 flags (positive control fired)
- boxtitle 46 titles, 0 DEFECT/OBSERVE/marginal
- spill 0 SPILL, 160 OBSERVE
- p8 compare CLEAN: 150/150 noted, missing [], extra 0, keydiff []
- freeze baseline 8/8 core SVGs byte-identical; freeze diff
  --strict-cjk added CJK only 葡萄牙語 furniture (36 chars)
- CJK↔Latin junction ink scan: 1602 junctions, min -0.15px,
  6 negative, identical statistics to core
- pdftotext -layout print = web byte-identical (112,573 B each);
  both 8 pages, 1462.5x2025 pts
- fonts: NotoSansCJKtc / NotoSerifCJKtc (web LucernaNoto*TC),
  Newsreader, DejaVu Sans, masthead; no SC/JP face
- 8 cards viewed in full, no overflow/overlap/footer intrusion
- TO-FILL 19 in SVG and text.md

Outputs:
- 2026-w52-zh-tw-pt.text.md 51,641 B
  sha256 4bd0f4513ce23af6445f72b1f51b3638136dd37d05ef5022a61e9ac84f2cd191
- Lucerna-VOL9.pdf 1,145,285 B
  sha256 d9eedeb00880914d849510b84b98d6458072793e166f3fbd71d841876ffe940c
- Lucerna-VOL9-web.pdf 913,401 B
  sha256 bfd58c0878438cacce9c4aeb7ade78920fc37d0b31a206812c07c5a1d1c9ff7f
- ABSTRACT.txt 682 B (Portuguese, single line, no ASCII quotes)
  sha256 974cf5951ee282c1c34ecc00730a54c15ba462c55b3a9b812f72002eca05308b

Self-proofread: proofread-round1.md (builder, not FINAL).
No insert/commit/push; weekly-direct untouched.

## Fix round (PROOFREAD-R2, takeover 2026-12-15)

Predecessor fixer had already applied all 9 R2 findings in sources
(content12/34/56/7/8, SVG + text regenerated) before the restart
drain; verified item by item against PROOFREAD-R2, then two
same-class sweep additions applied count-verified (1x each):
P2 And-you "ir ao estrangeiro ou voltar a casa" (verb restored);
P7 gold "A maratona de Taipé parte..." (臺北 restored). Sweeps:
8 gold phrases, 4 And-you boxes, P7 preview head, 約/總數
(cerca de 28.000 x3, cerca de 356.738 km), interval vs inclusive
(41/78 inclusive kept, 60/126 intervalo wording) — no other hits.
Fixes: P2 weather rail (dez.–fev., média acima do normal, chuva
normal a acima da média, vagas de frio possible); P6 winter note
"normal a mais quente"; P6 booking "separadas por apenas três
dias úteis" (x2 glosses); answers 60/126 "dias de intervalo";
P5 exam note (exames no solstício e na véspera de Natal, depois
folga de Natal e férias de inverno); P7 gold x3 qualifiers
(ainda sem acabar o tangyuan/os exames, véspera de Natal);
P2 And-you ir ao estrangeiro/voltar a casa; P4 HBL (1.º dia,
2.ª parte, 19 pontos de desvantagem, campeã em título);
answer 61 cerca de 28.000.
Rebuilt: run.py TOTAL 150 (A2 44/B1 74/B2 32, pages
10/18/18/18/18/18/12/38), zero overflow; render under
render.lock.d (claimed 2026-12-15T03:59:56Z, avail 856MB, own
lock released) print raw 7,986,711 -> JPEG q80 5,757,419 ->
dedup 1,145,838 B; web raw 2,156,877 (49,257 text bytes) ->
JPEG q80 1,676,283 -> dedup 913,956 B. q80 render diff vs raw
72dpi: print max 0.000140, web max 0.000204 (≤0.0005, q80, no q85).
Gates rerun: checks PASS; occlusion 0 flags (positive control
fired, no --selftest flag); boxtitle 46 titles 0/0/0; spill
0 SPILL 162 OBSERVE; p8 compare CLEAN 150/150 missing []
extra 0 keydiff []; freeze --strict-cjk added CJK only 葡萄牙語
furniture 36 chars; pdftotext -layout print = web byte-identical
113,027 B each, 8 pages 1462.5x2025 pts; fonts TC only
(NotoSans/SerifCJKtc print, LucernaNoto*TC web), no SC/JP;
TO-FILL 19 (SVG/text/sources); 8 cards viewed in full, no
overflow/overlap/footer intrusion.
Outputs after fix:
- 2026-w52-zh-tw-pt.text.md 52,056 B
  sha256 dd061a468cc8b6dc2db62733ebd50c80da206f75e17084f69a61e562314fa912
- Lucerna-VOL9.pdf 1,145,838 B
  sha256 d179ba48b638b7afc5076ce1eb1f9ed13a45f4193602a5bbcf8140acc07006ed
- Lucerna-VOL9-web.pdf 913,956 B
  sha256 e63d66ee4cd718b9c9b107bdccb84a69f0d90c4ce96bd2d47737fe67829af4cc
- ABSTRACT.txt 682 B unchanged
  sha256 974cf5951ee282c1c34ecc00730a54c15ba462c55b3a9b812f72002eca05308b
Not FINAL (fixer); needs independent re-proofread.
No insert/commit/push; weekly-direct untouched.
