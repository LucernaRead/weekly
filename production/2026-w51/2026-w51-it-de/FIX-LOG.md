# FIX-LOG — 2026-w51-it-de

Every fix made during this fan-out build, with before/after numbers.
No fix touches the Italian target content; all fixes are in the German
explanation layer or in a rendering condition. Sources are edited only via
exec Python replacements (never with write/edit tools); rebuilds run
`run.py` in a scratch copy only, and only changed SVGs are copied into the
edition dir.

## 1. P8 note shortening — 15 notes (2026-12-07)

**Problem.** First build: P8-keys FLOW OVERFLOW ×7, flow ending y=2595 vs
bottom 2552. Root cause: 15 German P8 notes wrapped to 2 lines where the
Italian note was 1 line (total key lines 153 in the core → 167 in the
edition). Each note was verified to fit on 1 line at 13pt in 422.5px via
`wrap()` before applying.

**Fix.** `fix_p8_notes.py` (scratch, count-asserted), applied to
`content8.py`:

| Key | Before (2 lines) | After (1 line) |
|---|---|---|
| Q2 | (longer German note) | "Das Duell Dune–Avengers heißt Dunesday" |
| Q5 / Q8 | (longer German note) | "In den USA starten die beiden Filme am 18. Dezember" |
| Q9 | (longer German note) | "Der Özpetek-Film startet am Donnerstag, 17. Dezember" |
| Q11 | (longer German note) | "Die Weihnachtsausgaben 2026: 17,8 Milliarden Euro" |
| Q12 | (longer German note) | "Die Geschenke kosten im Schnitt 216 Euro pro Person" |
| Q37 | (longer German note) | "indiscrezioni = inoffizielle Gerüchte" |
| Q65 / Q80 | (longer German note) | "Alex Fontana gewann X Factor am Donnerstag, 3. Dezember" |
| Q69 | (longer German note) | "Anna Safroncik gewann das Halbfinale mit 100 Bonuspunkten" |
| Q92 | (longer German note) | "Die Maßnahme gegen teure Energie: 2,5 Milliarden Euro" |
| Q125 | (longer German note) | "Die manovra muss bis 30.–31. Dezember beschlossen sein" |
| Q130 | (longer German note) | "Marco sieht am Donnerstag, 17. Dezember, Özpetek im Kino" |
| Q137 | (longer German note) | "Der 16. Dezember 2026 ist Mittwoch, nicht Dienstag" |
| Q139 | (longer German note) | "Der Streik ist Freitag, 18. Dezember, nicht am 19." |

**After.** Rebuild: 0 overflow, P8-keys ends y=2531 (= core). No fact
changed — every shortened note keeps the same key, date, number, and
meaning as the Italian original.

## 2. Q150 ✓ fix (2026-12-07)

**Problem.** The core renders the writing exercise in the P8 keys flow as
"150. ✓ <note>" (special case `if e_["type"] == "Scrittura"` in
`content8.py`). Translating the type to "Schreiben" broke the special
case, so the edition rendered "150. (offene Aufgabe, Mustertext unten)
—..." (2 lines, key shown instead of ✓). W50 it-de had the identical
rendering and adjudicated keydiff=[150] as informational; this task's
gate demands keydiff=[].

**Fix.** Edition `content8.py`: condition extended to
`if e_["type"] in ("Scrittura", "Schreiben")` (exec Python replacement,
count-asserted 1×).

**After.** Rebuild: only `p8-valutazione.svg` changed (verified by cmp;
other 7 SVGs byte-identical); P8-keys ends y=2516; Q150 line is
"150. ✓ Mustertext in Kasten H (87 Wörter)" at SVG y=2500.8. The
registry key stays German ("(offene Aufgabe, Mustertext unten)") —
matches W50's text.md; only the rendered line changed. `p8.py compare`
vs core: CLEAN, keydiff=[].

## 3. checks.py expectation correction (2026-12-07)

**Problem.** `checks.py` expected "il calendario è stretto" ×3 (the core
count). The edition has ×2.

**Cause (not a defect).** The core's 3rd occurrence is the P7 FRASI
explanation, which is legitimately German in the fan-out ("Der Kalender
ist eng" — German explanation layer). The two remaining occurrences are
the Italian article text, unchanged.

**Fix.** Expectation corrected to ×2 in `checks.py`. `checks.py`: PASS.

## 4. Incidental rebuild (no fix; recorded for the record)

At ~21:09 a registry-dump attempt imported the edition content modules
directly, which re-executed `run.py` in the edition dir and rewrote the
8 SVGs. Verified byte-identical to the build-copy (build3) SVGs (cmp,
all 8 IDENTICAL) — the build is deterministic; no artifact changed and
no gate result was affected. The registry comparison was redone with the
safe stub/runpy method in a scratch copy. Lesson: never import edition
content modules directly; always use the stub/runpy dump method.
