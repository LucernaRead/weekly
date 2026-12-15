# FINAL — 2026-w52-de-it VOL.9 independent proofread round 2

Verdict: **FINAL** (one full round, zero findings; SOP §8.4).
Date: 2026-12-14. Fresh independent proofreader, skeptical pass,
read-only; this report is the only file written. No insert/commit/push.

Edition: German target, Italian reader explanations, week
21–27 December 2026, 8 pages, 150 exercises. Core:
`/home/hatch/workspace/weekly-git/production/2026-w52/core-de/`
(FINAL, round 4). SOP and W52 proofreader brief read in full;
edition WEEKLY-KIT.md, proofread-round1.md and SYNC-LOG.md read.

## Full-round scope actually performed (P1–P8, line by line)

- Whole visible text read page by page (text export in full, 1,756
  lines, + all 8 cards viewed in full): German spelling/umlauts/
  gender/number/conjugation/punctuation, no repeated words, no
  truncated sentences; Italian explanation layer checked item by
  item against the German core strings it replaces (core-vs-edition
  text diff reviewed hunk by hunk — every change is
  explanation-layer or furniture; no article, prompt, option,
  matching word, caption, head, box title/item, chart label,
  table row, P7 lesson/example, clinic FALSCH/RICHTIG sentence,
  reader letter, teaser, P8 writing prompt, MUSTER text or answer
  key/note changed). Every glossed headword occurs in its article
  (P1 Weihnachtssingen/Arena/Mitglied/Wintersonnenwende; P2
  Feiertag/Brückentag/Autobahn/je Meter/Tauwetter; P3
  Durchschnitt/Pfand/Ritual/Krone/Segen; P4
  Winterpause/Tabellenführer/Schanze/Eröffnung/erstmals; P5
  Köder/Provokantes/Algorithmus/Aufrufe; P6
  Anpassung/Haushalt/geheim/verfallen). No residual German
  explanation layer (grep clean: HINWEIS, ERKLÄRUNGEN AUF DEUTSCH,
  Antworten auf Seite 8, Lückentext, Multiple Choice, Die Daten der
  Woche, Mehr dazu, Auswahl:, MUSTERTEXT, ALLE ANTWORTEN, Und Sie);
  German remains only where frozen by design. Italian accents and
  apostrophes (l’articolo, all’8, un’esca, Qual è, è tra parentesi)
  render correctly on all cards, no tofu.
- Known defect classes swept explicitly:
  - FEHLERKLINIK Euro note (P7) reads: "Euro non ha un plurale in
    -s: ein Euro, fünf Euro. Ma: die Euros nel linguaggio
    colloquiale." — German forms ein Euro / fünf Euro kept
    verbatim, die Euros only as colloquial; no Italian plural
    substituted for the German example, consistent with the
    FALSCH/RICHTIG pair. The other three clinic notes agree with
    their frozen sentences (verb-second; sinken = scendere /
    steigen = salire with 14,60 > 13,90 in Italian decimal form;
    «weil» quoted verbatim, verb at the end).
  - Deadline semantics: no `entro` anywhere; "Pausa fino all’8
    gennaio" (bis zum 8. Januar), defer "Nessuna lettera vera è
    arrivata prima della chiusura" with the TO-FILL 10 marker
    verbatim inside. The P7 phrase summary for the Pflege quote
    states no date of its own; the frozen quote carries bis zum
    31. Dezember.
  - erstmals rendered "per la prima volta" (first time, not
    sequence/order); no first-vs-order confusion elsewhere.
  - Same-string mapping checked: no answer key, note or fact-box
    string was caught by the explanation map (registry
    page/level/key/note identical to core 150/150; p8 keydiff=[];
    instr/type pairs kept distinct: Riscrivi/Riscrittura,
    Ordina/Abbina, Completa/Cloze).
  - Italian preposition + partitive: no `con dei/delle/degli`
    constructions anywhere (grep 0); partitives and articulated
    prepositions checked in every gloss (con cui si pescano i
    pesci, con le parole del riquadro, allo stadio, alle pagine
    1 e 7, a pagina 8, fino all’8 gennaio, nel linguaggio
    colloquiale, in seconda posizione, alla fine).
  - Modal/strength fidelity checked gloss by gloss: Provokantes
    "qualcosa che deve irritare gli altri" (ärgern soll, purposive
    deve), geheim "nessuno deve saperlo" (idiomatic equivalent of
    niemand darf es wissen), verfallen "andare perduto se non lo
    si usa", der Crashout "la perdita totale di controllo",
    die Kreide "con cui si scrive sulla porta" (use-description,
    as in the German gloss), etvous boxes consistently formal Lei
    (Torna/Va/Guarda as Lei indicatives, Scriva imperative, Sua)
    against tu imperatives in instr lines (Completa/Calcola/
    Decidi/Ordina/Abbina/Riscrivi/Leggi/Scegli/Metti), matching
    the established Italian-reader convention.
  - Borderline items checked and retained as printed: P7 intro
    "Tutto in questa pagina è in tedesco: lezioni, esempi,
    esercizi e lettere dei lettori." scopes to the listed German
    content, explanations handled in the next sentence (same
    adjudication as de-en FINAL round 3 / de-es FINAL round 2);
    P1 BLITZQUIZ caption "Leggi la prima pagina e scegli la
    risposta giusta　Risposte a pagina 8" is two fragments split
    by the fullwidth space (same furniture form as de-en FINAL);
    P7 phrase summary "Glühwein: 4,60 euro in media." is an
    Italian summary of the amount (lowercase euro correct), not a
    statement of the German form; "Continua a pagina 7 / alle
    pagine 1 e 7" is the established W51 de-it furniture for
    Mehr dazu.
- All 150 answers re-verified against prompts/articles/charts:
  numbering continuous 1–150 (by page 10/18/18/18/18/18/12/38;
  A2 69 / B1 68 / B2 13), contents page/level badges and cross-page
  references (Seite 2/4/6/7, word of the week pagine 1 e 7,
  Risposte a pagina 8) correct. Arithmetic re-checked: 2×25=50,
  2×33=66, 5+5=10, 5 leave days → 11 days off,
  36,5+33,8+29,7=100,0, 30−26=4 points, 14,60−13,90=70 Cent,
  66,80−63=3,80 Euro, 131×3=393, 44 of 83 with 42 needed and 39
  own seats (≥5 from other groups). MUSTER counted at exactly
  100 words.
- Weekdays re-verified with `date -d` (Europe/Berlin): 21 Dec Mon,
  22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 29 Tue, 31 Thu,
  1 Jan Fri, 8 Jan Fri, 8 Dec Tue, 11 Dec Fri, 18 Dec Fri,
  20 Dec Sun — all as printed.
- Images viewed with captions/credits: P1 Advent wreath (three
  violet, one pink candle, all four lit; CC0), P3 Dresden Stallhof
  market (CC0), P4 football header (public domain), P7 Library of
  Congress reading room (public domain), P8 1905 football (public
  domain). No overflow, overlap, or footer intrusion on any card.
- TO-FILL 1–10 each exactly once in text export and in pdftotext,
  markers verbatim as in the core (incl. TO-FILL 10 inside the
  Italian defer line). ABSTRACT.txt: Italian, one line, no ASCII
  double quotes, names Die Lucerna / Settimanale tedesco VOL.9,
  week dates, the stadium singing Wed 23 Dec, Christmas Eve and
  markets, winter pause and Torneo dei Quattro Trampolini,
  Ragebait and Anpassungskrise, A2–B2, 150 esercizi — all facts
  from this issue.

## Mechanical gates re-run by this proofreader

- Four SHA recomputed, all match dispatch and KIT (below); core-de
  four SHA also recomputed and unchanged (text e27a13ed… 44,627 B;
  print bd8ed9bc… 602,160 B; web bdc70814… 312,986 B; ABSTRACT
  4ba68580… 295 B).
- Frozen German: core-vs-edition text diff shows explanation-layer
  and furniture changes only; registry page/level/key/note
  identical to core 150/150 (only type labels translated: Cloze
  55 / Scelta multipla 52 / Costruzione di frasi 13 / Abbinamento
  12 / Vero o falso 8 / Dialogo 5 / Riscrittura 4 / Scrittura 1).
- freeze.py diff core→edition: rc=0; added CJK = 6 chars, all
  U+3000 furniture separators, no CJK glyphs; 254 added Latin
  strings, all explanation-layer/furniture.
- p8.py compare vs core: **CLEAN**, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], **keydiff=[]** (P8 note-set equal).
- occlusion_audit.py: selftest OK (6 planted classes fired),
  **0 flags**.
- boxtitle_check.py: 28 titles, 233 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal.
- pdftotext print vs web: **byte-identical, 45,505 bytes each**
  (plain and -layout cmp-clean); both PDFs 8 pages.

## Four SHA (recomputed, match dispatch + KIT)

- text `2026-w52-de-it.text.md` — 44,438 B —
  `21c78b9ab3a0f5483cbadba6cbd0362e4d446f4509745c92a8e8aadaee5b5926`
- print `Die-Lucerna-VOL9-de-it.pdf` — 604,099 B —
  `05782f9bb0ce6cbc74b2426eeb9b7589c8c76f9646d04e301bde7c7f8f78e3fe`
- web `Die-Lucerna-VOL9-de-it.web.pdf` — 314,937 B —
  `7f09237739ca7253caf8208495c3fd5f68129e09f9c15834dd4d23dd4d0dd6e3`
- ABSTRACT `ABSTRACT.txt` — 440 B —
  `96a9a3d85bc901d819a0e2d4e69f8cd97fe0294d552d8c1db51f88c74affbac5`

Verdict: **FINAL** — zero findings in this full independent round.
