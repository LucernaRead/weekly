# WEEKLY KIT — 2026-w51-pt-it (fan-out from core-pt, VOL.8), issue week 2026-12-14 – 2026-12-20

**Status:** built, rendered, all gates green; self-proofread round 1 CLEAN
after fix F1 (see `proofread-round1-self.md`); **not final** — an
independent proofreading round follows. No commit, no push, no publish
(per brief; parent handles those).

Fan-out of core-pt (round-3 FINAL, 2026-12-07). Only the explanation layer
was translated to Italian; all Portuguese target content (articles,
headlines, stems, keys, facts, captions, model text) is byte-identical to
the core — registry keys 150/150 match core, zero key changes. Full change
record: `FIX-LOG.md` (F1: P8 match-set instruction overflow).

## ⚠ Anomaly — stale shipped core p8 SVG (core-pt NOT modified; coordinator decision needed)

- `freeze.py baseline` gave **7/8**: p1–p7 byte-identical, but the shipped
  `core-pt/svg/p8-avaliacao.svg` (sha `2e39c0054b2ecf68434b008ad73233b0e45
  259acec69d0782030ae428b54aee4`, mtime 2026-12-07 15:18:02 UTC,
  582,385 B) differs from a fresh core rebuild (sha `aba91276bff825bb…`,
  605,203 B — exactly the sha recorded in core KIT §4).
- Difference: the shipped p8 numbers the P8 exercise stems **1.–38.**,
  the rebuild numbers them **113.–150.** (the answers section is
  identical in both). The shipped file was evidently rewritten at 15:18
  by a standalone `content8.py` run after the 15:00–15:03 fix render;
  pt-de's `freeze-true.log` (2026-12-08) still showed core p8 =
  `aba91276…` 8/8, so the change happened between pt-de's run and mine.
- Core print PDF verified correct via `pdftotext` p.8: stems numbered
  113–150 (each twice: stem + answer). Core sources + PDFs are correct
  and FINAL; only the shipped intermediate SVG file is stale.
- Decision taken: proceed using the freeze-rebuilt core p8
  (KIT-matching) as the gate reference for p8 compare / freeze diff;
  also ran freeze diff vs shipped core for the record
  (`freeze-diff-shipped.log`: p8 +222/−105 vs +179/−194 — the delta is
  exactly the stem-numbering artifact). **Did NOT touch core-pt.**
  Coordinator must decide whether to restore the shipped core p8 from
  the rebuild.

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green `#37402f`,
  olive `#46581f`, goose-yellow `#f6e08e`; Newsreader (Latin) + Noto Serif
  (Portuguese); no gold / red-brown / near-black.
- Masthead: `A Lucerna` (UnifrakturMaguntia; Portuguese feminine article,
  SOP §1). Head line: `VOL. 8　OTTAVA EDIZIONE` /
  `OGNI SETTIMANA IN PORTOGHESE　TESTI E SPIEGAZIONI IN ITALIANO` /
  `SETTIMANALE PORTOGHESE　VOL.8　IL CINEMA　LA TREDICESIMA　LA MEGA DA
  VIRADA`. Foot line: `A Lucerna　SETTIMANALE PORTOGHESE VOL.8　TESTI IN
  PORTOGHESE　SPIEGAZIONI IN ITALIANO`; page line: `Pagina {n} di 8`.
- 8-page ladder (§4): P1 capa / P2 vida / P3 cultura / P4 esporte /
  P5 jovens / P6 aprofundamento / P7 língua / P8 avaliação e respostas.
  Same as core.
- 150 exercises, unified continuous numbering, P8 answers generated from
  the registry (§5). P8 writing key prints as `150. ✓ …` by design
  (header: `Il ✓ segna la domanda aperta.`).
- Images: Public Domain / CC0 only (§6), same files as core (see
  core `WEEKLY-KIT.md` §7 for credits/md5).
- Print PDF: CairoSVG full render. Web PDF: `tools/webpdf.py`, text layer
  present and byte-identical to print. No slimming applied (raw renders
  kept as shipped).

## Contents (same as core-pt; Italian is the explanation layer only)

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
  EM DEZEMBRO? · PARA NÃO ERRAR · Nota (parcela · desconto · antecipar ·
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
  words). RESPOSTAS: all 150, by page, each with a short Italian note;
  ✓ marks the open question (150). Photo: Copacabana, Rio, 1927–1933
  (Instituto Moreira Salles, public domain).

## Translation scope (what is Italian, what stays Portuguese)

- Italian: all glosses (`Nota — ` prefix / `— ` headword glosses),
  exercise instructions and section-head glosses, type names
  (Completa la frase / Scelta multipla / Abbina le parole /
  Costruisci la frase / Vero o falso / Riscrivi / Scrittura),
  box-title glosses, P7 teaching-paragraph translations, reader-letter
  disclosures, error-clinic notes, the 'E tu?' prompts, answer-key
  notes, foot/page lines, masthead furniture, ABSTRACT.txt.
- Portuguese (byte-identical to core): articles, headlines, stems, keys
  (150/150 match core), facts, captions (Italian caption translations
  added alongside — see below), P7 teaching paragraphs, example letter,
  model text, TO-FILL placeholder, section heads, box titles' Portuguese
  part, date-strip labels, P7 quotes glosses and `(Página N)`, the P4
  press-time note.
- Photo captions: Italian translations added (P1 Washoe Theater, P3
  Roberto Carlos concert, P5 library, P7 Thomas Nast, P8 Copacabana).
- Map: 206 entries (`scratch-fanout-pt-it-dec08/map.json`); sources
  restored from core-pt, map regenerated and re-applied for the F1
  rebuild (build 2). (Same old-string set as pt-de/pt-fr 207, minus the
  `("Nota — " + s` pair — Italian "Nota — " is already identical.)

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-pt-it`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-pt-it-dec08`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Render lock: `/home/hatch/workspace/weekly-git/tools/render.lock.d`
(waiter protocol in `<scratch>/render_driver.sh`: 5-s foreground poll,
atomic mkdir claim, release only own lock; never run run.py while
holding the lock).

```
# build 2 (final; build 1 superseded by F1, see FIX-LOG.md)
./venv/bin/python run.py > <scratch>/run2.log 2>&1
./venv/bin/python dump_reg.py > <scratch>/dump-reg2.log 2>&1
./venv/bin/python <scratch>/export_text_fanout.py   # -> 2026-w51-pt-it.text.md
# render (lock-gated; <scratch>/render_driver.sh, 360x5s poll)
sh <scratch>/render_driver.sh
# gates (from weekly-git/tools/)
./venv/bin/python freeze.py diff --core-svg <scratch>/core-rebuild/svg \
  --edition-svg ../production/2026-w51/2026-w51-pt-it/svg/ --json <scratch>/freeze-diff-resume.json
./venv/bin/python p8.py extract --p8 ../production/2026-w51/2026-w51-pt-it/svg/p8-avaliacao.svg --total 150
./venv/bin/python p8.py compare --core-p8 <scratch>/core-rebuild/svg/p8-avaliacao.svg \
  --edition-p8 ../production/2026-w51/2026-w51-pt-it/svg/p8-avaliacao.svg --total 150
./venv/bin/python occlusion_audit.py ../production/2026-w51/2026-w51-pt-it/svg/ --core <scratch>/core-rebuild/svg
./venv/bin/python boxtitle_check.py ../production/2026-w51/2026-w51-pt-it --json-dir <scratch>
./venv/bin/python spill_sweep.py ../production/2026-w51/2026-w51-pt-it --json-dir <scratch>
./venv/bin/python <scratch>/three_way_check.py
```

Note: `core-pt/svg/` on disk is a stale standalone-run artifact (P8 sha
`2e39c005…`, stems 1–38); the true build-2 core SVGs are reproduced by
`run.py` in `<scratch>/core-rebuild/svg/` (P8 sha `aba91276…`). All core
comparisons above use `core-rebuild/svg` as the reference. See the
anomaly section at the top.

Render note: the first render driver (started ~21:5x UTC) was killed by
SIGTERM at ~22:03 UTC while waiting for the lock (a runtime event that
also killed the zh-cn-nl and ko-ru drivers); it had never claimed the
lock, so no cleanup was needed. The restarted driver claimed the lock
22:10:12 UTC and finished render+webpdf 22:13:14 UTC, rc=0.

## Measurements

- Print PDF `Lucerna-VOL8.pdf`: **9,426,714 B**, sha256
  `c2f6643cdae4002c8a6faf380165b71eb004d5f6cb10bb508a05cbd7109710f9`
- Web PDF `Lucerna-VOL8.web.pdf`: **934,257 B**, sha256
  `7d81f36b58cbf514925a47ac4c54cad2e7fd326f292f6c8bf9d21c71418f4a80`
- Text `2026-w51-pt-it.text.md`: **51,036 B** (1,333 lines), sha256
  `0baf13968d6d608a8ffe4c1250298adc323f4eaa84e0e9c57f4e05f91850818c`
- `ABSTRACT.txt`: **332 B**, sha256
  `b7cc01931b22880da7c29920037baeef818683f4472ea09fbb7a2d8738bd3dac`
- Core (for reference, from core-pt WEEKLY-KIT.md §3): print PDF
  9,428,192 B, sha256
  `92d1c24bf0577ec7e20f0427b5ccf8bac417ce79e120183c19bca7731c7ebb69`;
  web PDF 935,690 B, sha256
  `eb48e43608a34ddeda5d843154f65fb8f633c54b34756c7f4d8176106e12d0e5`.
- Text layer: `pdftotext` print vs web byte-identical, **48,324 bytes**
  (plain and `-layout`).
- P8 min answer font size: **10.125 pt** (PyMuPDF, same as core).
- P8 true last baseline: **2547.5 px** (answer 79, col 1; SVG text max y
  excluding footer), footer hline 2596 — **48.5 px clean gap**. The
  P8-keys flow cursor (2299) is only the last column's end, not the
  page's lowest line. P1 last printed baseline 2517.9 px (quiz flow
  cursor 2559/2560 is tight but no ink crosses the footer).
- Flow ends (build 2, `run2.log`): P1-headline 1672/1828; P1-tv
  2184/2300; P1-quiz 2559/2560; P2-feature 1469/1540; P2-ex 2338/2580;
  P3-main 1536/1560; P3-ex 2467/2580; P4-main 1069/1080; P4-ex
  2546/2580; P5-main 938/1560; P5-ex 1794/2580; P6-main 959/1520;
  P6-ex 2445/2580; P7-a2 1220, P7-b1 1154, P7-b2 1217 (bottom 1560);
  P7 image ends ~1659.5; P7 col3 ends 1694.42; P8-ex 949/1252; P8 image
  ends ~1243.25; P8-keys 2299/2560. All inside bottoms.
- D2 fix: present in edition `svglib.py` line 304 (ported from core-ko
  via zh-tw-pt, same block as pt-de map entry 0); `_D5_READER = "latin"`.
  No CJK text in this edition (Latin reader, PT target); the U+3000
  furniture separators render correctly on all 8 cards.

## Proofread record

- Self-proofread round 1 (builder, 2026-12-08,
  `proofread-round1-self.md`): full read of the 1,333-line text export +
  all 8 cards viewed + all gates. Found and fixed: F1 (P8 match-set
  instruction overflow, found by the occlusion gate; fixed in-map,
  rebuild 2). Conclusion CLEAN. **Not FINAL** — independent proofreading
  follows.
- Inherited from core (not changed, for the independent reader):
  P7 A2 column repeats the «em»-with-date point twice (deliberate
  recapitulation, noted in core round 3); P3 «PALAVRAS DA MÚSICA» and
  «Nota» boxes use «·» as list separator (established glossary-box
  style, noted in core round 2); the Multishow TO-FILL (§10); Q56–59
  comparatives compare goals to points (number-only practice, as core);
  Q145–149 stems begin with «–» (core stem format for the G section).

## Gate results (final build)

- `run.py`: rc 0, zero warnings, TOTAL 150; by level A2 48 / B1 71 /
  B2 31; by page 10/18/18/18/18/18/12/38; by type
  Completa la frase 74 / Scelta multipla 49 / Abbina le parole 12 /
  Costruisci la frase 7 / Vero o falso 3 / Riscrivi 4 / Scrittura 1;
  model words 100. Zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE.
- `freeze.py baseline` (edition vs shipped core): **7/8** — see the
  anomaly section at the top (shipped core p8 is stale; p1–p7 identical).
- `freeze.py diff` (core-rebuild vs edition): added CJK characters **1**
  (a single U+3000 separator on P1 from the masthead furniture line; no
  added CJK text); added Latin strings 397, all Italian explanation
  layer / P8 Italian notes / re-wrap fragments.
- `p8.py extract`: noted set **150 of 150**. `compare`: **CLEAN**
  (missing=[], extra_count=0, uncertain=[], keydiff=[];
  core-rebuild reference).
- `occlusion_audit.py`: **0 flags** (selftest OK).
- `boxtitle_check.py`: **0 DEFECT**, 0 OBSERVE, 0 marginal
  (20 titles, 226 body lines).
- `spill_sweep.py`: **0 SPILL**, 68 OBSERVE (all below-threshold
  near-box texts; checked visually on the cards — none is a spill).
- Three-way check (`three_way_check.py`): (a) registry keys vs core
  **150/150**; (b) printed keys **149/150** (only Q150, which prints
  `✓` by design); (c) key-in-article (first word, 64 checked) 0 missing.
- Strict key-in-article (all 150 keys, article body only — text.md
  before RESPOSTAS — case/punct/thousands-insensitive, no skips):
  9 misses, **all also missed in core-pt under the identical check**
  (core: 12 misses), zero edition-only misses. Classes are by design:
  conjugated verb forms (Q18/40/76–79), composed sentences
  (Q138–140), Q150 writing placeholder. No fan-out defect.
- Leakage scan: TO-FILL appears once (P3 Multishow, §10, carried from
  core); VOL.7 appears once in the core-inherited readers' corner
  disclosure sentence (no real VOL.7 letters arrived; promise carries
  to VOL.9); no TODO / FIXME / W50 / VOL.6 / W49 in the edition text
  or SVG text.
- Text export: 1,333 lines; 0 U+FFFD.
- Visual: all 8 cards viewed after the post-fix render (overflow,
  overlap, truncation, orphan, wrong image, footer intrusion) — no
  defects. P8 Q150 verified `150. ✓ Testo modello sotto (100 parole)`.

## TO-FILL (carried from core)

1. **Prêmio Multishow 2026 winners** — ceremony Wed 9 December, after
   the 7 December press time (and after this 8 December build). The
   printed text carries the honest placeholder `[TO-FILL: vencedores
   do Prêmio Multishow 2026, 9 de dezembro]` in place of the winners'
   list. Fill at closing review with the official winners (ceremony is
   after press time; cannot be closed before). Same class as ko-en's
   relegation-playoff TO-FILL.

## Files

- `2026-w51-pt-it.text.md` (51,036 B, 1,333 lines)
- `Lucerna-VOL8.pdf` (print, 9,426,714 B — render artifact, NOT for the repo)
- `Lucerna-VOL8.web.pdf` (web, 934,257 B, text layer)
- `ABSTRACT.txt` (Italian, 332 B)
- `WEEKLY-KIT.md` (this file)
- `FIX-LOG.md` (F1)
- `proofread-round1-self.md` (builder self-check, NOT FINAL)
- `svg/` (8 pages), `cards/` (8 PNGs), `content*.py`, `bslib4.py`,
  `svglib.py`, `run.py`, `render.py`, `dump_reg.py`, `gates_core.py`
- Scratch (not in repo): `scratch-fanout-pt-it-dec08/` — map.json (206
  entries), gen_map.py / apply_map.py, build logs 1–2, freeze/p8/
  occlusion/boxtitle/spill/three-way logs (build 1 + build 2),
  render drivers 1–2 + logs, core-rebuild SVGs, print/web text dumps.
