# Self-proofread round 1 — 2027-w01-de-fr (builder, not FINAL)

Scope: full text diff core-de vs de-fr (328 changed lines), all 150
answer notes, furniture/badge pairing, TO-FILL markers, dates/weekdays
(`date -d` Europe/Berlin 2027-01-04…10 Mon–Sun, verify.py checks ok),
mechanical gates, 8 cards viewed page by page.

Findings (all fixed, then rebuilt + gates re-run + re-rendered):
1. Bare note replacements had leaked into core-layer strings at the
   same 17 positions as de-en (e.g. „In Hessen sind encore en
   vacances bis", „69e fois", „Palme d'or … 146 minutes", „deux
   points"); fix1 restored core German verbatim, count-asserted.
2. Three answer notes still German: „nicht arbeiten: b", „Team: c",
   „Sprint: d" — fix2 translated to „ne pas travailler : b",
   „équipe : c", „sprint : d".

Checked, no change:
- Core German layer byte-identical outside explanation strings
  (freeze diff: added CJK = 6 ideographic spaces only; p8 compare
  CLEAN, keydiff empty).
- Explanation layer fully French: glosses (Note —), vocab boxes,
  exercise instructions, answer notes, captions (Photo : … domaine
  public), badge, edition line, footer, `Page N sur 8`.
- TO-FILL 12 items / 18 markers retained verbatim from core.
- P8 answers at 9.75 pt floor, last baseline y=2553.86 (footer 2624).
- 8 cards: no overflow, overlap, footer intrusion or truncation.

Conclusion: self-proofread clean after fixes. Independent proofreading
round still required before insert; this file does not certify FINAL.
