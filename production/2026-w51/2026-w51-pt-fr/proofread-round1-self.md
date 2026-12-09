# Proofread round 1 (self) — W51 pt-fr fan-out, 2026-12-08

Builder self-pass over the exported text (2026-w51-pt-fr.text.md,
51.684 B, 1.333 lines, 150 exercises) + all gate outputs. This is a
SELF pass, not an independent proofread — FINAL certification requires
an independent round by a separate proofreader (SOP §8).

## Method

- Read the full exported text P1–P8 in order (headlines, articles,
  boxes, exercises, answers 1–150).
- Spot-checked answer keys against stems (Q22, Q56–59, Q80, Q113,
  Q123, Q125, Q141–144, Q150) — all consistent with the core registry
  (three-way check (a) 150/150, (c) 64/64).
- Checked every French explanation string for grammar, agreement,
  terminology (13e mois, 2e/1re tranche, futur du subjonctif,
  pretérito perfeito, jours abrégés mer./jeu./ven./sam./dim./lun./
  mar.) and for consistency where the same note repeats (Q6/Q49/Q115,
  Q15/Q23, Q76/Q77, Q44/Q46/Q133/Q136).
- Verified the TO-FILL box is carried over verbatim (P3 Multishow,
  1 occurrence) and the P7 readers' corner disclosure + VOL.9 preview
  are intact.

## Findings

**CLEAN — 0 issues found at text level.**

- French furniture: masthead (HUITIÈME ÉDITION, 14 AU 20 DÉCEMBRE
  2026, HEBDOMADAIRE PORTUGAIS, LE JOURNAL HEBDOMADAIRE…),
  top strip, footer « Page N sur 8 », bridges, glosses, captions,
  E VOCÊ? prompts, P7 bridges, readers' corner, P8 furniture
  (RÉPONSES, « Chaque question a une courte note. Le ✓ marque la
  question ouverte. », « — Page N — ») — all French, no Portuguese
  left in the explanation layer except intentional Portuguese
  headwords/terms (estreia, parcela, 13º, Fuvest, Enem, Pai Natal).
- Core layer untouched: articles, headlines, stems, keys, facts,
  figures (82 points, R$ 691, 8.147 vagas, 50,4 %, 8.193 deaths,
  65.706/5.850, dates) byte-identical to the core (registry keydiff
  [] vs core; freeze removed-string audit: every removed string is
  a translated note/footer/separator or a wrapped gloss fragment —
  0 article strings removed).
- Deliberate deviations from the W50 pt-fr precedent, both per the
  W51 brief + pt-de W51 precedent: (1) P8 page separators translated
  (« — Page {pg} — », W50 kept « — Página n — »); (2) E VOCÊ?
  prompts fully translated including the question (W50 kept the
  question in PT); (3) match_set instruction shortened to
  « Associez les mots » (W50 « Reliez chaque mot à sa définition »
  overflowed its one-line box at 295 px; the W51 core draws it on
  one line at x+196 with a ~226 px budget).
- Known non-defect carried over from the core: the closing note
  « Nota: esta edição fechou em 7 de dezembro… » stays in Portuguese
  (pt-de did the same; it is a factual press-time note, not
  explanation layer).
- Fix 1 (P4 gloss overflow) applied via the map and rebuilt; build 2
  is 0-overflow. See FIX-LOG.md.

## Still to verify after the render (not text-level)

- All 8 cards viewed by eye (overflow, overlap, truncation, footer
  intrusion; P7 attributions inside their column, tight to the quote).
- P8 true last baseline measured from the print PDF (SVG units).
- Print vs web pdftotext byte-identical, > 0 bytes.
- D2 re-test: all CJK↔Latin boundaries re-checked on crops after
  the re-render (no eaten spaces).

## Verdict

**Round 1 self: CLEAN (text level). NOT FINAL — independent round
still required.**

## Addendum — F1-analog check (coordinator follow-up, 2026-12-08 ~22:39 UTC)

The follow-up was addressed to the zh-cn-pt resume builder (F1 in
zh-cn-nl: the fan-out map translated 77 Chinese furniture labels
into Dutch, dropping the Chinese; P7 B2 head « 十个词，一张快照 »
→ « Tien woorden », Q110 key 快照 no longer derivable). I did NOT
touch zh-cn-pt; instead I ran the analogous check on this pt-fr
edition (target pt, reader fr):

- All `head()` calls (32, all 5 content files) byte-identical to
  core-pt; all `band()` calls identical — PT section/exercise heads
  fully retained, including P7 B2 « B2　O FUTURO DO SUBJUNTIVO ».
- Boxtitle check re-run: 0 DEFECT, 0 OBSERVE.
- Source-level literal scan (777 core literals vs 780 edition):
  196 core strings absent verbatim — every one classified:
  P8 answer notes, exercise instructions, « E você? » prompts,
  glosses, grammar notes, masthead/footer furniture — all
  translated to French per the established pt-fan-out pattern,
  verified identical in behaviour across pt-de/pt-en/pt-es/pt-it
  siblings (exercise-type labels, « sujet + verbe + temps »
  construction hints, « Pág./Página » contents refs all match
  the siblings). No PT head/label was replaced by French-only.
- Key-derivability (body-only, P1–P7, excluding the Answers
  section): 142/150 first tokens present; the 8 absent are the
  6 verb-conjugation keys (recebemos/anunciaram/sairá/sairão/
  começará — infinitives receber/anunciar/sair/começar ARE in the
  body) + 2 « Falso » true/false keys — core design, identical
  in the core registry, not a label loss.

**Result: no F1-type defect in pt-fr. No in-map fix, no rebuild
needed on this account.**

## Addendum — resume-builder re-verification (second restart-drain re-dispatch, 2026-12-08 ~23:10 UTC)

Predecessor (052c171d) died in render-lock wait with no PDF produced.
I re-ran every gate from scratch on the build-2 sources (logs
`*-resume3.*` in the scratch dir); nothing was taken on trust:

- `run.py` rc 0, TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE; P8-keys ended col 3 y=2314 (bottom 2560).
- `freeze.py diff` vs core-pt/svg: identical numbers to the
  predecessor's run (added CJK 1 × U+3000 — a bare separator space in
  one P1 string; added Latin 410 = French explanation layer). I
  audited all 362 removed strings myself: every one is a translated
  note / instruction / gloss / furniture string, or a re-wrapped
  photo-caption fragment — the captions are translated per the brief
  (图注 in translation scope), confirmed identical in behaviour across
  the pt-de / pt-en / pt-es siblings.
- `p8.py extract` 150/150, `compare` CLEAN; `occlusion_audit.py`
  0 flags (selftest OK); `boxtitle_check.py` 0 DEFECT / 0 OBSERVE;
  `spill_sweep.py` 0 SPILL / 69 OBSERVE.
- Three-way check re-run: (a) 150/150, (b) 150/150 parsed, 149/150
  printed (Q150 `✓` by design), (c) 64/64.
- Strict key-in-article (body-only, all 150 keys, my own run):
  6 misses, the same 6 in core-pt, 0 edition-only misses.
- `2026-w51-pt-fr.text.md` re-exported from the build-2 sources and
  cmp-identical to the shipped file (51,684 B, 1,333 lines).
- Leakage scan: TO-FILL ×1 (P3 Multishow, carried from core);
  no TODO / FIXME; W50/W49 hits in SVGs are inside base64 image data;
  VOL.7 ×1 is the legitimate P7 readers'-corner disclosure.
- Stale-core check: no core text.md / core web PDF / core
  proofread-round*.md in the edition dir; `WEEKLY-KIT.md` was still
  the verbatim core-KIT copy, so I rewrote it as a proper pt-fr
  fan-out KIT (pt-de style; print/web measurements TBD after render).

**Result: no new defect found. No map change, no rebuild. Render
still pending (lock queue); visual check + P8 baseline + D2 re-test
follow the render.**

## Addendum — post-render verification (resume builder, 2026-12-08 23:24–23:28 UTC)

Render: lock claimed attempt 133 at 23:24:15Z (waiters ahead: ko-fr,
pt-en, fix-ko-ru-r2); render.py exit 0 at 23:24:59Z, webpdf.py exit 0
at 23:25:37Z, lock released by owner. Print PDF 9,429,135 B, web PDF
936,691 B (48,934 text bytes).

- Post-render script (`verify_post_render.py`, log
  `verify-post-render.log`): print/web 8 pp, 1462.5×2025 pt; pdftotext
  diff 0 (plain and `-layout`); P8 min font 10.125 pt; whole-doc min
  font 10.125 pt (SOP floor 9.75). **PASS**.
- P8 true last content baseline (my own measure, footer spans
  excluded): 1912.94 pt = 2550.59 SVG px, last line «118. A — 4e
  bougie (violette) le dim. 20.», 29.4 px clear of the 2580 px footer
  band. (The script's raw max, 2624.00 px, is the footer furniture
  itself, not content.)
- Print text checks: «8.147 vagas» ×1, «8.747» ×0 in both PDFs;
  «150. ✓ Texte modèle ci-dessous (100 mots)» present; RÉPONSES present.
- Visual: all 8 cards viewed (see KIT Gate results) — no overflow,
  overlap, truncation, orphan, wrong image, or footer intrusion.
- D2 re-test: P1 top-strip + P8 footer crops at full resolution —
  every U+3000 separator gap present, no eaten space.

**Result: post-render verification PASS. No defect found, no rebuild.
Self verdict remains CLEAN (text + render level). NOT FINAL —
independent round still required.**
