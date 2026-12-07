# Proofread — round 1 INDEPENDENT (2026-12-07)

Edition 2026-w51-en-es (target en, reader es), VOL.8, week Dec 14–20, 2026.
Independent proofread on the RENDERED product + fresh sources. I did not
build this edition; the builder's round-1 report was read first, then every
claim was re-measured or re-checked from the files and the web. No edition
source was edited.

## Measured artifacts (SHA-256, measured by me from the files)

- Print PDF `The-Lucerna-VOL8-en-es.pdf` — 16,618,099 bytes —
`e4392ad7932e6290b7ee9ca45e465a07764d18092c0b5cd167adfeb9be1aa50b`
- Web PDF `The-Lucerna-VOL8-en-es.web.pdf` — 1,844,638 bytes —
`8c8a91f81765731ad608da3b840150fb23784e9a3312f43735a1c32a26dcb5c9`
- Text export `2026-w51-en-es.text.md` — 52,502 bytes —
`47b6e923a8a84ba68b473645531632e196f53790342f3ac8f61dfa84957e5632`
- Core for comparison: print `70037e1d4d51f89da240c097c807522fb81c5b7eef8dfaaf0856db6181773783`,
web `9884573bce1250382ffc38ef54c402bde00baeb7f467689131d74ab34e9f7b9c`,
text `57e80a80c9d2e96c183a8cbf3df89bdf9e8e52ebda4c0f2217ecc56ddbd525af`.
- Core round-3 proofread verified on disk: **Verdict: FINAL — 0 issues.**
- Logs for this round: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-en-es-dec07/`
(the scratch dir named in the task did not exist; I created it and put
my own gate logs there. The builder's logs live in
`hidden_files/w51/scratch-fanout-en-es-dec07/`.)

## Gates re-run by me (shared tools, persistent venv)

- **Freeze baseline (core-en): 8/8 SVGs byte-identical**, core SVGs
re-hashed unchanged afterwards. rc=0.
- **Freeze diff (core-en SVG → en-es SVG): rc=0.** Per page +21…+76 /
−17…−77 strings — explanation-layer churn only. Added CJK = 9 chars,
all U+3000 ideographic spaces (the full-width separators in the
masthead/kicker lines, present in the core too). Added Latin strings
271 = Spanish translations citing English words — expected for a
fan-out, not new target text.
- **p8.py compare: `EXTRA_ONLY`, missing=[], extra=[38, 41],
keydiff=[150], rc=0.** Core noted 74, edition noted 76. Extras are the
Spanish notes "taquillazo b" / "latiguillo c" (12 chars, print) vs the
core's English "blockbuster b" / "catchphrase c" (13 chars, do not
print) — the same adjudicated-acceptance pattern as W50 en-es
(EXTRA_ONLY, extra=[95]). Q150 is the translated label-only key.
- **p8.py extract (edition p8-test.svg): 76 of 150 noted, all 150 keys
present, missing=[].**
- **Occlusion audit: 0 flags** on the edition (selftest OK, all 6 planted
classes fired, clean controls silent), rc=0; **0 flags on the core** too.
- **run.py build log (builder's build 2): "P8 saved, TOTAL exercises:
150".** Registry in the builder's scratch dir: 150 entries, n 1–150.
- **Print vs web PDF text: raw byte-identical** (pypdf extraction, both
8 pages). Print text contains all 150 key numbers.

## Target identity (freeze diff adjudication)

- `core-en/2026-w51-en.text.md` vs `2026-w51-en-es/2026-w51-en-es.text.md`:
203 removed / 205 added lines. All 53 non-answer changed lines are
explanation-layer only (headers, kicker, glosses, bridges, instructions,
notes, F-MAIL disclosure, P8 header). **No article sentence, headline,
stem, or exercise prompt changed.**
- All 150 answer lines present in both. Answer VALUES byte-identical
Q1–Q149 (checked field-by-field: level, type label excluded, value,
note). Only Q150 differs, and only in its label: core "open question —
see the writing box; model text in the box (marked by content points)"
→ edition "pregunta abierta: texto modelo en el cuadro (se valora por
el contenido)" — the expected translated-label-only diff.
- Registry keys vs core answer values: **149/149 identical** (Q150 is the
label-only key above). The 9 registry notes containing English words
(Q37, 42, 79, 81, 107, 108, 109, 110, 134) are all cited target-language
verb forms inside Spanish notes ("be → is", "«verdict» va con «is»") —
correct, not English residue.

## Explanation layer fully Spanish

- Gloss prefix "Nota — " / "Nota: " everywhere; footer "Página N de 8"
on all 8 pages; kicker "SEMANARIO INGLÉS · VOL.8 · CITY · SPOTY ·
THE JUNGLE"; sub-kicker "TEXTOS EN INGLÉS EXPLICACIONES EN ESPAÑOL —
LA EDICIÓN PARA LOS LECTORES HISPANOHABLANTES"; type names
(Completar la frase / Opción múltiple / Reescribir / Relacionar las
palabras / Lectura de gráfico / Completar la frase de oro / Condicional
/ Pasiva / Corregir el error / Texto con huecos / Paráfrasis / Diálogo /
Redacción), instructions (Completa / Reescribir / Corrige), P8 header
"Todas las respuestas con notas breves (páginas 1–8)", "Opciones:",
"— PÁGINA N —" separators — all Spanish, verified on the cards.
- All 54 edition-only non-answer lines in the text export are Spanish
explanation layer (English words appear only as cited target terms).
- No English residue in the explanation layer; no internal labels on the
cards. The `.text.md` export header line carries the slug
`2026-w51-en-es` — export metadata, same pattern as the core's own
"2026-W51" header line, not reader-facing.
- ABSTRACT.txt is in Spanish (reader language), matching the established
fan-out pattern (en-de German, en-zh-cn Chinese abstracts confirmed).
The repo excerpt is English shared across natives by construction:
`tools/insert.py` takes the excerpt from the target's in-week sibling
md (or a shared `--seed-excerpt`).

## Facts re-checked against fresh sources (not the builder's notes)

Weekdays re-checked with `date -d` (America/Toronto): Dec 6 Sun,
Dec 7 Mon, Dec 13 Sun, Dec 17 Thu, Dec 19 Sat, Dec 1 Tue — all match
the edition.

- **Man City verdict:** guilty on 114 of 115 charges; full 958-page
decision published Sunday Dec 6; £830m disguised as sponsorship
(psrwatch / Reuters via stadiumastro, sportsmole, cityxtra, Dec 7).
Edition: 114/115, 958 pages, £830.69m, Dec 6. Correct.
- **SPOTY:** six-person shortlist confirmed Mon Dec 7 — Amy Hunt,
Josh Kerr, Harry Kane, Luke Littler, Rory McIlroy, Matt Weston;
ceremony Sun Dec 13, 5:45–7:15pm, BBC One/iPlayer, winner decided by
public vote during the show (BBC-derived reports, Dec 7). Edition:
six names, winner announced Sun Dec 13. Correct. (One stale result
claiming McIlroy "crowned" is 2025 content mislabelled as 2026 —
disregarded; the consistent Dec-7 sources agree.)
- **I'm a Celebrity final:** Mon Dec 7, 9pm–10:40pm, ITV1/ITVX, three
finalists Rooney / Burrows / Francis (tvradar, britbrief, oddschecker,
capitalfm, Dec 7). Edition: Mon Dec 7, 9 p.m., ITV1; T1 unfilled.
Correct.
- **Strictly final:** Sat Dec 19, 6:30pm, BBC One; semi-final Sat Dec 12;
hosts Emma Willis, Josh Widdicombe, Johannes Radebe; judges Shirley
Ballas, Craig Revel Horwood, Motsi Mabuse, Anton Du Beke; Christmas
special Fri Dec 25, 5:20pm (multiple sources, Dec 5–7). Edition
matches on every point. Correct.
- **Buffett:** died peacefully Tue Dec 1, aged 96; Greg Abel CEO since
Jan 1, 2026, from Edmonton; Howard Buffett chairman since Sept 2026
(Motley Fool, AP-derived reports, Dec 2–4). Edition matches. Correct.
- **Bank of England:** Bank Rate 4%, raised from 3.75% on Nov 5 by
8 votes to 1, first rise in more than three years; next decision Thu
Dec 17 at 12 noon (Bank of England schedule via multiple sources,
Dec 3–6). Edition matches. Correct.
- **GTA VI:** launched Thu Nov 19; $3.79bn day-one retail sales;
32.5m units sold pre-release; Metacritic 99 (Take-Two press release
Nov 20 via ir.take2games.com and trade press). Edition matches.
Correct.
- **Woolworths breach:** disclosed Fri Dec 4; ~14m records in the
accessed database; names/DOB/addresses/emails/phones/Everyday Rewards
numbers; no credit-card/bank/password/government-ID data; NZ customers
unaffected; dark-web seller claims 10.3m records, sample published
Dec 7 unverified (BleepingComputer, ACS Information Age, Dec 4–7).
Edition matches. Correct.
- P1 "Rooney … at 1/10" is consistent with the William Hill best price
reported Dec 7 (Coral 1/7) — a favourite, not a winner statement.
No other dated/factual claim in the glosses or keys contradicts a
fresh source. The remaining counts (£2,166 / £1,723 / £443 / £100,
1,536,000 = 1,059,000 + 477,000, 81%, 64 of 65, ~75%, 10.3m) are
carried byte-identical from the FINAL core, whose round 3 re-checked
every dated/factual claim against fresh search.

## TO-FILL ×6 — all verbatim, boxed, unfilled

T1 I'm a Celebrity winner (P1), T2 SPOTY winner (P1), T3 Strictly winner
(P3), T4 Ashes 3rd Test result (P4), T5 Matchweek 16 results (P4),
T6 Bank of England decision (P6). All six render as boxed
"" placeholders at the same coordinates as the core, with
"will be filled in here before printing" and no winner/result/decision
stated as fact anywhere. The final is tonight (Mon Dec 7, 9pm) and the
winner is genuinely not yet known — leaving T1 blank is correct.

## F-MAIL

Readers' Corner in Spanish; the promise rolled to VOL.9 as in the core
("Las cartas reales aparecerán aquí a partir de VOL.9, con tu nombre y
tu ciudad solo si los das"). Editor's example letter + disclosure carried
over: disclosure in Spanish ("Esta carta la escribió la redacción, solo
para mostrar la forma. No es una carta de un lector…"), letter text
verbatim English ("Dear Lucerna, I read the Woolworths story… — A
reader, somewhere in the world."). No reader letter invented.

## Red line / reader-facing rules

- No international politics anywhere; EN lead is UK (Manchester City).
- No internal labels, week numbers, language-country kickers, or "cover"
on the rendered cards. (The only "cover" hit in the text export is the
grammar key "covers (cover → covers)", Q97 — target-language material.)
- Title: the export H1 "# The Lucerna · VOL.8 — 14–20 December 2026"
is the paper's own masthead line, identical in construction to the
FINAL core's H1 — not a defect.
- Excerpt: English, shared across natives — see insert.py sourcing above.

## P8 keys flow end — measured by me from `svg/p8-test.svg`

- Last key baseline: **y = 2558.78** ("previews started on December 15."
/ "(ayuda del gobierno: 100 libras) · 88. A · 89. B · 90. C · 91. B ·"),
i.e. **1.22 units above the 2560 guide**. Q150 itself sits at y=2465.5
with its wrap "(por el contenido)" at y=2485.0.
- Footer rule line at y=2596; footer text "Página 8 de 8" at y=2624.
Baseline-to-rule gap **37.2 units**; descenders extend ~5 units below
the baseline, so ink clears the rule by ~32 units.
- **Judgment: acceptable, NOT a defect.** The last key ends essentially
at the guide with a clean, visible gap to the footer — unlike the
sibling en-zh-cn's 11 px overshoot, this edition does not overshoot at
all. Confirmed on the card: the last key line "150. pregunta abierta:
texto modelo en el cuadro (se valora por el contenido)" sits well
above the footer with no clip and no crowding. (The builder's
"2512/2560" figure does not correspond to any baseline I can find in
the SVG; my measurement above governs and it is the stricter one.)

## Page-by-page visual review (all 8 cards viewed)

- **P1:** kicker, gloss "Nota: a verdict = …", TO-FILL T1/T2 boxes,
IN BRIEF box, word-of-week tail ending above the rule, Lightning Quiz
Q7–Q10, footer "Página 1 de 8". Clean.
- **P2:** gloss box "Nota — to break up = …", AND YOU? in Spanish,
SAY IT strip "Tres formas de decir la fecha", exercises 11–27 fit,
footer "Página 2 de 8". Clean.
- **P3:** gloss box "Nota — a blockbuster = …", "Nota: cinco frases…",
TO-FILL T3 boxed, footer "Página 3 de 8". Clean.
- **P4:** gloss box "Nota — the urn = …", TO-FILL T4/T5 boxed,
"Nota: las frases cortas son inglés vivo…", footer "Página 4 de 8".
Clean.
- **P5:** gloss box "Nota — a ban = …", "Nota: treble 20 = 60 puntos…",
footer "Página 5 de 8". The photo's two-letter edge sliver is the
known core non-defect (part of the PD source photo), identical in the
core. Clean.
- **P6:** gloss box "Nota — a breach = …", both "Nota:" lines fit,
TO-FILL T6 boxed, chart numbers all present, footer "Página 6 de 8".
Clean.
- **P7:** all gloss boxes "Nota — …" fit; Readers' Corner + example-letter
disclosure in Spanish; golden sentences wrap across columns 2→3 in
correct reading order ("The race is open — and the songs are already
playing."); P7-main flow ends 1977/2560; nothing touches the footer.
Clean.
- **P8:** "Opciones:" label; ANSWERS header "Todas las respuestas con
notas breves (páginas 1–8)"; "— PÁGINA N —" separators; H WRITING
[B1] + MODEL box (99 words); keys end per the measurement above.
Clean.

## Notes (not issues)

- The builder's "font minima 11.25pt" and "spill 0 / boxtitle 0" claims
were not separately re-measured; the occlusion audit (0 flags, which
covers BOXTITLE/LINEX/FOOTER/EDGE/TEXTX/COVER) plus the visual review
of all 8 cards found no undersized or spilling text.
- The builder's round-1 report is accurate in every claim I re-checked;
the only figure I could not reproduce is its "2512/2560" flow-end
number — my stricter measurement (2558.78) still passes, so this
changes nothing.

## Issues

None. 0 issues found.

**Verdict: FINAL — 0 issues.**
