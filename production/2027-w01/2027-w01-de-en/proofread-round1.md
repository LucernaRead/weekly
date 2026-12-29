# Self-proofread round 1 — 2027-w01-de-en (builder, not FINAL)

Scope: full text diff core-de vs de-en (326 changed lines), all 150 answer
notes, furniture/badge pairing, TO-FILL markers, dates/weekdays
(verify.py date checks 2027-01-04…10 all ok), mechanical gates.

Findings (all fixed, then rebuilt + gates re-run):
1. Predecessor fix1 (17 entries): bare note replacements had leaked into
   core-layer strings (e.g. „In Hessen sind still on holiday bis",
   „69th time", „Palme d'Or … 146 minutes", „two points"); restored to
   core German verbatim.
2. Photo credits still read „Foto: …" (5×) — explanation layer, changed
   to „Photo: …" (fix2, count-asserted).
3. Answer note 78 double parenthesis „(sich ärgern (to be annoyed))" —
   changed to „sich ärgern: to be annoyed" (fix2).

Checked, no change:
- Core German layer byte-identical outside explanation strings
  (freeze diff: added CJK = 6 ideographic spaces only; p8 compare
  CLEAN, keydiff only Q150 note translation).
- Explanation layer fully English: glosses, vocab boxes, exercise
  instructions, answer notes, captions, masthead strap, footer
  „GERMAN WEEKLY VOL.11 / TEXT IN GERMAN / EXPLANATIONS IN ENGLISH /
  Page N of 8".
- TO-FILL 12 items / 18 markers retained verbatim from core.
- P8 answers at 9.75 pt floor, last baseline y=2553.86 (footer 2624).

Conclusion: self-proofread clean after fixes. Independent proofreading
round still required before insert; this file does not certify FINAL.
