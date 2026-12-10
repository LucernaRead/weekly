# Proofread round 1 — 2026-w51-fr-pt (self-review, builder)

**Verdict: FINAL — 0 issues.**

Build r1, 2026-12-10. Self-review of the rendered product: all 8 cards read at full
resolution, P8 answers block re-read at 2× (crops `p8-ans-left.png` /
`p8-ans-right.png` in the build scratch), the full `.text.md` read end to end
(1,103 lines), all 150 answers spot-checked against their articles, all
weekdays re-verified with `date -d` (Europe/Paris).

## What was checked

- **Cards P1–P8:** masthead, badge (`TEXTOS EM FRANCÊS　EXPLICAÇÕES EM
  PORTUGUÊS — A EDIÇÃO PARA OS LEITORES PORTUGUESES`), footer
  (`SEMANÁRIO FRANCÊS VOL.8`, `Página N de 8`), no overflow, no clipped
  headings, no orphaned punctuation. P5 `LE CINÉMA DU MERCREDI` box: the
  `cine_note` is date-last from the first draft
  (`« Avengers: Doomsday » e « Dune: troisième partie », a partir de
  quarta-feira, 16 de dezembro, no cinema.`) — no orphaned `».` (fr-ko
  defect class preempted).
- **P8 at 2×:** answers 1–150 all present and legible; tail ends
  `150. Pergunta aberta – os pontos estão no quadro de escrita; o modelo
  está no quadro ao lado (Avaliado pelos pontos pedidos)` — no truncation.
- **Answers vs articles:** every answer key cross-checked against the
  article text it depends on (dates, scores, counts, verb forms, agreement).
  Spot-checks include Q11–14 (mardi/jeudi/vendredi/samedi — all match
  `date -d`), Q44/45/57/58 (0-2, 4-3), Q66 (vendredi 11 décembre),
  Q114 (`aimé`, no agreement — object follows the verb), Q119 (jeudi 26
  novembre), Q125–129 (reading passage), Q140–149 (matching + dialogue).
- **Portuguese layer:** read in full. `prémio de humor político`
  (date_15) is a faithful translation of the core's `prix de l'humour
  politique` (fr-en: "political humour prize"; fr-nl: "prijs voor
  politieke humor"). `A VIDA DE TODOS OS DIAS` (band_p2) is the W50
  shipped form. No mistranslations, no leftover English/Dutch, no
  untranslated French in explanation strings.
- **Dates:** 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun Dec
  2026; 5 Sat, 7 Mon, 8 Tue, 9 Wed, 12 Sat Dec; 26 Thu Nov; 15 Jan 2027
  Fri; 18 Apr 2027 Sun — all match the edition's weekday claims.
- **Core-frozen content:** all French article text, scores, counts and
  dates are byte-identical to core-fr by construction (content*.py,
  bslib4.py, run.py copied unchanged); freeze diff confirms only the
  Portuguese explanation layer was added.

## Gates (all green, build r1)

- `freeze.py diff` vs core-fr: TOTAL added CJK 22, all U+3000
  (fullwidth-space separators in bilingual headings); added Latin 479
  (the Portuguese explanation layer, expected).
- `p8.py extract --total 150`: noted set 121/150 (design value).
  `p8.py compare`: **CLEAN** — 121/121, missing=[], keydiff=[150]
  (translated writing label, by design).
- `occlusion_audit.py`: selftest OK (6/6 planted classes fired, clean
  controls silent); **0 flags**.
- `checks.py`: **PASS** — 8 golden sentences at core counts, badge 1,
  footer 8, no forbidden strings, page lines 1 each. Note: the donor
  `checks.py` used naive substring matching for the forbidden list and
  false-positived on Portuguese `TODOS` (contains `TODO`); fixed to
  word-boundary matching in this edition's `checks.py` and re-run PASS.
  The band string itself is the W50 shipped form and is unchanged.
- Three-way key check: **PASS** — (a) registry vs core 149/150 (#150
  translated label only); (b) printed keys 150/150 parsed, 149/150
  exact (#150 short label); (c) key-in-article 28 checked, 0 missing;
  ex. 71 key `Dune` unchanged.
- Web slim: 7/7 JPEG, 0 Flate; print/web `pdftotext` byte-identical
  (52,148 B each); render diff (PyMuPDF 100 dpi) worst MAE 0.000206
  (P1), all ≤ 0.0005; P8 min font 11.25 pt print and web.
- Fonts: print/web embed Newsreader + UnifrakturMaguntia; CJK faces are
  Noto CJK SC subsets used only for the U+3000 separators — no CJK text
  in this edition (Latin reader).

## Non-issues noted (no action)

- P3 `DATES À RETENIR` lists 5, 7, 8, 16, 12 (not chronological) — core
  order, frozen; not changed.
- P6 `LE CALENDRIER` carries the post-freeze fill note (`A votação do
  Senado de 9 de dezembro e a decisão de 17 de dezembro serão
  preenchidas.`) — same standing formulation as fr-nl/fr-ko; the Dec 9
  Senate vote result and Dec 17 decision are schedule/deadline items,
  results pending (W50 promises list).
- P7 courrier is the editor's example with disclosure in French and
  Portuguese (F-MAIL rule), not a reader letter.

## Files

- text SHA-256 `344b5376484c43065ebf95d957c6690814dcd5270cf8c9c3cc1a4db2622d08a0` (51,885 B)
- print PDF SHA-256 `4b36a9234096de65b4525420f935351d7405329c9efc2f2d650c70c5ed8a9ada` (14,718,231 B)
- web PDF SHA-256 `395fced3a2d201e0e13bb807dbfe6d6049490d0476e903af23c5b2ac535f6028` (383,962 B)
- ABSTRACT SHA-256 `f44b4fd0a67eaffb370e6b0cbc4a0cf9350f5a943dd6b0e6abfc117f68ace59d` (332 B)
