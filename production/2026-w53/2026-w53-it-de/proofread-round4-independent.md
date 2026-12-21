FINAL

# Independent proofread round 4 — 2026-w53-it-de, VOL.10

Date: 2026-12-21. Independent proofreader (fan-out edition: Italian
target text frozen from core-it, German explanation layer), fresh
full round after fix round 3. Scope per brief-proofreader.md and
dispatch: SOP read in full; it-de WEEKLY-KIT, core-it WEEKLY-KIT,
round-2 independent report (NOT FINAL, 4 findings), FIX-LOG-round3
and fixer self-check round 3 read in full; all visible text read
page by page (text export, 1,876 lines); all 150 answers re-checked
against stems/articles/chart; all 8 cards visually inspected;
mechanical gates re-run by the proofreader (logs in
/tmp/itde-proof4/). No source file changed, no git, nothing
published.

## Findings: 0

## Round-2 findings — all four verified fixed in the printed issue

1. P8 answer notes 14, 87, 123 now read «91 % derer, die über alle
   Feiertage verreisen, bleiben in Italien» (text lines 1722, 1799,
   1842; P8 card visually confirmed, one line each, clear of the
   footer). Denominator matches the P2 article (19 million travel
   for all the holidays, 91% of them stay in Italy) and the core
   note. Old wording «91 % bleiben über die Feiertage» absent.
2. P4 HINWEIS gloss: «la gara unica, das Einzelspiel» (text line
   715; P4 card visually confirmed inside the box), consistent with
   matching option 54a «ein einziges Spiel: Wer gewinnt, kommt
   weiter». «Das eine Spiel» absent.
3. P6 HINWEIS gloss: «il maxiemendamento, Maxi-Änderungsantrag»
   (text line 1188; P6 card visually confirmed, wraps inside the
   HINWEIS box). «Großantrag» absent.
4. P8 answer note 141: «brindisi = Anstoßen um Mitternacht (b)»
   (text line 1860; P8 card visually confirmed), consistent with
   option 141b «um Mitternacht hebt man das Glas» and the P1/P7
   definition. «Glas um Mitternacht» absent.

## Four SHA — verified, all match dispatch and KIT §5

- text `2026-w53-it-de.text.md` 51,297 B
  `3f81b41e62c6e3a56eafd28e5f22303767adcc778c5b37f82c12970959d289cd` ✓
- print `La-Lucerna-VOL10-it-de.pdf` 458,449 B
  `694317994e69eb8566f6937f11412615f15d7d8609bfb056a94073160743ba3e` ✓
- web `La-Lucerna-VOL10-it-de-web.pdf` 380,772 B
  `ad770cb7ed2af9007d334dba6b88d1ef412045ef8fccfc0bd60e6e4444aeb7ed` ✓
- `ABSTRACT.txt` 441 B
  `77f174a9a138ab5e08c13c53a5210d879be407d70d451fce321da1071bde15f7` ✓
- Core-it four SHA re-verified against core KIT §8 (text b1adebf2…
  50,453 B; print 85482253… 449,679 B; web a8111222… 371,943 B;
  ABSTRACT f1ca4158… 314 B) — unchanged; core round-6 independent
  FINAL stands as the frozen base.

## Gates re-run by proofreader — all pass

- Freeze diff (tools/freeze.py diff, core-it/svg vs it-de/svg):
  added CJK only U+3000 ×49 (7/6/6/7/6/6/8/3 by page), no other
  CJK; added Latin 479 strings = German explanation layer; removed
  strings are Italian explanation/furniture/captions/answer notes
  only — the only removed string >90 chars is the P1 Politeama
  caption (99 chars, explanation layer). No Italian article,
  headline, exercise stem or key removed; Italian target text
  frozen verbatim.
- P8 note-set equality (tools/p8.py): extract 150/150; compare
  **CLEAN, missing=[] extra_count=0 uncertain=[] keydiff=[]**.
- Occlusion audit (tools/occlusion_audit.py, --core core-it):
  selftest OK (all 6 planted classes fired, clean controls
  silent), **0 flags, NEW vs core 0**.
- Boxtitle check: 26 titles, 212 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. Spill sweep: 29 boxes, 101 candidates, 0 SPILL,
  101 OBSERVE (same adjudicated geometry class as core/round 2).
- checks.py: PASS (8 FRASI quotes with counts [1,1,2,2,1,1,1,1],
  footer ×8, badge ×1, page lines 1–8 ×1, TO-FILL == 11,
  2026-w53 / W53 / TODO / standalone "cover" all 0).
- pdftotext print vs web: plain byte-identical (52,506 B),
  -layout byte-identical (114,538 B); both PDFs 8 pages,
  1462.5×2025 pt, embedded subset fonts, text layer present.
- Weekdays re-verified `date -d` Europe/Rome: 28 Mon, 29 Tue,
  30 Wed, 31 Thu Dec 2026; 1 Fri, 2 Sat, 3 Sun, 5 Tue, 6 Wed,
  7 Thu Jan 2027; 6 Sat, 7 Sun, 16 Tue, 20 Sat Feb 2027;
  4 Oct 2027 Mon — all as printed.

## Full-read checklist

- Explanation layer German throughout: instructions, matching
  options (25–28, 52–55, 141–144), captions + photo credits
  (gemeinfrei/CC0), chart subtitle/footnote («echte Daten»,
  «Eine Skala für alle»), P7 error/word/letters/frasi
  attributions, P8 answer notes. Italian remains only as frozen
  target text, quoted terms, gloss word lists and verb-form notes
  (e.g. «mangiare (essen): noi mangiamo…», notes 93–96 grammar
  formulas) — no Italian explanation residue found.
- Masthead badge visible on P1 card: ITALIENISCHER TEXT　DEUTSCHE
  ERKLÄRUNGEN — DIE AUSGABE FÜR DEUTSCHSPRACHIGE LESER; footer
  TEXT AUF ITALIENISCH　ERKLÄRUNGEN AUF DEUTSCH on all 8 pages.
- ABSTRACT.txt: single line, German, no ASCII double quote, names
  the issue's real topics (Silvester/Palermo, cenone, Fenice,
  Orvieto jazz, Bormio, Serie A, Sanremo 2027, Haushaltsgesetz),
  A2–B2, 150 exercises, German explanations.
- Reader letters P7: editors' example with German disclosure
  («Beispiel der Redaktion: Kein echter Brief ist rechtzeitig
  angekommen. Schickt eure: Die besten erscheinen in VOL.11.»),
  promise rolled to VOL.11, as in the core. No invented letter.
- 150 exercises: numbering continuous 1–150 (single badges plus
  ranges 25–28, 52–55, 141–144), level badges present throughout,
  page distribution P1 10 / P2–P6 18 each / P7 12 / P8 38 and
  cross-references (Seite 1–8, VOL.11) correct. Every answer
  re-derived from stem/article/chart: keys all correct, incl.
  arithmetic 57,78−33,27=24,51 and 582+679=1.261, matching keys
  25b/26a/27d/28c, 52b/53d/54a/55c, 141b/142d/143a/144c,
  comparatives 56–59, congiuntivo 93–96/105–108, periodo
  ipotetico 109–112, and model text counted at 88 words (80–100).
- Glosses: every printed gloss term carries its article and a
  German meaning, and the lemma occurs in this issue (P4 «la
  ripresa» noun in gloss/exercise/answer, verb «riprende» in the
  article — same as core). Meanings correct, incl. the two fixed
  glosses.
- TO-FILL: 11 printed markers, same 8 groups as core KIT §7 /
  it-de KIT §7, nothing pre-written (no cast, score, vote, rating
  or lyric anywhere); Tuffo nel Tevere printed as «atteso».
- No internal semantics on the page: no week code, TODO,
  SOP/proofread or process language; «TO-FILL» markers are the
  sanctioned printed form, as in the core.
- 8 cards visually inspected page by page: no overflow, overlap,
  footer intrusion or caption/image mismatch; images match
  captions (Politeama, spumante, Fenice 1950, Bormio tribunes,
  Mina 1960, Manzoni, Vermeer). P4/P6 fixed glosses inside their
  boxes; P8 answers legible, notes 14/87/123 one line each, last
  answer above the footer.
- Retained as correct (checked, not findings): «auf den Piazze»
  (Duden plural of Piazza is die Piazze — ABSTRACT, P7);
  «il Campione, Champion» and «la fiducia, Vertrauen» as literal
  glosses (context/P8 note 98 give the institutional sense);
  elliptical note fragments in P8 (house style, as core);
  P6 numbers box «Per tutte le feste il 91% resta in Italia»
  carries its scope in the same line (frozen core text).

## Verdict

FINAL — one full independent proofread round, zero findings.
The four round-2 findings are fixed in the printed issue, the
Italian core text is frozen verbatim, and all mechanical gates
pass. Nothing published by the proofreader.
