NOT FINAL — 1 problem (Q128 answer note left in English)

# Independent proofread round 2 — 2026-w53-en-de, VOL.10 (2026-12-21)

Independent proofreader, full scope per brief-proofreader.md and SOP §8:
full text export P1–P8 read, all 150 answers rechecked against stems /
articles / chart, German explanation layer read in full, all 8 cards
visually inspected, mechanical gates re-run by the proofreader
(freeze diff, p8 compare/extract, occlusion_audit, boxtitle_check,
pdftotext print/web). No source files changed, no git, no publish.

## Problem (1)

1. **P8, answer 128 — explanation note not translated (English residual).**
   Printed: `128. B (the darts final is Sun Jan 3)` (visible on the P8
   card, answers column 4; also in `2026-w53-en-de.text.md` registry
   appendix and `content8.py` line 52).
   Expected: German, like every other answer note in this edition, e.g.
   `128. B (das Darts-Finale ist am So., 3. Jan.)` (cf. Q6/Q10/Q14/Q49
   notes, all German: "das Darts-Finale ist am Sonntag / am 3. Jan.").
   Evidence: it is the only non-German explanation note among the 150
   registry notes (arrow notes like `read → will read`, match notes like
   `resolution c`, and the Q150 key are documented in the KIT as kept;
   this note is in none of those kept classes). Brief rule: explanation
   layer fully in the reader's native language, no residual other-language
   explanation. Fix requires a rebuild, so all four SHA will change.

## Four SHA verification (all match builder claim / KIT)

- text `2026-w53-en-de.text.md` 64,517 B
  sha256 b14e111dab8b21bb79b9131e6a88bc48711c89228293ba199e12c278e34a5c54 ✓
- print `The-Lucerna-VOL10-en-de.pdf` 813,488 B
  sha256 f67041337bb50325926675898aa063e5f525fd023b31a061072629fed5e34488 ✓
- web `The-Lucerna-VOL10-en-de.web.pdf` 363,526 B
  sha256 f7957e8436f7a64c2c08b9b8dbac63021ba1d458cf881b9b079d416f9d10ed04 ✓
- `ABSTRACT.txt` 520 B
  sha256 94c703c32b1027fafa1c7e29fe58ef0ea2c3ded5b8bc00da2289d6897e580d74 ✓
- Core four SHA also recomputed, all match core KIT (text b3017ca0…,
  print eeff3427…, web b3535452…, ABSTRACT 9b8e281a…).

## Gates re-run (proofreader)

- freeze.py diff core vs edition: added Latin 365 strings (all German
  explanation layer), added CJK 30, **all U+3000**; removed strings
  inspected item by item — furniture, instructions, glosses, captions,
  answer notes only; no article text, headline, stem or key removed.
  English body/stems/keys frozen ✓
- p8.py compare: **CLEAN**, core 73 noted = edition 73 noted (73/150),
  missing=[], extra_count=0, uncertain=[], **keydiff=[]**; printed-note
  set identical to core, note print-status flips 0 ✓
- occlusion_audit.py: selftest OK, **0 flags** ✓
- boxtitle_check.py: 29 titles, 253 body lines, 0 DEFECT / 0 OBSERVE ✓
- pdftotext print vs web: byte-identical, 51,736 B each; both PDFs
  8 pages, 1462.5×2025 pt ✓

## Content checks

- 150 exercises, numbering 1–150 continuous; by page 10/17/18/18/18/18/12/39;
  by level A2 60 / B1 68 / B2 22; MCQ n=45 spread A12 B14 C10 D9 — all as
  KIT. All 150 keys rechecked against stems/articles/chart: correct,
  identical to core (p8 keydiff=[]). No answer depends on a TO-FILL result.
- Q139 independently verified: edition key "In Britain, days grow longer
  after Dec 21." matches core `content8.py` source and core P8 SVG
  verbatim; only the core scratch `registry.json` is stale ("The days
  grow longer after December 21."). Registry diff edition vs core
  scratch = Q139 only. Builder claim confirmed ✓
- Weekdays re-verified with `date -d` (Europe/London): Dec 21 Mon,
  Dec 25 Fri, Dec 26 Sat, Dec 28 Mon, Dec 29 Tue, Dec 30 Wed, Dec 31 Thu,
  Jan 1 Fri, Jan 2 Sat, Jan 3 Sun, Jan 4 Mon, Jan 5 Tue — all as printed ✓
- Masthead badge visible: "ENGLISCHER TEXT　DEUTSCHE ERKLÄRUNGEN — DIE
  AUSGABE FÜR DEUTSCHSPRACHIGE LESER"; kicker/footer German as KIT ✓
- German layer otherwise complete: instructions, HINWEIS glosses,
  captions (incl. „Ally Pally“ quotes), answer notes, AND YOU / YOUR TURN,
  CHECK YOURSELF, Readers' Corner promise + editor's-example disclosure
  in German (example letter itself English, no name/city), golden-sentence
  attributions "—— Von Seite N dieser Ausgabe." English retained only in
  the KIT-documented W52-precedent classes (furniture/section heads,
  bylines, contents, P7 teaching paragraphs, model text, writing prompt,
  TO-FILL boxes, chart labels, match right-hand definitions, credit
  lines) — plus the one Q128 defect above.
- Gloss article-level: every glossed term (countdown, fireworks, vantage
  point, resolution, challenge, bank holiday, Hogmanay, the bells, first
  footing, ceilidh, fixture, transfer window, quarter-final, comeback,
  tie, vineyard, honour, citation, medal, service) occurs in the body ✓
- Golden sentences: all 8 occur exactly twice in the text export ✓
- ABSTRACT.txt: German, single line, no ASCII double quotes, names the
  issue's real topics, A2–B2, 150 exercises ✓
- TO-FILL T1–T8: 8 boxes as core (T1/T2 + T7 P1, T2 P3, T1 + T6/T7 + T3/T4
  P4, T5 P5, T8 P6), wording verbatim from core, no result pre-written;
  press-time line Monday, December 21, 2026 kept on P6 ✓
- Zero US-news framing (no United States/America/USA mentions); no
  internal structure semantics in reader-facing text ✓
- All 8 cards visually inspected: no overflow, overlap or footer
  intrusion; captions match images (Sky Tower, English Bay postcard,
  Edinburgh Castle, Alexandra Palace, Sydney summer sky with bridge at
  edge, Samuel Johnson); P8 answers end above the footer rule ✓

## Verdict

NOT FINAL: fix the Q128 note into German, rebuild, and re-proofread the
whole round (SOP §8.4). Everything else in this round is clean.
