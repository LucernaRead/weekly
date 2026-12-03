# PROOFREAD — ROUND 1 (independent) — A Lucerna VOL.7 (2026-W50)

**Edition:** 2026-W50, week of 7–13 December 2026 · **VOL.7** · target Portuguese, reader English
**Proofer:** independent (no relation to the build) · **Date:** 2026-11-30
**Object verified:** 8 cards PNG (`cards/`), print PDF `A-Lucerna-VOL7.pdf`
(13,533,917 B, 8 pp., sha256 `5a534acb0277b15a94a5bbe87b98736afd86682da36ba21efb755b131520c087`),
web PDF `2026-w50-pt-en.web.pdf` (1,046,510 B, 8 pp.,
sha256 `55d04ebb4273386488d95782c9a1aa5e326127e5cf23c4be298023db494bb8d4`),
8 SVG (`svg/`), `2026-w50-pt-en.text.md` (40,589 B, sha256
`5d8171ef96865edc0cd3cc827c44b87977168dda61e52d164bb902b4a5940d7a`),
`ABSTRACT.txt`, builder KIT, core `2026-w50-pt-pt` (incl. its proofread rounds 1–2).
All three SHA-256s match the KIT — the files verified are the ones the builder shipped.
**Method:** full read of the edition `.text.md` (1,038 lines) + source-level diff of
every build file core vs edition (`content12/34/56/7/8.py`, `bslib4.py`, `svglib.py`,
`render.py`, `run.py`); visual check of all 8 cards one by one; all 150 answers
re-verified (keys via `p8.py compare` + every English answer note read against its
stem and key, with stem/note verb-form consistency checked per the Q75 lesson);
dates/weekdays re-checked with `date` (America/Sao_Paulo); independent re-runs of
the gates (`gates.py`, `occlusion_audit.py`, `p8.py`, `freeze.py baseline` + `diff`).
No edition file was modified — only this report.

## Conclusion

**NOT FINALIZED — 1 problem (1 medium + 0 minor).**
The builder must fix it, re-render the edition, and submit it to a new full
proofreading round (SOP §8.4: any finding → fix the source → re-render →
a new full round; zero problems in a whole round = finalized).

## Finding

### MEDIUM

**M1 — P5: two lines of the "OS JOVENS EM NÚMEROS" box are in English, one stays in Portuguese — frozen Portuguese body text was translated.**
- Position: P5, right column, box "OS JOVENS EM NÚMEROS".
- What the page shows (card `p5-jovens.png`, confirmed in `svg/p5-jovens.svg`):
  1. "A Fuvest tem cerca de 31,7 mil convocados para a 2ª fase." (Portuguese)
  2. "Unesp has 65,706 candidates for 5,850 places." (English)
  3. "CCXP26 ran from Thursday 3 to Sunday 6." (English)
- Evidence: the core has all three lines in Portuguese (`core-pt/content56.py`,
  `facts = [...]`, lines 34–36). The edition's `content56.py` lines 35–36 replace
  lines 2–3 with the English sentences, while line 1 is untouched — so one box
  now mixes two languages. The English facts themselves are correct (65,706
  candidates / 5,850 places; Thursday 3 and Sunday 6 December 2026 both check
  out with `date`), so this is a freeze/consistency defect, not a factual error.
- Why it happened (root cause, verified in the fan-out machinery): the two
  sentences are also P8 answer notes (Q67, Q68), so the builder put them in the
  `EX_NOTES` translation table (`scratch-pt-fanout-A/tables_en50.py`, lines
  120–121). The string-keyed transform then replaced **every** occurrence —
  including the body-text occurrence in the `facts` list. A whole-string scan
  of all translated keys against the core sources confirms these two lines are
  the **only** body-text strings caught this way: every other non-note match is
  legitimate furniture / gloss / match-definition / quote-caption text.
- Why the KIT missed it: the KIT's freeze claim ("379/383 frozen strings present,
  4 absent = the `E você?` prompts") is wrong. `freeze_adjudicate2.py` builds its
  frozen set by excluding **all** `EX_NOTES` keys wholesale, so a body occurrence
  of a note string is never checked. The two facts-box lines are absent from the
  edition in Portuguese, and the adjudicator never saw them.
- Precedent: W49 did **not** do this — in `2026-w49-pt-en/content56.py` the
  `facts` list is byte-identical to the W49 core (all three lines Portuguese).
  The other recap boxes in **this** edition also stayed Portuguese (P1 "A SEMANA
  EM NÚMEROS", P2 day-by-day, P3 "OS DOMINGOS DO ADVENTO", P4 "OS NÚMEROS" and
  "A SEMANA DO FUTEBOL", P6 charts), so the P5 box is the lone exception.
- Fix: restore the two Portuguese lines in the `facts` list of
  `2026-w50-pt-en/content56.py` only — the P8 answer notes for Q67/Q68 stay in
  English (they are explanation layer and are correct). Then re-render and
  re-run a full proofread round. (Tool note, for the coordinator, not a second
  finding: `freeze_adjudicate2.py` should not exempt note-table keys that also
  occur as body text, or the transform should scope note mappings to note
  contexts only.)

## Checks that passed

- **Numbering:** 1–150 continuous, no gaps or repeats (`p8.py extract --total 150`
  = 150/150; `compare` vs core CLEAN, missing=[] extra=0 keydiff=[]).
  Distribution: P1 1–10 · P2 11–28 · P3 29–46 · P4 47–64 · P5 65–82 · P6 83–100 ·
  P7 101–112 · P8 113–150.
- **Answers, all 150 re-verified:** the keys are identical to the core (whose
  round 2 verified all 150 keys correct against stems, texts and charts), and
  every English P8 note was read against its stem and key. Stem/note verb-form
  consistency (the Q75 lesson) holds throughout: e.g. Q36 stem "vamos ver a
  árvore ___ ." / key "acender" (infinitive) / note "acender = to make the light
  start"; Q104 "«comparar»: the «nós» form is «comparamos»" (key B comparamos);
  Q108 "«venceram» is the past tense of «vencer» in the plural" (key B venceram);
  Q109–111 future-subjunctive notes give chegar / ganhar / tiver, matching keys
  chegar / ganhar / tiver; Q137–140 rewrite notes ("In the past, «é» becomes
  «foi»", "use «vai + infinitive»", "«venceu» becomes «venceram»") match keys;
  matching exercises 25–28 / 52–55 / 70–75 / 97–100 / 141–144: letters in the
  notes match the printed definition letters (verified against the SVG layout,
  e.g. P4: a = rodada, b = rebaixamento, c = taça, d = piloto; keys 52=b, 53=a,
  54=d, 55=c). The `.text.md` export interleaves matching rows and looks swapped
  at first glance — that is an export flattening artifact, not a content error.
- **Frozen Portuguese body, apart from M1:** source diff core vs edition shows
  changes only in the explanation layer (furniture, glosses, bridges,
  instructions, answer notes, "E você?" tails, P7 quote captions, editor's
  notes) plus the two M1 lines. All article paragraphs, headlines, stems,
  options, captions, TO-FILL markers and answer keys are byte-identical to the
  core. No stray Portuguese left in the explanation layer (12 PT
  furniture/instruction patterns searched in the edition SVGs: 0 occurrences).
  "Note |" as the gloss header follows the W49 pt-en precedent
  (`bslib4.py:199` in both weeks).
- **English explanation layer is native:** read in full (glosses, bridges,
  instructions, all 150 P8 notes, quote captions, editor's notes). Consistent
  British English (metres, colour, instalment, "Flamengo are", "Palmeiras have");
  no machine-translation phrasing found. English weekday names in the notes all
  check out with `date`: Wednesday 2, Thursday 3, Saturday 5, Sunday 6,
  Monday 7, Sunday 13, Friday 18, "the 20th falls on a Sunday" (20 Dec = Sunday),
  Friday 25 December, Sunday 6 December; "31 August 2026" and "11 February 2027"
  carry no weekday claim (31 Aug 2026 = Monday, 11 Feb 2027 = Thursday).
- **Print = web text:** `pdftotext` of both PDFs 47,411 bytes each, diff 0 lines;
  text layer present in both; web PDF 1,046,510 B < 7 MB; 8 pages each.
- **P8 minimum font:** 9.75pt measured (PyMuPDF, both PDFs p. 8; min 9.75, max
  34.5) — exactly the SOP §1.1 floor, as the KIT states.
- **TO-FILL (7 items A–G, 12 markers):** 12 occurrences in the edition SVGs,
  same as the core (P1×2, P4×6, P5×4); all honest markers, no score, winner or
  date pre-written; the P4 press-time note ("esta edição fechou em 30 de
  novembro…") is intact.
- **Dates and weekdays in the body:** unchanged from the core (verified in core
  rounds 1–2); the P7 preview (VOL.8) dates all check out (Sun 20, Mon 21 17h50,
  Tue 15 + Wed 16 Enem, Thu 17 premieres, Sat 26 Encontro, Fri 25 Christmas).
- **P7 "FRASES DA SEMANA":** 8/8 quotes verbatim from this issue's texts, with
  the right page (gates check + visual); English captions correct.
- **Glossaries:** P2–P6, 5 items per page (25 total), all headwords appear in the
  text (gates check); the P3 word box reads on one line
  "árvore · vela · acender · estreia · inventa · Natal" (round-1 M1 fix held);
  the three orphaned section titles from core round 1 (P2 D, P4 B, P5 C) sit with
  their items (fix held).
- **Images:** 5/5 PD/CC0 with caption and credit (gates check + visual):
  Garrincha stadium (P1), Honthorst (P3), library (P5), Lusíadas 1572 (P7),
  Rua 25 de Março 1894 (P8). No cropped faces, no overflow, no overlap on any
  card; no thin line through any text seen on any of the 8 cards.
- **Masthead / furniture:** "A Lucerna" masthead; "PORTUGUESE WEEKLY VOL.7";
  "TEXT IN PORTUGUESE　EXPLANATIONS IN ENGLISH — THE EDITION FOR
  ENGLISH-SPEAKING READERS"; footer "A Lucerna　VOL.7　Text in Portuguese
  Explanations in English" + "Page N of 8" on all 8 pages; P8 separator stays
  PT ("— Página n —") per the W49 precedent noted in the KIT.
- **Headline:** 34 non-space characters (≤ 56). **Model text Q150:** 85 words by
  the declared criterion (same text as the core, verified in core round 2).
- **ABSTRACT.txt:** English one-liner, no ASCII double quotes, 456 bytes; real
  themes of the issue (Copa final Grêmio × Palmeiras Sun 6 Dec, Palmeiras'
  fourth Libertadores title, round 38, Fuvest/Unesp second phases, second
  13th-month instalment, Ibirapuera tree, planned R$ 1,741 minimum wage),
  "150 exercises", "levels A2–B2". No facts from outside the issue.
- **Levels:** every exercise carries [A2]/[B1]/[B2]; page progression matches the
  core (P1 A2 · P2 A2 · P3 A2→B1 · P4 B1 · P5 B1 · P6 B2 · P7 A2/B1/B2 · P8 mixed).
- **No international politics:** full-text sweep — the English layer introduces
  no wars, geopolitics, diplomacy or partisan politics; the Abu Dhabi GP enters
  only as a race. No anniversary-as-theme. No Portuguese minimum wage.
- **VOL.6 (W49) promises:** carried by the core (verified in core round 2);
  nothing in the fan-out changes them.

## Mechanical gates (independent re-runs, outputs in `scratch-pt-en-proof1/`)

| Gate | Result |
|---|---|
| `gates.py` (edition) | **17/17 PASS**, FAILURES: none (`gates-rerun.log`) |
| `tools/p8.py extract --total 150` | **PASS** — noted set 150/150 (`p8-extract.log`, `p8-extract.json`) |
| `tools/p8.py compare` (core vs edition P8) | **CLEAN** — missing=[] extra_count=0 keydiff=[] (`p8-compare.log`) |
| `tools/occlusion_audit.py svg --core svg` | **PASS** — selftest OK (6 planted classes fired, clean controls silent), **0 flags** (`occlusion.log`, `occlusion.json`) |
| `tools/freeze.py baseline` (edition build) | **PASS** — 8/8 SVGs byte-identical; shipped SVGs unchanged by the run (`freeze-base.log`) |
| `tools/freeze.py diff` (core vs edition) | added CJK 3 (all U+3000), added Latin 392 — matches the KIT numbers exactly (`freeze-diff.log`, `freeze-diff.json`); note: the 392 include the two M1 English lines, which the tool does not distinguish from explanation-layer additions |
| print vs web `pdftotext` | 47,411 bytes each, diff 0 |
| P8 minimum font (PyMuPDF, both PDFs p. 8) | **9.75pt** (SOP §1.1 floor) |
| 150 questions | **150/150 verified** (keys + English notes, stem/note form consistency) |

## Not independently re-verified in this round

External facts already verified in core proofread rounds 1–2 (Libertadores final,
round-37 table, Qatar GP, PLOA 2027 / R$ 1,741 / INPC 4.93% / GDP 2.3%, Copa
final ticket prices, Enem re-application, Fuvest, Unesp, the 13 capitals,
Ibirapuera tree, "Vingadores: Doutor Destino" 17 Dec premiere, Rio Réveillon)
were **not** re-verified externally here: the Portuguese body carrying them is
frozen and byte-identical to the core, and the English layer restates them
without changing any number, date or name (each restatement was checked against
its Portuguese original above). Nothing in this is a finding — it is a stated
limit of this round.

## Review record

- Full text read (`.text.md`, 1,038 lines) + source diff of all build files
  core vs edition + all 8 cards viewed one by one.
- All dates/weekdays checked with `date`; all 150 answers re-verified
  (keys + notes); minimum-wage arithmetic and model-text word count accepted
  from core round 2 (same frozen text).
- Tools re-run by the reviewer (builder outputs not reused); outputs in
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-en-proof1/`
  (`gates-rerun.log`, `p8-extract.log/.json`, `p8-compare.log/.json`,
  `occlusion.log/.json`, `freeze-base.log`, `freeze-diff.log/.json`,
  `text-diff.txt`, `print.txt`, `web.txt`).
- Resources: no rendering done by the reviewer (read-only + tools; the render
  lock was not needed). No build code was changed — only this report.
