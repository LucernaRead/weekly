NOT FINAL

# Independent proofread round 2 — 2026-w53-it-pt (Italian target, Portuguese reader)

Date: 2026-12-22. Independent, suspicion-first, full round on the rendered
edition (8 cards viewed page by page + full `.text.md` read, 1,856 lines).
1 finding. No edition files changed, nothing published.

## Finding (1)

1. **P7, B1 column «SPERO CHE + CONGIUNTIVO», Nota line** — a qualifier /
   trigger phrase present in the core explanation is dropped in the
   Portuguese rendering.
   - Printed: `Nota — depois de «spero che», usa-se o conjuntivo
     presente: sia, faccia, vinca.`
   - Core (core-it, same Nota): `Nota — dopo «spero che», «è bello che»
     si usa il congiuntivo presente: sia, faccia, vinca.` — two triggers,
     «spero che» **and** «è bello che» (the column body itself also
     teaches both: `Dopo «spero che» e «è bello che» usiamo il
     congiuntivo`).
   - Should read e.g.: `Nota — depois de «spero che», «è bello che»
     usa-se o conjuntivo presente: sia, faccia, vinca.`
   - Evidence this is the established handling, not a style choice:
     W52 it-pt kept all three triggers of its core Nota (`depois de
     «è bello che», «spero che», «penso che» usa-se o conjuntivo
     presente`); the published W53 it-de keeps both (`Nach «spero che»,
     «è bello che»: congiuntivo presente`), as do it-en/it-ja/it-ko/
     it-ru. Only the Portuguese (and es/fr/nl) Nota silently narrows
     the rule to one trigger.

Everything else in the round was zero-finding (below). After the fix,
re-render and a fresh full independent round are required before FINAL.

## Four SHA (recomputed, byte-identical to dispatch + KIT)

- text `2026-w53-it-pt.text.md` 51,795 B
  `0bdc76edde1cf6a76e93e10d05fd606bf2cf285a0e75ac9f965eac3d2b7b889a` ✓
- print `Lucerna-VOL10-it-pt.pdf` 459,947 B
  `b44fb9534cae94f5a67d593735e0cabc194bd8bfb84fe95466a1553fc007bf3d` ✓
- web `Lucerna-VOL10-it-pt.web.pdf` 382,250 B
  `48d127649d21cbc8cb69cf5b4f16398ae50ca5f2735185755e2c8428934a7c75` ✓
- `ABSTRACT.txt` 316 B
  `9881e9348a9f2fb8ab42b2dc15c1585ea20df8e5b6d9933b0ee12b7cfab4a1ed` ✓

## Portuguese explanation layer (page by page, vs core)

- Read in full: top strip/kicker, band titles+subtitles, bridges,
  Nota glosses, captions+credits, IN BREVE, E TU? tails, exercise
  instructions and type labels, match-set definitions, P7 error
  explanations + FRASI glosses + Página refs, LA PAROLA second
  paragraph, LETTERE disclosure, RISPOSTE headers/separators, P8
  writing bridge, footer/`Página N de 8`. European Portuguese
  throughout (ecrã-class avoided; `Taça do Mundo`, `meias-finais`,
  `relâmpago`, `saldos`, `poupança`, `pensão complementar` correct);
  accents/agreement clean; no residual Italian explanation outside the
  adjudicated items below.
- Gloss headwords all occur in the same page's body: P1 conto alla
  rovescia/cenone; P2 portata/botti/lenticchie/cotechino/saldi/calza;
  P3 direttore d'orchestra/soprano/tenore/coro/brindisi; P4 discesa
  libera/super-G/quarti di finale/gara unica/ripresa (lemma form;
  body has `riprende`, ex. 55 the noun — core list unchanged); P5
  Campione/titolo/risparmio/obiettivo/pensione integrativa; P6
  fiducia/maxiemendamento/esercizio provvisorio/Gazzetta Ufficiale/
  entrare in vigore (lemma; body `entra in vigore` — core list
  unchanged).
- Qualifiers otherwise preserved: P1 caption `foto antiga` (not the
  present concert); P4 caption dated `segunda-feira, 28 de dezembro`;
  P6 Nota `à data de impressão, as votações finais ainda não
  terminaram … não os resultados`; answer 51 `espera-se` (= atteso);
  answer 86 `(soma de duas médias diferentes)`; match definitions
  keep `depois da pausa`, `quatro lugares nas meias-finais`, etc.
  The sole dropped qualifier is Finding 1.
- 18 verb-form grammar notes kept in Italian — exactly ex. 16–20,
  40–43, 60–64, 76–79, the same slots as W52 it-pt (whose 24 unchanged
  notes were these 18 + 2 arithmetic + 101–103/111); W52 precedent
  confirmed, not a finding. All other 132 notes translated, Italian
  key terms kept.
- Furniture vs W52 same slug: `SEMANÁRIO ITALIANO`, `TEXTOS EM
  ITALIANO`/`EXPLICAÇÕES EM PORTUGUÊS`, `Página N de 8`, `EXERCÍCIOS
  PÁGINA N`, `As respostas estão na página 8 · Encontra o exercício
  pelo número`, type labels (`Completa a frase` 62, `Associa
  palavras` 12, `Forma frases` 7, `Verdadeiro ou falso` 3, `Corrige`
  4, `Escrever` 1, `Escolha múltipla` 61), `— PÁGINA N —` ×8,
  `Foto: … domínio público` — all consistent. `E TU? E TU?` (Italian
  title + identical Portuguese) is the W52 design, not a duplicate-line
  defect.

## Freeze (Italian core zero drift)

`freeze.py diff` core-it vs edition, rc=0: added CJK 36 (all U+3000
furniture separators), added Latin 420. Every removed string adjudicated:
Italian explanations/furniture/type labels/captions/answer notes/match
definitions only — no article, headline, stem, key, byline, table,
TO-FILL text or MODEL text removed or altered. Every added string is
Portuguese explanation/furniture (plus wrap reflows of translated
lines).

## Mechanical gates (self-run)

- `occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  **0 flags**.
- `boxtitle_check.py`: 24 titles, 201 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- `p8.py compare` vs core: **CLEAN** — 150/150 noted both sides,
  missing=[], extra_count=0, uncertain=[], keydiff=[] (note-set
  equality 150/150).
- pdftotext print vs web: plain 52,994 B and layout 112,798 B,
  byte-identical both ways. Both PDFs 8 pages, 1462.5×2025 pt;
  web fonts embedded/subset (Newsreader/UnifrakturMaguntia/Noto CJK).
- 8 cards viewed: no overflow, overlap, footer intrusion, or
  caption/picture mismatch (Politeama old photo, Asti glass, Capecchi
  at La Fenice 1950, Bormio stands, Mina 1960, Manzoni, Vermeer letter
  — captions match images and credits); P6 chart bars proportional
  (57,78 / 33,27 / 582 / 1.388, single scale, sources labelled);
  P8 answers end clear of the footer.

## Answers three-way (150/150)

Registry (`registry.json`, 150 entries) → `.text.md` answer lines →
P8 printed key: keys identical to core for all 150 (ex. 150 writing,
✓ + model note); every registry key+note found verbatim (wrap-joined)
in the text export; p8 compare keydiff=[] (above). Each answer
rechecked against its stem/text/chart, incl. arithmetic 57,78 − 33,27
= 24,51 and 582 + 679 = 1.261. Numbering 1–150 continuous; by page
P1 10 / P2–P6 18 / P7 12 / P8 38; levels A2 46 / B1 71 / B2 33;
model text counted 88 words (80–100 brief, `88 palavras` correct).

## `.text.md` internal-semantics grep

All classes 0: `saved,`, `exercises so far`, standalone serif/sans
lines, colour hex codes, font names (Newsreader/Unifraktur/Noto/
CairoSVG), SOP/proofread/lint/scratch/freeze/occlusion/fan-out/
registry/placeholder, `wrap` literal, `cover` literal, core/edition
slug. No wrap-literal duplicate lines; the only adjacent duplicates
are the by-design `E TU?` title pairs (×4, as W52).

## TO-FILL, excerpt, dates, abstract

- TO-FILL: 11 markers, same positions, same order, same surrounding
  Italian text as core (context strings identical); nothing
  pre-written (Rai cast/crowds/ratings, cinema box office ×2, Bormio
  results, volleyball semifinalists, Serie A scores/standings +
  schedule-box results, Tuffo, manovra votes/Gazzetta, President's
  message — all still boxed).
- Excerpt donor: KIT excerpt verbatim from published
  `issues/2026-w53/2026-w53-it-de` frontmatter (`Giovedì 31 dicembre
  l'Italia festeggia il Capodanno in piazza. A Palermo la Rai
  trasmette in diretta «L'anno che verrà», con Marco Liorni.`),
  donor `exercises: 150` ✓.
- Dates/weekdays `date -d` Europe/Rome: 2026-12-28 Mon, 29 Tue,
  30 Wed, 31 Thu; 2027-01-01 Fri, 02 Sat, 03 Sun, 05 Tue, 06 Wed.
  Every Portuguese weekday/date string matches (`quinta-feira, 31 de
  dezembro`; `sexta-feira, 1 de janeiro`; `segunda-feira, 28`;
  `terça, 29`; `sábado, 2 de janeiro`; `quarta-feira, 6 de janeiro`).
- ABSTRACT.txt: Portuguese, single line, no ASCII double quote, W52
  frame, W53 themes, 8 páginas / A2–B2 / 150 exercícios ✓.

Scratch (gate logs, freeze/p8 JSON, pdftotext outputs):
`hidden_files/w53/scratch-proof-it-pt/`.
