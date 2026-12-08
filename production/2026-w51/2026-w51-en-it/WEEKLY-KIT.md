# WEEKLY-KIT — 2026-w51-en-it

Edition: English target × Italian reader, VOL.8, week
14–20 December 2026. Slug `2026-w51-en-it`.

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-en/`
  (build 4, 2026-12-07 13:12 UTC). Independent proofread round 3:
  **Verdict: FINAL — 0 issues.** Core print PDF 16,610,773 B, sha256
  `70037e1d4d51f89da240c097c807522fb81c5b7eef8dfaaf0856db6181773783`;
  core web PDF 1,837,288 B, sha256
  `9884573bce1250382ffc38ef54c402bde00baeb7f467689131d74ab34e9f7b9c`.
- Reference: W50 en-it fan-out (the pair precedent for which strings
  are translated) and the W51 en-zh-cn fan-out (its KIT, proofread
  record and scratch scripts).
- SOP: `hidden_files/w51/SOP-2026-w51.md`.
- Scratch (this build): `hidden_files/w51/scratch-fanout-en-it-dec07/`
  (map.json, apply_map.py, build1.log, build2.log, render.log,
  registry.json, dump_reg2.log, render_driver.sh, export_text_fanout.py,
  three_way_check.py, check_printed_keys_svg.py, freeze1, print.txt,
  web.txt, diff_core_side.txt, diff_it_side.txt).

## Build

- Copied the core's build sources (content12/34/56/7/8.py, bslib4.py,
  svglib.py, run.py, render.py, dump_reg.py, assets/) unchanged, then
  applied a 165-entry literal translation map (scratch `map.json`,
  applied by `apply_map.py` with per-entry count verification; the
  applier aborts without writing on any count mismatch and checks for
  U+FFFD). Changed lines vs core (diff `^[<>]` count): content12 106,
  content34 120, content56 120, content7 68, content8 92, bslib4 6,
  render.py 2, dump_reg.py 2. `.text.md` diff vs core: 408 changed
  lines; every one is an explanation-layer string, a registry-note /
  type-name line in the Answers appendix, or a furniture line — no
  article paragraph, stem, key, caption, chart figure or model-text
  line changed.
- run.py: rc=0, zero warnings, TOTAL 150 exercises, MODEL 99 words.
  Flow ends (build 3, final): P1-headline 1756/1828; P1-countries
  2264/2300; P1-quiz 2487/2560; P2-feature 387/1540; P2-ex 2231/2560;
  P3-main 1775/2560; P3-col3 1594/2560; P4-main 1345/2560; P4-col3
  1535/2560; P5-main 1375/2560; P5-col3 1656/2560; P6-main 2441/2560;
  P6-col3 1259/2560; P7-main 1871/2560 (cascade build 4: was 1919, golden
  block tightened, see FIX-LOG.md); P7-col3 2005/2560; P8-battery
  1269/1555; P8-keys 2532/2560 (inside; lowest printed baseline
  y=2558.8, footer hline 2596 — 37.2 px clean gap, verified by eye
  on the P8 card and by SVG measurement).
- 150 exercises; by page 10/17/18/18/18/18/12/39; A2 58 / B1 68 /
  B2 24. Types (Italian names): Completa la frase 33, Scelta
  multipla 45, Riscrivi 16, Abbina le parole 20, Lettura di un
  grafico 6, Completa la frase d'oro 6, Condizionale 1, Passivo 1,
  Correggi l'errore 4, Testo con buchi 8, Parafrasi 4, Dialogo 5,
  Scrittura 1.
- Print PDF: `The-Lucerna-VOL8-en-it.pdf` — 16,615,083 B, sha256
  `fc02bb9a16f9e6330007b37474f59e8cc892da6bb8f7fb6030a42fb5ac016641`
  (cascade build 4; was 16,615,044 B,
  `d785ad01b46793f2f5f29e4ba8da312c43c47778ea3cb205b540991091958d8e`).
- Web PDF: `The-Lucerna-VOL8-en-it.web.pdf` — 1,841,599 B, sha256
  `d05352b8bc52fb67feef4aa0a1ceca14d4614ca19c68d7ba49189548708cd8c0`
  (cascade build 4; was 1,841,559 B,
  `a43874d336ddf11987223c3447173ec77fe84b973f09040c5c201ce21c75f75d`)
  (via `tools/webpdf.py svg/ …`; 100 distinct chars).
- Text export: `2026-w51-en-it.text.md`, 51,864 B, sha256
  `ab9b7c82c4920d51b9422f567239ed9e3ec1d8a5a4fe4a653bbdc7907cf3c8a9`
  (cascade build 4; was 51,778 B,
  `b113b1e9188e608f98d5f47957597d97869fb4527667b1ca1d349405a1c356da`)
  (exported from the build sources, not from the PDF).
- ABSTRACT.txt: Italian, one line, names VOL.8, no ASCII double
  quotes (409 B).

## Gates (final render, 2026-12-07 17:19–17:22Z)

- run.py: zero warnings.
- freeze.py baseline (core self-reproduction): 8/8 byte-identical.
- p8.py extract: 75/150 noted; compare vs core EXTRA_ONLY,
  missing=[], extra=[41] (adjudicated acceptance per DECISION.md —
  Italian note "tormentone c" is 12 chars so it prints on the P3
  key line, core "catchphrase c" is 13 so it does not),
  keydiff=[150] (translated Q150 open-question label, same as the
  W50 pair precedent and the W51 en-zh-cn sibling).
- occlusion_audit.py: 0 flags (selftest OK).
- pdftotext print vs web: byte-identical (46,648 B; cascade build 4
  re-render 2026-12-07 20:12–20:14Z, was 46,555 B).
- Three-way key check: (a) registry keys vs core 149/150 (only
  Q150 translated label); (b) registry vs P8-SVG printed keys
  150/150 exact (para-aware parse of p8-test.svg; the naive
  PDF-text parse glues page-group headers to adjacent entries and
  is not used); (c) key-in-article 150 checked, 0 missing.

## Translation decisions

Translated into Italian (W50 pair precedent): masthead furniture
lines ("WEEKLY IN ENGLISH Una volta a settimana La vita vera, in
inglese"; kicker "SETTIMANALE INGLESE · VOL.8 · CITY · SPOTY ·
THE JUNGLE", spacing measured 8.2 to match the core kicker width
1612.1 px → 1613.0 px; learners' line "TESTI IN INGLESE
SPIEGAZIONI IN ITALIANO — L'EDIZIONE PER I LETTORI ITALIANI"),
gloss/bridge strings, exercise type names + registry notes, `instr`
values, match-set label lists, quiz instructions, P2 etvous
("AND YOU?"), "Three ways to say the date", P7 glosses/bridges/
drills/clinic notes, Readers' Corner promise + disclosure paras
(VOL.7→VOL.8 / VOL.8→VOL.9 rollover), P8 ANSWERS header / page
separators ("— PAGINA {pg} —") / "Opzioni:", footer left ("The
Lucerna　SETTIMANALE INGLESE VOL.8　TESTI IN INGLESE　SPIEGAZIONI
IN ITALIANO"), footer right ("Pagina {n} di 8"), gloss prefix
("Nota — "), bridge prefix ("Nota: "), P1 word-of-the-week
headword prefix ("Verdict. ").

Kept English (byte-identical to core): section heads, band
subtitles, box titles, article paras, captions + credits, TO-FILL
box bodies, P7 language-column `f.para` lines, golden-sentence
attributions, example-letter body, model text, cloze/dialogue
passages, writing instruction, phrase panels, "From page N of this
issue".

Type names: Complete the sentence→Completa la frase, Multiple
choice→Scelta multipla, Rewrite→Riscrivi, Match the words→Abbina
le parole, Chart reading→Lettura di un grafico, Fill in the golden
sentence→Completa la frase d'oro, Conditional→Condizionale,
Passive→Passivo, Correct the mistake→Correggi l'errore,
Cloze→Testo con buchi, Paraphrase→Parafrasi, Dialogue→Dialogo,
Writing→Scrittura. instr: Fill in→Completa, Rewrite→Riscrivi,
Match the words→Abbina le parole, Correct it→Correggi.
content8.py type-check tuple updated to `("Correggi l'errore",
"Lettura di un grafico")`.

Conventions: dates abbreviated `ven. 18 dic.` / `lun. 7 dic.` /
`sab. 19 dic.` / `dom. 13 dic.`; £ amounts as `N sterline`; large
numbers Italian style (`1.536.000`, `3,79 miliardi`). Grammar
formulas kept in English: P8 D-item note `will + verb`, P7 drills
note `would + verb` (12 chars, prints on the P7 key line), Q71
key `accounts` unchanged.

P8-keys fit: 24 key notes shortened in build 2 (454 chars saved —
longest notes first, all kept >12 chars so none starts printing
on P1–P7 key lines, all still accurate glosses); then two more
in build 3 after p8 compare reported SHORT missing=[58, 106]:
Q58 note "punteggio complessivo b" (23) → "punteggio b" (11) and
Q106 note "would + verbo" (13) → "would + verb" (12), so both
print on their page-group key lines again. Compare is now
EXTRA_ONLY with missing=[].

## TO-FILL T1–T6 (carried over verbatim, none filled)

- T1 I'm a Celebrity winner (final Mon Dec 7, 9 p.m. ITV1).
- T2 SPOTY winner (announced Sun Dec 13, Salford).
- T3 Strictly winner (final Sat Dec 19, 6:30 p.m. BBC One).
- T4 Ashes 3rd Test result (Thu Dec 17–Mon Dec 21, Adelaide).
- T5 PL Matchweek 16 results (Sat Dec 19–Mon Dec 21).
- T6 Bank of England decision (Thu Dec 17, 12:00 noon).

## Standing rules honoured

- P6 "about 75%" market figure kept as in the core (round-3
  proofreader verified it as a fair approximation; Q84 key unaffected).
- F-MAIL: no real letter arrived; the editor's example letter +
  disclosure are printed, in Italian framing; no reader letter invented.
- EN story mix (non-US preference) unchanged — translation did not
  alter the mix.
- No commit, no push (parent handles insertion).
- Render lock: heavy contention on 2026-12-07 (zh-tw-pt, zh-tw-ja,
  en-ko, en-ja, zh-tw-ko, de-en, en-fr holders in sequence); the
  second render waited ~26 min (attempt 14/15) and released cleanly.
  Note: the first version of scratch `render_driver.sh` had a
  quoting bug in its release check (pattern `*\"$$\"*` expected
  literal quotes around the PID); fixed to `*$$*` before the second
  run — do not reuse the quoted form.

## Proofread record

- Self-proofread round 1: `proofread-round1.md` in this directory.
  0 defects found; no fixes.
- Independent proofread: pending (this edition is ready for it).
