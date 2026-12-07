**Verdict: FINAL — 0 issues.**

# Proofread round 1 (independent) — 2026-w51-ru-pt

Date: 2026-12-07. Proofreader: independent proofreader (not the fan-out builder).
Scope: full fresh check of the rendered products (SVG + cards + both PDFs),
all gates re-run from scratch, Russian target layer vs core-ru byte-compared,
Portuguese explanation layer read in full (878 lines). Builder's
`proofread-round1.md` was read only after my own checks, as a cross-check —
no finding below relies on it.

Work notes (scratch): `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ru-pt-dec07/`
(`run.log`, `freeze-diff.json`, `p8-extract/compare.json`, `occlusion.json`,
`boxtitle.log`, `spill.log`, `gates.log`, `check_core.log`, `junctions-pt/core.json`,
`qc/*.png` crops). `run.py` was run only in the scratch build copy, never in
the edition dir; edition SVG hashes re-verified unchanged afterwards (§8).

## §1 Target layer (Russian) vs core-ru — identical

- Pages 8, exercises 150, levels A2 41 / B1 84 / B2 25, types Completar frases 54 /
  Escolha múltipla 55 / Associação de palavras 20 / Construção de frases 12 /
  Transformação 4 / Parafrasear 4 / Escrita 1 (scratch `run.py` rc=0, TOTAL 150).
- Exercise stems + key answers, text.md line-by-line vs
  `core-ru/2026-w51-ru-core.text.md`: 130 `[level · type]` lines + 20 matching-pair
  lines (`25–28`, `39–42`, `57–60`, `75–78`, `141–144`) — **0 stem diffs,
  0 key-answer diffs**. The only apparent diff is ex. 150 (essay, no single
  answer — explanation text, expected). Ex. 71 key `трилогия` unchanged
  (body line + appendix line 71, both).
- Answers appendix: 150/150 present, in order, answer tokens identical to core
  except ex. 150 (same essay reason). Model essay byte-identical to core, 86 words.
- All other differing text.md lines are explanation layer only: section-heading
  PT glosses (`### … · EM CIFRAS / AGORA TU / OS MÉDIA …`), gloss boxes (`>`),
  instructions (`*…*`), clinic notes, P7 disclosure, quotes glosses, answers notes.
  No article body paragraph differs (except the P6 chart disclaimer, which keeps
  the Russian sentence and appends its PT translation — see §2).
- P5 box title `«ПРОСТОКВАШИНО»` 24pt at x=1475.6, y=738.5 — identical size and
  position to core (`p5-molodezh.svg`, both). The +40.3px `КТО` overflow is the
  inherited core geometry, verified by the core's own run in the same
  `boxtitle_check.py` invocation (§4), observe-do-not-fix. P5 last ink baseline
  2557.225 (measured from SVG), footer clearance 38.8px.
- Palladium sentence (P6): NEW sentence present 1×, OLD sentence 0×, in
  `content56.py`, `2026-w51-ru-pt.text.md`, the P6 SVG joined text, the P6 card
  (read on the card), and both PDFs' extracted text:
  «О работе сообщили 2 декабря: она вышла в журнале Nature Communications
  11 сентября.» Core SVG carries the same NEW sentence (its shipped PDFs still
  carrying the OLD sentence is outside this edition; core KIT §2 P6 line is
  stale doc text, also outside this edition).

## §2 Explanation layer — all Portuguese, correct

- Full read of `2026-w51-ru-pt.text.md` (878 lines). Portuguese is correct,
  idiomatic European Portuguese throughout: `tu` register used consistently
  (`Lê`, `Completa`, `Associa`, `E TU?`, `AGORA TU`); `ecrã`, `secção`, `aspeto`,
  `comboio`, `mil milhões`, `2,46 mil milhões`, `27 %` / `18 %` (space before %),
  `em Calgary`, `tempo` (not `tiempo`).
- Spanish-residue scan (fresh, tight Spanish-only word list over text.md,
  ABSTRACT.txt and all `content*.py`): **0 residue**. `tiempo` 0 hits,
  `en Calgary` 0 hits, `em Calgary` 2 hits (ex. 50 + answer 50). The only hits
  were false positives of the scan itself (`outra vez`, `Cada resposta…` are
  Portuguese; `y`/`y0` are Python variables in code, not text).
- `ABSTRACT.txt`: Portuguese, 0 Cyrillic chars; week 14–20 Dec 2026, 150 exercises,
  practice framing («150 exercícios com respostas e explicações em português»).
- P7 disclosure correct: «Não chegou nenhuma carta real: aqui ficam exemplos da
  redação. A promessa fica para o VOL.9.» Clinic notes correct
  (`As datas vão no genitivo: «17 декабря».`, `«Na каток» — para onde? «На катке» — onde?`,
  `«На коньках», e não «на коньки».`, `«Чемпионат» é o sujeito, vai no início.`).
- Weekdays verified with `date -d` (Europe/Lisbon): 9 Wed, 10 Thu, 11 Fri, 12 Sat,
  13 Sun, 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 30 Dec Wed,
  11 Jan 2027 Mon — all match the printed labels (P4 table Чт 10.12 / Пт 11.12 /
  Сб 12.12 / Вс 13.12 / Вт 15.12 / Ср 16.12 / Чт 17.12; P6 calendar 14 пн … 20 вс,
  19–20 highlighted; ex. 113 note «segunda-feira 14 de dezembro»).
- P6 chart 34/27/21/18% with bilingual disclaimer, rendered on the card:
  «Это учебный опрос редакции для упражнений — не настоящая статистика.
  É um inquérito de prática elaborado pela redação para os exercícios, não são
  estatísticas reais.» (The plural `não são` with elided subject = the chart
  data; mirrors the ru-es sibling's «no estadísticas reales» and is fuller than it.
  Checked and accepted, not a finding.)

## §3 Geometry — 0 flags, cards viewed, P8 baseline measured

- `occlusion_audit.py` (edition svg, `--core` core svg): selftest OK,
  **0 flags, 0 NEW vs core**.
- `spill_sweep.py` (edition + core): **0 SPILL** both (pt 35 boxes, 204 candidates).
- `gates.py` (edition dir): **17/17 PASS**, FAILURES: none (TO-FILL == 10,
  footer VOL.8, P6 chart labels 0% coverage, gloss headwords 0 missing,
  P7 quotes 8× with page tags, readers-corner disclosure, images 3/3,
  P1 headline 42 chars ≤ 56, same-baseline collisions 0, page-frame crossings 0).
- `check_core.py`: rc=0, golden BAD 0, gloss fails 0, orphan line-starts [],
  same-baseline collisions 0.
- `dump_cjk.py`: rc=0, only U+3000 separators.
- All 8 cards viewed (1950×2700 PNGs): P1 masthead/headline/lead, `EM CIFRAS`
  box title fits its cream box, badge line, weather TO-FILL, Red Square image +
  caption, quiz 7–10; P2 gloss boxes fit, exercises 11–28, rink image + caption;
  P3 exercises 29–46, Navka TO-FILL; P4 Cup + KHL tables with TO-FILL scores,
  exercises 47–64; P5 exercises 65–82, «Ёлки 13» TO-FILL, `КТО` overflow visible
  (inherited, §4); P6 palladium paragraph, calendar, chart, exercises 83–100;
  P7 A2/B1/B2 columns + clinic + word box + letters box + disclosure, Pushkin
  portrait + caption, 8 quotes + page tags, VOL.9 band; P8 sections A–H, model
  essay, answers appendix. No occlusion, no overflow, no orphaned word anywhere.
- **P8 last baseline measured from the rendered SVG (NOT flow cursor):
  y=2547.277**, key 119 «119. A — 11 de janeiro» (x=989.0), inside the 2560
  guide, footer hline 2596, clearance 48.7px. Confirms the builder's 2547.277
  exactly. Both PDFs 8 pages, min font 9.75pt (PyMuPDF spans, print + web).

## §4 boxtitle + spill — only the 2 inherited items

- `boxtitle_check.py` (edition + core, one invocation): pt run shows P1 [BODY]
  observe +16.7px `2026 ` and P5 [TITLE] DEFECT +40.3px `КТО`; the core run in
  the same invocation shows P1 [BODY] DEFECT +16.7px `2026 ` and P5 [TITLE]
  DEFECT +40.3px `КТО` — **identical values, inherited core geometry**.
  The tool's `regression vs core (core -78.0px)` line on the P5 item was
  disregarded as instructed (proven unreliable); the direct core run is the
  evidence. No other DEFECT. P1 `EM CIFRAS` (23pt, x=801.4) is not flagged
  and visibly fits its box on the P1 card.

## §5 D2 junctions — 411 / 193 re-measured, 0 real defects

- Re-ran `junctions.py` fresh on both SVG sets: **pt 411 junctions, 193 with
  ink-bbox gap < 1.0px; core 489 / 250** — exact match to the builder's numbers.
- Every one of the 193 has a core counterpart with identical words and identical
  gap (0 unmatched by word+gap); 191 are digit→Cyrillic (`11 декабря`,
  `14–18 декабря`, `34 площадках`, `100 метров`, `2026 года`, …), 2 are Roman
  numeral→Cyrillic (`XVIII века` −0.4, `XXVI зимний` 0.0), both byte-identical
  in the core at identical coordinates. 19 of the 193 sit at a different y than
  in the core (PT notes reflowed the exercise columns) but are the same words
  with the same gap — reflow, not new junctions.
- 6 worst-gap crops viewed at 4× on the rendered cards (`qc/*.png`):
  p3 `1 января` −0.5, p6 `14–18 декабря` −0.5, p1 `11 декабря` −0.4,
  p2 `34 площадках` −0.4, p3 `XVIII века` −0.4, p3 `XXVI зимний` 0.0 —
  **glyphs visibly separated in every crop**; the sub-1px ink-bbox overlaps are
  measurement artefacts (antialiasing/overhang), not touching glyphs.
  0 real D2 defects. No space eaten at any Russian↔Portuguese boundary.

## §6 P8 keys, print/web identity, freeze, TO-FILL

- `p8.py extract --total 150`: noted set **150/150**; `compare` vs core:
  **CLEAN, missing=[] extra_count=0 uncertain=[] keydiff=[]**.
- Print vs web PDF extracted text (`pdftotext -layout`): **byte-identical,
  111,186 B each**.
- `freeze.py baseline` (core re-run): **8/8 SVGs byte-identical**, core SVGs
  unchanged by the run. `freeze.py diff` (core vs edition) on my fresh JSON:
  added CJK 51 (U+3000 only), added Latin 385 — adjudicated with
  `adjudicate_w51.py` on my own diff JSON: **bad_removed=0, bad_added=0,
  a4_only=0, PASS** (removed strings are Russian explanation fragments +
  the P6 OLD-sentence fragments; added strings are Portuguese values).
- TO-FILL: **10 occurrences** (9 lines; line 331 carries 2), verbatim from core,
  all future tense, unfilled: P1 GP Final, P4 Cup scores ×3 + Итоги, P4 closing
  para ×2, P5 «Ёлки 13», P1 weather, P3 Navka show. Nothing invented.
- Scratch `run.py` re-run reproduces the edition SVGs byte-for-byte (all 8
  hashes match); edition SVG hashes match WEEKLY-KIT.md §3 exactly, and were
  re-verified unchanged after all my work (no edition file modified except this
  report, as tasked; no commit, no push).

## §7 Notes (checked, not findings)

- P6 disclaimer wording, see §2 (accepted).
- `СЕЙЧАС ВЫ · AGORA TU` / `А ВЫ? · E TU?`: `tu` register is the edition-wide
  choice (all instructions use `tu` forms); consistent, not an error.
- P3 column break «1–24 декабря в Пушкинском / музее» is normal newspaper flow
  (continuation at the top of the next column), not an orphan.
- `## Answers` in the `.text.md` export is inherited scaffolding, identical in
  the core and in W50 ru-pt (line 706) — not a defect.
- The `��` seen in one tool dump of text.md line 539 was a display artefact of
  that tool call, not file corruption: both text.md files decode as valid UTF-8
  and the line reads «экономят время» intact.

## §8 Findings

None.

**Verdict: FINAL — 0 issues.**
