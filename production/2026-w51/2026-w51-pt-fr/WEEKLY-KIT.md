# WEEKLY KIT — 2026-w51-pt-fr (fan-out from core-pt, VOL.8), issue week 2026-12-14 – 2026-12-20

**Status:** built, rendered, all gates green; self-proofread round 1
CLEAN (see `proofread-round1-self.md`); **not final** — an independent
proofreading round follows. No commit, no push, no publish (per brief;
parent handles those). Render completed 2026-12-08 23:24–23:25 UTC.

Fan-out of core-pt (round-3 FINAL, 2026-12-07, verdict 0 issues).
Only the explanation layer was translated to French; all Portuguese
target content (articles, headlines, stems, keys, facts, model text)
is byte-identical to the core — registry keys 150/150 match core,
zero key changes. Full change record: `FIX-LOG.md` (Fix 1: P4 gloss
overflow, found in build 1, fixed in-map, rebuild 2).

Core build + four SHAs (for the independent reader):

- core text.md `2026-w51-pt-pt.text.md` — sha256
  `9b5d1ff2ee037c1a3a02d5d4a6afb342af17c650a590a3e2ccd14bc776cd9c7e`
- core print `A-Lucerna-VOL8.pdf` (9,428,192 B) — sha256
  `92d1c24bf0577ec7e20f0427b5ccf8bac417ce79e120183c19bca7731c7ebb69`
- core web `2026-w51-pt-pt.web.pdf` (935,690 B, 49,551 text bytes) —
  sha256 `eb48e43608a34ddeda5d843154f65fb8f633c54b34756c7f4d8176106e12d0e5`
- core `ABSTRACT.txt` — sha256
  `5ae24b740e552644aa8148d7cb052c8bbf168fc76270f8db1f267595c905b855`

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green
  `#37402f`, olive `#46581f`, goose-yellow `#f6e08e`; Newsreader (Latin)
  + Noto Serif (Portuguese); no gold / red-brown / near-black.
- Masthead: `A Lucerna` (UnifrakturMaguntia; Portuguese feminine
  article, SOP §1). Head line: `VOL. 8　HUITIÈME ÉDITION` /
  `14 AU 20 DÉCEMBRE 2026` / `HEBDOMADAIRE PORTUGAIS` /
  `TEXTES EN PORTUGAIS　EXPLICATIONS EN FRANÇAIS`.
  Foot line: `A Lucerna　HEBDOMADAIRE PORTUGAIS VOL.8　TEXTES EN
  PORTUGAIS　EXPLICATIONS EN FRANÇAIS`; page line: `Page {n} sur 8`.
- 8-page ladder (§4): P1 capa / P2 vida / P3 cultura / P4 esporte /
  P5 jovens / P6 aprofundamento / P7 língua / P8 avaliação e respostas.
  Same as core.
- 150 exercises, unified continuous numbering, P8 answers generated from
  the registry (§5). P8 writing key prints as `150. ✓ Texte modèle
  ci-dessous (100 mots)` by design (header: `Chaque question a une
  courte note. Le ✓ marque la question ouverte.`).
- Images: Public Domain / CC0 only (§6), same files as core (see core
  `WEEKLY-KIT.md` §7 for credits/md5).
- Print PDF: CairoSVG full render. Web PDF: `tools/webpdf.py`, text layer
  present and byte-identical to print. No slimming applied (raw renders
  kept as shipped).
- D2 fix ported into this edition's `svglib.py` (from core-ko via
  zh-tw-pt): trailing-space runs advance by unkerned width, so no
  space is eaten at CJK↔Latin boundaries; re-tested after the render
  (see Measurements).

## Contents (same as core-pt; French is the explanation layer only)

- **P1 capa (A2, 10 ex.)** — Lead «Dois gigantes do cinema em dois
  dias» («Dunesday»: «Vingadores: Doutor Destino» Wed 16/12,
  pre-screenings from 15/12; «Duna: Parte Três» Thu 17/12; 2nd
  instalment of the 13th Fri 18/12, legal deadline 20/12 falls on a
  Sunday; Mega da Virada exclusive sales from Wed 16/12, prize over
  R$ 1 billion, draw 11h Fri 1 Jan 2027, Espaço da Sorte, São Paulo —
  date changed for the first time). Boxes: A SEMANA, DIA A DIA (Mon
  14–Sun 20) · NESTA EDIÇÃO (P2–P8 with levels) · A PALAVRA DA SEMANA
  «a estreia» · A SEMANA EM NÚMEROS (2 films · R$ 1 billion · 18 ·
  2 a 1) · AGORA VOCÊ (ex. 1–6) · A SEMANA EM DOIS TEMPOS (Wed 16 /
  Thu 17) · EM POUCAS PALAVRAS (O DUNESDAY · O 13º · A MEGA DA
  VIRADA) · QUIZ RELÂMPAGO (ex. 7–10). Photo: old cinema hall, Washoe
  Theater, Montana, USA (HABS, public domain).
- **P2 vida (A2, 18 ex.)** — «O dinheiro de dezembro: o 13º e o Bolsa
  Família» — 2nd instalment of the 13th by Fri 18/12; 1st instalment
  30/11; INSS (7.5–14%) + income-tax deductions on the 2nd instalment;
  2026 news: 13th up to R$ 5k/month, as a rule, no income-tax
  withholding; retirees paid early (Apr–Jun). December Bolsa Família
  unified: everyone from 10/12, no NIS wait; minimum R$ 691 per family.
  Portugal counterpoint: cod +34% in a year, 16-item Christmas basket
  € 60.22 (Deco Proteste record), cod € 22.42/kg. Boxes: A SEMANA DO
  DINHEIRO, DIA A DIA (WED 16 · FRI 18 · SAT 19 · SUN 20) · VOCÊ
  SABIA? · E VOCÊ? · COMPRAR EM DEZEMBRO? · PARA NÃO ERRAR · Nota
  (glossário: parcela · desconto · antecipar · unificar · cesta).
- **P3 cultura (A2→B1, 18 ex.)** — «Sandy & Junior voltam — e o Natal
  acende» — residency «Nada É Por Acaso», 20 years after the duo ended
  (2007), 8 years after the «Nossa História» tour (2019): 6 nights at
  Nubank Parque (1, 3, 9, 11, 23, 25 July 2027) + 6 extra dates; 363k
  people in the virtual queue; pre-sale sold out in under two hours.
  Prêmio Multishow 2026 (Wed 9/12, Farmasi Arena, Rio; Tadeu Schmidt
  and Kenya Sade; Anitta leads with 10 nominations; João Gomes 6; Jão
  and Marina Sena 5; Alceu Valença, Troféu Especial do Ano) —
  **[TO-FILL: vencedores, cerimônia de 9 de dezembro, após o
  fechamento]** (§10). Shows in São Paulo: Slayer Thu 17/12 (Nubank
  Parque, 40 years of «Reign in Blood»); Roberto Carlos Fri 18/12;
  Lionel Richie Sat 19/12 and Sun 20/12; «Natal das Estrelas» in
  Salvador (19–20/12). Advent: 4th candle (purple) lights Sun 20/12;
  3rd candle (pink) lit Sun 13/12; summer begins Mon 21/12, 17h50;
  Christmas Fri 25/12. «Sócrates Brasileiro» (Walter Salles docuseries,
  5 episodes, Globoplay, premiered Fri 4/12). Encontro de Natal: Sat
  26/12, Palco Rio, Copacabana (Zeca Pagodinho, Alcione, Jorge Aragão).
  Boxes: OS DOMINGOS DO ADVENTO (29 Nov · 6 · 13 · 20 Dec) · E VOCÊ? ·
  PALAVRAS DA MÚSICA (o show · o ingresso · a fila · o palco) · Nota
  (dupla · fila virtual · esgotar · vela · estreia). Photo: Roberto
  Carlos live in Budapest, 2021 (Ruda Jesień, CC0).
- **P4 esporte (B1, 18 ex.)** — «O Palmeiras é penta — e a temporada
  acabou» — Copa do Brasil final, single match, Sun 6/12, Mané
  Garrincha, Brasília: Palmeiras 2 × 1 Grêmio (Flaco López and Jhon
  Arias in the 1st half; Wallace pulled one back in the 2nd); first
  single-match final in 38 editions; Palmeiras' 5th Copa title (1998,
  2012, 2015, 2020). Brasileirão: Flamengo champions, 82 points (title
  decided 21/11, 1 × 1 draw with Palmeiras; trophy lifted at the
  Maracanã after the 0 × 0 with Chapecoense in round 38); Palmeiras
  2nd, 75 points; Botafogo and Internacional relegated; Grêmio survived
  (1 × 0 Mirassol); Pedro (Flamengo) top scorer with 21 goals (tied
  with Viveros, Athletico-PR). Portugal: Braga won by the minimum
  margin; Porto 2 × 2 Santa Clara; Benfica 4 × 0 Nacional; Portugal
  women's team did not qualify for the 2027 World Cup (lost to
  Iceland). Supercopa 2027: Sun 24 January 2027, Flamengo × Palmeiras
  — met twice before in the Supercopa, one win each (2021 Flamengo,
  2023 Palmeiras). Table O FIM DA TEMPORADA, DIA A DIA (Sat 21.11 ·
  Wed 02.12 · Sat 05.12 · Sun 06.12 · Sun 24.01) · OS NÚMEROS · E VOCÊ?
  · Nota (penta · artilheiro · cair · rodada · goleou). Closing note:
  «esta edição fechou em 7 de dezembro…» (stays in Portuguese, see
  Translation scope).
- **P5 jovens (B1, 18 ex.)** — «Fuvest: a redação foi sobre a
  mortalidade — e agora, a espera» — 2nd phase Sun 6/12 (10 Portuguese
  discursive questions + essay, 100 pts; gates 12h–13h, 4h exam) and
  Mon 7/12 (12 subject-specific, 100 pts); about 31.7k called for
  8,147 USP places; 1st-day absence 6.5%; 1st call 26 January 2027.
  Essay theme: dissertation «O ser humano é mortal, mas suas criações,
  nem sempre» or 1st-person narrative describing the appearance of
  G.H., character of «A paixão segundo G.H.», by Clarice Lispector.
  Unesp: 2nd phase Sun 13 + Mon 14/12 (36 discursive + essay, 35
  cities); 65,706 candidates for 5,850 places; Medicine expanded from
  90 to 105 places; final result 27 January 2027. Enem: reapplication
  Tue 15 + Wed 16/12, only for approved requests (request by 20/11;
  result 27/11); Enem 2026 scores 18 January 2027. Festival weekend:
  Primavera Sound São Paulo 2026 (Interlagos, 5–6/12: Gorillaz, The
  Strokes, FKA twigs, Lily Allen); Ed Sheeran two shows at Nubank
  Parque (5–6/12, 5th sold out); Djavan packed the Pacaembu (12–13/12,
  50 years on stage). Boxes: O PLANO DA ESPERA (5 steps) · OS JOVENS
  EM NÚMEROS · E VOCÊ? · Nota (vestibular · redação · convocado ·
  vaga · chamada · portões). Photo: students in a library (Gary Todd,
  CC0).
- **P6 aprofundamento (B2, 18 ex.)** — «A covid volta a subir — e a
  vacina volta à conversa» — Fiocruz InfoGripe bulletin, Thu 3/12:
  hospitalisations for covid-19 SRAG rising in ten states (Bahia, Mato
  Grosso, Mato Grosso do Sul, Goiás, Minas Gerais, São Paulo, Rio de
  Janeiro, Espírito Santo, Paraná, Santa Catarina) and the Federal
  District; lineage PJ.2.1, monitored by the WHO since 19/11; low
  booster uptake among the elderly. In the last four weeks, covid-19
  accounted for **50.4%** of deaths from SRAG with identified virus; in
  2026 the country recorded **8,193** SRAG deaths. The Health Ministry
  began sending WhatsApp messages encouraging vaccination; booster
  recommended before the year-end holidays, for the elderly. Chart: A
  COVID NAS MORTES POR SRAG (last four weeks, identified virus) —
  Covid-19 50.4% × Other viruses 49.6% (bars; source: Fiocruz InfoGripe
  bulletin, 3 December 2026). Boxes: O CAMINHO ATÉ A ALTA (19 NOV. ·
  3 DEZ. · 10 ESTADOS · + DF · 50,4% · 8.193) · LER OS NÚMEROS (three
  questions before a number) · O QUE OS NÚMEROS DIZEM (say × don't say)
  · Nota (internação · linhagem · adesão · reforço · óbito).
- **P7 língua (A2/B1/B2, 12 ex.)** — Three level columns: **A2 — O
  NATAL E AS DATAS** («em» with the date: «em 18 de dezembro»; «na
  sexta, 18» for the day; Papai Noel × Pai Natal; ceia × Consoada;
  panetone × bacalhau; «Feliz Natal» × «Bom Natal») · **B1 — O
  PRETÉRITO PERFEITO** (telling the final at Mané Garrincha: venceu,
  marcou, descontou; vencer → venceu; plural: venceram, marcaram,
  descontaram) · **B2 — O FUTURO DO SUBJUNTIVO** (after «quando»,
  «se» and «quem»: chegar, ganhar, for, tiver; the crase marks the
  hour: «às 21h30», «às 16h», «à meia-noite»). ERROS COMUNS (4 items:
  «O Palmeiras é o campeão de 2025» · «A final da Copa foi Grêmio 2 ×
  1 Palmeiras» · «A segunda parcela é no dia 20» · «Em Portugal, é
  Papai Noel») · A PALAVRA «a estreia» · CARTAS DOS LEITORES (newsroom
  example + disclosure: real letters and the best VOL.7 texts did not
  arrive before press time — promise carries to VOL.9; no letter
  fabricated) · FRASES DA SEMANA (8 quotes from this issue, with source
  page) · **A PRÓXIMA SEMANA (VOL.9)**: Mon 21/12 summer 17h50 · Fri
  25 Christmas · Sat 26 Encontro de Natal (Palco Rio, Copacabana) ·
  Thu 31 Réveillon · Fri 1 January 11h Mega da Virada draw. Photo:
  «Merry Old Santa Claus», by Thomas Nast, 1881 (public domain).
- **P8 avaliação + respostas (ex. 113–150)** — Assessment: A COMPLETE
  AS FRASES (113–120) · B PERGUNTAS GERAIS (121–124) · C LEIA E
  RESPONDA (125–132, text about Rafael) · D CONSTRUA AS FRASES
  (133–136) · E REESCREVA (137–140) · F AS PALAVRAS DA SEMANA
  (141–144) · G NO CINEMA (145–149) · H ESCREVA VOCÊ (150, Christmas
  card, 80–100 words; model text 100 words). RÉPONSES: all 150, by
  page, each with a short French note; ✓ marks the open question (150).
  Photo: Copacabana neighbourhood, Rio, 1927–1933 (Instituto Moreira
  Salles, public domain) — caption links to the 26/12 Encontro de
  Natal preview.

## Translation scope (what is French, what stays Portuguese)

- French: all glosses (`Note — ` prefix / `— ` headword glosses),
  exercise instructions and section-head glosses, type names
  (Complétez la phrase / Choix multiple / Vocabulaire / Construction
  de phrases / Vrai ou faux / Réécrivez / Écriture), box-title glosses,
  P7 teaching-paragraph translations, reader-letter disclosures,
  error-clinic notes, the `E VOCÊ?` prompts (fully translated,
  including the question — W50 kept the question in PT), answer-key
  notes, foot/page lines, masthead furniture, photo captions, P8 page
  separators (`— Page {pg} —`; W50 kept `— Página n — `), ABSTRACT.txt.
- Portuguese (byte-identical to core): articles, headlines, stems, keys
  (150/150 match core), facts, P7 teaching paragraphs, example letter,
  model text, TO-FILL placeholder, section heads, box titles'
  Portuguese part, date-strip labels.
- Photo captions: French translations added (P1 Washoe Theater, P3
  Roberto Carlos concert, P5 library, P7 Thomas Nast, P8 Copacabana) —
  same pattern as pt-de / pt-en / pt-es siblings.
- Known non-defect carried over from the core: the closing note «Nota:
  esta edição fechou em 7 de dezembro…» stays in Portuguese (pt-de did
  the same; it is a factual press-time note, not explanation layer).
- Map: 207 entries (`scratch-fanout-pt-fr-dec08/map.json`); edition
  sources restored from core-pt, map regenerated and re-applied for the
  Fix-1 rebuild (build 2).

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-pt-fr`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-pt-fr-dec08`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Render lock: `/home/hatch/workspace/weekly-git/tools/render.lock.d`
(waiter protocol in `<scratch>/render_driver.sh`: 5-s foreground poll,
atomic noclobber claim, release only own lock; never run run.py while
holding the lock; 360 attempts then restart the driver).

```
# build 2 (final; build 1 superseded by Fix 1, see FIX-LOG.md)
./venv/bin/python run.py > <scratch>/run2.log 2>&1
./venv/bin/python dump_reg.py > <scratch>/dump-reg2.log 2>&1
./venv/bin/python <scratch>/export_text_fanout.py   # -> 2026-w51-pt-fr.text.md
# render (lock-gated; <scratch>/render_driver.sh, 360x5s poll)
sh <scratch>/render_driver.sh
# gates (from weekly-git/tools/)
./venv/bin/python freeze.py diff --core-svg /home/hatch/workspace/weekly-git/production/2026-w51/core-pt/svg \
  --edition-svg ../production/2026-w51/2026-w51-pt-fr/svg/ --json <scratch>/freeze-resume3.json
./venv/bin/python p8.py extract --p8 ../production/2026-w51/2026-w51-pt-fr/svg/p8-avaliacao.svg --total 150
./venv/bin/python p8.py compare --core-p8 /home/hatch/workspace/weekly-git/production/2026-w51/core-pt/svg/p8-avaliacao.svg \
  --edition-p8 ../production/2026-w51/2026-w51-pt-fr/svg/p8-avaliacao.svg --total 150
./venv/bin/python occlusion_audit.py ../production/2026-w51/2026-w51-pt-fr/svg/
./venv/bin/python boxtitle_check.py ../production/2026-w51/2026-w51-pt-fr
./venv/bin/python spill_sweep.py ../production/2026-w51/2026-w51-pt-fr
./venv/bin/python <scratch>/three_way_check.py
```

## Measurements

- Exercises: **150** (P1 1–10 · P2 11–28 · P3 29–46 · P4 47–64 ·
  P5 65–82 · P6 83–100 · P7 101–112 · P8 113–150).
- By level: A2 **48** · B1 **71** · B2 **31**.
- By type: Complétez la phrase **74** · Choix multiple **49** ·
  Vocabulaire **12** · Construction de phrases **7** · Vrai ou faux
  **3** · Réécrivez **4** · Écriture **1**.
- Model text ex. 150: **100 words** (inherited from core).
- P1 headline: 30 chars without spaces (≤56, `cover.mjs`
  LIMITS.headline; inherited from core).
- Print PDF: `Lucerna-VOL8.pdf` — **9,429,135 B**, 8 pp, 1462.5×2025 pt,
  sha256 `38f05942bf611fac223c0fccec1dbf526bb281432c197b0c0d619c3aac7c82f0`,
  rendered 2026-12-08 23:24 UTC (lock claimed attempt 133, render.py
  exit 0; lock released by owner).
- Web PDF: `Lucerna-VOL8.web.pdf` — **936,691 B** (< 7 MB), 8 pp,
  sha256 `333171da1ab0171406b652a81226676fd37aa24992cd5cf5e45a25ea24d90947`,
  rendered 2026-12-08 23:25 UTC (webpdf.py exit 0). Text layer:
  **48,934 bytes**, print vs web pdftotext diff **0** (plain and
  `-layout`, 106,811 bytes each in layout mode).
- P8 answer font: min **10.125 pt** (print PDF p. 8; whole-doc min also
  10.125 pt) — above the SOP §1.1 concession floor 9.75 pt, below the
  11.25 pt target (same as core).
- P8 true last **content** baseline (PDF span origins, footer spans
  excluded): **1912.94 pt = 2550.59 SVG px** — last line «118. A — 4e
  bougie (violette) le dim. 20.»; 29.4 px clear of the 2580 px footer
  band. (The verify script's raw max span origin, 2624.00 px, is the
  footer furniture itself — «A Lucerna / HEBDOMADAIRE PORTUGAIS VOL.8
  / … / Page 8 sur 8» at y=1968 pt — which belongs at the page bottom,
  not content intrusion.)
- Text export: `2026-w51-pt-fr.text.md` — **51,684 B, 1,333 lines**,
  identical to a fresh export from the build-2 sources (resume builder
  re-export, `text-resume3.md`, cmp clean).
- ABSTRACT.txt (French, single line, no ASCII quotes): **488 B**.

## Proofread record

- Self-proofread round 1 (builder, 2026-12-08, `proofread-round1-self.md`):
  full read of the 1,333-line text export + all gate outputs. Found and
  fixed: Fix 1 (P4 gloss overflow, in-map, rebuild 2). Conclusion CLEAN
  (text level). **Not FINAL** — independent proofreading follows.
- Resume-builder re-verification (2026-12-08 ~23:10 UTC, second
  restart-drain re-dispatch): all gates re-run from scratch (see Gate
  results); text.md re-exported and cmp-identical; strict key-in-article
  body-only check re-run (6 misses, same 6 in core, 0 edition-only);
  F1-analog check re-run (all 32 `head()` calls byte-identical to core,
  boxtitle 0 DEFECT; 196 absent core literals all classified as
  translated explanation layer; no PT head/label replaced by French-only).
  No new defect found; no map change, no rebuild needed on that account.
- Inherited from core (not changed, for the independent reader):
  P7 A2 column repeats the «em»-with-date point twice (deliberate
  recapitulation, noted in core round 3); P3 «PALAVRAS DA MÚSICA» and
  «Nota» boxes use «·» as list separator (established glossary-box
  style, noted in core round 2); the Multishow TO-FILL (§10); Q56–59
  comparatives compare goals to points (number-only practice, as core).
- W50 promises (§9 of `w50-promises.md`, 7 items): all fulfilled in the
  core and carried into this fan-out — 4th Advent candle Sun 20/12
  (purple, P3 + ex. 32/33 + P7 preview); summer Mon 21/12 17h50
  (preview, P3 + P7); Enem reapplication Tue 15 + Wed 16/12 (P5);
  cinema Thu 17/12 (P1 lead); Encontro de Natal Sat 26/12 (preview, P3
  + P7 + P8 photo); Christmas Fri 25/12 (preview, P3 + P7); reader
  letters (P7 example + disclosure, promise carries to VOL.9).

## Gate results (final build, resume-builder re-runs)

- `run.py`: rc 0, zero warnings, TOTAL 150; by level A2 48 / B1 71 /
  B2 31; by page 10/18/18/18/18/18/12/38; by type Complétez la phrase
  74 / Choix multiple 49 / Vocabulaire 12 / Construction de phrases 7 /
  Vrai ou faux 3 / Réécrivez 4 / Écriture 1; model words 100. Zero FLOW
  OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE. P8-keys ended col 3
  y=2314 (bottom 2560); P4-main ended col 2 y=1069 (bottom 1080).
- `p8.py extract`: noted set **150 of 150**. `compare`: **CLEAN**
  (missing=[], extra=0, keydiff=[]; core-pt reference).
- `freeze.py diff` (core-pt/svg vs edition svg): added CJK = 1 × U+3000
  only (a bare full-width-space separator in one P1 string — SOP §1.1
  separator style, invisible blank, same class as the 12 in core);
  added Latin strings 410, all French explanation layer / P8 French
  notes / re-wrap fragments (incl. the translated photo captions, same
  pattern as the pt-de/pt-en/pt-es siblings).
- `occlusion_audit.py`: **0 flags** (selftest OK, 6 classes fired).
- `boxtitle_check.py`: **0 DEFECT**, 0 OBSERVE, 0 marginal
  (20 titles, 228 body lines).
- `spill_sweep.py`: **0 SPILL**, 69 OBSERVE (all below-threshold
  candidates, same class as core's; none is a spill).
- Three-way check (`three_way_check.py`): (a) registry keys vs core
  **150/150**; (b) printed keys **149/150** (only Q150, which prints
  `✓` by design); (c) key-in-article (first word, 64 checked) 0 missing.
- Strict key-in-article (resume builder, all 150 keys, article body
  only — text.md before RÉPONSES — case/punct/thousands-insensitive):
  6 misses, **all also missed in core-pt under the identical check**
  (Q18 recebemos, Q40 anunciaram, Q76–79 sair\u00e1/sair\u00e3o/come\u00e7ar\u00e1 — conjugated
  verb forms whose infinitives ARE in the body), zero edition-only
  misses.
- Leakage scan: TO-FILL appears once (P3 Multishow, §10, carried from
  core); no TODO / FIXME in the edition text or visible SVG text
  (W50/W49 hits in the SVGs are inside base64 image data, not text);
  VOL.7 appears once, in the legitimate P7 readers'-corner disclosure.
  Text export: 1,333 lines; 0 U+FFFD.
- Visual: all 8 cards viewed after the render (2026-12-08 ~23:27 UTC,
  resume builder): P1 masthead/headline/photo + French caption/quiz;
  P2 article/boxes/E VOCÊ?/Note gloss; P3 Roberto Carlos photo + French
  caption/Advent box/TO-FILL placeholder; P4 Fix-1 gloss box (5 lines,
  fits)/table/closing note in PT; P5 «8.147 vagas» in the article/library
  photo + French caption; P6 chart/numbers/Note gloss; P7 three level
  columns with French translations tight to the quotes/error clinic/
  readers' corner/Thomas Nast photo + French caption/VOL.9 preview;
  P8 assessment A–H/RÉPONSES 1–150/Q150 «150. ✓ Texte modèle
  ci-dessous (100 mots)»/Copacabana photo + French caption. No
  overflow, overlap, truncation, orphan, wrong image, or footer
  intrusion on any page. D2 re-test: P1 top-strip and P8 footer crops
  viewed at full resolution — every U+3000 separator gap present, no
  eaten space (all U+3000s are standalone furniture separators, same
  class on all pages).

## TO-FILL (carried from core)

1. **Prêmio Multishow 2026 winners** — ceremony Wed 9 December, after
   the 7 December press time (and after this 8 December build). The
   printed text carries the honest placeholder `[TO-FILL: vencedores
   do Prêmio Multishow 2026, 9 de dezembro]` in place of the winners'
   list. Fill at closing review with the official winners (ceremony is
   after press time; cannot be closed before). Same class as ko-en's
   relegation-playoff TO-FILL.

## Files

- `2026-w51-pt-fr.text.md` (51,684 B, 1,333 lines)
- `Lucerna-VOL8.pdf` (print, 9,429,135 B, sha256 `38f05942…c82f0`)
- `Lucerna-VOL8.web.pdf` (web, text layer, 936,691 B, sha256
  `333171da…0947`)
- `ABSTRACT.txt` (French, 488 B)
- `WEEKLY-KIT.md` (this file)
- `FIX-LOG.md` (Fix 1)
- `proofread-round1-self.md` (builder self-check, NOT FINAL)
- `svg/` (8 pages), `cards/` (8 PNGs, re-rendered 2026-12-08 23:24 UTC),
  `render.py`, `run.py`, `dump_reg.py`, `gates_core.py` (core copy,
  unused by the fan-out gates)
