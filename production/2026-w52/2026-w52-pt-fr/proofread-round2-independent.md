FINAL — 2026-w52-pt-fr 独立校对 round 2，完整一轮零问题。

# Proofread round 2 (independent) — 2026-w52-pt-fr

Independent proofreading (fresh, sceptical) of the Portuguese-target ×
French-reader edition against core-pt (round-3 independent FINAL).
Scope: all 8 rendered cards viewed page by page, full
`2026-w52-pt-fr.text.md` read (1,377 lines), all 150 answers rechecked
question by question against stems/text/figures, core↔edition text diff
read in full, mechanical gates re-run by me. Read-only; nothing changed
except this report.

## Four SHA recomputed (match dispatch and KIT exactly)

Core: text 51,695 B `9becced3…138d0` · print 960,965 B `ee624410…6f06` ·
web 400,870 B `19e2a549…1a0` · ABSTRACT 407 B `76ad746e…25d`.
Edition: text 52,155 B `37b4a22f…acb` · print 962,489 B `5954bdf3…c03` ·
web 402,420 B `00f89852…8c` · ABSTRACT 465 B `86e060d9…514`.

## Portuguese core frozen

Core↔edition text diff read end to end: every removed string is a
Portuguese explanation original (furniture, gloss definitions, bridges,
captions, « Et vous ? » bodies, P7 teaching bridges, editor disclosure,
150 answer notes, ABSTRACT); no article, headline, stem, option, key,
fact, model text or matching-definition (rights) text removed or
altered. Section/box heads, band subtitles, « Verdadeiro ou falso? »,
« (Página N) » references stay Portuguese as core layer, consistent with
the fan-out scope. `freeze.py diff` re-run: p1 +28/−27, p2 +32/−32,
p3 +36/−35, p4 +31/−31, p5 +35/−35, p6 +24/−25, p7 +39/−38,
p8 +191/−197; added CJK = 1 × U+3000 (P1 masthead spacing) only.

## French explanation layer

All French read in context and checked against the Portuguese originals:
masthead/footer furniture, P1 vocabulary bridge, 25 gloss items (P2–P6,
headwords all present in the body, inflected forms included, e.g.
aproveitar/aproveite), instruction bridges and labels (Complétez /
Construisez / Réécrivez / Écrivez / Répondez / Associez les mots),
« Et vous ? » prompts, captions (P1 Copacabana, P2 panetone, P3 Igreja
Matriz São Pedro, P5 Washoe Theater, P7 Thomas Nast 1881, P8 Copacabana
1927–1933 — each matches its image, credit lines unchanged), P7 bridges,
word of the week, reader-letter label + editor disclosure, P8 answers
head, open-question bridge, all 150 answer notes. Native French
throughout (vous form, guillemets with spaces, space before ; : ! ?,
decimal comma, « 1er janvier », « à 11 h »); no Portuguese explanation
residue (searched: « As respostas estão », « Leia o texto », « Nota — »,
« Escreva duas », « Questão aberta » etc. — none). No note mistranslates
its Portuguese example or contradicts a correction: Q134 key stays
Portuguese « O Natal é na sexta, 25. » while Q146 note is French
« Noël tombe le vendredi 25. »; P5 fact-box line « Em Portugal, as aulas
voltam na segunda, 4 de janeiro. » stays Portuguese while Q68 note is
French « reprise des cours le lundi 4 janvier ». First/order/deadline
semantics verified: estreia = première projection, « Mettez les mots dans
le bon ordre », editor disclosure « ne sont pas arrivés avant le
bouclage », Q48 window « ouvre le 4 janvier, jusqu'au 2 mars », Q85
« jusqu'en février », Q130 « premier jour de l'été », Q69 « après les
vacances d'été » — all faithful to the core.

## 150 answers rechecked

Numbering continuous 1–150 (P8 extract 150/150 noted); every key
re-derived from stem/text/figure and every note compared with the core
note. Arithmetic spot-verified in full where numeric: 79 % + 19 % = 98 %,
difference 60 points, 44,6 % / 0,4 % / 35 % / 103,7 milliards / 250 vols /
88 jours (22 Oct–17 Jan inclusive) / 1 sur 50 063 860 / 15 kilomètres /
55 mille places; model text recount = 86 words (80–100 asked);
Q150 prints « ✓ Texte modèle ci-dessous (86 mots) ».
`p8.py compare` re-run: CLEAN, missing=[], extra_count=0, uncertain=[],
keydiff=[] — P8 note-set equal to core, keys identical.

## Dates and weekdays

`date -d` in both America/Sao_Paulo and Europe/Lisbon for every dated
claim: 29 Nov 2026 Sunday; 1 Dec Tue, 2 Dec Wed, 6 Dec Sun, 9 Dec Wed,
14 Dec Mon, 16 Dec Wed, 17 Dec Thu, 18 Dec Fri, 21 Dec Mon, 22 Tue,
23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon, 29 Tue, 30 Wed, 31 Thu;
1 Jan 2027 Fri, 4 Jan Mon, 17 Jan Sun, 2 Mar Tue, 20 Mar Sat — all match
the printed Portuguese text and the French notes in both timezones.

## TO-FILL, gates, PDFs, ABSTRACT

Both TO-FILL placeholders present verbatim and byte-identical to core
(SVG text nodes and text.md): P4 « [TO-FILL: resultado da final da Copa
Intercontinental, 16 de dezembro] » and « [TO-FILL: resultados da Liga
Portugal, 21, 22 e 27 de dezembro] »; no exercise depends on either.
`occlusion_audit.py` re-run: selftest OK, edition 0 flags, core 0,
NEW vs core 0. `boxtitle_check.py` re-run: 20 titles, 223 body lines,
0 DEFECT / 0 OBSERVE / 0 marginal. `spill_sweep.py`: 31 boxes, 0 SPILL.
Print and web PDFs both 8 pages, 1462.5×2025 pt; `pdftotext` plain
53,235 B each byte-identical, `-layout` 112,492 B each byte-identical.
ABSTRACT.txt: French, single line, no ASCII double quotes, facts match
the issue (été lundi 21, Noël vendredi 25, Mega plus d'un milliard de
reais, 150 exercices A2–B2, réponses page 8).

## Visual (8 cards)

P1–P8 each viewed: no overflow, overlap, footer intrusion, clipped
caption or orphaned punctuation; French gloss/bridge/caption blocks sit
inside their boxes; P8 answer block ends clear of the footer; images
match captions with credits intact.

## Verdict

Zero findings in a complete independent round. FINAL.
