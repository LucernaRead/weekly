# Proofread round 2 (independent) — 2026-w53-ru-nl

FINAL — whole round, zero findings.

Independent proofreader (fresh dispatch, sceptical pass), 2026-12-21.
No files changed except this report and scratch
`hidden_files/w53/scratch-proof-ru-nl/`; no insert, commit, push or
`index.json` change. SOP read in full; edition WEEKLY-KIT.md,
ABSTRACT.txt, proofread-round1.md, SYNC-LOG.md and core-ru
WEEKLY-KIT.md read before checking.

## Four SHA (recomputed, all match dispatch and KIT)

Edition:
- text `2026-w53-ru-nl.text.md`: 69,485 B
  `e6146d721f88eaf037b685cc75af47b86f420ddd906c20ca8f4063ff59ad065a`
- print `Lucerna-VOL10-ru-nl.pdf`: 569,487 B, 8 pages
  `97b2d0fe8672c8690bdc0d71dad84f527e7ab62853308de24c878afa55db6b6e`
- web `Lucerna-VOL10-ru-nl.web.pdf`: 595,149 B, 8 pages
  `5e58cfb9019a0e5843192bf2821148ebb12433094dd1d8dc6c6b61e09cd02029`
- `ABSTRACT.txt`: 410 B
  `322c8b7497a62150a450442bb3eecd2cb75ec83f68dcda0ecd76fa0640686fee`

Core (unchanged):
- text 74,218 B
  `9247978c0c68d25428da34af2b84ae7e1ce24beaa8c0e7c91e1b96da5296eaa8`
- print 524,991 B
  `27be76c6e078778c0d7684f8e9e24b8c411d83faaf50d491a6fafb7b05c2b04c`
- web 566,176 B
  `39fe1c4fb30581a121facf6b2aaf6e40aa38cb520f03ea34c65b5aa78914b79b`
- ABSTRACT 658 B
  `49f7d5dda06a5423124f6a3bdc44353f5ba2094ce68059d7b0417e08759a92a3`

## Dutch explanation layer (read page by page, P1–P8 + ABSTRACT)

Full text export read end to end (922 lines) and all 8 cards viewed.
Dutch checked for de/het (het woord/museum/gezin/bestaansminimum/
startnummer; de ijsbaan/tijdzone/vertoningsperiode/opbrengst/
belofte/bioscoop/klok), verb position (Vul het werkwoord in de
juiste vorm in; Zet de woorden in de juiste volgorde; in januari
veranderen de pensioenen niet; Het museum opent om 14.00 uur),
prepositions (op Kamtsjatka, in Jaroslavl, om 14.00/23.00/13.00 uur,
vanaf 6 jaar, tot 27 juni / tot 10 januari, naar de ijsbaan/bioscoop),
Dutch time notation `om 14.00 uur` throughout (no `14:00 uur`),
decimal comma (5,2 miljoen; 6,8%) and thousands dot (28.935 /
20.227 / 1.842 roebel). Glosses, bylines (Van de redactie van
Lucerna · Leesniveau), captions and credits (Basiliuskathedraal /
Bolotnaja-plein ijsbaan / Bilibin Morozko, CC0 and public-domain
credits retained), P2 word list, P4 sports words, P5
хочу/мечтаю/обещаю box, P6 calendar/chart lines, P7 error clinic,
word box, reader-letter disclosure (Nog geen echte brieven:
redactievoorbeelden. Belofte: VOL.11.), golden-phrase glosses with
Pagina 1–7, P8 bridge (geen eenduidig antwoord; modeltekst 89
woorden — recount 89) and all 150 answer notes read against stems
and keys: no error found. ABSTRACT is Dutch, one line, no ASCII
double quotes, topics as material, A2–B2, 150 oefeningen, VOL.10.

Furniture verbatim from `tables.py furniture nl --target ru
--week 2026-w53`: badge long form in tables; masthead carries the
measured short form `TEKSTEN IN HET RUSSISCH　UITLEG IN HET
NEDERLANDS` (ru-it precedent, recorded in KIT, clear of the Russian
date line on the P1 card); footer `Lucerna　RUSSISCH WEEKBLAD
VOL.10　TEKSTEN IN HET RUSSISCH　UITLEG IN HET NEDERLANDS` ×8;
`Pagina N van 8` ×8 (each N once); gloss prefix `Uitleg — `;
exercise header `Antwoorden op pagina 8: zoek het nummer van de
oefening`; P8 separators `— PAGINA 1 —` … `— PAGINA 8 —` all
present in print text. No `Пояснение` residue.

## Russian core frozen

freeze.py diff core-vs-edition: added CJK only U+3000 (47 chars
total, per page 11/6/4/6/4/6/6/4); added Latin 450 strings = Dutch
explanation layer. Source diff vs core confined to explanation-layer
lines; run.py/dump_reg.py/check_core.py identical. Registry keydiff
only #150 label `(open opdracht; modeltekst hieronder)`.
Excerpt seed present verbatim in P1 export. Golden phrases 8,
each ×2 (8th P7 only, as core), BAD 0. Gloss fails 0 — every
glossed word occurs in the body.

## Answers, arithmetic, dates

150 exercises, numbering 1–150 continuous, all keys re-checked
against stems/text/chart (match sets 25–28, 39–42, 57–60, 75–78,
141–144 letter keys verified). Arithmetic: 28.935 − 27.093 =
1.842 (+6,798…% → 6,8%); 11 time zones / 10-hour wave; holidays
31 Dec–10 Jan = 11 days; week 28 Dec–3 Jan = 3 working + 4 holiday
days; 2027 m promise run. Weekdays verified `date -d`
Europe/Moscow: 2026-12-28 Mon, 29 Tue, 30 Wed, 31 Thu;
2027-01-01 Fri, 02 Sat, 03 Sun, 04 Mon, 07 Thu, 09 Sat, 10 Sun,
11 Mon, 14 Thu — all weekday mentions agree.

## TO-FILL

10 markers, extracted list byte-identical to core in value and
order (diff clean), none pre-filled, none added.

## Mechanical gates (self-run, logs in scratch)

- occlusion_audit.py svg: selftest OK (6 planted classes fired),
  0 flags.
- boxtitle_check.py: 81 titles, 852 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal.
- spill_sweep.py: 37 boxes, 191 candidates, 0 SPILL.
- p8.py compare vs core: CLEAN, 150/150 noted both,
  missing=[] extra_count=0 uncertain=[] keydiff=[].
- style_check.py: rc=0, 8 pages, paper #fbfaf6, CJK visible 0,
  badges 135 mismatch 0, P8 min font 9.75pt.
- pdf_edge_scan.py: 8 pages, 0 TOUCH, 0 NEAR.
- check_core.py: golden BAD 0, gloss fails 0, orphan []; one
  same-baseline measurement collision p1 'полночь' vs '»' as in
  core, card viewed clean.
- pdftotext print vs web: byte-identical, 64,522 B each, cmp clean.

## Cards and reader surface

All 8 cards (p1–p8) viewed in full: no overflow, overlap, footer
intrusion or truncated Dutch; images match captions. No internal
semantics on the reader surface (SOP/proofread/occlusion/cover/
excerpt/lint absent from text export; TO-FILL by design).

## Verdict

FINAL — one whole independent round, zero findings.
