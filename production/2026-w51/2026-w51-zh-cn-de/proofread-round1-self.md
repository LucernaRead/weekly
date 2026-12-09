# Self-proofread, round 1 — 2026-w51-zh-cn-de

**Status: round complete. NOT certified FINAL — independent proofreading
still to come. One issue found and fixed (see below); no open issues from
this round.**

## What was read

- All 8 rendered cards (`cards/p1–p8.png`, final render 2026-12-08 22:40–22:42 UTC),
  looked at in full: overflow, overlap, truncation, orphan lines, wrong
  images, footer intrusion, CJK↔Latin junction spacing.
- All German explanation text against the core: badge, footer, heads,
  glosses, teaching paragraphs, instructions, error clinic, sentence frame,
  quotes, readers'-corner disclosure, TO-FILL lines, P8 keys heading /
  separators / all 150 notes, chart note, photo-caption gloss parts.
- Registry cross-check vs core (`dump_reg.py`): 150/150, (page, level, key)
  identical, types unchanged.
- `.text.md` (49,171 B, SVG-sourced) and `ABSTRACT.txt` (German) read in full.

## Checks that passed

- **Numbers/dates vs core:** Dec 14–20, 2026; exam Dec 19–20; 347万 / 3,47 Mio.;
  474 / 438 / 388 / 343 / 347 (chart); Star Awards Dec 20; PMGC/PGC finals
  Dec 11–13; 125万 m²; 328 ¥; 19.05万 Guangdong; 12月5日 21:06; all match the core.
- **German:** date format "14.–20. Dez." / "16. Dez."; number format "3,47 Mio.",
  "40.000", "19.05"; consistent terms (Aufnahmeprüfung, Eis- und Schneewelt,
  Star Awards, Rodel-Weltcup, CBA, E-Sport-Finals); umlauts/ß correct
  (Prüfungen, für, weiß, schließen); no leftover English — automated scan of
  all added Latin strings found only German words, the kept "TO-FILL" marker,
  and the core loanword label "Level" in section headers (bylines use
  "Lesestufe").
- **TO-FILL:** present on P3, P4, P5 in German. P4 correctly omits
  "Nicht erfinden." (the core's P4 line omits "Do not invent."); P3 and P5
  include it. Harbin opening date still TBC (expected mid-December) in P1
  note, P2 text, P8 key 148.
- **Quotes of the week:** all 8 present with German glosses and "(S. n)"
  page refs (S. 1, S. 2, S. 3, S. 4, S. 5, S. 6, S. 7, S. 6).
- **Readers' corner:** editor example letter + Chinese disclosure + German
  editor's note ("Hinweis der Redaktion: Bis 7. Dez. keine echten Briefe.
  Auf VOL.9 verschoben, nicht abgesagt.") all present; photo attribution
  in-column next to the letter.
- **P8:** test 113–150 all present; writing model 132 characters; keys
  150/150 noted, `p8.py compare` CLEAN, keydiff []; heading
  "Lösungsschlüssel — nach Seiten, mit einem Hinweis zu jeder Antwort";
  separators "— Seite n —"; "Alle Hinweise auf Deutsch ✓ = die
  Schreibaufgabe".
- **D2 junctions:** 258 trailing-space CJK↔Latin junctions in the final SVGs,
  0 under-advanced (analytic check with correct font mapping); spot-checked
  visually on P1 (calendar "— " junctions) and P2/P7 (pinyin glosses) — no
  collapsed spaces.
- **Layout gates (final render):** freeze baseline 8/8 byte-identical (core
  rebuild); freeze diff added-CJK only badge/footer furniture
  {简体中文正文德语讲解　}; occlusion 0 flags; boxtitle 0 DEFECT / 0 OBSERVE /
  0 marginal; spill 0 SPILL; pdftotext print vs web byte-identical (95,577 B).
- **Core layer intact:** freeze-diff removed-CJK is only the replaced page-number
  footer "第N版／共8版" → "Seite N von 8" (zh-tw-de precedent), the P1 badge
  "英语讲解" → "德语讲解", and one 万 inside translated note 119
  ("347万" → "3,47 Mio."); all Chinese stems/articles/captions unchanged.

## Issue found and fixed

1. **P1 press-time note spilled 6.3 px out of its tinted panel** (spill_sweep:
   1 SPILL, core: 0). The German paragraph wrapped to 5 lines (core: 4).
   Fixed by shortening the German to 4 wrapped lines, keeping every fact
   (see FIX-LOG.md). Rebuilt, re-rendered, re-gated: spill 0 SPILL, all
   other gates still green. The final SHAs in WEEKLY-KIT.md are from the
   fixed render.

## Open items (not defects)

- The three TO-FILL items (P3/P4/P5) await press-time fills — coordinator's
  job, same as the core.
- Independent proofreading round still to come; this report is self-proofread
  only and does not certify FINAL.
