# Self-proofread round 1 — 2026-w51-pt-en (builder, NOT FINAL)

**Status:** CLEAN after fixes F1 + F2 (see FIX-LOG.md). This is the builder's
own round-1 check only. **Not FINAL** — an independent proofreading round
follows (coordinator's job).

## Text read (build-1 export, 2026-12-08; re-verified against the build-2 export by diff)

- Read the full exported `2026-w51-pt-en.text.md` (1,335 lines, P1–P8 + all
  150 answers) end to end.
- All 150 answers verified against their stems; all weekday claims in the
  English notes match the `date -d` check (America/Sao_Paulo).
- One adjudicated item (not a defect): Q22 key is `7,5` (Portuguese decimal
  comma) while the English note reads `INSS: 7.5% to 14%.` — English
  decimal-point convention in the reader-language note; intentional.
- Build-2 export diff vs build-1: exactly one line changed (1333, F2).
  No other text changed.

## Visual check (all 8 cards)

- Build 1 (2026-12-08 ~23:19 UTC render): all 8 cards viewed — overflow,
  overlap, truncation, orphan lines, wrong image, footer intrusion; P7
  attribution lines inside columns and tight to quotes; D2 trailing-space
  spots (P8 E-section stems, `Each question has a short note. The ✓…`
  header). No defects found. One latent defect escaped this visual pass
  and was caught by the coordinator instead: P8 Q150 printed the key
  instead of ✓ (F1) — I had misread `p8.py compare`'s `keydiff=[150]` as
  "by design". Lesson recorded: `keydiff=[150]` on a fan-out is the
  Q150-branch bug signature, not a by-design exception; the tool's
  `CLEAN` verdict does not clear it.
- Build 2 (2026-12-08 23:41 UTC render, after F1): P8 card re-viewed in
  full. Q150 now reads `150. ✓ Model text below (100 words)`; header,
  sections A–H, model text, Copacabana photo/caption, all other 149
  answers unchanged; no overflow/overlap. P1–P7 cards are byte-identical
  renders of byte-identical SVGs (freeze baseline: p1–p7 hashes unchanged
  from build 1), so no re-view was needed.

## Fixes applied in this round

- F1 (coordinator flag #1): `content8.py:139` condition `== "Escreva"` →
  `== "Writing"` (via the map; build 2). P8 Q150 now prints ✓.
- F2 (coordinator flag #2): export open-question branch; text.md:1333 now
  `150. ✓ Model text below (100 words)`.
- No other fixes. No defects remain open in this edition from round 1.

## Inherited from core (not changed, for the independent reader)

- P3 carries `[TO-FILL: vencedores do Prêmio Multishow 2026, 9 de dezembro]`
  (ceremony after press time; see WEEKLY-KIT.md TO-FILL).
- P7 A2 column repeats the «em»-with-date point twice (deliberate
  recapitulation, noted in core round 3); P3 «PALAVRAS DA MÚSICA» and
  «Nota» boxes use «·» as list separator (established glossary-box style,
  noted in core round 2); Q56–59 comparatives compare goals to points
  (number-only practice, as core).
- The shipped core `svg/p8-avaliacao.svg` was stale in build 1
  (`2e39c005…`); all core comparisons in this edition used the fresh
  core rebuild (`aba91276…`). The shipped core file was later reverted
  to stale again (23:22 UTC) and restored by the coordinator; re-verified
  read-only (see FIX-LOG.md).

## Conclusion

CLEAN, 0 issues. **Not FINAL.**
