# Proofread round 2 (independent) — 2026-w53-pt-es (VOL.10)

NOT FINAL — 1 problem.

## Problem

1. **P1 masthead top line: text-on-text overlap (rendered defect).**
   Location: `cards/p1-capa.png` top line, y=92 in `svg/p1-capa.svg`.
   The pairing string `TEXTOS EN PORTUGUÉS, EXPLICACIONES EN ESPAÑOL`
   starts at x=862.9 (17px, letter-spacing 1.7) and runs past
   x=1347.2, where the date string
   `28 DE DICIEMBRE DE 2026 AL 3 DE ENERO DE 2027` starts on the same
   baseline. In the rendered card the two collide: `ESPAÑOL` and
   `28 DE DICIEMBRE` overprint each other and neither is cleanly
   legible (verified on the full card and on a 2× top-strip crop).
   The KIT/round-1 claim "no overflow, overlap" and the
   occlusion_audit 0-flag result do not cover this: it is a
   text–text collision in the masthead furniture, visible only on
   the rendered page.
   **裁决 (how to fix):** shorten or reposition the top line so the
   pairing string ends before the date starts — e.g. drop the
   redundant `TEXTOS EN PORTUGUÉS, EXPLICACIONES EN ESPAÑOL` segment
   from the top line (the badge line directly under the masthead
   already carries `TEXTOS EN PORTUGUÉS　EXPLICACIONES EN ESPAÑOL —
   LA EDICIÓN PARA LOS LECTORES HISPANOHABLANTES`), or reduce
   size/letter-spacing / move the date so there is clear space
   between the two strings. Then re-render print + web + cards,
   re-export text.md if the string changes, update KIT SHAs, and
   re-run a full independent proofread round. Do not publish as-is.

## Everything else checked, no findings

Method: full read of `2026-w53-pt-es.text.md` (8 pages) against
core-pt text (line diff), all 150 P8 answer notes against
stems/keys, 8 cards viewed at full size, mechanical gates re-run
by me, dates with `date -d` (America/Sao_Paulo).

- **Portuguese frozen:** core↔edition text diff touches only the
  Spanish explanation layer (furniture, glosses, bridges, labels,
  captions, answer notes, ABSTRACT). Articles, headlines, stems,
  options, matching/cloze stems and matching-definition rights,
  keys, model text unchanged. `p8.py compare`: CLEAN,
  missing=[], extra=0, uncertain=[], keydiff=[].
  `freeze.py diff`: p1 +29/−25, p2 +30/−31, p3 +35/−35, p4 +27/−28,
  p5 +33/−34, p6 +24/−24, p7 +38/−39, p8 +180/−174; added CJK =
  2× U+3000 only (P1 furniture).
- **Spanish layer native, no Portuguese explanation residue:**
  furniture/badge/footer match tables.json es column verbatim
  (`TEXTOS EN PORTUGUÉS　EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA
  LOS LECTORES HISPANOHABLANTES`; footer `TEXTO EN PORTUGUÉS`);
  glosses, ¿Y tú? prompts, P7 bridges (incl. `futuro del
  subjuntivo`), captions, reader-letter disclosure, 150 answer
  notes all Spanish; Portuguese examples inside notes kept in
  original form.
- **Qualifiers / numbers:** `se esperan unos 2,5 millones de
  personas` (P1 caption), `premio estimado de más de 1000 millones
  de reales` (Q117 note + ABSTRACT), `busca — la búsqueda en
  internet, todavía sin reserva` (P2 gloss) all present; Spanish
  notes use `R$ 1743` (no thousands separator), `1 entre
  50 063 860`, decimal commas; no `billón` anywhere; frozen body
  keeps `R$ 1.743` / `R$ 1 bilhão`.
- **text.md internal semantics grep = 0** (standalone serif/sans,
  hex colour values, font names Newsreader/Unifraktur/Noto,
  build-log fragments FLOW OVERFLOW/HEAD TOO WIDE, flow tags
  P*-col*). Stems present; golden quotes (P7) each carry source
  page (Página 1/4/1/5/2/6/3/7); TOC page numbers Pág. 2–8 present.
- **ABSTRACT:** Spanish, single line, no ASCII double quotes,
  framework `150 ejercicios hechos a partir de los temas de esta
  semana`, A2 a B2, answers p.8; qualifier and `R$ 1743` kept.
- **P8 note-set 150/150** (`p8.py extract`: noted set = 150 of
  150); numbering continuous 1–150; arithmetic rechecked
  (49+32=81, 49−32=17, 1621+122=1743 ≈ +7,5%); model text 90 words.
- **Occlusion:** `occlusion_audit.py` 0 flags (selftest OK; core 0,
  NEW vs core 0) — but see Problem 1, which it missed.
  `boxtitle_check.py`: 20 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
- **TO-FILL 14** carried verbatim (14 markers in SVG and in
  text.md, same as core).
- **Dates/weekdays:** 28 Mon, 29 Tue, 30 Wed, 31 Thu, 1 Fri, 2 Sat,
  3 Sun, 4 Mon, 5 Tue, 11 Mon, 18 Mon — all Spanish and Portuguese
  weekday mentions agree.
- **Cards P2–P8:** no overflow, overlap, footer intrusion, or
  caption/image mismatch. P1 otherwise clean.
- **Text layer:** print vs web `pdftotext` 53,391 B each,
  byte-identical (plain and `-layout`, 110,916 B each); both 8 pp,
  1462.5×2025 pt.

## Four SHA recomputed — match KIT/task exactly

- text `2026-w53-pt-es.text.md` 52,349 B ·
  `358f70cf80deae6faddffdc2a06b8bea2183753dd4feafdbc18051e710ff3586`
- print `A-Lucerna-VOL10.pdf` 881,854 B ·
  `ea4448af6c09b37d884766f3f1c83b5f9a775b36cc8b9b78f8acef7c49a10645`
- web `2026-w53-pt-es.web.pdf` 383,431 B ·
  `953630f4832637c00c00537f672a4cb61d983e01e759a35dd8dbb7449cb625ab`
- ABSTRACT `ABSTRACT.txt` 532 B ·
  `035cb91c82a2fa34cb1e0e59eea7dd2089d51576eb9341f0842ba52fc2cee853`

Verdict: NOT FINAL — fix Problem 1, re-render, full re-proofread.
