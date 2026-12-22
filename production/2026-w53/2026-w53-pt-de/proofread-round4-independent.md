FINAL

# proofread-round4-independent — 2026-w53-pt-de (VOL.10, 2026-12-28–2027-01-03)

Independent full re-proofread after fix round 2 (new proofreader, sceptical
pass, whole edition, not only the fixed spot). No production files changed,
nothing published; only this report and QC artefacts under
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-proof-pt-de-r4/`.
Zero problems found. The round-3 problem is fixed, the 6 round-2 fixes remain
closed, and the adjudicated `empfängt derselbe Platz/Strand` personification
is retained exactly as recorded in FIX-LOG.md (not re-flagged).

## Fix verification

- P1 réveillon gloss now prints `réveillon — Feier in der Nacht zum
  1. Januar` (exactly 1 in build source and .text.md, visible on the P1
  card); old `Feier in der Nacht zum 31. Dezember` 0 residue in source,
  .text.md and both PDF text layers.
- Round-2 fixes all still closed, old strings 0 residue: masthead centre
  line `JEDE WOCHE AUF PORTUGIESISCH　ERKLÄRUNGEN AUF DEUTSCH` (no
  `TEXTE UND` false claim; zoom crop
  `scratch-proof-pt-de-r4/qc/masthead-zoom-r4.png` shows clear gaps to
  `VOL. 10　ZEHNTE AUSGABE` and `28. DEZEMBER 2026 BIS 3. JANUAR 2027`,
  no text–text collision); note 83 `«Starker» El Niño` (`Starkes` 0);
  P5 caption `des Washoe Theaters … zeigen die Kinosäle Brasiliens`
  (`empfangen die Kinosäle` 0); P3 `fünf Nächte in Salvador`;
  note 55 `janela = Transferfenster (Spielerwechsel) (d)`;
  note 81 `In Portugal beginnt der Unterricht am 4. Januar, in Brasilien
  im Februar.`
- Adjudicated ambiguity retained verbatim, 1 each in build source:
  P3 `empfängt derselbe Platz am Fluss die Feier «VIVA 2027!»`,
  P8 `empfängt derselbe Strand den Réveillon` — matches the FIX-LOG
  ruling, not a problem.

## Four SHA (recomputed, match KIT/FIX-LOG/brief exactly)

- text 52,032 B `4b3dc3e1758b4027433f9aee422859ef072a92eab43c5178e38603469d7c5826`
- print 882,297 B `1fa3ca156ab2b716ae08801b8279c65f50137e49889208db2c5012a22ff9eb51`
- web 383,887 B `e8c1b7ab359b5148beca23cae88951b3a8fc1db123c3482903631077fbb9ffcf`
- ABSTRACT 613 B `2c81b2411a4cd518f825e37291ec42df7815e39b0e6a0476eda400a8770c4fb0` (unchanged)

## Verified clean

- **Full read, all 8 pages** (.text.md line by line + all 8 cards):
  Portuguese spelling/accents/agreement/conjugation/punctuation clean, no
  repeated words (adjacent-word scan hits are column-interleave artefacts
  plus correct `Lisboa para para o dérbi`) or truncated sentences; German
  explanation layer fully German, grammar/gender/number/case/compounds
  checked throughout; every glossed word occurs in the body (réveillon,
  contagem regressiva, fogos silenciosos, bolão, desejo, feriado, ponto
  facultativo, destino, busca, escala, palco, gratuito, greve, kit,
  placar, dérbi, janela, estreia, dublagem, inscrição, salário mínimo,
  jornada, perspectiva, probabilidade, posse — all present); no Portuguese
  explanation residue beyond frozen core furniture (bylines, section
  heads, TOC, quote sources).
- **Frozen Portuguese:** AST comparison of ex()/match_set() calls core-pt
  vs edition (141 calls each): level diff 0, key diff 0, stem diff 0; only
  type labels, answer notes, instr strings and matching right-hand
  definitions differ (the German layer). Cloze/dialogue stems, options and
  answer keys remain Portuguese. Levels A2 47 / B1 72 / B2 31 = 150; per
  page 10/18/18/18/18/18/12/38; numbering continuous 1–150; badges, TOC
  Pág. 2–8, cross-references (Páginas 4 e 6; Página 1–7 quote sources)
  and `Seite n von 8` 8/8 correct.
- **150 answers rechecked** against stems/text/chart: arithmetic
  49+32=81, 49−32=17, 1.743−1.621=122, 1.621×1,0489×1,025=1.742,77,
  51,79+48,21=100, 90+5+5=100; model text recounts to exactly 90 words.
- **Qualifiers retained, each exactly 1 in source and .text.md:**
  `erwartet die Stadtverwaltung etwa 2,5 Millionen`,
  `auf über R$ 1 Milliarde geschätzt`, `Suchen, keine Buchungen`;
  P6 source line qualifier half-sentence (`regras e perspectivas`)
  intact. German number formats correct throughout: 2,5 Millionen,
  R$ 1.743, R$ 15,80, 51,79 %, 50.063.860, 55.000.
- **Facts/dates:** weekdays verified fresh with `date -d`
  (America/Sao_Paulo): 16 Wed, 18 Fri, 28 Mon, 29 Tue, 30 Wed, 31 Thu,
  1 Fri, 2 Sat, 3 Sun, 4 Mon, 5 Tue, 6 Wed, 7 Thu, 8 Fri, 10 Sun,
  11 Mon, 18 Mon, 19 Tue, 23 Sat, 25 Mon, 29 Fri. Fresh web checks
  corroborate: Mega da Virada concurso 3100, prize estimated over
  R$ 1 billion, bets to 31/12 22h, draw 1/1 11h Espaço da Sorte, R$ 6,00,
  1 in 50.063.860, 90/5/5, no rollover (Caixa); minimum wage
  R$ 1.621 → R$ 1.743 from 1/1 (INPC 4,89% + 2,5% cap, R$ 1.742,77
  rounded up, decree still pending — TO-FILL correct); Copacabana
  13 stages, 70+ free shows, Palco Rio line-up, 12 min fireworks from
  19 barges, drone show (Riotur/Prefeitura). Remaining facts match the
  trend file `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/trend-pt.md`.
- **ABSTRACT:** German, single line, no ASCII double quotes, contains
  `150 Übungen zu den Themen dieser Woche`, A2–B2, qualifiers retained
  (`etwa 2,5 Millionen … erwartet`, `auf über R$ 1 Milliarde geschätzt`),
  R$ 1.743 correct.
- **Visual (all 8 cards read individually):** no overflow, overlap or
  footer intrusion; images match captions with credits (P1/P2/P7 CC0
  Wilfredor, P3 Dirk Stoop public domain, P5 Historic American Buildings
  Survey, P8 Instituto Moreira Salles); P1 masthead no collision (zoom
  crop above); P7 VOL.11 preview title line `A PRÓXIMA SEMANA (VOL.11)`
  unbroken.
- **Mechanical gates (rerun by proofreader):** occlusion_audit 0 flags,
  NEW vs core 0 (selftest fired all 6 planted classes); boxtitle_check
  20 titles, 234 body lines, 0 DEFECT/0 OBSERVE/0 marginal; spill_sweep
  31 boxes, 0 SPILL (64 OBSERVE); p8 compare CLEAN, note-set 150/150,
  missing=[], extra_count=0, uncertain=[], keydiff []; freeze baseline
  rc=0 (8/8 core SVGs byte-identical, core integrity OK); freeze diff
  added CJK 7, all U+3000 furniture spaces, added Latin 424 (German
  layer); run.py rerun in scratch copy
  `scratch-proof-pt-de-r4/run-copy/` TOTAL 150, zero FLOW OVERFLOW /
  HEAD TOO WIDE / BOX TITLE TOO WIDE, all 8 SVGs byte-identical to the
  edition SVGs; pdftotext print vs web byte-identical (53,088 B;
  -layout 112,002 B); pdffonts all emb/sub/uni yes; 8 pages both PDFs.
- **.text.md internal-semantics grep 0** for standalone serif/sans, hex
  colour values, font names (Newsreader/Noto/Unifraktur), build-log/
  registry fragments, `saved,`, `exercises so far`, `TOTAL exercises`,
  `MODEL words`, flow tags (incl. P*-col*), wrap literals,
  SOP/proofread/lint/scratch. Cloze/dialogue stems, quote sources with
  page numbers, TOC Pág. 2–8 all present.
- **TO-FILL:** 14 markers / 13 items, marker strings identical to core-pt
  source (P1×1, P2×1, P3×2, P4×6, P5×1, P6×3), none pre-filled,
  consistent with KIT list.
