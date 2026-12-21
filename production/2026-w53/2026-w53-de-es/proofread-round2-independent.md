NOT FINAL

# Independent proofread round 2 — 2026-w53-de-es (Die Lucerna VOL.10)

Independent full round, 2026-12-21. German core FINAL (core-de round 4);
this round re-ran every mechanical gate and read all visible text
(text.md in full + 8 cards viewed in full). One defect class found
(Spanish register inconsistency); everything else clean. No source
changed, no git, no publish.

## Four SHA recomputed — all match the dispatch/KIT exactly

- `2026-w53-de-es.text.md` 45,274 B
  `d49b4320a78490aed912bbd26c066eb26203d0bd5f409e88b53b30ba7bc97bff`
- `Die-Lucerna-VOL10-de-es.pdf` 648,123 B
  `03e2242c6d3ec53bcb529d05d73bb3a64a89fa8863b037cadebb979866795d61`
- `Die-Lucerna-VOL10-de-es.web.pdf` 334,366 B
  `e346126f0b60bc3893e6346fe3419490ee4cc30861dde18c02619ef5d6e8d6be`
- `ABSTRACT.txt` 434 B
  `dd20359c872344e922a28989a386a9c7073f70f07afa7330cbf29f4fa6447079`

## Defect (1 class, 21 places) — Spanish tú/usted register mix in the explanation layer

Per-item instruction labels are tú imperatives (69 occurrences:
Completa/Calcula/Decide/Ordena/Relaciona/Reescribe), and the KIT
itself specifies tú forms ("instr: Ergänzen→Completa, Rechnen→Calcula,
Entscheiden→Decide, Ordnen→Ordena, Ordnen Sie zu→Relaciona,
Umschreiben→Reescribe"). But all 19 exercise-block instruction
sentences are usted imperatives, on the same page and for the same
exercises as the tú labels. Examples (text.md line numbers):

- L161 P1 BLITZQUIZ: "Lea la portada y elija la respuesta correcta"
- L318 P2 A: "Complete las fechas del artículo." — items 11–15 below
  it each labelled "Completa"
- L342 P2 B: "Calcule con las cifras del artículo." — items "Calcula"
- L369/L574 "Elija la respuesta correcta."; L520/L1029 "Decida:
  ¿verdadero o falso?" — items "Decide"; L546/L971/L1232 "Complete
  con las palabras del recuadro."; L594 "¡Ordene las palabras!" —
  items "Ordena"; L745/L808/L945/L1156/L1185 "Lea … y elija …";
  L784/L1208 "Complete con el comparativo / la forma correcta …";
  L1001 "Reescriba las frases con „nicht". Fíjese en la posición …"
  — items "Reescribe"
- L1428 P7 FEHLERKLINIK intro: "Cuatro errores frecuentes de los
  estudiantes — corríjalos primero usted y compare después"
  (also awkward word order; cf. W52 de-es "corrígelos primero tú y
  luego compara")
- ABSTRACT.txt: "aprenda alemán leyendo" (usted; cf. W53 ja-es
  abstract "aprende japonés …")

House convention evidence: W52 de-es and W53 fr-es use tú throughout
the exercise instructions ("Lee la portada y elige…", "Completa las
fechas…", "Elige la respuesta correcta.", "Decide: ¿verdadero o
falso?"). The usted forms here appear to be literal renderings of the
German Sie-block instructions, while the per-item labels were
rendered tú — the two registers collide inside single exercise
blocks (e.g. P2 A, P3 A/D, P5 C/D), which is not native Spanish
editorial practice.

Required fix: convert the 19 block instructions, the P7 clinic intro
and the abstract verb to tú (Lee/elige, Completa, Calcula, Elige,
Decide, ¡Ordena las palabras!, Reescribe … Fíjate …, "corrígelos
primero tú y compara después" or equivalent, "aprende alemán
leyendo"), rebuild, and re-proofread a full round. Note: the
"¿Y usted? … ¡Escriba dos frases en alemán!" boxes (P2/P3/P4/P5) are
NOT part of this defect — they mirror the German "UND SIE?" Sie-form
and match W52 de-es exactly; keep them.

## Ambiguity / minor (for coordinator adjudication, not counted above)

- P7 DER WERKZEUGKASTEN: "zwischen den Jahren = los días después de
  Navidad" is imprecise (the phrase means the days between Christmas
  and New Year, as the P2 Nota gloss correctly says); shortened
  during the P7 layout fix. Acceptable as a toolbox shorthand or
  tighten if the register fix reflows P7 anyway.
- P3 FESTWÖRTER "die Kreide — se escribe con ella en la puerta" and
  P7 clinic "sinken significa: bajar. steigen significa: subir." are
  understandable but slightly non-idiomatic; no change required.

## Gates re-run independently (all clean)

- freeze.py diff core-de→de-es: rc=0; added CJK = 6 chars, all
  U+3000 fullwidth furniture separators (P1 +3, P8 +3), no CJK
  glyphs; 256 added Latin strings, all Spanish explanation/furniture.
  German core layer frozen.
- p8.py compare: CLEAN, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- Registry vs core: n/page/level/key/note identical 150/150;
  numbering continuous 1–150; by page 10/18/18/18/18/18/12/38;
  A2 69 / B1 68 / B2 13. All 150 keys re-checked against the
  articles/exercise stems in the full text read (incl. calculations:
  66,80−63=3,80; 14,60−13,90=70 Cent; 31 vs 29 Punkte).
- occlusion_audit.py: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check.py: 28 titles, 226 body lines, 0 DEFECT / 0 OBSERVE
  / 0 marginal. spill_sweep.py: 32 boxes, 0 SPILL / 88 OBSERVE
  (adjudicated non-spill; incl. P7 col3 box bottom y=1484.0).
- pdftotext print vs web: byte-identical, 46,364 B each; both PDFs
  8 pages, 1462.5×2025 pts.
- pdffonts print+web: all embedded/subset/unicode (Newsreader +
  UnifrakturMaguntia + Noto Sans/Serif CJK SC for the fullwidth
  separators only); print font profile identical to core.
- Weekdays re-verified with `date -d` (Europe/Berlin): 28 Dec 2026
  Mon, 29 Tue, 31 Thu, 1 Jan 2027 Fri, 2 Sat, 3 Sun, 5 Tue, 6 Wed,
  8 Fri — all as printed (incl. P4 calendar Mo/Di/Do/Fr/Sa/So and
  P7 "Mi., 6. Januar").
- TO-FILL: 10 literal markers in text.md and pdftotext (1,2,3,5,6,7,
  8,9 once each, 4 twice), verbatim from core, none pre-written.
- Explanation layer otherwise fully Spanish: furniture, badges,
  footer "Página N de 8" 8/8, gloss prefix "Nota — ", type/instr
  labels, "Opciones:", "Respuestas en la página 8", abstract (one
  line, no ASCII double quotes, real topics, A2–B2, 150 ejercicios).
  German remnants grep (Antworten auf / Ergänzen Sie / Wählen Sie /
  Mehr dazu / HINWEIS / Auswahl:) = 0; remaining German is the frozen
  core layer (articles, stems, keys/notes, captions, SEITE
  separators, LEVEL/Leseniveau badges — same in de-en/W52 de-es).
  No internal semantics (SOP/proofread/lint/scratch) on the page.
- 8 cards viewed in full: no overflow/overlap/footer intrusion;
  images and credits as core (P1 Berlin fireworks CC0, P3
  Sternsinger public domain, P4 1907 ski jump public domain, P7
  reading room public domain, P8 darts CC0). P7 right column:
  NOCH EIN WORT box bottom sits well above the SÄTZE DER WOCHE rule
  with clear spacing; SÄTZE captions and FEHLERKLINIK columns clean.
  P8 answers end above the footer, min size as KIT (9.75 pt).

## Verdict

NOT FINAL — fix the tú/usted register class above (21 places),
rebuild, then a fresh full independent round must come back zero
(SOP §8.4). All other checks in this round are clean.
