NOT FINAL

# Proofread round 2 (independent) — 2026-w52-de-en VOL.9

Date: 2026-12-14. Independent proofreader, fresh skeptical pass per
`/home/hatch/workspace/weekly-direct/SOP.md` (read in full) and
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/brief-proofreader.md`.
Read: edition WEEKLY-KIT.md, proofread-round1.md (builder self-check),
SYNC-LOG.md, core-de WEEKLY-KIT/proofread-round4-independent.md (FINAL),
trend-de.md, w51-promises.md (de section). Full visible text read
(text export in full), all 8 cards viewed in full, all 150 answers
rechecked against stems/articles/charts, mechanical gates re-run by me
(logs in
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-proof-de-en-r2/`).
No files changed except this report; no insert/commit/push.

## Finding (1 — blocks FINAL)

1. **P7 FEHLERKLINIK, item 3, English explanation mistranslates the
   German example and contradicts the correction it explains.**
   - Printed: FALSCH „Der Glühwein kostet fünf Euros.“ / RICHTIG
     „Der Glühwein kostet fünf Euro.“ / note: “Euro has no plural
     with -s: one euro, five euros. But: die Euros in colloquial
     speech.”
   - Core (frozen source of the note): “Euro hat keinen Plural mit
     -s: ein Euro, fünf Euro. Aber: die Euros in der
     Umgangssprache.”
   - Problem: the examples were translated into English, so the note
     now claims Euro takes no -s plural and immediately gives
     “five euros” with -s; worse, it never shows the German forms
     (ein Euro, fünf Euro) that the clinic item is teaching, and
     “five euros” echoes the FALSCH form fünf Euros the item corrects.
     An English reader cannot learn the German rule from this note.
   - Should be (example): “After a number, German Euro takes no -s:
     ein Euro, fünf Euro. But: die Euros in colloquial speech.”
   - Evidence: text export P7 clinic; p7-sprache.png card, third
     clinic column; freeze-diff P7 removed/added pair quoted above;
     content7.py clinic list, third tuple.

No other findings. Everything below verified clean; after the one
fix, a fresh full round is still required before FINAL (SOP §8.4).

## Four SHA — recomputed at start, all match dispatch and KIT

Core-de (FINAL round 4):
- text `e27a13ed94e0345bae5d9cda3cc24cf24700fd57c593828e15cc60acea6688b3` 44,627 B
- print `bd8ed9bc25dba0986ffa5af7bb1018a936f36d15c6c0adde4d206ef83833011a` 602,160 B
- web `bdc708144bc23037cc1ee97a1b94b7b764a1b00280e4288c34c5f30a78527974` 312,986 B
- ABSTRACT `4ba68580fa49c55ec44aacae436c970ce7bb1a26896cddce09bf80562f92cb71` 295 B

This edition:
- text `a20195faef8967479c5a514a695ddbac0bca2a763ca8fd6dd18be7bdb58f59c0` 44,031 B
- print `f1f128628e46835a524c16ac9066a33c7b97e579a821e49165ce349d4dc3998a` 603,739 B
- web `9390c4e39e115a5ce7b6f9d6e7e5fd6cf8fde34f05990f30c7e5b0fc7ed3e254` 314,563 B
- ABSTRACT `3360b6053d29027ebd77fc7f5bd56c645a5a657965856c888fa2cb8ce8df1560` 409 B

## Frozen German core / explanation layer

- freeze.py baseline (core, scratch copy): 8/8 core SVGs
  byte-identical, core integrity re-hash unchanged.
- freeze.py diff core→edition: rc=0. Per page only explanation/
  furniture strings added/removed (248 added Latin strings, all
  English explanation layer/furniture; removed strings all German
  explanations/furniture). Added CJK = 6 chars, all U+3000
  fullwidth furniture separators, no CJK glyphs. German articles,
  stems/options/matching words, captions, heads, box titles/items,
  chart labels, table rows, P7 lesson paras/examples, clinic
  wrong/right sentences, label/invite/reader letter, teaser, P8
  writing prompt and MUSTER text unchanged (multiset-identical
  outside the diff above).
- English explanation layer read in full: glosses/bridges (German
  headword kept, English explanation; headwords occur in their
  articles incl. die Arena, das Ritual, Provokantes, die
  Anpassung), vocab lists, P7 toolbox/clinic/phrase summaries,
  UND SIE? boxes, instr/type labels, furniture (footer/tagline/
  subtitle/top strip English, `Note — ` on the five P2–P6 gloss
  boxes, `Page N of 8` 8/8, `Answers on page 8`, BLITZQUIZ caption,
  P8 band/MUSTER/ANTWORTEN bilingual as KIT/W51 precedent).
  Leftover-German sweep (HINWEIS, ERKLÄRUNGEN AUF, Antworten auf
  Seite, Ergänzen, Wählen/Entscheiden Sie, Und Sie?, Mehr dazu,
  MUSTERTEXT, Auswahl:, Seite N von, TEXT AUF DEUTSCH, DEUTSCHE
  WOCHENZEITUNG): zero hits. Remaining German is the frozen core
  layer plus the answer notes (core-frozen German, per dispatch/
  W51 precedent). Sole exception to native-English quality is
  Finding 1.
- ABSTRACT.txt: English, one line, no ASCII double quote, names
  Die Lucerna German Weekly VOL.9, 21–27 December 2026, real
  topics (Deutschland singt 23 December, Christmas Eve/markets,
  Bundesliga winter break, Four Hills Tournament, Ragebait,
  Anpassungskrise), A2–B2, 150 exercises. Facts match the issue.

## TO-FILL, answers, dates

- TO-FILL: exactly 10 literal markers, numbered 1–10 once each, in
  text export and pdftotext, byte-identical to the core markers
  (incl. #10 verbatim inside the English defer line on P7). 1:1
  with KIT list. No result invented.
- 150 answers rechecked item by item against stems/articles/
  charts: all keys correct, incl. arithmetic 2×25=50, 2×33=66,
  5+5=10, 5 Urlaubstage = 11 freie Tage, 36,5+33,8+29,7=100,0,
  14,60−13,90=0,70, 66,80−63=3,80, 30−26=4, 44−39=5, 131×3=393.
  Registry vs core: n/page/level/key/note identical 150/150,
  numbering continuous 1–150, by page 10/18/18/18/18/18/12/38,
  levels A2 69 / B1 68 / B2 13. MUSTER recounted: 100 words.
- p8.py compare: CLEAN, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], **keydiff=[]** — P8 note-set equal
  to core.
- Dates/weekdays (`date -d`, Europe/Berlin): 21 Dec Mon, 23 Dec
  Wed, 24 Dec Thu, 27 Dec Sun, 29 Dec Tue, 31 Dec Thu, 1 Jan Fri
  (also 18 Dec Fri, 19 Dec Sat, 20 Dec Sun, 28 Dec Mon for TO-FILL
  due dates) — all as printed, incl. P4 calendar Mo–So rows and
  P7 next-issue preview (Do. 31. Dezember / Fr. 1. Januar).
- Cross-refs/contents: P1 contents S.2–S.8 with levels, in-text
  (Seite n) pointers, P7 quote page tags, “More on page(s) …”,
  Answers on page 8 — all correct.

## Mechanical gates (re-run by me)

- occlusion_audit.py: selftest OK (6 planted classes fired),
  **0 flags**.
- boxtitle_check.py: 28 titles, 229 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal.
- freeze.py baseline 8/8 + diff rc=0 (above); p8.py compare CLEAN,
  keydiff=[] (above).
- pdftotext print vs web: byte-identical, 45,092 bytes each
  (plain and -layout both cmp-clean; 10 TO-FILL markers present).
  Both PDFs 8 pages, 1462.5×2025 pts. pdffonts web: Newsreader
  Regular/Bold/Italic + UnifrakturMaguntia embedded (plus CJK
  subsets for the U+3000 separators only); no tofu on cards.

## Visual (8 cards viewed in full)

P1–P8: no overflow, overlap, footer intrusion or clipped text;
English furniture/glosses fit their boxes; images and credits as
core (P1 Advent wreath four flames visible matching caption; P3
Dresden Stallhof market; P4 Kopfball; P7 Library of Congress
reading room; P8 Fußball 1905), captions match pictures; P5/P6
charts clean (Jugendwort 36,5/33,8/29,7; Mindestlohn
13,90/14,60); P8 Options lines, badges, MUSTER box and answer
block clear of the footer rule.

## Verdict

**NOT FINAL** — 1 finding (P7 clinic Euro note, above). Fix the
note, re-render, and run a fresh full independent round; all other
checks in this round were clean.
