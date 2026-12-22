FINAL

# W53 en-pt (VOL.10) — Independent proofread, round 3 (full re-proof)

Date: 2026-12-22. Object: production/2026-w53/2026-w53-en-pt/ (target=en,
reader=pt). Method: SOP.md and brief-proofreader.md read in full;
WEEKLY-KIT.md, proofread-round2-independent.md (NOT FINAL, 2 clusters)
and FIX-LOG.md read; W52 en-pt furniture compared; all 8 rendered cards
inspected; full .text.md read page by page (Portuguese explanation
layer, European Portuguese tu forms); mechanical gates re-run by the
proofreader in scratch-reproof-en-pt/ (run.py never run in the edition
dir; registries rebuilt only in scratch copies). No edition file
changed except this report, nothing published.

## Round-2 defects — both closed, verified item by item
1. Old .text.md line 307 standalone `P2 col3 ends`: gone. Context now
   reads "AND YOU?" → "SAY IT: HAPPY NEW YEAR!" directly.
2. Old .text.md lines 2205–2221 registry fragments after the ANSWERS
   header (`page`, `— Página`, `key`, `note`, `note`, `type`,
   `Corrigir o erro`, `Leitura de gráfico`, `note`): gone. The ANSWERS
   header (now line 2201) is followed directly by "## Respostas".
Old-vs-new diff against the preserved pre-fix export is pure deletion,
exactly 20 lines (2 + 18, content lines plus blank separators), no
additions or changes. Legitimate standalone reader lines preserved and
not misjudged: `page` ×1 (line 1679, golden-sentence word),
`Corrigir o erro` ×4 (lines 1763/1775/1787/1799), `Leitura de
gráfico` ×6 (lines 1347–1387).

## Whole-file internal-semantics rescan — all 0
Flow variants (`col3 ends`, `^P[0-9]+ .*ends$`, `^P[0-9]+-[a-z]`,
`^P[0-9]+ col`, `^middle$`, `^end$`); registry field standalone lines
(`^key$`, `^note$`, `^type$`, `^— Página$`); print-literal leaks (every
print() literal in content*.py/bslib4.py/run.py/dump_reg.py checked as
substring: `P1/P2/P8 saved`, `P2 col3`, `flow[`, `ended col`,
`registry:`, `by page:/level:/type:`, `ALL DONE` — all 0); build-log
class (`saved,`, `exercises so far`, `TOTAL exercises`, `MODEL words`,
`FLOW OVERFLOW`, `HEAD TOO WIDE`, `BOX TITLE`, `TOO WIDE`); font names
(Newsreader/Unifraktur/Noto Serif/Noto Sans), hex colours
`#[0-9a-fA-F]{6}`, standalone `^serif$`/`^sans$`, `.py`, SOP/proofread/
lint/scratch/registry/groupby — every class 0.

## Four SHA — recomputed, all match the dispatch/KIT exactly
- text 63,723 B a7525717afd5a37b614f6944fd4a46a5fe27cc4dcf4de2128039f3473aa9c413
- print 817,366 B 9438f20fd1e65a7eb6b6e493ded88c788f8885baab616a946217cd16653fd720
- web 367,403 B c9156d44b96217abc7a6cd05149841ac300368d30cb9bbfee8ae42da5dff8cd8
- ABSTRACT 628 B fefe8addf33dfbe12a44c48abcd3a0d2556d8d65e43d85810a65eaa89c1296ad
ABSTRACT: single line, Portuguese, no ASCII double quotes, 150
exercises A2–B2, topics as exercise material, answers page 8 — clean.

## Gates re-run (all clean)
- occlusion_audit (selftest OK, 6 planted classes fired): **0 flags**.
- boxtitle_check: 29 titles, 241 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. spill_sweep: 45 boxes, 206 candidates, 0 SPILL.
- p8.py compare vs core: CLEAN, core noted 73/150, edition noted
  73/150, note sets equal, missing=[], extra_count=0, uncertain=[],
  keydiff=[150] (Q150's translated label only).
- freeze.py diff vs core-en: added Latin strings 342 (all Portuguese
  explanation layer), added CJK 15, all U+3000 furniture separators.
  Removed strings audited page by page (scratch freeze-audit.txt):
  furniture, glosses, captions, instructions, Readers' Corner and P8
  note fragments only — no article text, stem, headline, number or key
  removed. English frozen, zero drift.
- pdftotext print vs web byte-identical, 51,631 B each; both PDFs
  8 pages, 1462.5×2025 pt; pdffonts all embedded/subset/unicode.

## Answers — three-way 150/150
Registries rebuilt in scratch copies (edition + core): 150 entries
each, by page 10/17/18/18/18/18/12/39, by level A2 60 / B1 68 / B2 22,
types as KIT. Page/level/key identical to core except Q150's translated
label. Registry vs .text.md "## Respostas": 150/150 exact line-for-line
(level, type, key, note), numbering continuous 1–150. P8 printed
answers vs core: p8 compare CLEAN above (note-set equality 73/150).
Every answer re-checked against its stem/article/chart (dates, 31
days, 60 hours, £5m/£1m, 1,157, nearly nine in ten, 107th, 18
countries, 628 nm) — no wrong key. Golden sentences: all 8 occur
exactly twice in the text export, attributed "—— Da página N deste
número." on card P7.

## Portuguese layer — page-by-page read, clean
European Portuguese, tu forms throughout (lê, escolhe, completa,
reescreve, escreve, conta, vê, fazes, vais, envia, ganha/ganhas); no
Brazilian residue, no other-language explanation residue (English kept
only for target content, band/box titles, stems, options, P7 teaching
paragraphs, model text, credits, TO-FILL boxes — W52 en-pt precedent;
furniture/badge/Nota prefix/type names match W52 en-pt). Accents
correct on all cards (inglês, explicações, página, resolução, ténis,
Chéquia, Letónia, Escócia, Edimburgo). Every gloss headword occurs in
the body (countdown, fireworks, vantage point, resolution, challenge,
bank holiday, Hogmanay, the bells, first footing, ceilidh, fixture,
transfer window, quarter-final, comeback, tie, vineyard, honour,
citation, medal, service — verified by count and in context).
Qualifiers preserved in notes/captions: "quase nove em cada dez",
"pelo menos 60 horas", "por volta das 5h46", "1.157 pessoas", "por
volta de 1772", "só se os deres"; times "às 13 h / às 21 h", dates
"a 31 de dez." form. Captions match images (Sky Tower above trees;
English Bay old postcard; Edinburgh Castle over Grassmarket; Alexandra
Palace; Sydney Harbour summer sky, bridge at edge; Samuel Johnson).
Readers' Corner promise + editor's-letter disclosure fully in
Portuguese, no invented reader.

## TO-FILL, donor, dates
- TO-FILL: 8 marker occurrences, verbatim, equivalent and in core
  order (T1/T2, T7, T2, T1, T6/T7, T3/T4, T5, T8) — sequence diffed
  against core-en .text.md, identical; also present on the cards;
  nothing pre-written; no answer depends on a TO-FILL result.
- Donor excerpt in KIT verified verbatim against the published en-de
  frontmatter (weekly-direct/issues/2026-w53/2026-w53-en-de/),
  exercises=150 there; excerpt not printed in the edition.
- Dates/weekdays verified `date -d` Europe/London: 2026-12-25 Fri,
  26 Sat, 27 Sun, 28 Mon, 29 Tue, 30 Wed, 31 Thu; 2027-01-01 Fri,
  02 Sat, 03 Sun, 04 Mon — every weekday/date pairing in the English
  text and Portuguese notes agrees.
- Visual: all 8 cards inspected — badge/footer pairing visible on P1,
  footer "Página {n} de 8" throughout, no overflow, overlap, footer
  intrusion or wrong image; P8 answers end above the footer.

## Verdict
FINAL — one full independent round, zero problems. Both round-2
export-only leak clusters are closed (pure-deletion diff, 20 lines),
the whole-file internal-semantics rescan is 0 in every class, and the
printed edition, Portuguese layer, answers, TO-FILL and all mechanical
gates are clean.
