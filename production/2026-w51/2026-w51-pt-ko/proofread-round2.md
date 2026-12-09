# Proofread — round 2 (independent) — 2026-w51-pt-ko

Reader: independent round-2 proofreader (not the builder). Date: 2026-12-08.
Scope: full independent re-run of every gate + full read of the exported text
(`2026-w51-pt-ko.text.md`, 150 exercises + answers) + visual read of all 8
rendered cards (`cards/p1–p8*.png`). SOP §8, one full round from scratch;
builder's self-round conclusions were not relied on.

## 0. SHAs verified (before any other work)

| File | sha256 | Bytes | Match |
|---|---|---|---|
| `Lucerna-VOL8.pdf` (print) | `2f4bc6e00dd94ff46399c7c3af386315b7bb46ed05ea7175a78d049995fc551d` | 13,151,765 | ✓ as assigned |
| `Lucerna-VOL8.web.pdf` (web) | `b796f4620fdb16b5fec83484db19abbb79ac6fc7711b0635816f77c498698631` | 1,308,710 | ✓ as assigned |
| `2026-w51-pt-ko.text.md` | `cac8981cf263205b50a6787b87ac8d9f150474e65e0752e8d280fc9d6f7c8e9d` | 52,848 | ✓ as assigned |
| `ABSTRACT.txt` | `b9be4fcfa2da951f0173eef92f80218913e4dacb9316babefb86643d55381fec` | 403 | ✓ as assigned |

## 1. Core baseline (task point 1)

- On-disk core P8 SVG is the restored one: sha256
  `aba91276bff825bb831611f54aad4929fd25d943b347f75c31d325ea6ffaa985`,
  exactly the core KIT §4 hash; all 8 core SVGs match the KIT hashes.
- `freeze.py baseline` on core-pt (independent re-run): **8/8 SVGs
  byte-identical**, including p8 `aba91276…`. No workaround was needed;
  the p8 compare below ran directly against the restored on-disk core P8.
- `freeze.py baseline` on this edition (independent re-run): **8/8 SVGs
  byte-identical** (repointed files: dump_reg.py only).

## 2. Freeze diff core-vs-edition (adjudicated per item)

- `freeze.py diff` (against restored core SVGs): added CJK **3,540** chars
  (all Korean explanation layer); added Latin **283** strings — all
  adjudicated legitimate: Portuguese headwords quoted inside Korean
  glosses/notes (e.g. `a estreia = `, `quina — `, `«quando», «se», «quem» `,
  `«Merry Old Santa Claus», 1881`), furniture fragments (`VOL.8`, `VOL.9`,
  `VOL.7`), and P8 answer keys with Korean notes.
- Removed strings (449 total: P1 22, P2 23, P3 29, P4 24, P5 25, P6 18,
  P7 33, P8 205): every one is PT explanation-layer text — furniture
  (`SEMANÁRIO PORTUGUÊS VOL.8`, `Página N de 8`, `EXPLICAÇÕES EM
  PORTUGUÊS`), instruction lines (`Complete`, `Ligue a palavra à
  definição`, `Use as palavras do quadro`), PT gloss definitions, PT
  captions, PT P7 explanations, PT P8 answer notes (replaced 1:1 by Korean
  notes, keys preserved — see §3). **No article text removed.**
- U+3000 standalone nodes removed 3–6/page are run-merging only (U+3000
  chars in SVGs: core 73 vs edition 74, all present).

## 3. P8 note set (equality)

- `p8.py compare` core-p8 vs edition-p8 (restored core, direct):
  **CLEAN**, core 150 noted, edition 150 noted, missing=[], extra_count=0,
  keydiff=**[150]** only. Q150's printed entry is `Texto modelo abaixo`
  (the open-question note, by design — same as the core and pt-en); the
  single `✓` in the P8 SVG is the legend line (`✓ 표시는 열린 문제입니다`),
  exactly as in the core (core also has exactly one `✓`).
- Independent `p8.py extract` on the edition P8: noted set 150/150.
- Registry (re-dumped independently, two separate processes): 150 entries;
  **key mismatches vs core: []** (page/level/key identical for all 150);
  all 150 edition notes contain Hangul; no core note contains Hangul.
  Types (Korean names): 문장 완성 74, 객관식 49, 단어 연결하기 12,
  문장 만들기 7, 참/거짓 3, 다시 쓰기 4, 글쓰기 1.

## 4. Token-aware key-in-article (own script, body only, answers excluded)

Script: `scratch-proof-pt-ko-r2-dec08/key_in_article.py`.
Corpus = text before `## Answers` (articles, boxes, captions, gloss lines,
exercise stems); answers region excluded. Numeric keys checked exactly
(not skipped).

- Fill-in / rewrite / sentence keys (74 + 4 + 7): **0 failures**. All key
  tokens grounded in the body, including every numeric key: 16, 17, 18, 6,
  2, 82 (Q1–6), 18, 7,5, 691, 34 (Q21–24), mais/menos (Q56–59).
  Verb-form keys are grounded via the verb stem/infinitive (e.g. Q40
  `anunciaram` ← `anunciar`; Q76–78 `sairá/sairão` ← `sair`, whose present
  `sai/saem` is in the P5 article; Q18 `recebemos` ← `receber`).
- MC / True-False (52) + match words (12): correct-option content tokens
  checked against article prose with stems removed: **0 gaps in 64**.
  (Q128 `desenhista` passes on the 4-char stem `dese`; adjudicated below —
  it is correct general knowledge: Thomas Nast was a cartoonist; the
  distractors `jogador/compositor` are absurd. Not a defect.)
- Model text Q150: 101 whitespace tokens minus the standalone `—` = **100
  words** (program convention, same as the core KIT); content matches the
  week's facts (final, Unesp result, Avengers/Dune, 13th salary, Advent
  candle, Christmas wishes).

## 5. Geometric gates (real runs, no --selftest)

- `occlusion_audit.py` on edition `svg/`: selftest OK (all 6 planted
  classes fired), **0 flags**.
- `boxtitle_check.py`: 20 titles, 467 body lines, **0 DEFECT, 0 OBSERVE,
  0 marginal**.
- `spill_sweep.py`: 31 boxes, 94 candidates, **0 SPILL, 94 OBSERVE** (all
  candidates are adjacent-but-not-same-flow neighbours: headers, section
  titles, adjacent columns — same adjudication as the builder).
- P8 true last baseline (not the flow cursor): SVG max non-footer text y
  **2537.09** (PDF span origin **1902.82 pt**), 22.9 units inside the 2560
  guide; footer at SVG 2624 / PDF 1968.0. P8 min font **10.125 pt** (same
  as the core; above the §1.1 concession floor 9.75 pt).
- P1 quiz flow ends 2559/2560 and P4 main flow 1069/1080: visually
  confirmed clean on the cards (all 4 quiz items fit, footer clear; P4
  article complete, no clipping).

## 6. D2 junctions (task point 2)

- The edition's `svglib.py` carries the plain-D2 block (trailing-space
  runs advance by unkerned per-char width sum), code-identical in logic to
  core-ko's D2 fix (only the comment header differs — it notes the port
  path via the pt-de fan-out). D2b was not applied.
- Independent re-measurement on the final render cards (own copy of the
  measurement script in my scratch): **164 junctions, 0 at ≤1 px,
  0 unmeasured; min gap 4 px** (p8 `«Pai Natal», ` → `브라질에서는`),
  distribution 4–28 px. Plain D2 is effective on this edition's cards.

## 7. Text layer + abstract

- `pdftotext` print vs web: **byte-identical, 51,314 bytes** (raw and
  `-layout`). Both PDFs 8 pages, 1462.5 × 2025 pts.
- `ABSTRACT.txt`: in place — Korean, **1 line, 0 ASCII double quotes**;
  masthead name, target-language name, A2–B2, 150 exercises; topics all
  from this issue (Avengers/Dune, 13th salary, Mega da Virada, Palmeiras
  penta, Fuvest 2nd phase, covid rising); week dates 14–20 December 2026
  correct.

## 8. Full read (content, facts, answers)

- Read the full exported text P1–P8 + all 150 answers in order.
- **Dates/weekdays** verified with `date -d` (America/Sao_Paulo): Dec 3
  Thu, Dec 4 Fri, Dec 5 Sat, Dec 6 Sun, Dec 7 Mon, Dec 9 Wed, Dec 12 Sat,
  Dec 13 Sun, Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri,
  Dec 19 Sat, Dec 20 Sun, Dec 21 Mon, Dec 25 Fri, Dec 26 Sat, Dec 31 Thu,
  Jan 1 2027 Fri, Jan 24 2027 Sun, Nov 21 2026 Sat — every weekday named
  in the text matches.
- **Counts**: exercises 150, continuous 1–150, by page 10/18/18/18/18/18/
  12/38; A2 48 / B1 71 / B2 31; model text 100 words (see §4). NESTA EDIÇÃO
  page refs and levels match the actual pages.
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
  dezembro]` is verbatim core text (same wording in the core export,
  only wrapped across lines there). Not a defect.
- Q39/Q111/Q112: verified in the read (Q39 `palco`, Q111 `tiver`,
  Q112 `estrear` — all correct); no issue applies to this edition.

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
  `150. Texto modelo abaixo — 아래 모범 글 (100단어)`.

## Observations (not issues)

1. P1 gloss word `bolão` appears only in the P1 gloss strip itself, never
   in an article or exercise (its pair `quina` is exercised in P8 Q123).
   This is core content verbatim — identical in the FINAL core (round 3,
   0 issues) and in pt-en — and the Korean gloss (`함께 거는 내기`) is
   correct. The P1 strip is the issue's topic-vocabulary list for the
   Mega da Virada (group betting is a standard Mega concept). The fan-out
   cannot change core content; recorded here for the coordinator, not
   counted as a defect.
2. Q112's Korean note says `«quando» + 미래형은 접속법 …` ("future tense"
   where Q109–111 say `미래 접속법`, future subjunctive). The note still
   states the subjunctive is required and the B2 column explains
   `futuro do subjuntivo`; wording is loose, not wrong. Not counted.
3. Incident during this round (own error, repaired and verified): my
   registry-dump script ran the edition's and core's content modules in
   one process, so `bslib4.REG` accumulated to 300 and the run re-saved
   all 16 SVGs — the core's 8 SVGs were overwritten (incl. p8 with a
   300-answer overflowed layout). I restored the core's 8 SVGs from my
   scratch `freeze-core/build-copy/svg/` (byte-identical reproductions
   made before the incident) and verified: all 8 hashes exactly equal the
   core KIT §4 hashes (p8 `aba91276…`), core `freeze.py baseline` re-run
   8/8, `p8.py compare` re-run CLEAN. The edition's 8 SVGs were
   re-rendered byte-identical (hashes unchanged) and the 4 deliverable
   SHAs in §0 were re-verified after everything. No content was lost;
   only the 16 SVG files were touched (mtime only for the edition's).
   Lesson: never run two editions' content modules in one process;
   registry dumps must run in separate processes (the corrected
   two-process dump is in my scratch as `dump_one.py`).

## Verdict

**Verdict: FINAL — 0 issues.**
