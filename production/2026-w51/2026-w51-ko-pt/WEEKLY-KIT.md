# WEEKLY KIT — W51 Korean for Portuguese readers (ko-pt, VOL.8), issue week 2026-12-14 – 2026-12-20

**Status:** fan-out built, rendered, all gates green; self-proofread round 1
returned **0 findings in the fan-out layer** (2026-12-08, see
`proofread-round1-self.md`); **not final** — independent proofread follows.
No commit, no push, no publish, no Discord (per brief; parent handles those).

## Spec

- Fan-out of `core-ko` (round-3 FINAL, 2026-12-07). Only the explanation layer
  was translated into Portuguese; the core layer (articles, headlines, stems,
  keys, facts, TO-FILL boxes, model text) is byte-identical to the core.
- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green `#37402f`,
  olive `#46581f`, goose-yellow `#f6e08e`; Noto Serif CJK KR (Korean), Newsreader
  (Latin); no gold / red-brown / near-black.
- Masthead: `Lucerna` (UnifrakturMaguntia) — Korean has no article, so no
  article is added (SOP §1).
- 8-page ladder (§4): P1 표지 / P2 생활 / P3 문화 / P4 스포츠 / P5 청년 /
  P6 깊이 읽기 / P7 말 공부 / P8 시험과 답.
- ~150 exercises, unified continuous numbering, P8 answers generated from the
  registry (§5). P8 writing key prints as `150. ✓ …` by design.
- Images: Public Domain / CC0 only (§6), inherited byte-identical from the
  core (see core KIT `assets/CREDITS.md`).
- Print PDF: CairoSVG full render. Web PDF: `tools/webpdf.py`, text layer
  present (pdftotext bytes > 0, identical to print).

## Translation scope (what changed vs core)

- **Translated (Portuguese):** gloss lines (`Nota — …`), exercise type names
  (完形单选→"Texto com lacunas", 单选→"Escolha múltipla",
  完成句子→"Completar a frase", 填空→"Preencher", 造句→"Formar frases",
  词汇配对→"Ligar as palavras", 句型转换→"Transformar", 改写→"Reescrever",
  判断→"Verdadeiro ou falso", 翻译→"Traduzir", 写作→"Escrever"), section
  instructions (A/B/C/D per page), box-title tails ("Figuras", "Calendário",
  "Números"), date-strip labels, "E você? Fale de si." prompts, P7 grammar
  glosses + clinic notes + frame + quotes translations + reader-corner
  disclosure, P8 section headings ("Teste e respostas", "Chave de respostas —
  por página; procure o número", "Uma nota breve em português por item ✓ marca
  a redação"), footer ("Texto em coreano　Explicações em português",
  "Página N de 8"), Q137–139 model-answer keys (KO→PT) and the Q150 key label
  ("(pergunta aberta, ver o modelo abaixo)", en-pt precedent), all 150 answer
  notes.
- **Left untranslated (ko-family precedent, W50 ko-pt + W51 ko-en):** P8
  answers separators `— 제{pg}면 —` and the model prefix `예: `.
- **Map:** 248 entries (232 from the ko-en map — same old strings/counts/order
  — + 16 extra: 15 Korean instruction headers + the Q150 label). Applied by
  `apply_map.py` to 7 files; 0 CJK ideographs in the content files after
  applying (1 deliberate `中` in content7.py, subject of the spacing note).
- **Type names:** both match instructions render "Ligar as palavras".
- **Furniture:** footer per W50 ko-pt precedent; gloss prefix "Nota — ".

## Per-page contents

Same as the core KIT (content byte-identical); reader-facing Portuguese layer
noted per page:

- **P1 표지 (A2, 10 ex.)** — Lead: 「LG 공장이 멈췄어요」 (LG Energy Solution
  cyberattack). "Manchete", "Figuras", "Agora pratique", "Neste número",
  "Palavra da semana", "Notícias breves", "Quiz-relâmpago" tails; lightning
  quiz instruction "Leia a primeira página e escolha　Respostas na página 8".
  Exercises: 6 completion + 4 quiz.
- **P2 생활 (A2, 18 ex.)** — Flu surge + year-end tax preview. "Vida",
  "Gripe e acerto de fim de ano", "A gripe em números", "Calendário de fim de
  ano", "Prevenção da gripe", "E você? Fale de si."; date strip "Datas de
  dezembro" (18 de dezembro: fim da prévia fiscal / 19 de dezembro: Dongji em
  Unhyeongung / 20 de dezembro: concurso do sono / 22 de dezembro: Dongji).
  A 5 MC + B 5 completion + C 4 completion + D match 4.
- **P3 문화 (A2→B1, 18 ex.)** — Seoul Winter Festival + '두번째 시그널' +
  two films Dec 16 + Jeon Do-yeon Oscar race + Dongji preview. "Cultura",
  "Festival das luzes e dois filmes", "Calendário". A 5 MC + B 5 completion +
  C 4 completion + D match 4.
- **P4 스포츠 (B1, 18 ex.)** — FC Seoul champions + relegation playoff
  (TO-FILL placeholder line, unchanged) + coronation + KBO Kim Tae-gun.
  "Desporto", "Futebol, primeiro título em 10 anos", "Jogos de dezembro".
  A 5 MC + B 5 completion + C 4 past-tense conversions ("Passe as frases para
  o passado. Todas as frases mudadas falam de coisas deste jornal.") + D
  match 4 (Korean left terms: '두번째 시그널', 영화 두 편, 동지, FC서울,
  이동경, 김태군, 승강 2차전).
- **P5 청년 (B1, 18 ex.)** — Jungkook / Dec 14 releases / year-end concerts /
  SBS Gayo Daejeon preview / Hanyang AI cheating / 2027 fortune searches.
  "Juventude", "Concertos e músicas novas", "Números", "SBS Gayo Daejeon,
  24–25 de dezembro — os resultados, na próxima semana." A 5 MC + B 5
  completion + C 4 completion + D 4 sentence-making ("Ponha as palavras na
  ordem certa para formar uma frase.").
- **P6 깊이 읽기 (B2, 18 ex.)** — LG deep read + status table + stock law /
  budget / exports / CPI + drone appeal. "Leitura aprofundada", "Se as
  baterias pararem, o que para?", "Números", "Até onde voltaram as fábricas
  da LG?". A 5 table-reading MC ("Leia a tabela da página 6 e escolha a
  resposta certa.") + B 5 MC + C 4 completion + D 4 true/false ("Se a frase
  estiver certa, escolha 맞다; se estiver errada, escolha 틀리다.").
- **P7 말 공부 (A2/B1/B2, 12 ex.)** — A2 `-(으)면` (condition), B1 `-기 전에 /
  -은 후에` (order), B2 `-는 바람에` (unexpected cause); error clinic
  ("Deixe um espaço antes de 「中」." / "Com consoante final, usa-se 「을」." /
  "Uma pista de gelo «é aberta» — usa-se 「열리다」." / "Com consoante final,
  usa-se 「은」."); frame `~아야/어야 해요` ("A estrutura da semana",
  "A estrutura: «ter de ~». Para perguntar: «~아야 해요?»"); reader corner
  with editor's example letter + disclosure in Korean and Portuguese ("Carta
  de exemplo da redação — não é uma carta real." / "Nota: até ao fecho não
  chegaram cartas reais nem os melhores textos da página 8, por isso
  publicamos o exemplo outra vez; passa para o VOL.9."); rink 1893 photo;
  8 quotes with Portuguese translations; next-week preview VOL.9. 4+4+4.
- **P8 시험과 답 (all, 38 ex.)** — A 연표 8, B 일반 8, C mini-reading 4
  (하은이's week story), D 造句 4, E 翻译 4 (Q137–139 KO→PT, Q140 PT→KO),
  F match 4, G dialogue cloze 5 (학교에서), H writing 1 「12월 18일 금요일,
  나의 하루」 + model text (151 chars). "Teste e respostas", "Chave de
  respostas — por página; procure o número".

## Measured counts (final build, build 3 + render, 2026-12-08 20:53–22:26 UTC)

- TOTAL 150. By page: 1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38.
- By level: A2 50 / B1 73 / B2 27.
- By type: Completar a frase 48, Escolha múltipla 52, Ligar as palavras 16,
  Texto com lacunas 13, Formar frases 8, Transformar 4, Verdadeiro ou falso 4,
  Traduzir 4, Escrever 1. (Same counts as core: 完成句子 48, 单选 52, 词汇配对
  16, 完形单选 13, 造句 8, 句型转换 4, 判断 4, 翻译 4, 写作 1.)
- P8 model: 151 chars. P8 answer min font: 9.975pt (floor 9.75pt, measured on
  the print PDF with PyMuPDF, 769 spans on P8; whole-doc min also 9.975pt —
  same as core).
- P8 true last line: Q150 baseline y=2455.2 (col 3, x=1439.5); lowest baseline
  across all columns 2533.6 (Q113, col 2); footer rule at 2580.
- Flow ends: P1-headline 1761/1828, P1-weekend 2094/2290, P1-quiz 2491/2540;
  P2-feature 1000/1540, P2-ex 2342/2580; P3-feature 1111/1560, P3-ex 2234/2580;
  P4-feature 927/1180, P4-ex 2053/2580; P5-feature 1144/1560, P5-ex 2372/2580;
  P6-feature 1016/1180, P6-ex 2312/2580; P7-a2 1056, b1 1145, b2 1145 (bottom
  1560); P8-ex 561/1252, P8-keys 2471/2540 (69px margin). 0 FLOW OVERFLOW /
  HEAD TOO WIDE / BOX TITLE TOO WIDE in the build-3 log (full log read).
  (P5-ex 2372 vs core 2225, P6-feature 1016 vs core 948 — longer pt strings,
  still fit.)
- Print PDF `Lucerna-VOL8.pdf`: 53,650,852 bytes,
  sha256 `113e777fd79a173858ff41f73af57ae3e791eec8ca9770c4bb3d879610557d76`.
- Web PDF `Lucerna-VOL8-web.pdf`: 2,253,365 bytes (< 7 MB),
  sha256 `5a52cb8543920c2d89bf8df1fc72a4cf9063b0023afa8adfadd6917435680e14`.
- Text export `2026-w51-ko-pt.text.md`: 56,717 bytes, 150 exercises,
  sha256 `bf02f684202b8936cf9c3dce8db8400fc28a3ad4e371a59c182d8b1cfae9594e`;
  registry keydiff vs core = [137, 138, 139, 150] only.
- ABSTRACT.txt: 428 bytes, single line, no ASCII double quotes; Portuguese.
  sha256 `0436fe985d2c7a9a72fba978aeb9a2eff5895df23a2c63fb260fbe6667179e24`.
- pdftotext print vs web: byte-identical, 53,526 bytes each (text layer
  present).

## Core build (verified, read-only)

- Core-ko round-3 FINAL (0 issues). Core SHAs (verified 2026-12-08 by
  sha256sum): print `2ad68b31ffb3bfb6a144a0d2c4a3c00de798e6b8a6bcef8054d4879ae33b8108`
  (55,071,970 B); web `d9a8c8c41c9b936cccdf3d4fe3d02044f3ff240b31c6ddf6296c2bdcdf350e12`
  (2,587,465 B); text.md `25270e7aaa0ee6e0747683708e95055cb245985fb2b5427f06470f95fb4f32bc`
  (39,859 B); ABSTRACT `d49197cf824d75839722d3456cd048278e5e1ab13c7897375dd176658159b633`
  (348 B). Core SVG sha256 all 8 match the core KIT exactly.
- Core facts: 150 exercises; by page 10/18/18/18/18/18/12/38; levels A2 50 /
  B1 73 / B2 27; types 完成句子 48, 单选 52, 词汇配对 16, 完形单选 13, 造句 8,
  句型转换 4, 判断 4, 翻译 4, 写作 1; P8 model 151 chars; P8 answer min font
  9.975pt (floor 9.75pt).

## Trend / fact sources

Inherited from the core (same facts, same sources — see core KIT):
`goals/lucernaread-social-media-operations/hidden_files/w51/trend-ko.md`
(16 items, ranked). No scores, winners, or grade cuts invented; fixtures and
releases are written as scheduled (예정/목표).

## W50 promises honoured (SOP §10)

From `hidden_files/w51/w50-promises.md` (Korean section, 5 items) — all
honoured in the core, carried into this fan-out unchanged:

1. **Ice rink opens Fri Dec 18 (Seoul Plaza)** — P1 calendar + brief, P3 lead
   section, P7 quote, P8 Q117/Q149. ✓
2. **Two films open Tue Dec 16 (Avengers: Doomsday × Dune: Part Three)** — P1
   calendar + quiz Q10, P3 films section, P8 Q116. ✓
3. **SBS Gayo Daejeon Dec 24–25** — preview only (VOL.9-week dates): P5 가요제
   section + next-week preview, P7 preview box. Results promised for VOL.9. ✓
4. **Christmas** — P3 Christmas photo + 크리스마스 달력 box, P7 preview. ✓
5. **Reader letters / best P8 writing** — none arrived, so P7 prints the
   editor's example letter + disclosure in Korean and Portuguese; promise
   carried to VOL.9. ✓

## TO-FILL (to fill at print time)

1. **Relegation playoff result (Dec 9 / Dec 12)** — P4 box carries the honest
   Korean placeholder line 「승강 플레이오프 결과는 인쇄 시점에 채워요」 (no
   literal TO-FILL marker in print). Fill the result + winner at print time;
   the P4 box and the fixtures diagram stay valid either way.
2. **VOL.9 carry-overs** (not TO-FILL for this issue): SBS Gayo Daejeon results,
   Christmas, Dongji Dec 22, genuine reader letters / best P8 writing.

## Images

Inherited byte-identical from the core (see core KIT for the table and licence
verification): `battery.jpg` P1 (CC0, Sevenethics), `flu.jpg` P2 (PD, CDC /
F. A. Murphy 1976), `christmas.jpg` P3 (CC0, Striker9498), `soccer.jpg` P4
(PD, Bain News Service), `rink1893.jpg` P7 (PD, William Notman & Son 1893),
`ski.jpg` P8 (CC0, Kalatpadai 2013). Captions honestly describe each photo and
label file photos 「자료 사진」.

## Reproduction

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-ko-pt
# translation map (scratch): 248 entries, pt_strings.json + pt_extra.json
# apply to the wholesale core copy:
#   scratch-fanout-ko-pt-dec08/apply_map.py  (applied 248 entries, 7 files)
# build SVGs (venv python; ~4 min, detached nohup, poll the log)
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
# registry dump (re-saves SVGs, same bytes)
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
# text export (stub-bslib4 style, adapted for pt)
/home/hatch/workspace/weekly-git/tools/venv/bin/python scratch-fanout-ko-pt-dec08/export_text_fanout_pt.py
# render (memory + lock gated: free -m ≥500 MB; mkdir tools/render.lock.d,
# write owner.txt, render, remove owner.txt + rmdir immediately after)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
# web PDF
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL8-web.pdf
```

Scratch (build logs, gate outputs, check scripts):
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-ko-pt-dec08/`
(`map.json`, `pt_strings.json`, `pt_extra.json`, `apply_map.py`,
`apply_map.log`, `measure_widths.py`, `fix_keys.py`, `build.log`,
`build2.log`, `build3.log`, `dump-reg.log`, `dump-reg3.log`,
`registry.json`, `export_text_fanout_pt.py`, `render_driver.sh`,
`render.log`, `render-driver.out`, `render-driver2.out`,
`render-driver3.out`, `freeze-baseline.log`, `freeze-baseline/`,
`freeze-diff.json`, `freeze-diff.log`, `freeze-adjudication.txt`,
`d2_gap_check.py`, `three_way_check.py`, `print.txt`, `web.txt`).

## Gates (final build, 2026-12-08 — all on the rebuilt artifacts)

- `run.py` build 3: TOTAL 150; **0 FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE** (full log read, not tail only).
- `tools/freeze.py baseline`: **8/8** byte-identical (core self-reproduction;
  repointed files: check_core.py, check_gloss.py, render.py, content12/34/56/
  7/8.py); core integrity: shipped core SVGs unchanged by the run.
- `tools/freeze.py diff` rc=0: per-page added/removed unique strings p1 32/28,
  p2 52/68, p3 39/52, p4 34/54, p5 47/67, p6 41/53, p7 54/79, p8 196/384.
  Added CJK total **24, all Hangul, p8 only**; added IDEO **0 except p7: 1**
  ('「中」' — the deliberate spacing-note subject); added Latin strings 470
  total (expected for a fan-out translation; `--strict-latin` is a same-slug
  gate only per freeze.py help). Full adjudication in
  `scratch-fanout-ko-pt-dec08/freeze-adjudication.txt`: added Hangul strings
  are U+3000-joined head fragments and P3/P4 match-note left terms plus wrap
  fragments; removed Hangul strings are Chinese-joined fragments and
  translated Korean instruction headers.
- `tools/p8.py extract`: noted set **150/150**. `compare` vs core: **CLEAN**,
  missing=[], extra_count=0, keydiff=[137, 138, 139] (Q150 excluded by design
  — the ✓ line).
- `tools/occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  **0 flags**.
- `tools/boxtitle_check.py`: 109 titles, 1,049 body lines, **0 DEFECT,
  0 OBSERVE, 0 marginal**.
- `tools/spill_sweep.py`: 56 boxes, 408 candidates, **0 SPILL, 408 OBSERVE**
  (two ABOVE −24.48px observes on P7: Korean text '해요' / '?»' at y=1260.4
  above box (1439.5,1284.8,422.5,547.0) — pre-existing core state, box layout
  core-identical).
- **D2 gap check** (`scratch-fanout-ko-pt-dec08/d2_gap_check.py`, en-pt
  method — measure rendered glyph gaps at KO↔PT script junctions on the
  print PDF): **CLEAN**. 19 junctions measured, all gaps 3.18–6.12 SVG units
  (normal space ~5 at 20.5pt; P8 keys ~3.25 at smaller size): P3 "DDP,
  보신각" 6.07, P5 "'Afterglow', 김지웅의" 6.07, "DAY6 스페셜" 6.12, "SBS
  가요대전은" 6.10, "KSPO 돔에서" 6.07, P8 "DAY6 콘서트는" 3.27, "SBS
  가요대전은" 3.18, P4 "KIA 타이거즈가" 6.05, P3 "tvN 월화드라마" 6.10,
  P7 "de 「中」" 4.74, "usa-se 「을」" 4.78, "usa-se 「은」" 4.78, P8 keys
  "피처링했어요. — sujeito" / "열려요. — sujeito" / "가요. — Ordem: sujeito" /
  "봐요. — Ordem: sujeito" / "타요. — Use-se 「에」" 3.25 each; controls
  "Página 1 de 8" 4.15, "O ciberataque à LG" 3.25. Two NOT FOUNDs, both
  explained: P7 "usa-se 「열리다」" is a line-wrap point (line breaks after
  "usa-se", "「열리다」." starts the next line — correct typesetting); P2
  "독감이 빠르게" — Hangul word spaces render as advances, not space glyphs
  (measured gaps 6.15 / 8.58 SVG units — normal). D2 fix from the core
  (`svglib.py` ~line 399) is present in this edition via the copy.
- **Three-way key check** (`three_way_check.py`): (a) registry keys vs core:
  **146/150**, diffs exactly [137, 138, 139, 150] (the 3 translated model
  answers + the translated Q150 label); Q140 key stays Korean. (b) printed
  keys in the PDF answers block: **149/149** (excl. Q150); Q150 prints
  "150. ✓ Ver o modelo na secção H desta página (151 caracteres)". (c)
  key-in-article: **48/48** (Completar-a-frase first words all in the text).
- Text layer: pdftotext print vs web byte-identical, 53,526 bytes each.
- Leakage scan: 0 hits for `TO-FILL` / `TODO` / `FIXME` / `ko-zh-cn` /
  `ko-en` / `2026-w50` in `.text.md` and extracted text.
- Visual sweep: all 8 rendered cards read in full in self-proofread round 1
  (`proofread-round1-self.md`) — 0 findings in the fan-out layer; P1 drop
  cap verified by crop ("1" is the "1" of "12월 6일").
- ABSTRACT.txt: 428 bytes, single line, no ASCII double quotes; Portuguese;
  contains masthead, target language, A2–B2, 150 exercises, real topics (LG
  cyberattack, flu 48.2, Signal eps 4–5, two films Dec 16, FC Seoul title,
  relegation playoff).
- **Not done here (per brief): no commit, no push, no publish, no Discord.
  Completion ≠ final draft — an independent proofread round follows.**

## Fix record (fan-out → final)

See `FIX-LOG.md` in this dir. Summary: translation map built from the ko-en
map (232 entries) + 16 extra; P8-keys overflow fixed in 2 rounds by shortening
17 Portuguese answer notes (SOP §1.1 step 2: each answer note to one line;
keys/stems/facts untouched); render lock claimed on the 3rd driver attempt
(22:20:21Z, render rc=0 22:25:00Z, webpdf rc=0 22:26:42Z, lock released
cleanly); no other agent's lock touched at any point.

## Stray files (from the wholesale core copy — coordinator's call)

The edition dir still holds core files carried over by the wholesale copy:
`2026-w51-ko-zh-cn.text.md`, `check_core.py`, `check_gloss.py`, `textmd.py`,
core `proofread-round1/2/3.md`. Not deleted (cleanup is the coordinator's
call). `WEEKLY-KIT.md` and `FIX-LOG.md` in this dir are the fan-out's own
(rewritten); `proofread-round1-self.md` is the fan-out's self-proofread.
