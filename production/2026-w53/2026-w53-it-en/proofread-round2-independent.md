FINAL

# Independent proofread round 2 — 2026-w53-it-en, VOL.10

Date: 2026-12-21. Scope per brief-proofreader.md and dispatch: SOP read
in full; it-en WEEKLY-KIT.md, builder proofread-round1.md, core-it
WEEKLY-KIT.md (frozen baseline, round-6 independent FINAL) read; all
visible text of the 8 pages read in full (text export, 1,872 lines) and
all 8 cards visually inspected page by page; all 150 answers rechecked
against stems/articles/tables/chart; weekdays verified with `date -d`
Europe/Rome; mechanical gates re-run by me (below). No source file was
modified, no git/publish action taken; this report is the only file
written.

## Four SHA — all match builder claim / KIT §5

- text `2026-w53-it-en.text.md` 50,819 B
  `f6498307b6922879368e457cb6a8b86d68b7c61623a8ac30a73e75ae1d9b9808` ✓
- print `Lucerna-VOL10-it-en.pdf` 456,756 B
  `2ba530ecaaa56e05ba9df915e09ace7c526aab61de34c62548df1c687637cccc` ✓
- web `Lucerna-VOL10-it-en.web.pdf` 379,029 B
  `324b73b9175c03bb48ed77fa3c4b275515d57b5694cc2ebb5157bc11484ed4bf` ✓
- `ABSTRACT.txt` 323 B
  `e22a96aa823fbe7911bb22bfa264269c77e6ee73d13980c5b7686cdfc8cbe37a` ✓

## Findings

None. This full independent round found zero problems.

## Fan-out gates (re-run by me)

- Freeze diff (`tools/freeze.py diff` core-it/svg vs it-en/svg):
  added CJK is only U+3000 ×44 (7+5+5+6+5+5+7+4 by page), the
  bilingual-head separator; added Latin 443 strings = English
  explanation layer. Every removed string inspected: all are
  explanation layer / furniture / captions / gloss / matching
  definitions / P8 answer notes — no Italian article, headline,
  exercise stem or answer key removed. The only removed string
  longer than 90 chars is the P1 Politeama caption (99 chars),
  replaced in print by its English translation ("The Teatro
  Politeama in Palermo in an old photograph: …" + "Photo: Giuseppe
  Damiani Almeyda — Wikimedia Commons, public domain") — caption is
  explanation layer, adjudication confirmed; caption matches the
  printed photo. P8 model-text lines differ only by rewrap; the
  model text itself is verbatim (88 words, recounted).
- P8 note-set equality (`tools/p8.py`): extract 150/150; compare
  **CLEAN, missing=[] extra_count=0 uncertain=[] keydiff=[]**.
  Exercise 150 instruction label reads "Write"; the stem's
  "Scrivi 80–100 parole" is frozen core exercise content, identical
  to the published W52 it-en convention, not instruction residue.
- Occlusion audit (`tools/occlusion_audit.py svg`): selftest OK
  (all 6 planted classes fired, clean controls silent), **0 flags**.
- Boxtitle check: 24 titles, 201 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. Spill sweep: 29 boxes, 0 SPILL (99 OBSERVE, head/band
  geometry as in core).
- `checks.py` re-run: PASS (8 FRASI quotes verbatim counts
  [1,1,2,2,1,1,1,1]; footer ×8; TO-FILL == 11; 2026-w53/W53/TODO/
  standalone "cover" all 0; "Page N of 8" ×1 each).
- pdftotext print vs web: plain byte-identical (52,025 B),
  `-layout` byte-identical (113,848 B); both PDFs 8 pages,
  1462.5×2025 pt, embedded subset fonts, native text layer.

## Content checks

- Explanation layer English throughout: glosses, exercise
  instructions, captions, P8 answer notes, furniture. Italian
  remains only as frozen core text, quoted terms, gloss word lists
  and verb-form answer notes (e.g. "dirigere al futuro: dirigerà"),
  mirroring W52 it-en. P7 FRASI "(Pagina N)" tags and P8
  "— PAGINA N —" separators likewise follow the W52 it-en printed
  convention. No "Nota / Le risposte / dominio pubblico" residue.
- Pairing badge visible on all 8 pages: footer "La Lucerna
  ITALIAN WEEKLY VOL.10 TEXT IN ITALIAN EXPLANATIONS IN ENGLISH"
  (×8 in text export and on cards).
- ABSTRACT.txt: single line, English, no ASCII double quote, names
  the issue's real themes (Palermo piazzas, cenone/lentils, Fenice,
  Orvieto jazz, Bormio, Serie A 2 January, Sanremo 2027, budget
  bill), VOL.10, A2–B2, 150 exercises, practice framing.
- All 150 answers rechecked one by one against stems, articles,
  fixture table and chart, including arithmetic (57,78−33,27=24,51;
  582+679=1.261), matching keys (25b/26a/27d/28c; 52b/53d/54a/55c;
  141b/142d/143a/144c), verb forms (present/future/subjunctive/
  conditional), and numbering 1–150 continuous with no gaps or
  duplicates; page separators PAGINA 1–8 correct. Model text
  88 words (80–100), in box H as the answer note states.
- Weekdays (`date -d`, Europe/Rome): 28 Mon, 29 Tue, 30 Wed,
  31 Thu Dec 2026; 1 Fri, 2 Sat, 3 Sun, 4 Mon, 5 Tue, 6 Wed,
  7 Thu Jan 2027; 6 Sat, 7 Sun Feb 2027 (volleyball Final Four);
  16 Tue, 20 Sat Feb 2027 (Sanremo); 4 Oct 2027 Mon (San
  Francesco ponti box) — all as printed.
- Glosses at article level: every glossed term occurs in its
  article (P1 conto alla rovescia/cenone; P2 portata/botti +
  lenticchie/cotechino/saldi/calza; P3 direttore d'orchestra/
  soprano/tenore/coro/brindisi; P4 discesa libera/super-G/quarti
  di finale/gara unica, ripresa from "la Serie A riprende" in the
  article, as in the core; P5 Campione/titolo/risparmio/
  obiettivo/pensione integrativa; P6 fiducia/maxiemendamento/
  esercizio provvisorio/Gazzetta Ufficiale/entrare in vigore).
- TO-FILL: 11 printed occurrences, same contexts as core-it,
  grouped as KIT §7's 8 items; no result, cast, score, vote or
  lyric pre-written anywhere (Tuffo printed "atteso").
- Reader letters: P7 prints the editors' example with English
  disclosure ("Editors' example: no real letter arrived in time.
  Send yours: the best ones appear in VOL.11."); promise rolled
  to VOL.11; P2 solicits entries for VOL.11. No invented letter.
- No internal semantics on the printed pages: no week codes, SOP /
  proofread / freeze / occlusion language, or standalone "cover"
  (checks.py + full read).
- 8 cards visually inspected: no overflow, overlap, footer
  intrusion or caption/image mismatch; captions match pictures
  with printed PD/CC0 credits (Politeama, spumante, Capecchi/
  Fenice 1950, Bormio stands, Mina 1960, Manzoni/Hayez, Vermeer);
  P6 chart single scale, bars proportional, real-data source line
  printed.

## Verdict

FINAL — zero findings in this full independent round. Nothing
published by me; no insert/commit/push/index.json change.
