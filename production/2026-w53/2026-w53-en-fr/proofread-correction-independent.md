FINAL

# Independent correction proofread, fix2 round — 2026-w53-en-fr (2026-12-22)

Scope: SOP + brief-proofreader read in full; WEEKLY-KIT.md + FIX-LOG.md +
previous correction report read. Fresh full round over all three en-de/en-es/
en-fr editions (shared English core read in full once, every differing
French reader line read in this edition), all 150 answers rechecked
against stems/articles/chart, dates verified with date -d (Dec 28 2026 Mon
through Jan 5 2027 Tue; Dec 21 Mon, Dec 25 Fri, Dec 26 Sat). No files
changed except this report; nothing published. run.py was run only in a
scratch copy.

## Previous round's 3 problem groups — all closed

1. Flow tags: P3-col3/P4-col3/P5-col3/P6-col3/P7-col3 gone. Diff vs
   text-before-fix2.md is exactly the claimed fix2 changes, nothing else
   (2,515 -> 2,495 lines). P1-P7 SVGs byte-identical to svg-before.sha;
   only P8 changed.
2. Header/answers preamble: title no longer carries the internal week
   code; L3 is now "Textes en anglais, explications en français. Niveaux A2–B2. 150 exercices."; exporter preamble deleted; answers
   heading L2195 is "## Réponses (page 8)".
3. Fragments: standalone ". [" deleted; levels restored to "Niveaux : 145–149 [A2]"
   (also in print pdftotext); 8 golden attributions are complete sentences
   "—— De la page N de ce numéro. (N=1,2,3,4,5,6,1,3)", orphan pair gone, page numbers match the sentences'
   source pages; Q150 key is reader-language in content8.py (note kept),
   .text.md body and answer 150, and in the printed PDF: "pas de réponse unique — voir l’encadré ; texte modèle dedans".

## Grep suite (.text.md, all 0)

^P\d+-[a-z0-9-]+$, col3, saved,, exercises so far, MODEL words, standalone
serif/sans/middle/end/key/note/type, font names, hex colours, FLOW
OVERFLOW/TOO WIDE, registry, export, manuscript, content*.py, 2026-w53,
2026-W53, open question, ^\. \[$, proofread/lint/scratch/build source/
Edition/Target:/SOP (word-boundary), orphan golden fragments. "total"
hits are the legitimate English word in body/chart text only.
Legitimate standalone "page" x1 kept; badges [A2] 61 / [B1] 69 / [B2] 22;
no consecutive duplicate lines, max blank run 1, no repeated-word errors.

## Content and answers

- All visible text read: English spelling/grammar/punctuation clean;
  explanation layer fully French, glossed words occur in the body,
  captions match their images and credits.
- Answers exactly 1-150, no gaps/duplicates; every key rechecked against
  its stem/article/chart (matching sets, cloze, dialogue, paraphrase
  included). Keys identical across en-de/en-es/en-fr except Q150's
  reader-language wording.
- TO-FILL 8 in .text.md and 8 in print pdftotext (T1/T2, T2, T1, T6/T7,
  T3/T4, T5, T8 boxes as in KIT); no answer depends on a TO-FILL result.
- ABSTRACT single line, reader language, no ASCII double quotes, facts
  match the issue.

## Gates (self-run, shared tools)

- freeze baseline (core-en, scratch): 8/8 SVGs byte-identical, core
  integrity re-hash clean. freeze diff: added Latin 336 / added CJK 16 (all U+3000).
- p8.py compare vs core: CLEAN, noted 73/150 = core 73, missing=[],
  extra_count=0, uncertain=[], keydiff=[150] — adjudicated: Q150 is the
  writing item, key legitimately re-aimed at the reader language; all
  other 149 printed keys identical to core.
- occlusion_audit: selftest OK (6 planted classes fired), 0 flags.
- boxtitle_check: 29 titles, 241 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal.
- spill_sweep: 45 boxes, 203 candidates, 0 SPILL (203 OBSERVE).
- pdftotext print vs web byte-identical, 51,889 B each; both PDFs
  8 pages, 1462.5 x 2025 pts.
- Scratch-copy run.py: TOTAL 150, MODEL 94, P8-keys ends y=2552/2560, no
  FLOW OVERFLOW/TOO WIDE; reproduced SVGs 8/8 byte-identical to shipped.
- Visual: all 8 cards inspected (contact sheet) — no overflow, overlap
  or footer intrusion; images match captions/credits. P1 masthead zoom:
  The Lucerna, VOL.10 kicker and pairing badge clean and unbroken;
  VOL.11 never split across lines in any SVG text node (checked all 8
  pages; "VOL.11." line-final wraps keep VOL.11 whole). P8 bottom crop:
  answer 150 fits above the footer rule.

## Four SHA (recomputed, match KIT/FIX-LOG/brief)

- text: 64,234 B b020a4a78225c059c9ce27113f021a84e300385631be3d9a026c9c1f11adc470
- print: 814,115 B 64ef8af51ab2a9c70ab031e9e37a1dbb45b4c94cc34bba89153106e00c8b1c95
- web: 364,157 B ca73cffb80efc4be51c5e85e5be1cc6cb572365cf82a2667c7ae7d425a6e7262
- ABSTRACT: 436 B 7630ff33a65db32513bdb1536e0dc2a20a2cb104774182800e0ab4a4a244aa4b

## Verdict basis

Fix2 closed all three previous problem groups exactly as claimed, and
this fresh full independent round found zero problems. FINAL.
