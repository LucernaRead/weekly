NOT FINAL — 2 findings (1 reader-facing, 1 KIT record). Independent proofread round 2, 2026-w52-it-nl VOL.9, 2026-12-14.

Scope: SOP (`/home/hatch/workspace/weekly-direct/SOP.md`) and
`brief-proofreader.md` read in full; edition WEEKLY-KIT.md,
proofread-round1.md, FIX-LOG.md, SYNC-LOG.md, core-it WEEKLY-KIT.md,
trend-it.md and W51 promises (it) read. All visible text P1–P8 read in
full (`2026-w52-it-nl.text.md`, 1,786 lines); all 150 answers
re-derived against stems/text/chart; dates/weekdays verified with
`date -d` Europe/Rome; main facts re-searched fresh; all 8 cards
visually inspected; mechanical gates rerun by me (scratch outputs in
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-proof-it-nl-r2/`).
No edition file modified except this report; `run.py` not run in the
edition dir; no insert/commit/push.

## Findings

### 1. P8 answer notes 89 and 125 — Dutch deadline shifted one day earlier

- Printed (both notes, P8): «89. B — De manovra moet vóór 31 december
  worden goedgekeurd» and «125. B — De manovra moet vóór 31 december
  worden goedgekeurd».
- Should be: «uiterlijk op 31 december» (or «op of vóór 31 december»).
- Evidence: the frozen Italian text the notes explain says «deve
  essere approvata entro il 31 dicembre» (P6), «entro quel giorno la
  legge deve essere approvata e pubblicata» of Thursday 31 December
  (P6), timeline «31 DIC. Scadenza: approvazione entro Capodanno»
  (P6), and the stems themselves «approvata entro… B. il 31 dicembre»
  (Q89/Q125) — i.e. approval ON 31 December is in time. Dutch «vóór
  31 december» means strictly before 31 December (latest 30
  December), so the Dutch note contradicts the article, the timeline
  and its own stem. The edition itself uses the correct form in note
  91 («De commissie sluit uiterlijk op 16 december» for «chiude entro
  il 16»). Fresh source check agrees with the core: Senate approval
  «entro il 31 dicembre», Gazzetta publication expected 30 or 31
  December. Fix both notes, rebuild, rerun gates, fresh full
  independent round.

### 2. WEEKLY-KIT.md §7 — freeze-diff counts do not match a rerun

- KIT §7 records: «P1 +32/−17 … P7 +53/−40».
- My rerun of `tools/freeze.py diff` (core-it/svg vs edition/svg)
  gives: P1 +31/−17, P2 +41/−30, P3 +38/−29, P4 +36/−23, P5 +36/−28,
  P6 +34/−27, P7 +55/−42, P8 +170/−165; added CJK total 37, all
  U+3000. All other pages match the KIT exactly; P1 added and P7
  added/removed do not. The diff content itself adjudicates clean
  (see below) — this is a stale gate record in the KIT (presumably
  pre-dating the FIX-LOG P7 reader-letter fix), not a reader-facing
  defect, but the KIT gate record must be corrected to the rerun
  numbers.

## Four SHA (recomputed by me; match dispatch and KIT §1 exactly)

Edition: text 48,051 B
`3ec10c99a697a137a70b823dc363acc2d89ac154bb2409895689070e29d6a98e`;
print 433,400 B
`140ac1ae970a34944fb323b21de5d5be5d24fae5340b640f41655c0b986524b4`;
web 363,337 B
`ffc98407bf2248a48f966afb8313f1d25831be6184da0fa49749f2a6e1a279f6`;
ABSTRACT 287 B
`e58f30ab54a713dff53c50732f7dc6eb2a9a5324ab13deaee68299bfe258c809`
(Dutch, single line, no ASCII double quotes; VOL.9, Italiaans
weekblad, A2–B2, 150 oefeningen, 8 pagina's all present).
Core: text 47,151 B `ea4a3694…732b`; print 428,296 B
`83c8c4ca…40c4`; web 358,207 B `59f8a14f…32f`; ABSTRACT 263 B
`1e8f85c0…a07` — all match dispatch.

## Language / frozen core

- Italian core layer read page by page: spelling, accents,
  gender/number, verb forms, punctuation — no defects; it is the
  core-it FINAL (round 3) text. Freeze diff adjudicated string by
  string: every removed string is explanation layer/furniture
  (bylines, Niveau, Opmerking glosses, exercise instructions and type
  tags, E TU? instructions, P7 quote/error notes, P8 answer notes,
  footer/page lines, band appends); no article, headline, stem,
  option, key, caption, facts-box, schedule/chart inner text or model
  text removed or altered. Added CJK = 37 × U+3000 separators only.
- Dutch explanation layer is native throughout apart from Finding 1:
  masthead/footer pairing («ITALIAANS WEEKBLAD VOL.9 / Italiaanse
  tekst / Uitleg in het Nederlands», «Pagina n van 8» ×8), band pairs
  (VITA DAGELIJKS LEVEN, CULTURA CULTUUR, SPORT SPORT, GIOVANI
  JONGEREN, APPROFONDIMENTO VERDIEPING, LINGUA TAAL, VALUTAZIONE E
  RISPOSTE TOETS EN ANTWOORDEN), 11 «Opmerking —» glosses, exercise
  instructions/type tags (Invullen, Woorden koppelen, Zinnen vormen,
  Waar of niet waar, Verbeter, Schrijven), P7 error explanations,
  golden-quote notes, reader-letter disclosure, P8 answer notes
  (143/150 changed; unchanged are the 5 «Soggetto + verbo…» formula
  labels 44–46/134/136 and 2 arithmetic notes 85/86). No residual
  Italian explanation sentence; no «Nota —», «Pagina n di 8» or
  Italian type label remains (Italian «Scrivi/Vero o falso» occur
  only inside frozen stems).
- Retained Italian by design, same adjudicated set as the W51 it-nl
  FINAL precedent (KIT §4): article/exercise bodies, captions and
  credits, facts boxes, schedule/chart inner text, P7 grammar
  teaching paragraphs (with Dutch Opmerking under each), match-set
  right-hand definitions, width-forced bare box/section titles,
  «(Pagina n)» references, E TU? Italian question with Dutch
  instruction, editor's-example letter in Italian with Dutch
  disclosure. None is residual explanation prose a Dutch reader must
  parse unaided.
- Every glossed term occurs in its page text (checked term by term:
  la finale secca, la sosta natalizia; irrinunciabile, gli avanzi,
  la Vigilia, il potere d'acquisto, la tregua; il botteghino, le
  presenze, a pari merito, il figurante/figuranti, la prenotazione;
  imbattuta, la manche, in notturna, la pausa, il derby; il
  tormentone, la classifica, in assoluto, la taglia, in anticipo;
  l'esercizio provvisorio, la seduta notturna/sedute notturne, la
  seconda lettura, la copertura, a rate). P7 eight golden quotes
  verbatim from P1/P2/P3/P4/P6 with correct page references and Dutch
  explanations. Contents box page numbers/levels correct; numbering
  1–150 continuous (P1 1–10, P2 11–28, P3 29–46, P4 47–64, P5
  65–82, P6 83–100, P7 101–112, P8 113–150); level badges match core.

## Answers (all 150 rechecked)

Every key re-derived from stem/text/chart: no wrong key. Match sets
25–28 (b/a/d/c), 52–55 (b/a/d/c), 141–144 (b/d/c/a) correct; chart
arithmetic 39−34=5, 34+34=68; standings Lazio 39 / Inter 34 / Milan
34 / Roma 33 / Como 32 / Frosinone 27 / Juventus 24 as printed P4
and P6; grammar keys (presente, passato prossimo incl. sono usciti /
sono arrivati / è stato, futuro, congiuntivo, periodo ipotetico,
comparativi più/meno/più bella/meglio) all correct; error-hunt
137–140 correct; model text recounted at 95 words (80–100). Dutch
notes introduce no new fact — except the deadline shift in Finding 1.

## Facts, dates, TO-FILL, promises

- Fresh searches (not KIT self-report) confirm as printed: Supercoppa
  single-match final Inter–Lazio Tue 22 Dec 21:00 San Siro on
  Mediaset after four Riyadh editions, Inter league + Coppa winner,
  Lazio Coppa finalist; AstraRicerche/Magazzini Gabrielli panettone
  42,0% / pandoro 38,8%, Boomer 53% / Gen Z 46%, 52,6% same budget,
  42,3% lower spending power; Sanremo 23 Big announced Fri 11 Dec,
  Giovani ex aequo Primogenito + Santamarea, 25 Campioni, Festival
  16–20 Feb 2027, song titles «Una carezza a mano chiusa» /
  «Chiamami temporale»; manovra ~€26bn, 6.558 amendments, ~700
  segnalati, committee close by Wed 16 Dec, Aula Fri 18 Dec, Camera
  vote before Christmas, Senate second reading 27–30 Dec (hedged
  «date previste»), approval by 31 Dec / esercizio provvisorio.
  Remaining printed facts are byte-identical to the core-it round-3
  FINAL text, whose fresh verification stands.
- Dates/weekdays via `date -d` Europe/Rome: 13 Sun, 14 Mon, 16 Wed,
  18 Fri, 19 Sat, 21 Mon, 22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27
  Sun, 28 Mon, 31 Thu Dec 2026; 1 Fri, 2 Sat, 6 Wed, 7 Thu, 8 Fri Jan
  2027 — all as printed in both languages.
- TO-FILL: exactly 11 markers in text.md and 11 across the 8 SVGs,
  same count/placement/items as core (Supercoppa result; Dunesday
  bilancio ×3; Serie A MD15 Monday ×2; MD16; Alta Badia/3Tre ski;
  Ballando winner; manovra votes). None filled, none invented.
- W51 promises (it): Natale Fri 25 + Santo Stefano Sat 26 covered;
  Capodanno Thu 31 and January Serie A resumption previewed for
  VOL.10; Dunesday bilancio held as explicit TO-FILL; no real reader
  letters — editor's example disclosed in Dutch on P7, promise rolled
  to VOL.10, entries solicited (F-MAIL; not a text defect).

## Gates rerun by me

- freeze baseline (core-it, scratch copy): 8/8 SVGs byte-identical,
  shipped core SVGs unchanged.
- freeze diff: counts as in Finding 2; added CJK 37 × U+3000 only;
  adjudicated clean (above).
- p8.py extract: noted set 150 of 150. p8.py compare vs core:
  CLEAN, missing=[] extra_count=0 uncertain=[] keydiff=[] —
  note-set equal, printed keys identical to core.
- occlusion_audit.py: selftest OK (6 planted classes fired, clean
  controls silent), 0 flags edition, 0 core, 0 NEW vs core.
- boxtitle_check.py: 24 titles, 205 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal. spill_sweep.py: 29 boxes, 78 candidates, 0 SPILL, 78
  OBSERVE (benign neighbours, adjudicated on cards).
- pdftotext print vs web byte-identical plain (49,182 B each) and
  `-layout` (105,824 B each); both PDFs 8 pages, 1462.5×2025 pt;
  web fonts embedded/subset; P8 minimum span 9.75 pt.
- 8 cards visually inspected page by page: no overflow, overlap,
  footer intrusion, clipped/struck text or caption/image mismatch;
  Dutch appends fit bands/heads; images/credits as core (San Siro
  1950s postcard labelled as such, panettone, Mina 1960, Stadio
  Olimpico, CC0 singer, Manzoni/Hayez, Vermeer letter); P6 chart
  bars/labels correct; P8 answers complete through Q150 ✓, clear of
  footer.

## Verdict

NOT FINAL — 2 findings: (1) P8 notes 89/125 Dutch «vóór 31 december»
shifts the manovra deadline one day earlier than the frozen text
(«entro il 31 dicembre»); change to «uiterlijk op 31 december» in
both notes. (2) KIT §7 freeze-diff counts for P1/P7 are stale vs a
rerun (P1 +31/−17, P7 +55/−42). Everything else — frozen Italian
core, Dutch layer, 150 keys, TO-FILL 11, dates, facts, geometry,
pdftotext identity, four SHA — passes. After fixing, rebuild, rerun
gates and take a fresh full independent proofread round.
