FINAL

# Independent proofread round 4 — 2026-w53-de-es (Die Lucerna VOL.10)

Independent full round, 2026-12-21, after fix round 3 (Spanish tú/usted
register unification). German core FINAL (core-de round 4); this round
re-ran every mechanical gate and read all visible text (text.md in full,
1,769 lines, + 8 cards viewed in full). Zero problems found. No source
changed, no git, no publish. Gate logs:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-proof-de-es-ind/gates-round4/`.

## Four SHA recomputed — all match the dispatch/KIT exactly

- `2026-w53-de-es.text.md` 45,276 B
  `5083bff3322fb60feb627d52781e768a1b091887c2f05ad16b4d37623fa222c0`
- `Die-Lucerna-VOL10-de-es.pdf` 648,113 B
  `bb08be93ee00f3640f14ed56e0d5fb03157341d914e8bf153b7ef3bcce1d5bd9`
- `Die-Lucerna-VOL10-de-es.web.pdf` 334,347 B
  `0cea61773934e2b3c6eb2660826c2a0546b7e4d767456cb2a47be38b81f30672`
- `ABSTRACT.txt` 434 B
  `e5a03a6366837126bdf06b617169dac505bb285d742e0d4dd1852d578a6e6ad6`

## Coordinator adjudications verified

1. Spanish register unified to tú: all 19 exercise-block instructions
   are tú (Lee/elige, Completa, Calcula, Elige, Decide, ¡Ordena,
   Reescribe … Fíjate), P7 FEHLERKLINIK intro "corrígelos primero tú y
   luego compara", ABSTRACT "aprende alemán leyendo". Usted-form grep
   (Lea/Elija/elija/Complete/Calcule/Decida/Ordene/Reescriba/Fíjese/
   corríjalos/aprenda) over text.md + ABSTRACT.txt: none. The only
   usted residue is the four adjudicated boxes (P2/P3/P4/P5), each
   "¿Y usted? … ¡Escriba dos frases en alemán!" mirroring German UND
   SIE? — grep confirms exactly those four.
2. P7 toolbox "zwischen den Jahren = los días entre Navidad y Año
   Nuevo" present, wraps in 2 lines inside the box (card viewed).
3. P3 "die Kreide — se escribe con ella en la puerta" and P7 "sinken
   significa: bajar." present unchanged, as adjudicated.

## Full-round checks (all clean)

- German core frozen: freeze.py diff core-de→de-es rc=0; added CJK =
  6 chars, all U+3000 fullwidth furniture separators (P1 +3, P8 +3),
  no CJK glyphs; 256 added Latin strings, every one Spanish
  explanation-layer/furniture; every removed string is a German
  explanation/furniture/instruction label (added/removed lists read in
  full). No German article, stem, key, note, caption or box string
  differs from the core.
- Explanation layer fully Spanish: furniture, footer "Página N de 8"
  8/8, gloss prefix "Nota — ", type/instruction labels, "Opciones:",
  "Respuestas en la página 8" (P1–P6), "Más en la página 2/3",
  "Los datos de la semana", P7 intro/clinic/toolbox/phrase captions,
  abstract (one line, no ASCII double quotes, real topics, A2–B2,
  150 ejercicios). German-remnant grep (Antworten auf / Ergänzen Sie /
  Wählen Sie / Mehr dazu / HINWEIS / Auswahl:) = 0; remaining German
  is the frozen core layer. No internal semantics (SOP/proofread/lint/
  scratch) on the page. Glossed terms all occur in their articles.
- 150 exercises re-checked item by item against articles/stems/charts
  in the full text read, including calculations (66,80−63=3,80;
  14,60−13,90=70 Cent; Leverkusen 31 vs Bayern 29, two points 1st–4th;
  survey 55/44/41 %). Registry vs core: n/page/level/key/note identical
  150/150 (only type labels differ, translated); numbering continuous
  1–150; by page 10/18/18/18/18/18/12/38; A2 69 / B1 68 / B2 13.
  MUSTER counted at exactly 100 words. P7 eight SÄTZE DER WOCHE quotes
  verified verbatim against the P1–P6 article text.
- p8.py compare: CLEAN, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- occlusion_audit.py: selftest OK (6 planted classes fired), 0 flags,
  NEW vs core 0. boxtitle_check.py: 28 titles, 226 body lines,
  0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep.py: 32 boxes,
  0 SPILL / 88 OBSERVE (adjudicated non-spill).
- pdftotext print vs web: byte-identical, 46,365 B each (same
  SHA-256); both PDFs 8 pages, 1462.5×2025 pts. pdffonts print+web:
  all embedded/subset/unicode (Newsreader + UnifrakturMaguntia + Noto
  Sans/Serif CJK SC for the fullwidth separators only); no tofu on
  cards.
- Weekdays re-verified with `date -d` (Europe/Berlin): 26 Dec 2026
  Sat, 27 Sun, 28 Mon, 29 Tue, 30 Wed, 31 Thu, 1 Jan 2027 Fri, 2 Sat,
  3 Sun, 5 Tue, 6 Wed, 8 Fri — all as printed (incl. P4 calendar
  Mo/Di/Do/Fr/Sa/So, P2 "2. Januar, einem Samstag", P7 "Mi.,
  6. Januar").
- TO-FILL: 10 literal markers, list identical to core (1,2,3,5,6,7,8,9
  once each, 4 twice), verbatim, none pre-written.
- 8 cards viewed in full: no overflow/overlap/footer intrusion; tú
  instructions visible on P1–P6; P7 toolbox/clinic intro clean, NOCH
  EIN WORT box clear of the SÄTZE DER WOCHE rule; P8 answers end above
  the footer; images and credits as core (P1 Berlin fireworks CC0, P3
  Sternsinger public domain, P4 1907 ski jump public domain, P7
  reading room public domain, P8 darts CC0), captions match images.

## Verdict

FINAL — one full independent round, zero problems (SOP §8.4).
