# Self-proofread round 3 (fixer) — 2026-w53-en-de, VOL.10 (2026-12-21)

Fixer self-check after the round-2 independent finding. This is NOT a
FINAL certification; an independent re-proofread is still required.

## Fix applied (1 item)

- P8 answer 128 note: `128. B (the darts final is Sun Jan 3)` →
  `128. B (das Darts-Finale ist am So., 3. Jan.)`, content8.py:52 only,
  matching Q6/Q10/Q14/Q49 note style. Whole issue rebuilt and re-rendered
  (8 pages, print/web q80, under the render lock: claimed after 96×2 s
  polling, available 1,388 MB, owner verified, own lock released).
- All 150 registry notes swept before and after the fix: no other
  non-German explanation note. Remaining non-German notes are only the
  KIT-documented kept classes (arrow notes, match notes,
  English-term = German-gloss notes, grammar labels like "will + Verb",
  Q150 key in English with German note).
- Old English note grep: zero residual in build sources, text.md, SVG and
  pdftotext output (only quoted in proofread-round2-independent.md / KIT
  fix log).

## New four SHA

- text `2026-w53-en-de.text.md` 64,533 B
  sha256 7f5ecd64faea4535079793a971860796d1e9f79a72d57a91a079f840832b6e3f
- print `The-Lucerna-VOL10-en-de.pdf` 813,488 B
  sha256 37fedac12ebe693621ed91ef72a348c6350af02bf6e3e589df080763346caf2a
- web `The-Lucerna-VOL10-en-de.web.pdf` 363,523 B
  sha256 ff9dd722094f08620e0d4d45ce2a8ac2cb86eae9451e20c4af0b025bfb4aeff4
- `ABSTRACT.txt` 520 B (unchanged)
  sha256 94c703c32b1027fafa1c7e29fe58ef0ea2c3ded5b8bc00da2289d6897e580d74

## Gates re-run

- run.py: TOTAL 150, MODEL 94 words, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE; flow ends unchanged (P8-keys 2532/2560).
- freeze.py diff core vs edition: added Latin 365 strings, added CJK 30,
  all U+3000; diff identical to the pre-fix diff except the two Q128 note
  fragments; removed set unchanged — English body/stems/keys frozen.
- p8.py compare: CLEAN, core 73 noted = edition 73 noted (73/150),
  missing=[], extra_count=0, uncertain=[], keydiff=[].
- occlusion_audit.py: selftest OK (all 6 planted classes fired), 0 flags.
- boxtitle_check.py: 29 titles, 253 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- spill_sweep.py: 45 boxes, 205 candidates, 0 SPILL, 205 OBSERVE.
- pdftotext print vs web: byte-identical, 51,744 B each; raw = q80 text.
  Both PDFs 8 pages, 1462.5×2025 pt.
- Render diff raw vs q80 (100 dpi, mean abs): print worst 0.000102, web
  worst 0.000293 — both ≤ 0.0005.
- P8 and whole-doc minimum font 11.25pt (PyMuPDF).

## Content checks (full round)

- Full text export P1–P8 read end to end (2,605 lines incl. registry
  appendix); German explanation layer read in full — instructions,
  HINWEIS glosses, captions (incl. „Ally Pally“ / „And you?“ quotes),
  answer notes, AND YOU / YOUR TURN, CHECK YOURSELF, Readers' Corner
  promise + editor's-example disclosure, golden-sentence attributions.
  English retained only in KIT-documented classes.
- All 150 answers rechecked against stems/articles/chart: correct,
  numbering 1–150 continuous; by page 10/17/18/18/18/18/12/39, by level
  A2 60 / B1 68 / B2 22, MCQ spread A12 B14 C10 D9. No answer depends on
  a TO-FILL result. Q128 key B (Sun, Jan 3) with the new German note.
- Weekdays re-verified with `date -d` (Europe/London): Dec 21 Mon,
  Dec 25 Fri, Dec 26 Sat, Dec 28 Mon, Dec 29 Tue, Dec 30 Wed, Dec 31 Thu,
  Jan 1 Fri, Jan 2 Sat, Jan 3 Sun, Jan 4 Mon, Jan 5 Tue — all as printed.
- Golden sentences: all 8 occur exactly twice in the text export.
- TO-FILL T1–T8: 8 boxes, wording verbatim vs core sources (T1/T2 + T7
  P1, T2 P3, T1 + T6/T7 + T3/T4 P4, T5 P5, T8 P6), no result pre-written;
  press-time line Monday, December 21, 2026 kept on P6.
- ABSTRACT.txt: German, single line, no ASCII double quotes, unchanged.
- All 8 cards visually inspected (opened and looked): masthead badge and
  German kicker/footer fit, no overflow/overlap/footer intrusion, images
  and German captions match (Sky Tower, English Bay postcard, Edinburgh
  Castle, Alexandra Palace, Sydney summer sky, Samuel Johnson), P8
  answers end above the footer rule, Q128 note printed in German.

## Conclusion

Zero issues found in this self-check round. Not self-certified FINAL —
independent re-proofreading required before insert/publish. No git, no
publish.
