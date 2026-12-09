# Proofread — round 3 (independent) — 2026-w51-pt-ko

Reader: independent round-3 proofreader (not the builder, not the FIX3/FIX4
agents). Date: 2026-12-08 (UTC, after the FIX4 PDF re-render).
Scope: one full round from scratch per SOP §8 — the two Q150 fixes were
re-verified independently on every layer (text.md, P8 SVG, both PDF text
layers, rendered card at 2×), all gates re-run, full text read, all 8 cards
visually read. Builder / fix-agent logs were not relied on. No git
operations, no publish, no edits to the edition (this report is the only
file written here), nothing deleted. No render was needed (no lock taken).

Scratch (all logs/scripts/crops):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-pt-ko-r3-dec08/`

## 0. SHAs verified (before any other work, and re-verified after all work)

| File | sha256 | Bytes | Match |
|---|---|---|---|
| `2026-w51-pt-ko.text.md` | `e8707a857e1bf63f15452e563e5653386377a762e27efe4b9074bbaa42f8f7e1` | 52,811 | ✓ as assigned |
| `Lucerna-VOL8.pdf` (print) | `ae294d3c3024ee09a3d4f2b03f938dd45cfbdfb051300350376d82e31e6e1948` | 13,158,606 | ✓ as assigned |
| `Lucerna-VOL8.web.pdf` (web) | `350a0d8b07439204b73c30600201f31ca2fac75455a8cf506db2545aeb35566e` | 1,312,743 | ✓ as assigned |
| `ABSTRACT.txt` | `b9be4fcfa2da951f0173eef92f80218913e4dacb9316babefb86643d55381fec` | 403 | ✓ as assigned |

## 1. Q150 — both layers, independently re-verified (the round's focus)

- text.md:1333 is exactly `150. ✓ 아래 모범 글 (100단어)` (read in the
  full Answers section, not just grepped).
- P8 SVG: XML parse (per-font-run grouping by y) — the Q150 answers line
  at y=2371.82 is exactly `150. ✓ 아래 모범 글 (100단어)`; the P8 SVG
  carries exactly 2 `✓` nodes (y=1302 header legend + y=2371.82 Q150).
- Both PDF text layers: line 2629 of each pdftotext output is
  `150. ✓ 아래 모범 글 (100단어)`.
- `Texto modelo abaixo` occurs **0** times in text.md and **0** times in
  each PDF text layer (print + web). It survives only as the registry key
  in `content8.py:111` (`f.ex("B1", "글쓰기", "Texto modelo abaixo", …)`),
  which is the allowed existence per the brief.
- `content8.py:139` now reads `if e_["type"] == "글쓰기":` — the ✓ branch
  fires. The remaining `Escreva` (line 112) is inside the Portuguese Q150
  exercise stem (`Escreva 80–100 palavras: …`) and correctly stays.
- Rendered card, 2× crop of the answers tail (`scratch/q150-crop.png`):
  `150. ✓ 아래 모범 글 (100단어)` visible with the ✓ rendered.
- Same-defect-class sweep (full edition): every Answers line 1–150 scanned
  for an exposed Portuguese registry key / instruction as the printed key —
  **no suspect line** besides Q150, which is now fixed. Leftover-PT sweep:
  `EXPLICAÇÕES EM PORTUGUÊS`, `TEXTOS EM PORTUGUÊS`, `Complete`,
  `Responda`, `Ligue a palavra`, `Construa`, `Reescreva` are **0** in
  text.md, all 8 SVGs, and both PDF text layers. The 9 `Página` hits in
  text.md are all legitimate Portuguese quote references (`(Página N)` in
  P7 FRASES DA SEMANA, 8×, plus `(Página 2)` in P1 EM POUCAS PALAVRAS).
  The single `Escreva` hit is the Q150 stem above.

## 2. Core inheritance (current disk files, not snapshots)

- Core P8 SVG on disk now: sha256
  `aba91276bff825bb831611f54aad4929fd25d943b347f75c31d325ea6ffaa985` —
  exactly the core KIT §4 hash. The stale `2e39c005…` hash from the KIT's
  Gates note is **not** what is on disk; no stale-file error applies.
- `freeze.py baseline` (edition, independent re-run): **8/8 SVGs
  byte-identical** (p8 `4e818cdd00f96c39…`, the FIX4 value).
- `freeze.py baseline` (core-pt, independent re-run): **8/8 SVGs
  byte-identical**, p8 `aba91276…`. Core integrity re-hash clean both runs.
- `freeze.py diff` core-vs-edition (no `--strict-cjk`; pt-target edition,
  Korean CJK in the reader layer is legitimate, per the 2026-12-08
  pt-zh-tw ruling): added CJK **3,540** chars — all Hangul/jamo/U+3000
  (checked: no Han ideograph, no U+FFFD anywhere in the edition SVGs,
  text.md, or ABSTRACT.txt); added Latin **282** strings (round 2: 283,
  −1 = the Q150 key string, exactly the FIX4 delta); removed **367
  unique / 447 occurrences** (round 2: 369/449, −2 = the Q150 lines).
  Adjudicated entry-by-entry (`scratch/freeze-adjudication.txt`):
  every added Latin string is a Portuguese headword quoted inside a Korean
  gloss/note (e.g. `a estreia = `, `quina — `, `«quando», «se», «quem» `,
  `«Merry Old Santa Claus», 1881`), a furniture fragment (`VOL.8`,
  `VOL.9`, `VOL.7`), or a P8 answer key with a Korean note (incl. `WHO`
  inside the Q87 Korean note — the standard abbreviation, also used in
  Korean); every removed string is Portuguese explanation-layer text —
  furniture (`SEMANÁRIO PORTUGUÊS VOL.8`, `Página N de 8`,
  `EXPLICAÇÕES EM PORTUGUÊS`), instructions (`Complete`, `Construa`,
  `Responda`, `Ligue a palavra à definição`), PT glosses, PT captions
  (Washoe Theater, Budapest 2021, library, Santa 1881, Copacabana
  1927–1933), PT P7 explanations, PT P8 answer notes replaced 1:1 by
  Korean notes. **No article text removed.**

## 3. P8 note set (equality)

- `p8.py compare` core-p8 vs edition-p8 (current on-disk core P8,
  direct): **CLEAN**, core 150 noted, edition 150 noted, missing=[],
  extra_count=0, **keydiff=[]** (round 2 had keydiff=[150]; the
  open-question line now matches).
- Independent `p8.py extract` on the edition P8: noted set **150/150**.

## 4. Geometric gates (real runs, no --selftest)

- `occlusion_audit.py` on edition `svg/`: selftest OK (all 6 planted
  classes fired), **0 flags**.
- `boxtitle_check.py`: 20 titles, 467 body lines, **0 DEFECT, 0 OBSERVE,
  0 marginal**.
- `spill_sweep.py`: 31 boxes, 94 candidates, **0 SPILL, 94 OBSERVE** (all
  candidates are adjacent-but-not-same-flow neighbours: headers, section
  titles, adjacent columns — same adjudication as round 2).
- P8 true last baseline (not the flow cursor): SVG max non-footer text y
  **2537.09** (answer 116's wrapped tail, col 3), 22.91 inside the 2560
  guide; PDF last content span origin **1902.82 pt**; footer at SVG 2624 /
  PDF 1968.0. P8 min font **10.125 pt** (same as the core; above the §1.1
  concession floor 9.75 pt).
- P1 quiz flow ends 2559/2560 and P4 main flow 1069/1080 (per KIT): visually
  confirmed clean on the cards (all 4 quiz items fit, footer clear; P4
  article complete, no clipping).

## 5. D2 junctions (task point: re-measured on the final render cards)

- Independent re-run of the junction measurement on the shipped cards:
  **163 junctions, 0 at ≤1 px, 0 unmeasured; min gap 4 px** (p8
  `«Pai Natal», ` → `브라질에서는`). Round 2 had 164: the one lost
  junction is the Q150 answers line itself, which no longer has a
  Latin→Korean run boundary. Plain D2 is effective on this edition's
  cards. Distribution 4–28 px.

## 6. Furniture labels — F1 spot check

- Only Han characters in the whole edition are the 3 in the moth
  `<title>Lucerna 三色蛾</title>` on P1 (SVG metadata, not visible text),
  byte-identical to the core. No visible Chinese furniture label exists
  in this edition, so there is nothing whose Chinese label could have
  been translated away; the moth title is preserved verbatim from the
  core. Korean furniture per the en-ko precedent (footer forms, gloss
  prefix `해설 — `, P8 separator `— 제 {n} 면 —`, `제 {n} 면 / 총 8 면`)
  is in place on every page (visually confirmed on all 8 cards).

## 7. Text layer + abstract

- `pdftotext` print vs web: **byte-identical, 51,294 bytes** (raw and
  `-layout`, 108,435 bytes). Both PDFs 8 pages, 1462.5 × 2025 pts.
  (Round 2: 51,314 — exactly −20: `Texto modelo abaixo — ` (22 chars)
  replaced by `✓ ` (2 chars).)
- `ABSTRACT.txt`: Korean, **1 line, 0 ASCII double quotes**; masthead
  name, target-language name, A2–B2, 150 exercises; topics all from this
  issue (Avengers/Dune, 13th salary, Mega da Virada, Palmeiras penta,
  Fuvest 2nd phase, covid rising); week dates 14–20 December 2026
  correct.

## 8. Full read (content, facts, answers)

- Read the full exported text P1–P8 + all 150 answers in order (text.md
  lines 1–1333, incl. the whole Answers region).
- **Counts**: exercises 150, continuous 1–150; by page 10/18/18/18/18/
  18/12/38 (stem lines counted 162 raw, minus 12 duplicate MATCH
  definition lines = 150); A2 48 / B1 71 / B2 31 (Q150 is the 71st B1,
  printed in the open-question form without a level bracket); types
  문장 완성 74 / 객관식 49 / 단어 연결하기 12 / 문장 만들기 7 /
  참/거짓 3 / 다시 쓰기 4 / 글쓰기 1; model text **100 words**
  (whitespace tokens minus the standalone `—`, same convention as the
  core KIT). NESTA EDIÇÃO page refs and levels match the actual pages.
- **Dates/weekdays** verified with `date -d` (America/Sao_Paulo): Nov 29
  Sun (1st Advent), Dec 3 Thu, Dec 4 Fri, Dec 5 Sat, Dec 6 Sun, Dec 7 Mon,
  Dec 9 Wed, Dec 12 Sat, Dec 13 Sun, Dec 14 Mon, Dec 15 Tue, Dec 16 Wed,
  Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 21 Mon, Dec 25 Fri,
  Dec 26 Sat, Dec 31 Thu, Jan 1 2027 Fri, Jan 24 2027 Sun — every weekday
  named in the text matches.
- **All 150 answers re-verified against stems/articles**: numbers check
  (82 pts, 75 pts, 21 goals, R$ 691, 34%, 50.4%/49.6% = 100%, 8,193
  deaths, 65,706/5,850, 31.7 mil/8,147); conjugations check (Q16–20,
  Q40–43, Q60–64, Q76–79, Q93–96, Q105–111 — persons, tenses and
  irregulars correct, incl. `sairão` for feminine-plural `As notas`,
  `respondeu` for feminine `a covid`, `esgotou`/`acendeu` for feminine
  `a pré-venda`/`a vela`); P7 quotes 8/8 verbatim from this issue's own
  articles with correct page refs; P7 reader-letters box carries the
  editor's example + the VOL.9 disclosure in Korean (W50 promise
  fulfilled; no reader letter invented); P4 production note stays in
  Portuguese per the pt-en precedent.
- **Korean explanation layer spot-checked for fidelity**: glosses
  (estreia/pré-estreia/parcela/desconto/bolão/quina, vestibular/redação/
  convocado/vaga/chamada, internação/linhagem/adesão/reforço/óbito),
  type/instruction names, captions (Washoe Theater, Budapest 2021,
  library, Santa 1881, Copacabana 1927–1933), footer forms, P8 separator
  `— 제 {n} 면 —`, gloss prefix `해설 — ` — all faithful; no new fact
  introduced by any Korean note.
- **TO-FILL**: `[TO-FILL: vencedores do Prêmio Multishow 2026, 9 de
  dezembro]` is verbatim core text — present in the core export too
  (`2026-w51-pt-pt.text.md`, only line-wrapped there), and in the core
  P3 SVG (1×) and the edition P3 SVG (1×) and print text layer (1×).
  Inherited from the FINAL core; not a defect.

## 9. Visual read of all 8 cards

- P1: masthead, kicker, headline, lead, numbers box, quiz 7–10 all fit;
  photo + Korean caption; footer clear. No overflow/overlap.
- P2: article, boxes, day-by-day strip, exercises 11–28 all fit; footer
  clear.
- P3: article + TO-FILL marker (inherited), Slayer photo + Korean
  caption, exercises 29–46 all fit; footer clear.
- P4: article, day-by-day table, PT production note, exercises 47–64 all
  fit; footer clear.
- P5: article, plan/numbers boxes, library photo + Korean caption,
  exercises 65–82 all fit; footer clear.
- P6: article, timeline box, 50.4%/49.6% chart bars in correct
  proportion, exercises 83–100 all fit; footer clear.
- P7: A2/B1/B2 columns each with its Korean explanation directly under
  its PT text and its exercises in-column (101–112); Santa image +
  Korean caption; ERROS COMUNS / A PALAVRA / CARTAS DOS LEITORES in the
  right rail; 8 FRASES DA SEMANA quotes with correct page refs;
  A PRÓXIMA SEMANA (VOL.9) bar; footer clear.
- P8: exercises 113–150, model text, Copacabana photo + Korean caption,
  answers 1–150 in 3 columns with `— 제 N 면 —` separators, last answer
  (150) well above the footer; footer clear. Q150 crop-viewed at 2×:
  `150. ✓ 아래 모범 글 (100단어)`.

## Observations (not issues)

1. P1 gloss word `bolão` appears only in the P1 gloss strip itself, never
   in an article or exercise (its pair `quina` is exercised in P8 Q123).
   Core content verbatim — identical in the FINAL core (round 3,
   0 issues) and in pt-en — and the Korean gloss (`함께 거는 내기`) is
   correct. The fan-out cannot change core content; recorded for the
   coordinator, not counted as a defect.
2. Q112's Korean note says `«quando» + 미래형은 접속법 …` ("future tense"
   where Q109–111 say `미래 접속법`, future subjunctive). The note still
   states the subjunctive is required and the B2 column explains
   `futuro do subjuntivo`; wording is loose, not wrong. Not counted.
3. P7 B2 example `«Se o Palmeiras ganhar a Copa, é o quinto título.»`
   is a hypothetical illustration of the futuro do subjuntivo; Palmeiras
   has already won the Copa this season, so the condition is
   counterfactual as a real-world statement. It is core content verbatim
   (FINAL core, round 3, 0 issues) and the fan-out cannot change it;
   recorded, not counted.

## Verdict

**Verdict: FINAL — 0 issues.**
