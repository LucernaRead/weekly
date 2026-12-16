# NOT FINAL — independent proofread round 1, 2026-w52-ru-pt (VOL.9)

Independent proofreader, fresh/sceptical pass, 2026-12-15. Read-only
except this report. Russian core frozen from core-ru (FINAL, TO-FILL
19); Portuguese explanation layer proofed sentence-by-sentence against
the Russian (full text.md diff vs core + full content*.py/bslib4.py
diff vs core, so furniture, bylines, captions, filler-box glosses and
P8 notes not in text.md were also covered). All 8 cards viewed
full-page; P1 badge area additionally cropped from card and from the
print PDF.

## Findings (1)

1. **P1 masthead badge line obscured by the moth (visual overlap).**
   The added line at y=452 in content12.py,
   "TEXTO EM RUSSO　EXPLICAÇÕES EM PORTUGUÊS — EDIÇÃO PARA LEITORES
   DE LÍNGUA PORTUGUESA", runs under the moth centred on the rule at
   y=420: the moth's lower wings/body cover the "S —" of
   "PORTUGUES — EDIÇÃO" in both cards/p1-pervaya.png and the print
   PDF (verified by crop of each). The badge pairing is still legible
   from context and repeated in the footer, but printed text is
   partially covered — not a zero-finding round. Fix direction (for
   the builder): move the line clear of the moth or shorten/split it
   so no glyph sits under the moth, re-render, then a fresh full
   independent round. Note occlusion_audit reported 0 flags; it does
   not catch this text-under-moth overlap, and the builder self-check
   claim "no overlap" / KIT "box titles and right edges clean" missed
   it.

No other findings. In particular, checked and clean:

- Portuguese: European Portuguese throughout (comboio, prendas, dia de
  folga, secção, espetáculo, equipa, desporto, aluguer, guarda-redes,
  golo/baliza, comércio a retalho, Moscovo); instruction person
  consistent formal (Leia, Complete, Escolha, Ligue, Ponha, Junte,
  Olhe, Transforme, Reformule, Escreva, procure; "A SUA VEZ",
  "E VOCÊ?"). No Brazilian forms found.
- Qualifiers/tense/numbers preserved in notes and glosses: "cerca de
  1 300" (Q51), "mais de 400 eventos" (Q23), "a partir das 9:00"
  (Q55), "até 10 de janeiro, inclusive" (Q146), "do 20.º para o 9.º
  lugar" (Q96), "bilhetes vendidos antes do primeiro dia",
  "um dia de descanso transferido" (not a feriado), "a partir de 6 de
  fevereiro de 2027" (year of the Goat). No shortened-away qualifier,
  no added fact found; P7 quote glosses match the Russian quotes,
  which are verbatim in the articles (check_core golden 8×2, BAD 0).
- Russian frozen: added Cyrillic tokens vs core text.md = 0; stems,
  options and keys identical (only the Q150 open-task note
  translated); TO-FILL 19 markers, same multiset as core, also 19 in
  extracted PDF text; headings 96 = core 96; first line
  "# VOL.9 · Russian text · Portuguese explanations"; assets
  byte-identical to core (sha256 compared).
- Exercises: 150 covered, numbers 1–150 complete, levels
  A2 41 / B1 84 / B2 25; P8 answers 1–150 sequential; model text
  84 words; all 150 answer notes re-derived against stems/keys and
  agree (incl. 610−357=253, chart order 357/458/610/811).
- Weekdays re-verified with date -d: 21 Dec 2026 Mon, 25 Fri,
  31 Thu, 1 Jan 2027 Fri, 7 Thu, 10 Sun, 11 Mon, 6 Feb 2027 Sat.
- ABSTRACT.txt: Portuguese, single line, no ASCII double quote,
  VOL.9, A2–B2, 150 exercises, topics match the issue.
- Cards P1–P8: apart from finding 1, no overflow, overlap, footer
  invasion or box-right-edge spill; Cyrillic word spacing tight in
  places (e.g. P2 Q24 "Поезд Деда") but the space is present on crop
  and identical in the core card — core rendering, not a fan-out
  defect. Captions match images (St Basil's, Bolotnaia rink, Morozko
  Bilibin 1932 PD on P7 and P8) with sources.

Retained as-is (not counted): transliterations in Portuguese notes
only (Klin, Vologda, Cheliabinsk, Grigorovitch, Lokomotiv — CSKA,
Masha, Ivan Bilibin); "em seu nome" (formal EP, acceptable);
"Derby" in the Q60 answer note (accepted Portuguese spelling
alongside "dérbi"); Q73 "como o preparar" (masculine clitic read as
the olivier; unambiguous enough in context).

## Gates re-run by this proofreader (not taken from KIT)

- check_core.py: golden 8×2, BAD 0, gloss fails 0, orphan
  line-starts [], same-baseline collisions 0.
- occlusion_audit.py svg: selftest OK, 0 flags (but see finding 1 —
  the moth overlap is outside its classes).
- boxtitle_check.py: 80 titles, 807 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal.
- spill_sweep.py: 39 boxes, 174 candidates, 0 SPILL (174 OBSERVE,
  all neighbouring-column text).
- p8.py compare --total 150: core 150 noted, edition 150 noted,
  CLEAN, missing=[] extra_count=0 uncertain=[] keydiff=[].
- freeze.py diff: added CJK only U+3000 ×51 (furniture separator);
  no added Cyrillic.
- pdftotext print = web byte-identical, 64,269 B each; both PDFs
  8 pages, 1462.5×2025 pt.
- KIT measurements spot-verified in the print PDF (PyMuPDF): P8
  answer minimum font 9.75 pt; last answer (118. B — 31 de dezembro)
  baseline 1911.4 pt; footer baseline 1968.0 pt. pdffonts: all
  embedded subsets, emb/sub/uni yes (Newsreader / Noto Sans /
  Noto Serif / UnifrakturMaguntia / NotoSansCJKSC families).

## Four SHA (recomputed, match dispatch and KIT exactly)

- text `2026-w52-ru-pt.text.md` 69,415 B
  `8254433200d202ec10d139478b72e56a793a261b1ae267a41b6a1b5385f22829`
- print `Lucerna-VOL9-ru-pt.pdf` 603,443 B
  `751fe4062f1de7c9b5c07c83b4ce95321e43bf8ea9a99c74a67e8745ca27aa41`
- web `Lucerna-VOL9-ru-pt.web.pdf` 601,803 B
  `baad248de535cf5484a91a0110f2f8fa40bc00418681a9f9824554bb93ae59c3`
- `ABSTRACT.txt` 565 B
  `3b9b0eeb7e5fda78d937e138ba36dfaf9a93938859b098432a1f6fd62e948cba`

Verdict: **NOT FINAL** — 1 finding (P1 badge line under the moth).
Fix, re-render, then a fresh full independent round; FINAL only on a
zero-finding round (SOP §8).
