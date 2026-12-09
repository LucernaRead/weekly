# WEEKLY KIT — 2026-w51-pt-en (fan-out from core-pt, VOL.8), issue week 2026-12-14 – 2026-12-20

**Status:** built, rendered (build 2), all gates green; self-proofread round 1
CLEAN after fixes F1 + F2 (see `proofread-round1-self.md`); **not final** — an
independent proofreading round follows. No commit, no push, no publish
(per brief; parent handles those).

Fan-out of core-pt (round-3 FINAL, 2026-12-07). Only the explanation layer
was translated to English; all Portuguese target content (articles,
headlines, stems, keys, facts, captions, model text) is byte-identical to
the core — registry keys 150/150 match core, zero key changes. Full change
record: `FIX-LOG.md` (F1: Q150 keys-flow branch; F2: text.md Q150 export
branch). Build 1 was superseded by F1/F2; all measurements below are
build 2 (final).

Core reference (re-verified read-only 2026-12-08): print PDF
`A-Lucerna-VOL8.pdf` 9,428,192 B, sha256
`92d1c24bf0577ec7e20f0427b5ccf8bac417ce79e120183c19bca7731c7ebb69`; web PDF
`2026-w51-pt-pt.web.pdf` 935,690 B, sha256
`eb48e43608a34ddeda5d843154f65fb8f633c54b34756c7f4d8176106e12d0e5`
(49,551 text bytes); `.text.md` 48,277 B, sha256
`9b5d1ff2ee037c1a3a02d5d4a6afb342af17c650a590a3e2ccd14bc776cd9c7e`;
`ABSTRACT.txt` 418 B, sha256
`5ae24b740e552644aa8148d7cb052c8bbf168fc76270f8db1f267595c905b855`.

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green `#37402f`,
  olive `#46581f`, goose-yellow `#f6e08e`; Newsreader (Latin) + Noto Serif
  (Portuguese); no gold / red-brown / near-black.
- Masthead: `A Lucerna` (UnifrakturMaguntia; Portuguese feminine article,
  SOP §1). Head line: `VOL. 8　EIGHTH EDITION` /
  `EVERY WEEK IN PORTUGUESE　PORTUGUESE TEXT, ENGLISH EXPLANATIONS` /
  `PORTUGUESE WEEKLY　VOL.8　THE CINEMA　THE 13TH SALARY　THE MEGA DA VIRADA`.
  Sub line: `PORTUGUESE TEXT　ENGLISH EXPLANATIONS — THE EDITION FOR
  ENGLISH-SPEAKING READERS`. Foot line: `A Lucerna　PORTUGUESE WEEKLY VOL.8
  Portuguese text　English explanations`; page line: `Page {n} of {total}`.
- 8-page ladder (§4): P1 capa / P2 vida / P3 cultura / P4 esporte /
  P5 jovens / P6 aprofundamento / P7 língua / P8 avaliação e respostas.
  Same as core.
- 150 exercises, unified continuous numbering, P8 answers generated from
  the registry (§5). P8 writing key prints as `150. ✓ …` by design
  (header: `The ✓ marks the open question.`).
- Images: Public Domain / CC0 only (§6), same files as core (see
  core `WEEKLY-KIT.md` §7 for credits/md5).
- Print PDF: CairoSVG full render. Web PDF: `tools/webpdf.py`, text layer
  present and byte-identical to print. No slimming applied (raw renders
  kept as shipped).

## Contents (same as core-pt; English is the explanation layer only)

- **P1 capa (A2, 10 ex.)** — Lead «Dois gigantes do cinema em dois dias»
  («Dunesday»: «Vingadores: Doutor Destino» Wed 16/12, pre-screenings
  from 15/12; «Duna: Parte Três» Thu 17/12; 2nd instalment of the 13th
  Fri 18/12, legal deadline 20/12 falls on a Sunday; Mega da Virada
  exclusive sales from Wed 16/12, prize over R$ 1 billion, draw 11h Fri
  1 Jan 2027, Espaço da Sorte, São Paulo — date changed for the first
  time). Boxes: A SEMANA, DIA A DIA (Mon 14–Sun 20) · NESTA EDIÇÃO
  (P2–P8 with levels) · A PALAVRA DA SEMANA «a estreia» · A SEMANA EM
  NÚMEROS (2 films · R$ 1 billion · 18 · 2 a 1) · AGORA VOCÊ (ex. 1–6) ·
  A SEMANA EM DOIS TEMPOS (Wed 16 / Thu 17) · EM POUCAS PALAVRAS
  (O DUNESDAY · O 13º · A MEGA DA VIRADA) · QUIZ RELÂMPAGO (ex. 7–10).
  Photo: old cinema hall, Washoe Theater, Montana, USA (HABS, public
  domain).
- **P2 vida (A2, 18 ex.)** — «O dinheiro de dezembro: o 13º e o Bolsa
  Família» — 2nd instalment of the 13th by Fri 18/12; 1st instalment
  30/11; INSS (7.5–14%) + income-tax deductions on the 2nd instalment;
  2026 news: 13th up to R$ 5k/month, as a rule, no income-tax withholding;
  retirees paid early (Apr–Jun). December Bolsa Família unified: everyone
  from 10/12, no NIS wait; minimum R$ 691 per family. Portugal counterpoint:
  cod +34% in a year, 16-item Christmas basket € 60.22 (Deco Proteste
  record), cod € 22.42/kg. Boxes: A SEMANA DO DINHEIRO, DIA A DIA
  (WED 16 · FRI 18 · SAT 19 · SUN 20) · VOCÊ SABIA? · E VOCÊ? · COMPRAR
  EM DEZEMBRO? · PARA NÃO ERRAR · Note (parcela · desconto · antecipar ·
  unificar · cesta).
- **P3 cultura (A2→B1, 18 ex.)** — «Sandy & Junior voltam — e o Natal
  acende» — residency «Nada É Por Acaso», 20 years after the duo ended
  (2007), 8 years after the «Nossa História» tour (2019): 6 nights at
  Nubank Parque (1, 3, 9, 11, 23, 25 July 2027) + 6 extra dates; 363k
  people in the virtual queue; pre-sale sold out in under two hours.
  Prêmio Multishow 2026 (Wed 9/12, Farmasi Arena, Rio; Anitta leads with
  10 nominations) — **[TO-FILL: winners, ceremony 9 December, after
  press time]** (§10). São Paulo shows: Slayer Thu 17/12; Roberto Carlos
  Fri 18/12; Lionel Richie Sat 19/12 + Sun 20/12; «Natal das Estrelas»
  Salvador (19–20/12). Advent: 4th candle (purple) Sun 20/12; summer
  starts Mon 21/12, 17h50; Christmas Fri 25/12. «Sócrates Brasileiro»
  (Walter Salles doc series, 5 eps, Globoplay, Fri 4/12). Encontro de
  Natal: Sat 26/12, Palco Rio, Copacabana. Photo: Roberto Carlos live in
  Budapest, 2021 (Ruda Jesień, CC0).
- **P4 esporte (B1, 18 ex.)** — «O Palmeiras é penta — e a temporada
  acabou» — Copa do Brasil final, single match, Sun 6/12, Mané
  Garrincha, Brasília: Palmeiras 2 × 1 Grêmio; first single-match final
  in 38 editions; 5th Palmeiras title (1998, 2012, 2015, 2020).
  Brasileirão: Flamengo champions, 82 pts (decided 21/11); Palmeiras 2nd,
  75 pts; Botafogo + Internacional relegated; Grêmio saved; Pedro top
  scorer, 21 goals. Portugal: Braga won by the minimum; Porto 2 × 2
  Santa Clara; Benfica 4 × 0 Nacional; Portugal women's team missed the
  2027 World Cup (lost to Iceland). Supercopa 2027: Sun 24 Jan 2027,
  Flamengo × Palmeiras. Press-time note: «esta edição fechou em 7 de
  dezembro».
- **P5 jovens (B1, 18 ex.)** — «Fuvest: a redação foi sobre a
  mortalidade — e agora, a espera» — 2nd phase Sun 6/12 + Mon 7/12;
  ~31.7k called for 8,147 USP places; 6.5% absence day 1; 1st call
  26 Jan 2027. Essay: «O ser humano é mortal, mas suas criações, nem
  sempre» or 1st-person narrative of G.H. (Clarice Lispector). Unesp:
  2nd phase Sun 13 + Mon 14/12; 65,706 candidates for 5,850 places;
  Medicine 90 → 105 places. Enem re-sit Tue 15 + Wed 16/12 (approved
  requests only). Primavera Sound São Paulo (5–6/12); Ed Sheeran two
  shows; Djavan packed Pacaembu (12–13/12, 50 years). Photo: students
  in a library (Gary Todd, CC0).
- **P6 aprofundamento (B2, 18 ex.)** — «A covid volta a subir — e a
  vacina volta à conversa» — InfoGripe/Fiocruz bulletin Thu 3/12: severe
  SRAG admissions from covid rising in ten states + DF; lineage PJ.2.1,
  WHO-monitored since 19/11; low booster uptake among the elderly. Last
  four weeks: covid = **50.4%** of SRAG deaths with identified virus;
  8,193 SRAG deaths in Brazil in 2026. Health Ministry WhatsApp
  vaccination push; booster before the holidays, for the elderly. Chart:
  A COVID NAS MORTES POR SRAG — Covid-19 50.4% × other viruses 49.6%.
- **P7 língua (A2/B1/B2, 12 ex.)** — A2 «O NATAL E AS DATAS» («em» with
  the date; Papai Noel × Pai Natal; ceia × Consoada) · B1 «O PRETÉRITO
  PERFEITO» (final at Mané Garrincha: venceu, marcou, descontou) ·
  B2 «O FUTURO DO SUBJUNTIVO» (after «quando», «se», «quem»: chegar,
  ganhar, for, tiver; crase marks the hour). ERROS COMUNS (4 items) ·
  A PALAVRA «a estreia» · CARTAS DOS LEITORES (editor's example +
  disclosure: no real letters arrived; promise carries to VOL.9) ·
  FRASES DA SEMANA (8 quotes from this issue, with source page) ·
  A PRÓXIMA SEMANA (VOL.9). Photo: «Merry Old Santa Claus», Thomas
  Nast, 1881 (public domain).
- **P8 avaliação + respostas (38 ex.)** — A COMPLETE AS FRASES (113–120)
  · B PERGUNTAS GERAIS (121–124) · C LEIA E RESPONDA (125–132, Rafael
  text) · D CONSTRUA AS FRASES (133–136) · E REESCREVA (137–140) ·
  F AS PALAVRAS DA SEMANA (141–144) · G NO CINEMA (145–149) ·
  H ESCREVA VOCÊ (150, Christmas card, 80–100 words; model text 100
  words). RESPOSTAS: all 150, by page, each with a short English note;
  ✓ marks the open question (150). Photo: Copacabana, Rio, 1927–1933
  (Instituto Moreira Salles, public domain).

## Translation scope (what is English, what stays Portuguese)

- English: all glosses (`Note — ` prefix / `— ` headword glosses),
  exercise instructions and section-head glosses, type names
  (Sentence completion / Multiple choice / Vocabulary matching /
  Sentence building / True or false / Sentence transformation / Writing),
  instr labels (Fill in / Build the sentence / Rewrite / Write / Answer /
  Match word to definition), box-title glosses, P7 teaching-paragraph
  translations, reader-letter disclosures, error-clinic notes, the
  'And you?' prompts, answer-key notes, foot/page lines, masthead
  furniture, ABSTRACT.txt.
- Portuguese (byte-identical to core): articles, headlines, stems, keys
  (150/150 match core), facts, captions (English caption translations
  added alongside — see below), P7 teaching paragraphs, example letter,
  model text, TO-FILL placeholder, section heads, box titles' Portuguese
  part, date-strip labels.
- Photo captions: English translations added (P1 Washoe Theater, P3
  Roberto Carlos concert, P5 library, P7 Thomas Nast, P8 Copacabana).
- Map: 207 entries (`scratch-fanout-pt-en-dec08/map.json`); sources
  restored from core-pt, map regenerated and re-applied for the F1
  rebuild (build 2). Export script carries the F2 open-question branch.

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-pt-en`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-pt-en-dec08`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Render lock: `/home/hatch/workspace/weekly-git/tools/render.lock.d`
(waiter protocol in `<scratch>/render_driver.sh`: 5-s foreground poll,
atomic noclobber claim, release only own lock; never run run.py while
holding the lock).

```
# build 2 (final; build 1 superseded by F1/F2, see FIX-LOG.md)
./venv/bin/python run.py > <scratch>/run2.log 2>&1
./venv/bin/python dump_reg.py > <scratch>/dump-reg2.log 2>&1
./venv/bin/python <scratch>/export_text_fanout.py   # -> 2026-w51-pt-en.text.md
# render (lock-gated; <scratch>/render_driver.sh, 360x5s poll)
sh <scratch>/render_driver.sh
# gates (from weekly-git/tools/)
./venv/bin/python freeze.py baseline --build <edition> --core-svg <edition>/svg --out <scratch>/freeze3
./venv/bin/python freeze.py diff --core-svg <scratch>/freeze-core/build-copy/svg \
  --edition-svg <edition>/svg/ --json <scratch>/freeze-diff-build2.json
./venv/bin/python p8.py extract --p8 <edition>/svg/p8-avaliacao.svg --total 150
./venv/bin/python p8.py compare --core-p8 <scratch>/freeze-core/build-copy/svg/p8-avaliacao.svg \
  --edition-p8 <edition>/svg/p8-avaliacao.svg --total 150
./venv/bin/python occlusion_audit.py <edition>/svg/ --core <scratch>/freeze-core/build-copy/svg
./venv/bin/python boxtitle_check.py <edition> --json-dir <scratch>
./venv/bin/python spill_sweep.py <edition> --json-dir <scratch>
./venv/bin/python <scratch>/three_way_check.py
```

Note: `core-pt/svg/` on disk is a stale standalone-run artifact (P8 sha
`2e39c005…`, keys 1–38); the true build-2 core SVGs are reproduced by
`run.py` in `<scratch>/freeze-core/build-copy/svg/` (P8 sha `aba91276…`).
All core comparisons above use `freeze-core/build-copy/svg` as the
reference — re-verified against the shipped (restored) core dir after
flag #3: shipped core p1–p8 all match the rebuild 8/8, and the diff
re-run against the shipped core reproduces the same numbers.

## Measurements

- Print PDF: `Lucerna-VOL8.pdf` · **9,428,613 B** · 8 pp · 1462.5×2025 pt ·
  sha256 `277b4c517983001e2ece72ec2706313044a07fc59219c81dd8e4300781b58a53` ·
  render 2026-12-08 23:41 UTC (build 2; build-1 print was 9,428,447 B,
  sha differs — Q150 line only).
- Web PDF: `Lucerna-VOL8.web.pdf` · **936,139 B** (< 7 MB) · 8 pp ·
  **48,079 bytes of text** · sha256
  `ec0c56c0314aeb9bc4c60cc182684fdb9dd9ec1054400865ba241ffa13fca076` ·
  render 2026-12-08 23:41 UTC (build-1 web was 935,823 B, 48,099 text
  bytes).
- Text layer: print vs web `pdftotext` 102,445 bytes each; diff 0 bytes
  (plain and `-layout`).
- text.md: **51,134 B**, 1,335 lines, 150 items,
  sha256 `41e1b6a369b9f2cb0ba9039ad5c55d06d68c45a3d076ab1805757fcbd97b4620`
  (build 1 was 51,169 B — F2 changed line 1333 only).
- ABSTRACT.txt: 297 B (English, single line, no ASCII double quotes),
  sha256 `0f6cb04de4cc20633f524635c6724d074a55de799670d12a857f0db900a2abb5`
  (unchanged from build 1).
- Registry: TOTAL 150; by level A2 48 / B1 71 / B2 31;
  by page 10/18/18/18/18/18/12/38;
  by type Sentence completion 74, Multiple choice 49,
  Vocabulary matching 12, Sentence building 7, True or false 3,
  Sentence transformation 4, Writing 1; model words 100.
- Flow ends (build 2): P1 headline 1672/1828, P1 tv 2184/2300,
  P1 quiz 2559/2560; P2 feature 1469/1540, P2 col3 883.0, P2 ex 2338/2580;
  P3 feature 1507/1560, P3 col3 927.5, P3 ex 2467/2580; P4 feature 1069/1080,
  P4 col3 848.5, P4 ex 2457/2580; P5 feature 938/1560, P5 col3 1171.0,
  P5 ex 1794/2580; P6 feature 959/1520, P6 col3 1066.0, P6 ex 2445/2580;
  P7 a2 1220, b1 1184, b2 1246 (bottom 1560); P7 col3 1663.89,
  P7 image ends ~1659.5; P8 ex 949/1252, P8 image ends ~1243.25,
  P8 keys 2299/2560. Zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE.
- P8 answer min font **10.125 pt** (PyMuPDF, fresh print PDF; floor
  9.75 pt; = core's 10.125 pt). Whole-doc min font 10.125 pt.
- P8 true last baseline: PDF max span origin y=1968.00 pt (page height
  2025 pt); SVG max text-node y=2624.0 (viewBox 2700) — the footer line
  (`Portuguese text`, `English explanations`, `Page 8 of 8`).
- Render (build 2): lock waiter protocol; driver6 started 23:35:19Z
  (1,187 MB free), claimed the lock at attempt 53, 23:39:46Z,
  render.py exit 0 at 23:41:00Z, webpdf.py exit 0 at 23:41:38Z
  (48,079 text bytes), lock released by owner. (Build-1 driver history:
  drivers 1–4 aborted/killed by queue + two runtime restarts; driver5
  completed the build-1 render 23:16:32–23:18:57Z.)

## Proofread record

- Self-proofread round 1 (builder, 2026-12-08,
  `proofread-round1-self.md`): full read of the 1,335-line text export +
  all 8 cards viewed + all gates. Found and fixed via coordinator flags:
  F1 (Q150 keys-flow branch) and F2 (text.md Q150 export branch).
  Conclusion CLEAN. **Not FINAL** — independent proofreading follows.
- Inherited from core (not changed, for the independent reader):
  P7 A2 column repeats the «em»-with-date point twice (deliberate
  recapitulation, noted in core round 3); P3 «PALAVRAS DA MÚSICA» and
  «Nota» boxes use «·» as list separator (established glossary-box
  style, noted in core round 2); the Multishow TO-FILL (§10); Q56–59
  comparatives compare goals to points (number-only practice, as core).

## Gate results (final build = build 2)

- `run.py`: rc 0, zero warnings, TOTAL 150; by level A2 48 / B1 71 /
  B2 31; by page 10/18/18/18/18/18/12/38; by type
  Sentence completion 74 / Multiple choice 49 / Vocabulary matching 12 /
  Sentence building 7 / True or false 3 / Sentence transformation 4 /
  Writing 1; model words 100. Zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE. P8-keys ended col 3 y=2299 (bottom 2560).
- `freeze.py baseline`: **8/8 SVGs byte-identical** (fresh out `freeze3`;
  p1–p7 hashes identical to build 1, only p8 changed:
  `ae5c7f49…` → `cf801b2a…`).
- `p8.py extract`: noted set **150 of 150**. `compare`: **CLEAN**
  (missing=[], extra=0, keydiff=[]; core-rebuild reference; build 1 was
  keydiff=[150] — the F1 bug).
- `freeze.py diff` (core-rebuild vs edition): added CJK = 1 × U+3000
  only (a lone U+3000 element in the P1 masthead line — same benign
  artifact as pt-de); p1 +29/−27, p2 +31/−30, p3 +37/−38, p4 +29/−30,
  p5 +36/−35, p6 +22/−23, p7 +39/−39, p8 +182/−196. Every added string
  eyeballed from the diff JSON: all English explanation-layer strings;
  every removed string its PT original. No article text changed.
  Re-run against the shipped (restored) core dir after flag #3 gives
  identical numbers.
- `occlusion_audit.py`: **0 flags** (selftest OK, 6 classes fired;
  core: 0 flags; NEW vs core: 0).
- `boxtitle_check.py`: **0 DEFECT**, 0 OBSERVE, 0 marginal
  (20 titles, 227 body lines).
- `spill_sweep.py`: **0 SPILL**, 69 OBSERVE (all below-threshold
  candidates, same class as core's; none is a spill).
- Three-way check (`three_way_check.py`): (a) registry keys vs core
  **150/150**; (b) printed keys **150/150** (Q150 prints `✓` by design);
  (c) key-in-article (first word, 64 checked) 0 missing.
- Leakage scan: TO-FILL appears once (P3 Multishow, §10, carried from
  core); TODO / FIXME / 2026-w50 / VOL.6: 0 in text.md and in SVG text.
  VOL.7 appears once, legitimate (P7 reader-letters disclosure: "the best
  texts from VOL.7 did not arrive before press time" — core content).
  `W50`/`W49` hits in the SVGs (18/11) are only random substrings inside
  the base64-embedded image data — the core SVGs carry the identical
  counts (18/11), so they are not readable text and not leakage.
- Text export: 1,335 lines; 0 U+FFFD; build-2 diff vs build-1 is exactly
  line 1333 (F2).
- Visual: all 8 cards viewed after the build-1 render; P8 re-viewed in
  full after the build-2 render (Q150 verified `150. ✓ Model text below
  (100 words)`). No defects.

## TO-FILL (carried from core)

1. **Prêmio Multishow 2026 winners** — ceremony Wed 9 December, after
   the 7 December press time (and after this 8 December build). The
   printed text carries the honest placeholder `[TO-FILL: vencedores
   do Prêmio Multishow 2026, 9 de dezembro]` in place of the winners'
   list. Fill at closing review with the official winners (ceremony is
   after press time; cannot be closed before). Same class as ko-en's
   relegation-playoff TO-FILL.

## Files

- `2026-w51-pt-en.text.md` (51,134 B, 1,335 lines)
- `Lucerna-VOL8.pdf` (print)
- `Lucerna-VOL8.web.pdf` (web, text layer)
- `ABSTRACT.txt` (English, 297 B)
- `WEEKLY-KIT.md` (this file)
- `FIX-LOG.md` (F1, F2, rsync incident, core-p8 flag #3 note)
- `proofread-round1-self.md` (builder self-check, NOT FINAL)
- `svg/` (8 pages), `cards/` (8 PNGs), `content*.py`, `bslib4.py`,
  `svglib.py`, `run.py`, `render.py`, `dump_reg.py`, `gates_core.py`
- Scratch (not in repo): `scratch-fanout-pt-en-dec08/` — map.json (207
  entries), apply/gen-map scripts, build logs 1–2, freeze/p8/occlusion/
  boxtitle/spill/three-way logs (build 1 + build 2), render drivers 1–6,
  freeze-core rebuild SVGs, text-md build-1 backup.
