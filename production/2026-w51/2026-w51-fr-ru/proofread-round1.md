# Proofread round 1 — 2026-w51-fr-ru (self-review, builder)

Full round on the rendered product (build r2/r3, cards + print/web PDFs + .text.md),
2026-12-10 ~09:45–10:00 UTC. Checked: all 8 cards visually, all gates re-run on the
final svg/, .text.md text checks, font routing, P5 cine_note orphan check.

## Method

- Visual: all 8 cards (p1–p8) read in full. P1 masthead/badge/agenda/g1 box/À VOUS/
  quiz; P2 g2 box/bridge_valise/dates/exercises; P3 mots_fetes/zoom/dates3/g3 box;
  P4 chiffres/mots_tennis/micro/bridge_treve; P5 cine box (orphan check)/mots_photo/
  sortir; P6 chart box/lire/3dates/micro6/g6 box; P7 outils/clinic/Vaugelas/teaser;
  P8 battery/writing strip/keys/Atget image.
- Text: .text.md grep (TO-FILL 0, W51 0, TODO 0, «·» 0); 8 golden sentences present;
  cine_note present verbatim; badge/footer present; 150 answers in RÉPONSES, item 150
  intact; ABSTRACT one line, 0 ASCII double quotes.
- Gates: run.py exit 0, zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE; freeze diff
  (added CJK 28, all U+3000); p8 extract 121/150, compare CLEAN (keydiff=[150]);
  occlusion 0 flags (selftest fired); checks.py PASS; three-way PASS.

## Findings

- 0 issues.
- Preempted defect class verified absent: P5 cine_note (« Avengers: Doomsday » и
  « Dune : troisième partie », в кино со среды 16 декабря.) — no orphaned « ». »
  on its own line; the closing guillemet sits mid-line. (fr-ko r5→r6 defect class.)
- Observations (not defects):
  - P2-feature column imbalance: the g2 gloss box moved to column 2 (Russian
    glosses run ~1 line longer), so column 1 ends at y=1250/1540. No warning, no
    overlap, no cut text — the flow's normal behaviour; the core's own P1 dates
    box does the same move.
  - Cyrillic in NotoSerifCJKsc faces (571 chars: subtitle + mots lists + a few
    serif-role glosses): identical to the W50 shipped fr-ru print PDF (540 chars).
    The serif role's `_SERIF` is NotoSerifCJK in both the W51 core and the W50
    fr-ru svglib.py; the face carries the Noto Serif Cyrillic design. No CJK
    text in the edition (freeze: only U+3000 added).
  - P8 min font 10.50 pt — the W50 fr-ru SOP §1.1 step-4 concession (keys 15→14 pt),
    not the 11.25 pt target. Same value as W50 shipped.

**Verdict: FINAL — 0 issues.**
