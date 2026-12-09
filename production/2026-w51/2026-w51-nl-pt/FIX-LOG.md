# FIX-LOG — W51 nl-pt fan-out (target Dutch, reader Portuguese), VOL.8

- Agent: `fanout-nl-pt-dec08`
- Time: 2026-12-08–09
- Source: `core-nl` FINAL (proofread-round3, 2026-12-08, verdict FINAL — 0 issues). Core untouched; fan-out only.
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-nl-pt-dec08/` (`map.json`, `build_map.py`, `apply_map.py`, `fix_overflow.py`, `fix_overflow2.py`, `fix_occlusion.py`, `fix_boxtitle.py`, `run1/2/3/4/5.log`, `freeze-*`, `p8-*`, `occlusion*.json`, `boxtitle*.log`, `spill*.log`, `render.log`, `render_driver.sh`)
- Method: all `.py` edits via exec-Python replacements, each asserted exact 1×; map.json regenerated from build_map.py after every fix round; no git commands, no publish.

## Coordinator follow-up checks (2026-12-09, recorded per instruction)

1. **Stray core copy deleted**: `2026-w51-nl-nl.text.md` in the edition dir was cmp-verified byte-identical to `core-nl/2026-w51-nl-nl.text.md` (leftover from the initial `cp -r`) and deleted. Nothing else deleted.
2. **Q105 note ASCII colon confirmed**: `content7.py:37` reads `wij + zullen: zullen horen` (ASCII `:`). Fullwidth colon `：` count is **0** in all 7 build sources (`content12/34/56/7/8.py`, `bslib4.py`) and in `2026-w51-nl-pt.text.md`. Sibling editions nl-es/nl-ko/nl-ja/nl-de carried the leftover fullwidth colon in this note; nl-pt does not. Re-verified at final build.

## Inherited adjudications (from the brief — NOT re-litigated, NOT fixed in-map)

- **P2 SPILL +7.77 px** (`lijnnummers IC, ICD en S.` in the "WIST JE DAT?" box) and **P4 boxtitle OBSERVE +40.5 px** (`SPEELRONDE 16: NOG ONBEKEND`) are byte-identical in FINAL core-nl's shared Dutch layer. Non-blocking inherited core items; core untouched, no in-map fix. Re-confirmed in this build: spill_sweep 1 SPILL = the P2 item only; boxtitle_check 0 DEFECT, 1 OBSERVE = the P4 item only.
- **keydiff=[137, 138] expected** (+Q150 registry-only placeholder, design — the writing placeholder is never printed). Registry keydiff vs core is [137, 138, 150]; p8 compare keydiff is [137, 138].
- **5 TO-FILL inherited from core** (KIT §8, VOL.9) — NOT filled.
- **Cross-page groundings Q32/Q45/Q33/Q77** are core design.

## Fix round 1 — overflow (run1 → run2)

- **P6-main +221 px**: P6 gloss wrapped 5 lines in PT (ZH/EN 4). Flow before the gloss is byte-identical to core (gloss starts y=1352 in both). Entry 88 shortened to `minimumleeftijd idade mínima · identificatieplicht ID · helmplicht capacete obrigatório · cyberaanval ciberataque · leverancier fornecedor.` (4 lines verified; articles dropped — all five terms are 'de' words, no gender contrast lost).
- **P8-ex +86 px, photo not placed**: H-section bridge wrapped 2 lines (core ZH 1; EN also 2). Entry 0 shortened to `Tarefa de escrita; ver o modelo abaixo.` (1 line).
- **P8-keys +30 px**: Q15 → `As greves de 14, 15 e 18 de dezembro foram canceladas`; Q22 → `Os salários dos transportes sobem 9,5% em dois anos`; Q29/Q121 → `A lista completa sai na segunda-feira, 14 de dezembro`; Q63 → `Verdadeiro: o jogo ADO–Excelsior foi cancelado`.

## Fix round 2 — overflow (run2 → run3)

- Root cause: each keys para advances flow by size + lines×size×lh + gap, so a 2-line key costs 45.3 px vs 29.7 px for 1 line; round-1 savings in early columns were absorbed by column packing. Total key lines had to come down toward EN level (162).
- 9 more PT 2-line keys shortened (all wrap-verified to 1 line): Q23 → `Cerca de 35% da limpeza da NS está em greve`; Q69 → `A nova época de Winter Vol Liefde começa a 4 de janeiro`; Q82 → `Verdadeiro: a final do Robinson é a 28 de fevereiro`; Q94 → `identificatieplicht = dever de ID`; Q103 → `pepernoten-pensioen é uma piada sobre Kramer`; Q112 → `Depois de als, o verbo da oração principal vem primeiro`; Q116 → `O novo horário da NS começa domingo, 13 de dezembro` (content8.py occurrence only — the identical P7 golden-sentence string in content7.py was left untouched); Q144 → `pepernoten-pensioen=reforma de pepernoten (piada) b`; Q148 → `O dinheiro vai para a Fundação de Queimados`.
- Deliberately left: Q135 (pattern note `Sujeito + verbo + tempo + objeto` cannot be shortened); Q33/Q123 stay 2 lines as in EN.

## Fix round 3 — occlusion audit, 4 flags (run3 → run4)

All four were in the Portuguese layer (introduced by the fan-out), measured with `text_w` before editing:

1. **[EDGE] P1 agenda subtitle** — `Os grandes acontecimentos da semana` ink ended 1996.95 > page 1950: → `Os grandes eventos da semana` (measured end 1926.4).
2. **[TEXTX] P1 top line** — centred line's Portuguese half overlapped the right-aligned date line by 36.8 px: `NEERLANDÊS A SÉRIO, TODA A SEMANA` → `NEERLANDÊS A SÉRIO` (measured end ~1227, ~40 px clear; the Dutch half already says ELKE WEEK, and this mirrors the EN precedent's `REAL DUTCH` half).
3. **[COVER] P2 mnemonic box title** — `Uma forma de memorizar` run started x=1294.5 and ended 1581.1, 141.6 px of it under the later-drawn col-3 facts rect (49% of ink): → `Lembrar` (measured end 1392.3, inside its own box, 47 px clear of the rect).
4. **[EDGE] P6 chart title** — `O gráfico (dados de treino)` ran past the page edge by 2.6 px: → `Gráfico (dados de treino)` (measured end 1933.1).
- Re-run: run4 zero `!!`; occlusion audit **0 flags** (selftest OK).

## Fix round 4 — boxtitle_check, 5 DEFECTs (run4 → run5)

The round-3 fixes cleared the *page* edge (1950) but two titles still crossed their *box* edge (1862 / box_x+404.5). All five are Portuguese-layer regressions vs core (core −22.0 px on each):

1. **P1 [TITLE] `DE WEEK IN CIJFERS　A semana em números` +128.2 px** (title 533.0 wide vs 404.5 avail): → `Números` (measured 383.6).
2. **P1 [BODY] agenda subtitle +64.2 px**: `Os grandes eventos da semana` → `Os grandes eventos` (367.7 vs 400.5 avail).
3. **P1 [BODY] agenda body line +9.5 px**: `Ver as páginas 2–6 para a agenda desta semana` → `Ver páginas 2–6 para a agenda desta semana` (387.3).
4. **P6 [TITLE] `Gráfico (dados de treino)` +71.6 px**: → `Gráfico (treino)` (363.9; the full `Dados de treino` note stays in the caption below the chart).
5. **P7 [TITLE] `HET WOORD　A palavra da semana` +9.1 px**: → `Palavra da semana` (387.4).
- Re-run: run5 zero `!!`; boxtitle_check **0 DEFECT, 1 OBSERVE** (the inherited P4 item); spill_sweep **1 SPILL** (the inherited P2 item); occlusion **0 flags**.

## Inherited core record (from core-nl FIX-LOG.md, fix-ronde 3, 2026-12-07)

- F1 75e → 76e zege (Flashscore/Reuters/grandprix247/yardbarker unanimous 76; 75 was the pre-Abu-Dhabi standing).
- P2-gloss trailing `。` removed; P7 PAS OP #1-gloss trailing `。` removed (P7 col3 1859.5 → 1830.0).
- Serious Request 18:00-start corrected at three places (P5-lead, P7 golden #7, ex. 149 rewritten with key B, 24 h/day); the `Optredens 18:00–00:00` evening-performances claim is a different claim and was left alone.
- Top 2000 top 10: NOT patched at fix time (not yet announced; announcement Mon 7 Dec 17:00–18:00 CET) — preview text left as-is, result goes to VOL.9 per KIT §8.
- Round-1 re-verifications intact: footer VOL.8 on all 8 pages; P7 last golden sentence #8 + note fully visible with free space above the VOLGENDE WEEK box.

## Build + gates (final, run5 SVGs)

- `run.py` run5: rc=0, TOTAL 150 (A2 47 / B1 71 / B2 32; per page 10/18/18/18/18/18/12/38; model essay 98 words); zero `!!`. Flow ends: P1-headline 1408, P1-extra 2229, P1-quiz 2521; P2-feature 1130, P2-ex 2473; P3-feature 1143, P3-ex 2526; P4-feature 1511, P4-ex 2435; P5-main 989, P5-ex 2524; P6-main 1544, P6-ex 1926; P7-a2 1539, b1 1312, b2 1279, col3 1976.0; P8-ex 940 with photo placed (ends 1253.8); P8-keys 2551/2560 (9 px spare).
- `freeze.py baseline`: **8/8 byte-identical** (core reproduction).
- `freeze.py diff`: rc=0. Per page added/removed strings: p1 +47/−73, p2 +54/−76, p3 +38/−59, p4 +40/−66, p5 +50/−76, p6 +46/−69, p7 +60/−148, p8 +193/−793. Added CJK total 9, all U+3000 (ideographic-space separators in PT furniture strings, not ideographs); added Latin strings 460 (expected for a fan-out translation). CJK ideograph scan of edition SVGs: p2–p8 zero; p1 has 3 ideographs 三色蛾, byte-identical to core p1 (inherited moth mark).
- `p8.py extract`: noted set **150/150**; `p8.py compare`: **CLEAN** (missing=[] extra_count=0 uncertain=[] keydiff=[137, 138]).
- `occlusion_audit.py`: **0 flags** (selftest OK, all 6 planted classes fired).
- `boxtitle_check.py`: **0 DEFECT, 1 OBSERVE** (inherited P4 +40.5 px).
- `spill_sweep.py`: **1 SPILL** (inherited P2 +7.77 px), 73 OBSERVE.
- Registry: 150 entries; keydiff vs core [137, 138, 150]; typediff 150 (all types translated).
- D2: ported from core-ko into svglib.py (trailing-space runs advance by unkerned width). D2 gap check: see proofread-round1-self.md.
- CJK check post-apply: **0 CJK chars** in all 7 build sources.

## Render + PDF gates (final, run5 SVGs, 2026-12-09 01:58 UTC)

- Render: lock claimed 01:58:07 UTC via `render_driver.sh` (queue wait ~8 min), render.py rc=0 (01:58:33), webpdf.py rc=0 (01:58:49), lock released cleanly. 8 cards regenerated.
- `pdftotext` print vs web: 117,933 B each; **813 non-empty lines byte-identical**; whitespace-stripped md5 identical (`99c1a9df677d3dc44b81605e406106bf`). Print text layer contains `Lembrar` 1×, `Uma forma de memorizar` 0×, old top line 0× — PDFs are from the run5 SVGs.
- D2 gap check (`d2_gap_check.py`, SVG-based — see proofread-round1-self.md for why): **9/9 junctions at exactly 1em, 0 defects** (P1 top line 64.64 due to 1.7 letter-spacing, not eaten).
- Three-way check: (a) keydiff [137, 138, 150] PASS; (b) printed keys 149/149 on re-verification — the initial 148/149 miss for Q140 was a pdftotext `-layout` column-interleaving artifact (key wraps 2 lines; full key verified present in the no-layout extraction); (c) key-in-article 60/64 with 4 adjudicated exceptions, all core design: Q45 cross-page grounding (`34`, Dickens 34e editie is a P2 fact), Q46 arithmetic (`1981` = 2000−19), Q59 grammar form (`scoorde`, past tense of `scoren`), Q85 arithmetic (`70` = 41+29).
- P8 true last-line baseline: **2551.3** (SVG + PDF agree; last line `38. stembus — stembus = autocarro do voto`; bottom 2560).
- P8 answer min font: **10.12 pt** (floor 9.75 pt).
- Self-proofread: proofread-round1-self.md — **CLEAN, NOT FINAL** (independent round required). All 8 cards viewed; P7 attributions checked line by line (8/8 verbatim, pages correct).

## Artifacts (final)

| Bestand | Grootte | SHA-256 |
|---|---|---|
| `2026-w51-nl-pt.text.md` | 56,870 B | `50afee2fd2f941258b7c4d98b8145f010df0575116b41b0e7f38dee5b7105320` |
| `Lucerna-VOL8.pdf` (print) | 20,279,833 B | `81756e150670ff649439c649d036d337d97fb3ead8f7654926180f2ee47ac6ee` |
| `Lucerna-VOL8.web.pdf` (web) | 1,566,406 B | `dc34caea3d0e386b2b8f9f3c49ce622871423991e8e8d0b09ecd04f543a48176` |
| `ABSTRACT.txt` | 582 B | `3325e89dd3018148227b8fd58b9dd23fdb706509bc8876bbb538e08ccf9c1841` |
