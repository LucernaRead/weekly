FINAL

# Independent proofread round 3 — 2026-w53-it-pt (Italian target, Portuguese reader)

Date: 2026-12-22. Independent, suspicion-first, full round on the rendered
edition (8 cards viewed page by page + full `.text.md` read, 1,857 lines).
Zero findings. No edition files changed, nothing published.

## Round-2 finding closed

P7 B1 Nota now prints both triggers, in `.text.md`, pdftotext and the P7
card: `Nota — depois de «spero che», «è bello che» usa-se o conjuntivo
presente: sia, faccia, vinca.` The Manzoni image and its Portuguese caption
(`Alessandro Manzoni, o autor de «Promessi sposi»: a língua italiana também
é a dele. Foto: Francesco Hayez — Wikimedia Commons, domínio público`) are
retained below ex. 108; B1 exercise spacing is even, no overflow or footer
intrusion. Closed.

## Four SHA (recomputed, byte-identical to dispatch + KIT)

- text `2026-w53-it-pt.text.md` 51,812 B
  `a819aa3429110c7e3811c0ee35d69d3a43686a6a562c43768987ced9ab529d03` ✓
- print `Lucerna-VOL10-it-pt.pdf` 459,970 B
  `a338529d12c42fdbca5ba34f508fec2e703a03be7e3cd6042a41b4384d94d55c` ✓
- web `Lucerna-VOL10-it-pt.web.pdf` 382,274 B
  `d5883a0caaa6b6a5d6c7994df07233d6b42bee6be9f810ad1ef01de48ea81d50` ✓
- `ABSTRACT.txt` 316 B
  `9881e9348a9f2fb8ab42b2dc15c1585ea20df8e5b6d9933b0ee12b7cfab4a1ed` ✓

## Portuguese explanation layer (page by page, vs core)

- Read in full: top strip/kicker, band titles+subtitles, bridges, Nota
  glosses, captions+credits, IN BREVE, E TU? tails, exercise instructions
  and type labels, match-set definitions, P7 error explanations + FRASI
  glosses + Página refs, LA PAROLA second paragraph, LETTERE disclosure,
  RISPOSTE headers/separators, P8 writing bridge, footer/`Página N de 8`.
  European Portuguese throughout (`Taça do Mundo`, `meias-finais`,
  `relâmpago`, `saldos`, `poupança`, `pensão complementar`, `ecrã`-class
  avoided); accents/agreement clean; no residual Italian explanation
  outside the adjudicated items below.
- Qualifiers preserved on every page: P1 caption `foto antiga` (not the
  present concert) and `As datas e os horários podem mudar.`; P2 `um prato
  do jantar, por exemplo o primeiro ou o segundo`; P4 caption dated
  `segunda-feira, 28 de dezembro`; P6 Nota `à data de impressão, as
  votações finais ainda não terminaram … não os resultados`; P7 A2 `mas a
  mezzanotte, a mezzogiorno`, B1 both triggers (above), B2 `depois de «se»
  nunca se usa o condicional`; answer 51 `espera-se` (= atteso); answer 86
  `(soma de duas médias diferentes)`; match definitions keep `depois da
  pausa`, `quatro lugares nas meias-finais`, `dois dias de férias, seis
  dias em casa`, `um duodécimo por mês`.
- Gloss headwords all occur in the same page's body: P1 conto alla
  rovescia/cenone; P2 portata/botti/lenticchie/cotechino/saldi/calza;
  P3 direttore d'orchestra/soprano/tenore/coro/brindisi; P4 discesa
  libera/super-G/quarti di finale/gara unica/ripresa (lemma form; body
  has `riprende`, ex. 55 the noun — core list unchanged); P5
  Campione/titolo/risparmio/obiettivo/pensione integrativa; P6
  fiducia/maxiemendamento/esercizio provvisorio/Gazzetta Ufficiale/
  entrare in vigore (lemma; body `entra in vigore` — core list unchanged).
- 18 verb-form grammar notes kept in Italian — exactly ex. 16–20, 40–43,
  60–64, 76–79 (absent from the freeze removed set), the same slots as
  W52 it-pt; W52 precedent confirmed, not a finding. All other 132 notes
  translated, Italian key terms kept.
- Furniture vs W52 same slug: `SEMANÁRIO ITALIANO`, `TEXTOS EM
  ITALIANO`/`EXPLICAÇÕES EM PORTUGUÊS`, `Página N de 8`, `EXERCÍCIOS
  PÁGINA N`, `As respostas estão na página 8 · Encontra o exercício pelo
  número`, type labels (`Completa a frase`, `Associa palavras`,
  `Forma frases` ×7, `Verdadeiro ou falso` ×3, `Corrige` ×4, `Escrever`),
  `— PÁGINA N —` ×8, `Foto: … domínio público` — all consistent.
  `E TU? E TU?` (Italian title + identical Portuguese) is the W52 design,
  not a duplicate-line defect.

## Freeze (Italian core zero drift)

`freeze.py diff` core-it vs edition, rc=0: added CJK 36 (all U+3000
furniture separators), added Latin 421. Every removed string adjudicated
(full list in scratch `freeze-removed.txt`): Italian explanations/
furniture/type labels/captions/answer notes/match definitions only — no
article, headline, stem, key, byline, table, TO-FILL text or MODEL text
removed or altered. Every added string is Portuguese explanation/furniture
(plus wrap reflows of translated lines; P7 added strings include the
restored Nota with both triggers).

## Mechanical gates (self-run)

- `occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  **0 flags**.
- `boxtitle_check.py`: 24 titles, 201 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- `p8.py compare` vs core: **CLEAN** — 150/150 noted both sides,
  missing=[], extra_count=0, uncertain=[], keydiff=[] (note-set
  equality 150/150).
- pdftotext print vs web: plain 53,016 B and layout 112,611 B,
  byte-identical both ways. Both PDFs 8 pages, 1462.5×2025 pt; web fonts
  embedded/subset (Newsreader/UnifrakturMaguntia/Noto CJK).
- 8 cards viewed: no overflow, overlap, footer intrusion, or
  caption/picture mismatch (Politeama old photo, Asti glass, Capecchi at
  La Fenice 1950, Bormio stands, Mina 1960, Manzoni, Vermeer letter —
  captions match images and credits); P6 chart bars proportional
  (57,78 / 33,27 / 582 / 1.388, single scale, sources labelled); P8
  answers end clear of the footer.

## Answers three-way (150/150)

`.text.md` answer lines 1–149 plus ex. 150 (✓ + `Texto modelo na caixa H
(88 palavras)`) → P8 printed key → core keys: keys identical to core for
all 150; p8 compare keydiff=[] (above). Each answer rechecked against its
stem/text/chart, incl. arithmetic 57,78 − 33,27 = 24,51 and 582 + 679 =
1.261. Numbering 1–150 continuous; by page P1 10 / P2–P6 18 / P7 12 /
P8 38; model text counted 88 words (80–100 brief, `88 palavras` correct).

## `.text.md` internal-semantics grep

All classes 0: `saved,`, `exercises so far`, standalone serif/sans lines,
colour hex codes, font names (Newsreader/Unifraktur/Noto/CairoSVG),
SOP/proofread/lint/scratch/freeze/occlusion/fan-out/registry/placeholder,
`wrap` literal, `cover` literal, core/edition slug, NOSPACE/OVERFLOW.
No wrap-literal duplicate lines; the only adjacent duplicates are the
by-design `E TU?` title pairs (×4, as W52).

## TO-FILL, excerpt, dates, abstract

- TO-FILL: 11 markers, equal count, same order, same surrounding Italian
  text as core (adjacent differences are only the translated furniture);
  nothing pre-written (Rai cast/crowds/ratings, cinema box office ×2,
  Bormio results, volleyball semifinalists, Serie A scores/standings +
  schedule-box results, Tuffo, manovra votes/Gazzetta, President's
  message — all still boxed).
- Excerpt donor: KIT excerpt verbatim from published
  `issues/2026-w53/2026-w53-it-de` frontmatter (`Giovedì 31 dicembre
  l'Italia festeggia il Capodanno in piazza. A Palermo la Rai trasmette
  in diretta «L'anno che verrà», con Marco Liorni.`), donor
  `exercises: 150` ✓.
- Dates/weekdays `date -d` Europe/Rome: 2026-12-28 Mon, 29 Tue, 30 Wed,
  31 Thu; 2027-01-01 Fri, 02 Sat, 03 Sun, 05 Tue, 06 Wed. Every Portuguese
  weekday/date string matches (`quinta-feira, 31 de dezembro`;
  `sexta-feira, 1 de janeiro`; `segunda-feira, 28`; `terça, 29`;
  `sábado, 2 de janeiro`; `quarta-feira, 6 de janeiro`).
- ABSTRACT.txt: Portuguese, single line, no ASCII double quote, W52
  frame, W53 themes, 8 páginas / A2–B2 / 150 exercícios ✓.

Scratch (gate logs, freeze/p8 JSON, pdftotext outputs, checks):
`hidden_files/w53/scratch-reproof-it-pt/`.
