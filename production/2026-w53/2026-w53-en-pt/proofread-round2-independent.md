NOT FINAL

# W53 en-pt (VOL.10) — Independent proofread, round 2

Date: 2026-12-22. Object: production/2026-w53/2026-w53-en-pt/ (target=en,
reader=pt). Method: SOP + brief-proofreader.md read in full; WEEKLY-KIT.md,
proofread-round1.md, SYNC-LOG.md read; W52 en-pt furniture compared; all
8 rendered cards inspected; full .text.md read page by page (Portuguese
explanation layer, European Portuguese tu forms); mechanical gates re-run
by the proofreader in scratch-proof-en-pt/ (run.py never run in the
edition dir; registry rebuilt only in scratch copies). No edition file
changed, nothing published.

## Defects (2 clusters, both in the .text.md export only)

1. **.text.md line 307 — build-log / flow tag leaked.**
   Position: P2 section, between "AND YOU? / Qual é a tua resolução…"
   and "SAY IT: HAPPY NEW YEAR!".
   Original: `P2 col3 ends`
   Should be: deleted (no such text is printed on card P2; it is the
   stdout of `print("P2 col3 ends", ey3 + eh)` in content12.py:204).
   Evidence: grep of the final .text.md finds exactly this one flow-tag
   line; the dispatch requirement is flow tags of every class = 0, and
   KIT/round1 claim "P1–P8 flow tags … = 0", which is false for this
   variant (the exporter filter caught `P3-col3`-style and
   `saved, …` lines but not `P2 col3 ends`). All other named classes
   are genuinely 0: `saved,` / `exercises so far` / `TOTAL exercises` /
   `MODEL words` / `FLOW OVERFLOW` / `content*.py` / font names /
   hex colours / standalone serif/sans / middle/end lines.
2. **.text.md lines 2205–2221 — registry field-name fragments leaked.**
   Position: immediately after "ANSWERS　Todas as respostas
   (páginas 1–8), 73 com notas breves", before "## Respostas".
   Original (standalone lines, in order): `page`, `— Página`, `key`,
   `note`, `note`, `type`, `Corrigir o erro`, `Leitura de gráfico`,
   `note`.
   Should be: deleted (internal code field names from the P8
   answer-printing condition in content8.py; none of this is printed
   on card P8, whose answers header is followed directly by
   "— Página 1 —"). These are internal-semantics strings in a
   reader-facing export, the same defect class as item 1.
   Fix for both: extend the exporter filter / clean re-export, then
   re-verify the whole internal-semantics grep including the
   `P\d col3 ends` and standalone `page|key|note|type` patterns.
   Print/web PDFs need no change if only the export is fixed; the
   text SHA/bytes below will change and must be re-pinned.

## Four SHA — recomputed, all match the dispatch/KIT exactly
- text 63,823 B 2e4f991610b1344054e6a6b1893d90e7ad7596bd773c38a3be52eb3c2cfa1993
- print 817,366 B 9438f20fd1e65a7eb6b6e493ded88c788f8885baab616a946217cd16653fd720
- web 367,403 B c9156d44b96217abc7a6cd05149841ac300368d30cb9bbfee8ae42da5dff8cd8
- ABSTRACT 628 B fefe8addf33dfbe12a44c48abcd3a0d2556d8d65e43d85810a65eaa89c1296ad
ABSTRACT: single line, Portuguese, no ASCII double quotes, 150
exercises A2–B2, topics as exercise material, answers page 8 — clean.

## Gates re-run (all clean)
- occlusion_audit (selftest OK, 6 planted classes fired): **0 flags**
  on the final SVGs — the shortened P1 week line
  "SEMANA DE 28 DE DEZ. A 3 DE JAN. DE 2027" no longer collides
  with the top strip (checked on card P1 as well).
- boxtitle_check: 29 titles, 241 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. spill_sweep: 45 boxes, 206 candidates, 0 SPILL.
- p8.py compare vs core: CLEAN, core noted 73/150, edition noted
  73/150, note sets equal, missing=[], extra_count=0, uncertain=[],
  keydiff=[150] (Q150's translated label only).
- freeze.py diff vs core-en: added Latin strings 342 (all Portuguese
  explanation layer), added CJK 15, all U+3000 furniture separators.
  Removed strings audited page by page (scratch freeze-audit.txt):
  furniture, glosses, captions, instructions, Readers' Corner and
  P8 note fragments only — no article text, stem, headline, number
  or key removed. English frozen, zero drift.
- pdftotext print vs web byte-identical, 51,631 B each; both PDFs
  8 pages, 1462.5×2025 pt; pdffonts all embedded/subset/unicode.

## Answers — three-way 150/150
Registry rebuilt in scratch copies (edition + core): 150 entries,
by page 10/17/18/18/18/18/12/39, by level A2 60 / B1 68 / B2 22,
types as KIT. Keys/levels/pages identical to core except Q150's
translated label; note print-status set identical (73). Registry vs
.text.md "## Respostas" list: 150/150 exact (level, type, key, note).
P8 printed answers vs core: p8 compare CLEAN above. Numbering
continuous 1–150 on the cards; every answer re-checked against its
stem/article/chart (dates, 31 days, 60 hours, £5m/£1m, 1,157,
nearly nine in ten, 107th, 18 countries, 628 nm) — no wrong key.
Golden sentences: all 8 occur exactly twice in the text export and
are attributed "—— Da página N deste número." on card P7.

## Portuguese layer — page-by-page read, clean
European Portuguese, tu forms throughout (lê, escolhe, completa,
reescreve, escreve, conta, vê, fazes, vais, envia, ganha/ganhas);
no Brazilian residue, no other-language explanation residue (English
kept only for target content, band/box titles, stems, options, P7
teaching paragraphs, model text, credits, TO-FILL boxes — W52 en-pt
precedent; furniture/badge/Nota prefix/type names match W52 en-pt).
Accents correct on all cards (inglês, explicações, página, resolução,
ténis, Chéquia, Letónia, Escócia, Edimburgo). Every gloss headword
occurs in the body (countdown, fireworks, vantage point, resolution,
challenge, bank holiday, Hogmanay, the bells, first footing,
ceilidh, fixture, transfer window, quarter-final, comeback, tie,
vineyard, honour, citation, medal, service — verified by count and
in context). Qualifiers preserved in notes/captions: "quase nove em
cada dez", "pelo menos 60 horas", "por volta das 5h46",
"1.157 pessoas", "por volta de 1772", "só se os deres"; times
"às 13 h / às 21 h", dates "a 31 de dez." form. Captions match
images (Sky Tower above trees; English Bay old postcard; Edinburgh
Castle over Grassmarket; Alexandra Palace; Sydney Harbour summer
sky, bridge at edge; Samuel Johnson). Readers' Corner promise +
editor's-letter disclosure fully in Portuguese, no invented reader.

## TO-FILL, donor, dates
- TO-FILL: 8 marker occurrences, verbatim, equivalent, core order
  (T1/T2, T7, T2, T1, T6/T7, T3/T4, T5, T8) in both .text.md and
  cards; nothing pre-written; no answer depends on a TO-FILL result.
- Donor excerpt in KIT verified verbatim against the published
  en-de frontmatter (weekly-direct/issues/2026-w53/2026-w53-en-de/),
  exercises=150 there; excerpt not printed in the edition.
- Dates/weekdays verified `date -d` Europe/London: 2026-12-25 Fri,
  26 Sat, 27 Sun, 28 Mon, 29 Tue, 30 Wed, 31 Thu; 2027-01-01 Fri,
  02 Sat, 03 Sun, 04 Mon — every weekday/date pairing in the English
  text and Portuguese notes agrees.
- Visual: all 8 cards inspected — badge/footer pairing visible on
  P1, footer "Página {n} de 8" throughout, no overflow, overlap,
  footer intrusion or wrong image; P8 answers end above the footer.

## Verdict
NOT FINAL — 2 defect clusters, both confined to the .text.md export
(lines 307 and 2205–2221). Everything printed (cards/PDFs), the
Portuguese layer, answers, TO-FILL and all mechanical gates are
clean. After a clean re-export and a fresh full internal-semantics
grep (including the two patterns above), a new independent round
over the changed text file is required; print/web SHA should be
unchanged if the fix is export-only.
