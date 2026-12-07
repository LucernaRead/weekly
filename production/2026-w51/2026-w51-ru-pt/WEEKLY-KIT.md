# WEEKLY-KIT — 2026-w51-ru-pt (Russian target × Portuguese reader, VOL.8)

Edition: `2026-w51-ru-pt` — Russian target text, Portuguese reader
explanations. Week 14–20 Dec 2026. Built 2026-12-07 by fan-out agent
(ru-pt). No commit, no push. Proofread round 1: FINAL, 0 issues
(`proofread-round1.md`).

## §1 Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-ru/`
  (FINAL Russian core; copied byte-identical, then the explanation layer
  translated to Portuguese; Russian target content unchanged).
- Method: programmatic map from the W51 sibling `2026-w51-ru-es`
  (169 ES→PT fragments, longest-first global replacement, `transform.py`
  in scratch), verified by a Spanish-only word scan of every PT map value
  (caught 2 residues — see FIX-LOG.md FIX 2/3) and by the freeze diff
  adjudication.
- Core fingerprints (recorded 2026-12-07, before this build):
  - print PDF 17,000,656 B sha256
    `3ef3447b5379cea97028ddfe198b5c5b70a9e4afd455f43abad437d32803891b`
  - web PDF 2,454,802 B sha256
    `b977da43c08aa451913af45ca410fa3764bb5e216f0aa6b618ca70a7d70f98b4`
  - core text 70,218 B sha256
    `08dbef97501c39d05a6d8b14f840c55d897ec91e4cb5e7698b98ef04b9f54b25`
- Core state note: the core as copied already carries the corrected P6
  palladium paragraph (`content56.py:130`, modified 2026-12-07 18:37 UTC):
  «О работе сообщили 2 декабря: она вышла в журнале Nature
  Communications 11 сентября.» — reported 2 Dec, published 11 Sept
  (DOI 10.1038/s41467-026-77431-1). The core's shipped PDFs and the
  ru-es sibling still carry the OLD sentence; the core KIT §2 P6 line
  («опубликовано 2 Dec 2026») is stale doc text. This edition prints
  the CORRECT paragraph. See FIX-LOG.md "Core state observed".
- Reference (layout/explanation conventions only): W50
  `2026-w50-ru-pt/`; sibling W51 `2026-w51-ru-es/` (KIT, gates,
  proofread).

## §2 Build

- Sources copied from core: content12/34/56/7/8.py, bslib4.py, svglib.py,
  run.py, render.py, ru_textmd.py, check_core.py, dump_cjk.py, assets/
  (6 files). No proofread-*.md / FIX-LOG.md / PDFs / svg / cards copied.
- run.py run in scratch build copy only (`scratch-fanout-ru-pt-dec07/
  build/`), never in the edition dir. rc=0, 0 FLOW OVERFLOW, 0 HEAD TOO
  WIDE. TOTAL 150; levels A2 41 / B1 84 / B2 25; pages 10/18/18/18/18/18/
  12/38; types Completar frases 54 / Escolha múltipla 55 / Associação
  de palavras 20 / Construção de frases 12 / Transformação 4 /
  Parafrasear 4 / Escrita 1; model essay 86 words.
- Apply: 391 AST replacements (68+93+101+48+81 — exactly matching
  ru-es), all literals matched, 0 unmapped. Changed lines vs core
  identical to ru-es: content12 127 / content34 138 / content56 156 /
  content7 88 / content8 102 / bslib4 13 / run.py 2 / render.py 4.
- Flow ends: P1-headline y=1539 (bottom 1838), P1-snow 2161 (2300),
  P1-quiz 2521 (2560), P2-ex 2341 (2580), P3-ex 1883 (2580), P4-ex 1990
  (2580), P5-ex cursor 2594 (bottom 2580 — para-gap bookkeeping, not
  ink; last ink baseline 2557.225, footer clearance 38.8px), P6-ex 2248
  (2580), P7 col3 ends 1729.34, P8-ex 929 (1252), P8-keys cursor 2261
  (2560). P8 last KEY baseline (rendered card) 2547.277 — key 119,
  "A — 11 de janeiro" — footer hline 2596, clearance 48.7px, inside
  guide 2560. P8 min font 9.75pt (both PDFs, PyMuPDF spans).
- Render: render.py rc=0 (19:18:47Z), webpdf rc=0 (19:20:23Z), under the
  shared render lock. First attempt failed (build dir recreated while
  the waiter held its cwd — see FIX-LOG.md); lock self-cleaned,
  relaunched, no edition impact.

## §3 Products

| product | bytes | sha256 |
|---|---|---|
| `Lucerna-VOL8-ru-pt.pdf` (print) | 17,005,173 | `12d4aafe88abbcbe254b150731680ade577d448df7a75cbedc50515e89c8453c` |
| `Lucerna-VOL8-ru-pt-web.pdf` (web) | 2,473,743 | `065be25a6d94a2f81c240e42c166f989bf4ef8bd6b73e345bec3b6591d793445` |
| `2026-w51-ru-pt.text.md` | 66,076 | `4b2a0755ff6fe1bdeac833a87cff7c7cda62a3bb75aec796403fc7b9e50ffee0` |
| `ABSTRACT.txt` | 476 | `e7f379d5ddb3581c850829c1723288160cf90536d3873ac1301ec562b4d271bc` |

- `.text.md` exported from the production source via `ru_textmd.py`
  (never from the PDF): 150 exercises, 288 blocks, 878 lines.
- Print vs web extracted text byte-identical (111,186 B each).
- SVG hashes (edition `svg/`, verified against the build):
  - p1 `a01a22386368ad255bbd95e500a96536cfdcbec26d1ef0971133cd4264318a2f`
  - p2 `21a8bf8e5ef344a86d88aa01b889f40ed63984e5a4aa448ee849ffdaf5b090fa`
  - p3 `04c313e6a7c6c66a0ee7c00a801c9b71735c98aac4dc3fd4292ff443569a19de`
  - p4 `2d86393d1ad440ed5ba4cd3d5d19dabc367de16e6eb5a49f38c4b0658ce00145`
  - p5 `695dec1a892b28fb00b83a47417364451757996f4cf68f2ba49787f65cdd5b33`
  - p6 `5b86695e61240ea1a733e631f02d1b87df1442572ea75343b9d3b8e0e45b2671`
  - p7 `3db7d3719bb2dc0c1dec7e87f77e2c37f16898055857862cbec34a5faeb2757e`
  - p8 `f8fca199b96b5b8ee6ebbf1a3c68b3362937f670445393aedb7b5a488aea1696`

## §4 Gates (all green)

- run.py: TOTAL 150, 0 overflow / 0 too wide (see §2).
- freeze baseline: 8/8 byte-identical (repointed files: none); shipped
  core SVGs unchanged by the run.
- freeze diff adjudicated PASS: bad_removed=0, bad_added=0, a4_only=0;
  added CJK 51 = U+3000 only; added Latin 385 (all whitelisted PT).
  The P6 cascade fix is whitelisted via an OLD_P6/NEW_P6 pair in
  `adjudicate_w51.py` (core SVG still carries the OLD P6 sentence).
- p8.py extract 150/150 noted; compare vs core CLEAN (missing=[] extra=0
  uncertain=[] keydiff=[]). Note: compare requires `--total 150`; without
  it the tool exits rc=2 — tool quirk, not a gate failure.
- occlusion_audit.py: 0 flags, 0 NEW vs core.
- boxtitle_check: 2 DEFECT, both inherited core geometry, byte-identical
  to the core run (P1 `2026 ` +16.7px, P5 `КТО` +40.3px) — observed, not
  fixed (W50 precedent).
- dump_cjk.py: only U+3000 separators.
- gates.py (edition dir): 17/17 PASS, FAILURES: none (footer VOL.8,
  TO-FILL == 10, P6 chart labels, gloss headwords, P7 quotes 2x,
  readers-corner disclosure, images 3/3, P1 headline 42 chars ≤ 56,
  same-baseline collisions 0, page-frame crossings 0).
- D2 junctions (SVG-level, `junctions.py`): 411 Cyrillic↔Latin
  junctions, 193 with ink-bbox gap < 1.0px — all digit→Cyrillic
  ("11 декабря", "14–18 декабря"), identical values at identical
  coordinates in the core run (489 / 250) — inherited geometry, not
  introduced by translation. 4 worst-gap crops viewed on the rendered
  cards (p3 "1 января" −0.5, p6 "14–18 декабря" −0.5, p1 "11 декабря"
  −0.4, p2 "34 площадках" −0.4): glyphs visibly separated in every crop.
  0 real defects.
- Card visual check: all 8 cards viewed by the builder (see
  proofread-round1.md §3). P1 box title `EM CIFRAS` fits its cream box
  (~21px spare); P5-ex last ink baseline 2557.225; P8 keys end 2547.277
  with 48.7px footer clearance; badge line at y=614; weather TO-FILL
  box, gloss boxes, P4 tables, P6 chart/calendar, P7 columns + Pushkin
  portrait + letters box + quotes, P8 sections A–H + model essay +
  answers — all present and clean.

## §5 Translation decisions (PT)

- Types: Дополните→`Completar frases`, Выберите→`Escolha múltipla`,
  Сопоставьте→`Associação de palavras`, Составьте→`Construção de
  frases`, Перепишите→`Transformação`, Перефразируйте→`Parafrasear`,
  Сочинение→`Escrita`.
- Instrs: Вставьте→`Completa`, Соедините даты→`Associa as datas`,
  Соедините пары→`Associa os pares`, Составьте→`Forma a frase`,
  Перепишите→`Transforma`, Перефразируйте→`Parafraseia`,
  Сочинение→`Escrita`.
- Footer: `Lucerna　SEMANÁRIO RUSSO VOL.8　TEXTO EM RUSSO　EXPLICAÇÕES
  EM PORTUGUÊS`. Page line: `Página {n} de {total}`. Gloss prefix
  `Nota — `. Top-strip append `TEXTOS EM RUSSO　EXPLICAÇÕES EM
  PORTUGUÊS`. Badge line `… — A EDIÇÃO PARA OS LEITORES DE LÍNGUA
  PORTUGUESA`. P8 title `ОТВЕТЫ — por página: procure o número do
  exercício`. P8 right note `Cada resposta com uma breve nota　✓ =
  texto modelo`. Essay bridge `Escrita (sem resposta única); texto
  modelo (86 palavras) abaixo.` Essay note `Ver o texto modelo na
  secção H desta página (86 palavras)`. Disclosure `Não chegou nenhuma
  carta real: aqui ficam exemplos da redação. A promessa fica para o
  VOL.9.` Clinic notes `Data: «17 декабря», genitivo.`,
  `«На каток» — para onde? «На катке» — onde?`,
  `«На коньках», e não «на коньки».`,
  `«Чемпионат» é o sujeito, vai no início.` City names Cheliabinsk,
  Pequim, Manejnaia.
- P1 numbers-box gloss shortened `EM NÚMEROS` → `EM CIFRAS` (box fit;
  FIX 1). Two Spanish residues fixed: `tiempo` → `tempo` (FIX 2),
  `en Calgary` → `em Calgary` (FIX 3). Map (`pt_fragments.json`,
  170 fragments) reproduces all three fixes.
- ABSTRACT.txt: single line, Portuguese, practice framing ("150
  exercícios com respostas e explicações em português").

## §6 TO-FILL ×10 (carried verbatim from core, all future tense, unfilled)

1. P1 GP Final results. 2–4. P4 First Channel Cup scores ×3 + Итоги.
   5–6. P4 closing para: Cup results + KHL derby score. 7. P5 «Ёлки 13»
   box office. 8. P1 box: Moscow weather 14–20 Dec. 9–10. P3 «Щелкунчик»
   Navka show reviews/box office. Model essay byte-identical to core
   (86 words). Ex. 71 key `трилогия` unchanged.

## §7 Standing rules (for the next reader)

- Never edit `.py` build sources with muse.write/muse.edit (exec
  Python replacements only). Use `tools/venv/bin/python` — never system
  python3 (Pillow 10.2.0 misses the D3 render-path fix).
- Never run run.py in the edition dir — scratch copy only; after ANY
  run.py invocation verify the edition's SVG hashes against §3.
- Render lock: single &&-chained command; cleanup only if you created
  the lock; on mkdir failure sleep and re-check, never touch another
  holder's lock; stale-lock removal only if owner.txt > 30 min old AND
  owner PID verified dead.
- P8 acceptance measure is the LAST BASELINE y on the rendered P8 card
  (guide 2560), NOT the flow cursor and NOT a glyph-bbox bottom.
- No commit, no push (insert is a separate step).

## §8 Proofread record

- Round 1: 2026-12-07, self-proofread by the fan-out builder
  (`proofread-round1.md`). Full text read (878 lines, ex. 1–150 +
  answers), all 8 cards viewed, all gates green. **Verdict: FINAL —
  0 issues.**
- Fixes during build: FIX-LOG.md (3 fixes: EM CIFRAS box fit, tiempo,
  en Calgary) + render incident note.
