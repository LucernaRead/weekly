FINAL

# Independent proofread round 3 — 2026-w53-pt-fr (VOL.10, 2026-12-28–2027-01-03)

Independent proofreader, sceptical pass, fresh full round after the
ABSTRACT fix. No edition files changed, nothing published (only this
report written). Read in full: SOP, proofreader brief, edition
WEEKLY-KIT.md / SYNC-LOG.md / proofread-round1.md /
proofread-round2-independent.md / FIX-LOG.md / ABSTRACT.txt, core-pt
WEEKLY-KIT.md, trend-pt.md, the full `.text.md`, and all 8 rendered
cards (plus a P1 masthead zoom crop in scratch qc/).

## Problems

None. Zero problems in the full pass below.

## ABSTRACT (fix verified, read in full)

- New clause present exactly once: «en blanc sur le sable, le Brésil
  fête le passage à la nouvelle année à la plage le jeudi 31» —
  semantically correct (celebrating the transition, matching Portuguese
  «vira o ano»); old phrase «passe la nouvelle année» count 0.
- Framework «150 exercices à partir des thèmes de cette semaine»,
  qualifier «au prix estimé à plus d'un milliard de reais», French
  thousands «R$ 1 743», «le jeudi 31», A2–B2, «réponses page 8» all
  present; single line, no ASCII double quotes; French accents and
  agreement clean throughout.
- ABSTRACT is not in the layout: «en blanc sur le sable» /
  «fête le passage» occur 0 times in all 8 SVGs and in the `.text.md`,
  so no re-render was needed and text/print/web are unchanged.

## Four SHA recomputed (match the fix values exactly)

- text.md `a6ad8af3882e907deff4f0d999e4343221e3a667c8d473421fdc2de39231ad5e` 52,816 B (unchanged)
- print `37c00b509f98569d14e92a008ef987a10dd1bb1ddc4aeb35043abedb7fd2eb73` 881,947 B (unchanged)
- web `cab49a2236f5f9d636149ce9997333dcda4e2dc6a65a009aac81a769ee5f77a8` 383,537 B (unchanged)
- ABSTRACT `fd9330656f7039859e55b86fb2745ad72dfc4d7cd66aa90d2cb0551a005f00b6` 604 B

## Text / language (full read, not sampled)

- Portuguese core: spelling, accents, gender/number agreement,
  conjugation, punctuation read page by page on the rendered cards;
  frozen vs core (freeze diff removed strings are the Portuguese
  explanation originals only). Apparent duplicates in the `.text.md`
  («shows shows», «para para») are column-interleaving artefacts of the
  export / the homograph «Lisboa para para o dérbi», not print defects
  (verified on cards). The P1 bridge flows from the foot of column 2
  («virada — le passage à la nouvelle année, à») to the head of
  column 3 («minuit · réveillon — …») — complete, not truncated.
- French layer: accents, gender/number agreement, conjugation, « »
  spacing, decimal commas, `1er`, weekday names checked throughout
  (furniture, bridges, 25 glosses, captions, prompts, P7 bridges,
  disclosure, all 150 answer notes). Token-splice seams specifically
  checked: no glued words, missing/extra spaces, misplaced
  punctuation, or f-string residue found.
- Gloss headwords all occur in the Portuguese text (aproveitar via
  «aproveite a virada», P5). Explanation layer is French throughout; no
  residual other-language explanation. Matching/cloze stems and
  matching rights stay Portuguese (P2/P4/P8); stems/options/keys frozen.
- Qualifiers retained: P1 caption «la mairie attend environ
  2,5 millions de personnes»; Q117 + ABSTRACT «estimé à plus d'un
  milliard de reais»; Q13 «des recherches, pas des réservations» (P2
  gloss in singular form: «une recherche en ligne, pas encore une
  réservation»); P6 source lines keep their qualifier halves verbatim
  («Fontes: governo federal · EC 141/2026 · INMET/NOAA — regras e
  perspectivas», «Fonte: NOAA/CPC, perspectiva de janeiro a março de
  2027; INMET/CPTEC-INPE/Funceme»). French thousands `1 743` / `55 000`
  / `1 sur 50 063 860` in the explanation layer; core `R$ 1.743`
  untouched.

## Answers (all 150 re-derived against stems/text/charts)

- Numbering continuous 1–150; per-page 10/18/18/18/18/18/12/38; TOC
  page numbers (Pág. 2–8) and level badges match; cross-references
  correct (Páginas 4 e 6; 8 quote sources with page numbers on P7).
- Arithmetic re-checked: 49% + 32% = 81%, difference 17 points,
  51,79% + 48,21% = 100%, 90/5/5 split, R$ 1.743 − R$ 1.621 = R$ 122
  (≈7,5%), model text counted at exactly 90 words (80–100 asked),
  Q150 «Texte modèle ci-dessus (90 mots)» correct as printed.
- No wrong key, no stem/key mismatch found; keydiff empty (below).

## Facts and dates (fresh checks, not KIT self-report)

- Weekdays verified with `date -d` (America/Sao_Paulo): 28 Mon, 29 Tue,
  30 Wed, 31 Thu, 1 Fri, 2 Sat, 3 Sun, 4 Mon, 5 Tue, 6 Wed, 7 Thu,
  11 Mon, 18 Mon, 19 Tue, 23 Sat, 25 Mon, 29 Fri — all printed
  weekday/date pairs agree.
- Fresh web corroboration of headline facts: Copacabana 13 stages /
  70+ free shows / Palco Rio from 18h with Djavan, Simone Mendes,
  Xande de Pilares, Pedro Sampaio, Unidos do Viradouro / 12 min
  fireworks from 19 barges / drone show (Riotur, Panrotas); Mega da
  Virada concurso 3100, estimated over R$ 1 billion, bets to 22h on
  31 Dec, draw 11h on 1 Jan at Espaço da Sorte, simple bet R$ 6,00,
  1 in 50,063,860, online bolão to 9h (Caixa reporting); minimum wage
  R$ 1.621 → R$ 1.743 from 1 Jan (INPC 4,89% + 2,5%, R$ 1.742,77
  rounded, +R$ 122, decree still pending — TO-FILL item 10). No
  contradiction with the printed text; estimates remain marked as
  estimates.

## Visual (8 cards, one by one)

- No overflow, overlap, footer intrusion, or clipped caption on any
  page. Images match captions and credits (P1 Copacabana CC0, P2
  Ipanema/Leblon CC0, P3 Terreiro do Paço 1662 public domain, P5
  Washoe Theater public domain, P7 Copacabana at night CC0, P8
  Copacabana 1927–1933 public domain).
- P1 masthead zoom crop: top line («VOL. 10 DIXIÈME ÉDITION / CHAQUE
  SEMAINE EN PORTUGAIS TEXTES EN PORTUGAIS EXPLICATIONS EN FRANÇAIS /
  28 DÉCEMBRE 2026 AU 3 JANVIER 2027»), pairing badge line and date
  string show clear gaps — no text–text collision.
- P7 VOL.11 preview prints complete inside its band, not clipped.

## Mechanical gates re-run by proofreader

- `occlusion_audit.py` (with core): selftest OK, **0 flags**, NEW vs
  core 0.
- `boxtitle_check.py`: 20 titles, 228 body lines, **0 DEFECT /
  0 OBSERVE / 0 marginal**.
- `p8.py extract`: noted set **150/150**. `p8.py compare`: **CLEAN**
  (missing=[], extra=0, uncertain=[], keydiff=[]).
- `freeze.py diff` core vs edition: p1 +32/−26, p2 +33/−32, p3 +36/−36,
  p4 +30/−30, p5 +36/−36, p6 +25/−25, p7 +41/−41, p8 +183/−187;
  added CJK = **3 × U+3000 only** (P1 masthead furniture).
- `pdftotext` print vs web: 53,840 B each, **byte-identical** (also
  `-layout`, 113,883 B each). `pdffonts` print and web: all fonts
  embedded (emb/sub/uni = yes). Print PDF 8 pp, 1462.5 × 2025 pt.
- `.text.md` internal-semantics grep: **0** for standalone serif, hex
  colours, font names, build-log/registry fragments, `saved,` /
  `exercises so far` / `TOTAL exercises` / `MODEL words`, flow tags
  (incl. P*-col*), wrap-literal repeats, SOP/proofread/lint/scratch.
  The only `sans` hits are the French word («sans bruit», «sans
  billet»), legitimate in context. Cloze/dialogue stems, quote sources
  with page numbers, and TOC page numbers all present.

## TO-FILL / excerpt

- TO-FILL: **14 markers / 13 items**, verbatim vs core (all 14 marker
  strings identical to core-pt) and matching the KIT list item by
  item, none filled in (Mega 1 Jan, ponto facultativo 31 Dec,
  Salvador substitute, Lisbon metro 31 Dec, São Silvestre 31 Dec,
  Copinha 2–3 Jan, derby 29 Dec, VOL.9 leftovers 16/21/22/27 Dec
  [two markers], Angry Birds 3 date, wage decree, STF judgment,
  5 Jan ceremony, P4 summary note).
- Excerpt as recorded in the KIT from donor pt-en frontmatter («Na
  quinta, 31, o Brasil vira o ano de branco, na areia. Em Copacabana,
  no Rio, são 13 palcos e mais de 70 shows gratuitos pela cidade.»)
  matches the printed P1 opening verbatim; exercises=150.
