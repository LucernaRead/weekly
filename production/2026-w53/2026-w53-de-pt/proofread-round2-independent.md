FINAL

# Proofread round 2 (independent) — 2026-w53-de-pt

Independent full-round proofread (sceptical pass) of the rendered
edition: German target, Portuguese (European) reader explanations,
Die Lucerna VOL.10, 28 December 2026–3 January 2027. Zero findings.
No edition files changed; nothing published.

## Four SHA recomputed (all match dispatch/KIT verbatim)

- text `2026-w53-de-pt.text.md` — 45,079 B —
  `b791f0e69eff32bef31b33b46aea0bc4a6882768c2ce186cb5d956a69a481426`
- print `Die-Lucerna-VOL10-de-pt.pdf` — 649,048 B —
  `51948c9b1efc5e428d9d90a0bf1fdea3860f2e8fa43978b1e36af6f3c740c713`
- web `Die-Lucerna-VOL10-de-pt.web.pdf` — 335,248 B —
  `517cb49b3ad5bdaf108bb8ad4b5232187c59959ba029ca384f573c573abcb331`
- ABSTRACT `ABSTRACT.txt` — 516 B —
  `40807edf155ea44b4c19e64e47b08231b7a067a9665fd351229a84e9581de392`

## Portuguese explanation layer (read page by page, P1–P8)

- European Portuguese throughout (prenda, talão, telemóvel, desporto,
  planeado, aprendentes, mascarar); no Brazilian forms, no residual
  German/English explanation layer. Furniture matches W52 de-pt
  (`SEMANÁRIO ALEMÃO`, `Nota — ` gloss prefix, `Página N de 8` 8/8,
  `Mais na página …`, `Respostas na página 8`), VOL.9→10 only.
- Gloss heads all occur in the same page's article text (lemma form
  where the article inflects: billigen/billigte, sich vornehmen/
  nehmen … vor): P1 Schanze/erstmals/Ticket/Feiertag/Silber (+
  Brückentag, pointed to p.2); P2 zwischen den Jahren/Urlaub/
  Umtausch/Kassenzettel/Gutschein/Kulanz; P3 Gottesdienst/Segen/
  Sketch/Dialekt/Wachs/Glücksbringer + FESTWÖRTER six; P4
  Gesamtwertung/gesetzt/Verlängerung/Weihnachtstabelle/
  Silvesterlauf; P5 Vorsatz/sich vornehmen/sparsam/sich
  weiterbilden/Umfrage + JUGENDWÖRTER six; P6 billigen/Entwurf/
  Feinstaub/Debatte; P7 toolbox/phrases/clinic glosses checked
  against the German phrases they render.
- Qualifiers kept: "quase toda a gente" (fast alle), "cabeça de
  série, com número fixo" (gesetzt), "ainda não é lei" (Entwurf),
  "em caso de empate" (Verlängerung), "deve trazer sorte" (soll),
  "já vale / ainda não" (beschlossen/geplant), "resultado ainda em
  falta" (Es steht noch aus).
- UND SIE? boxes (P2–P5): German title kept per W52 convention,
  body in consistent tu forms (Tens/Vais/Escreve; Danças/ouves/vês;
  Qual é o teu plano). Instr/type labels Portuguese throughout
  (Completa/Calcula/Decide/Ordena/Reescreve/Ligar as palavras;
  Texto com lacunas 55, Escolha múltipla 52, Construção de frases
  13, Ligar as palavras 12, Verdadeiro ou falso 8, Diálogo 5,
  Reescrita 4, Redação 1). P7 intro, defer line, NOCH-EIN-WORT,
  SÄTZE captions, clinic notes, P8 bands, Opções:, MUSTER label and
  ANTWORTEN header all Portuguese and accurate.

## Freeze (German core zero drift)

- Full text diff core-de → de-pt: every changed hunk is explanation
  layer or furniture; German articles, prompts, options, matching
  words, keys, notes, captions, box titles/items, chart labels,
  P7 lessons/examples, clinic sentences, reader letter, MUSTER and
  `— SEITE n —` separators byte-identical. In particular the P2
  article phrase "Die Geschäfte machen an Silvester oft früher zu"
  is untouched (the P7 phrase gloss was translated only in its
  phrase slot: "As lojas fecham mais cedo.").
- `freeze.py diff` self-run rc=0: added CJK = 5 chars, all U+3000
  furniture separators; 257 added Latin strings, all Portuguese
  explanation/furniture; removed strings all German explanation/
  furniture.

## Answers (three-way, 150/150)

- Registry: n continuous 1–150; by page 10/18/18/18/18/18/12/38;
  A2 69 / B1 68 / B2 13. Core vs edition reg: n/page/level/key/note
  identical 150/150, non-type diffs = 0.
- Printed P8 keys (p8 extract) vs registry keys: 0 diffs.
- `p8.py compare` self-run: CLEAN, noted 150/150 both sides,
  missing=[], extra_count=0, uncertain=[], keydiff=[] (note-set
  equality 150/150).
- Every answer re-derived against its article/chart/calendar
  (dates, 9 days, 3,80, 70 Cent, 14 days, 55/44/41 %, 31/30/30/29,
  393/quarter, 2.050 t, 14,60 vs 13,90, comparatives, passives,
  cloze/dialogue verb forms): all match the printed key. MUSTER
  counted at exactly 100 words.

## Mechanical gates (self-run, scratch-proof-de-pt/)

- `occlusion_audit.py`: selftest OK, 0 flags.
- `boxtitle_check.py`: 28 titles, 229 body lines, 0 DEFECT / 0 OBSERVE.
- `spill_sweep.py`: 32 boxes, 0 SPILL / 88 OBSERVE (non-spill).
- pdftotext print vs web: byte-identical, 46,167 B each; both PDFs
  8 pages, 1462.5×2025 pts.
- .text.md internal-semantics grep: 0 hits across serif/sans
  (word-boundary), colour codes, font names (Newsreader/Noto),
  SOP/proofread/lint/scratch/placeholder/cover, `saved,`,
  `exercises so far`, W53/2026-w53/de-pt slugs.

## TO-FILL, excerpt, dates, abstract

- TO-FILL: 10 markers, identical wording and order core vs edition
  in .text.md (3,2,7,5,1,4,4,6,9,8) and 10 in each PDF text layer;
  none pre-written, no results invented.
- Excerpt: donor de-en frontmatter excerpt verbatim in KIT
  (normalised whitespace) and verbatim in the P1 article;
  donor exercises = 150 = this edition's count.
- Weekdays re-verified with `date -d` (Europe/Berlin): 28 Dec Mon,
  29 Tue, 31 Thu, 1 Jan Fri, 2 Sat, 3 Sun, 5 Tue, 6 Wed, 8 Fri —
  all as printed (incl. P4 calendar Mo/Di/Do/Fr/Sa/So rows and
  P7 VOL.11 preview Mi. 6 January).
- ABSTRACT.txt: Portuguese, one line, no ASCII double quote,
  VOL.10, real themes, A2–B2, "150 exercícios feitos a partir dos
  temas desta semana".

## Rendered pages (8 cards viewed in full)

No overflow, overlap, footer intrusion or struck text; P7 toolbox/
defer/word box clear of the SÄTZE rule; P8 answers end above the
footer. Images and credits as core (P1 Berlin fireworks CC0, P3
Sternsinger public domain, P4 1907 ski jump public domain, P7
reading room public domain, P8 darts CC0), captions match images.

## Retained as-is (not findings)

- German box titles, captions, chart labels, P7 lesson paragraphs,
  reader letter/invite, teaser, MUSTER text: frozen core layer,
  same scope as published de-en and W52 de-pt.
- Core-inherited content (incl. P5 survey box/Q68 wording) is
  byte-identical to the FINAL core; no fan-out drift introduced.
