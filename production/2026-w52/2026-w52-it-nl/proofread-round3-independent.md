FINAL — zero findings. Independent proofread round 3 (fresh full round
after the fix takeover), 2026-w52-it-nl VOL.9, 2026-12-14.

Scope: SOP (`/home/hatch/workspace/weekly-direct/SOP.md`),
`/home/hatch/workspace/weekly-git/AGENTS.md` and
`brief-proofreader.md` read in full; edition WEEKLY-KIT.md,
proofread-round1.md (builder self-check, present),
proofread-round2-independent.md, FIX-LOG.md, SYNC-LOG.md read. All
visible text P1–P8 read in full (`2026-w52-it-nl.text.md`, 1,788
lines) against the frozen Italian core (core↔edition text diff
adjudicated line by line); all 150 answers re-derived against
stems/text/chart; dates/weekdays verified with `date -d`
Europe/Rome; all 8 cards visually inspected; mechanical gates
rerun by me (scratch outputs in
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-proof-it-nl-r3/`).
No edition file modified except this report; `run.py` run only in a
scratch copy; no insert/commit/push; weekly-direct untouched.

## Round-2 findings — both verified fixed

1. P8 notes 89 and 125 now read «De manovra moet uiterlijk op
   31 december worden goedgekeurd» in source
   (content56.py:205, content8.py:40), SVG, text.md and PDF text
   (2 occurrences). «vóór» occurs 0 times in source, SVG, text.md
   and PDF text. Deadline sweep of the whole Dutch layer: the only
   other «entro» note is 91, «uiterlijk op 16 december»; note 100
   «Zonder wet op tijd» preserves the inclusive deadline; frozen
   Italian «prima di Natale / prima della stampa» are
   strictly-before and correct. «entro il 31 dicembre» (approval
   ON 31 December is in time) is now faithfully rendered.
2. WEEKLY-KIT §7 freeze counts match my rerun exactly (below);
   no stale counts or old SHA remain in the KIT (pre-fix SHA appear
   only in FIX-LOG.md, explicitly labelled as the pre-fix state).

## Four SHA (recomputed by me; match dispatch and KIT §1 exactly)

Edition: text 48,063 B
`86fb6499ac3afff71feae125a02272cc173cc195a72db8d7785bad2fe32f6f5f`;
print 433,386 B
`6e6c0c943b4d47e5f4a7a574edb62fa6cd8d689b6cf4e5b2808be62de24c68d0`;
web 363,317 B
`51800324ad654f6a3e84c4a6b9996e0927a46a66f1c074cbdc6d996a95987e1b`;
ABSTRACT 287 B
`e58f30ab54a713dff53c50732f7dc6eb2a9a5324ab13deaee68299bfe258c809`
(Dutch, single line, no ASCII double quotes; VOL.9, Italiaans
weekblad, A2–B2, 150 oefeningen, 8 pagina's all present).
Core: text 47,151 B `ea4a3694…732b`; print 428,296 B
`83c8c4ca…40c4`; web 358,207 B `59f8a14f…32f`; ABSTRACT 263 B
`1e8f85c0…a07` — all match dispatch. Excerpt seed verbatim as the
P1 lead opening.

## Language / frozen core

- Italian core layer read page by page: no defects; it is the
  core-it FINAL text. Freeze diff adjudicated string by string:
  every removed string is explanation layer/furniture; no article,
  headline, stem, option, key, caption, facts-box, schedule/chart
  inner text or model text removed or altered. Added CJK = 37 ×
  U+3000 separators only.
- Dutch explanation layer checked item by item against the
  Italian for mistranslation, weakening/strengthening, scope,
  deadline semantics (entro inclusive, above), tense/modality
  (futuro/congiuntivo/condizionale notes 76–79, 93–96, 101–112),
  first-vs-order (note 133 «De weekdag komt eerst»), and
  preposition/partitive renderings (note 36 «Met de
  prenotazione», note 148 «pagare con carta = met de kaart
  betalen»): no defect. Masthead/footer pairing, band pairs, 11
  «Opmerking —» glosses, exercise instructions/type tags, P7 error
  explanations, golden-quote notes, reader-letter disclosure and
  P8 answer notes (143/150 changed; unchanged are the 5
  «Soggetto + verbo…» formula labels and 2 arithmetic notes) are
  native Dutch throughout; no residual Italian explanation
  sentence. Retained Italian is the adjudicated W51-precedent set
  (KIT §4).
- Every glossed term occurs in its page text; P7 eight golden
  quotes verbatim from P1/P2/P3/P4/P6 with correct page references
  and Dutch explanations; contents box page numbers/levels
  correct; numbering 1–150 continuous (P1 1–10, P2 11–28, P3
  29–46, P4 47–64, P5 65–82, P6 83–100, P7 101–112, P8 113–150);
  level badges match core; text.md box titles all present
  (LA SETTIMANA IN CIFRE, IN QUESTO NUMERO, IL PROGRAMMA,
  LA CLASSIFICA…, IL PIANO DELLA SETTIMANA, I GIOVANI IN NUMERI,
  LA STRADA DELLA MANOVRA, LEGGERE I NUMERI, I NUMERI DEL NATALE,
  LO SAPEVI?, LA PAROLA, LETTERE DEI LETTORI, LA PAROLA DELLA
  SETTIMANA, LA FRASE PER RICORDARE, ERRORI TIPICI, FRASI DELLA
  SETTIMANA).

## Answers (all 150 rechecked)

Every key re-derived from stem/text/chart: no wrong key. Match
sets 25–28 (b/a/d/c), 52–55 (b/a/d/c), 141–144 (b/d/c/a) correct;
chart arithmetic 39−34=5, 34+34=68; standings Lazio 39 / Inter 34 /
Milan 34 / Roma 33 / Como 32 / Frosinone 27 / Juventus 24 as
printed P4 and P6; grammar keys (presente, passato prossimo incl.
sono usciti / sono arrivati / è stato, futuro, congiuntivo,
periodo ipotetico, comparativi) all correct; error-hunt 137–140
correct; model text 95 words (80–100, rebuild log confirms).
Dutch notes introduce no new fact.

## Dates, TO-FILL

- Weekdays via `date -d` Europe/Rome: 13 Sun, 14 Mon, 16 Wed,
  18 Fri, 19 Sat, 21 Mon, 22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat,
  27 Sun, 28 Mon, 29 Tue, 31 Thu Dec 2026; 1 Fri, 2 Sat, 6 Wed,
  7 Thu, 8 Fri Jan 2027; 16 Tue – 20 Sat Feb 2027 — all as printed
  in both languages.
- TO-FILL: exactly 11 in text.md, 11 across the 8 SVGs, 11 in PDF
  text, same count/placement/items as core; none filled, none
  invented.

## Gates rerun by me

- Scratch rebuild of the edition sources: TOTAL 150 (P1 10 / P2 18
  / P3 18 / P4 18 / P5 18 / P6 18 / P7 12 / P8 38; A2 46 / B1 71 /
  B2 33; types as KIT §2), 0 FLOW OVERFLOW / HEAD TOO WIDE /
  NOSPACE; all 8 produced SVGs byte-identical to the shipped SVGs
  — cards/PDF are not stale relative to source.
- freeze baseline (core-it, scratch): 8/8 SVGs byte-identical,
  shipped core SVGs unchanged.
- freeze diff: P1 +31/−17, P2 +41/−30, P3 +38/−29, P4 +36/−23,
  P5 +36/−28, P6 +34/−27, P7 +55/−42, P8 +172/−165; added CJK 37
  × U+3000 only — exactly the KIT §7 record.
- p8.py extract: noted set 150 of 150. p8.py compare vs core:
  CLEAN, missing=[] extra_count=0 uncertain=[] keydiff=[] —
  note-set equal, printed keys identical to core.
- occlusion_audit.py: selftest OK (6 planted classes fired, clean
  controls silent), 0 flags edition, 0 core, 0 NEW vs core.
- boxtitle_check.py: 24 titles, 205 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal. spill_sweep.py: 29 boxes, 78 candidates,
  0 SPILL, 78 OBSERVE (benign neighbours, adjudicated on cards).
- pdftotext print vs web byte-identical plain (49,192 B each) and
  `-layout` (106,995 B each); both PDFs 8 pages, 1462.5×2025 pt;
  web fonts embedded/subset.
- 8 cards visually inspected page by page: no overflow, overlap,
  footer intrusion, clipped/struck text or caption/image
  mismatch; Dutch appends fit bands/heads; P8 notes 89/125 read
  «uiterlijk op 31 december», answers complete through Q150 ✓,
  clear of footer.

## Verdict

FINAL — one full independent round, zero findings. Both round-2
findings are fixed and verified; frozen Italian core, Dutch layer,
150 keys, TO-FILL 11, dates, geometry, pdftotext identity and the
four SHA all pass.
