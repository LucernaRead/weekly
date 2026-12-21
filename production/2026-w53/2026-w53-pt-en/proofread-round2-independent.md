FINAL

# Proofread round 2 (independent) — 2026-w53-pt-en — FINAL

Date: 2026-12-21. Independent proofreader (fan-out edition: Portuguese
target text frozen from core-pt, explanation layer in English).
Method per SOP §8 and the W53 proofreader brief: full read of all 8
cards and the exported text, all 150 answers rechecked against stems /
core notes, mechanical gates re-run by the proofreader (not copied from
the builder), freeze diff eyeballed in full. No source files changed.

## Four SHA (recomputed, all match builder claim and KIT)

- text `2026-w53-pt-en.text.md` 52,052 B ·
  sha256 `faba2858cea924388f6d1b98dde0e99cba0979bf222430eef81b0f8272b71942` ✓
- print `A-Lucerna-VOL10.pdf` 881,737 B ·
  sha256 `8333b22c133c6db7bb4ff20db128eef5f6a12a9de8d36ca189cfd292b0b05b7d` ✓
- web `2026-w53-pt-en.web.pdf` 383,315 B ·
  sha256 `bd4278ceef525e3649ba5190d1086ee70ca25bc14ea1548757c5a03202ceec17` ✓
- ABSTRACT.txt 451 B ·
  sha256 `079a4fd89e237156beb02de8519422a0ed64df144e55e37c358bee0766def877` ✓

Core-pt reference SHAs also recomputed and match the core KIT
(text 52,161 B `2a171e79…`, print 880,475 B `e76e4681…`,
web 382,043 B `008da2f6…`, ABSTRACT 448 B `244e9be1…`).

## Fan-out gates (re-run by proofreader)

- `freeze.py diff` core vs edition: p1 +30/−26, p2 +34/−32, p3 +39/−37,
  p4 +32/−31, p5 +35/−36, p6 +24/−24, p7 +41/−40, p8 +186/−186
  (string counts with multiplicity). Added CJK = 2 × U+3000 only
  (P1 masthead furniture full-width spaces). Every removed string
  eyeballed: all are Portuguese explanation-layer originals or
  furniture (masthead lines, footer, gloss definitions, instruction
  bridges, captions, answer notes). No article, headline, stem, option
  or key text removed — Portuguese core frozen verbatim.
- `p8.py extract`: noted set 150/150. `p8.py compare`: CLEAN —
  missing=[], extra_count=0, uncertain=[], keydiff=[] (note-set
  equality with core).
- `occlusion_audit.py` (with --core): 0 flags; selftest OK (6 planted
  classes fired); NEW vs core 0.
- `boxtitle_check.py`: 20 titles, 230 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. `spill_sweep.py`: 31 boxes, 0 SPILL, 62 OBSERVE
  (core 61; observes are side/above neighbours, eyeballed, no spill).
- `pdftotext` print vs web: 53,054 B each, byte-identical (plain and
  `-layout`, 113,255 B each). Both PDFs 8 pp, 1462.5×2025 pt;
  `pdffonts` all embedded/subset/unicode (Newsreader,
  UnifrakturMaguntia, Noto Sans/Serif CJK SC; no visible CJK).

## Content checks

- Explanation layer fully English: masthead furniture, pairing badge
  `PORTUGUESE TEXT　ENGLISH EXPLANATIONS — THE EDITION FOR
  ENGLISH-SPEAKING READERS` visible on P1 (plus
  `PORTUGUESE TEXT, ENGLISH EXPLANATIONS` in the head line), footer
  pairing on all 8 pages, `Note — ` gloss prefix and all 25 gloss
  definitions (P2–P6) plus P1 vocabulary bridge, instruction bridges
  and type labels, three P7 teaching bridges, word-of-the-week
  definitions (P1+P7), `And you?` bodies (P2–P5), photo captions
  (P1/P2/P3/P5/P7/P8, credits retained), reader-letter label +
  editor's disclosure, P8 answers head + open-question bridge, all
  150 answer notes. Portuguese explanation residue: 0 (scan of added
  strings for Portuguese explanation phrases: none; Portuguese that
  remains is core layer — articles, headlines, section/box heads,
  band subtitles, bylines, stems/options, matching definitions,
  error clinic, example letter, quotes and their glosses, next-week
  preview, model text — per the edition's stated translation scope,
  same as the W52 pt-en reference).
- Grammar-formula notes Q76–79 / Q105–107 unchanged
  (e.g. `eu vou + ver: vou ver`) — language-neutral, correct.
- Readers' letters (P7): editor's example retained in Portuguese with
  `EXEMPLO DA REDAÇÃO` byline, English label ("An editor's example,
  not a real letter") and English disclosure (VOL.9 letters did not
  arrive; promise passes to VOL.11) — as core. Nothing presented as a
  real letter.
- ABSTRACT.txt: English, single line, no ASCII double quotes; names
  A Lucerna / Portuguese, real topics (Réveillon Copacabana/Salvador/
  Fortaleza/São Paulo, silent fireworks, Mega da Virada > R$ 1 billion,
  São Silvestre, Copinha, Benfica × Sporting derby, R$ 1,743 minimum
  wage, 42-hour week), 150 exercises, A2–B2, answers on page 8.
  Facts all present in the issue; nothing pre-written.
- TO-FILL: 14 markers in text.md, in SVG and in both PDFs — identical
  count and wording to core (13 items, item 8 carries two markers);
  printed verbatim in Portuguese, no result pre-written, no exercise
  depends on any pending result.
- Gloss headwords (25) all occur in the Portuguese articles
  (lemma form where the text inflects, e.g. aproveitar/aproveite).
- No internal semantics in reader-facing text (no SOP / proofread /
  placeholder / scratch references; TO-FILL markers are the core's
  printed placeholders, carried by design).

## Answers 1–150 (each rechecked against stem and article)

- Numbering continuous 1–150 in the P8 answer block; per-page ranges
  match the ladder (P1 1–10 … P8 113–150); level badges as core.
- Keys identical to core (p8 keydiff=[]; AST string census of
  content*.py shows same string counts core vs edition, only
  explanation strings differ). Every English note correctly explains
  its key: dates/weekdays, verb forms (present/past/ir+infinitive/
  future subjunctive), matching pairs (25–28, 52–55, 141–144),
  true/false 80–82, Marina reading 129–132, rewrites 137–140,
  dialogue 145–149, Q150 model text.
- Arithmetic rechecked: 49+32=81, 49−32=17, wage R$ 1,621→R$ 1,743
  (+R$ 122 ≈ 7.5%), 51.79% vs 48.21%, Mega 1 in 50,063,860, 90/5/5
  split, model text counted at exactly 90 words (80–100 asked).
- Weekdays verified with `date -d` (America/Sao_Paulo; Europe/Lisbon
  same weekdays): 28 Dec Mon, 29 Tue, 30 Wed, 31 Thu, 1 Jan Fri,
  2 Sat, 3 Sun, 4 Mon, 5 Tue, 6 Wed, 7 Thu, 11 Mon, 18 Mon —
  English notes and captions agree throughout (incl. Lisbon derby
  Tue 29, metro strike Thu 31).

## Visual (8 cards viewed one by one)

No overflow, overlap, footer intrusion or clipped caption on any page.
Images are the core's 6 PD/CC0 files; English captions match the
pictures (Copacabana beach, Ipanema/Leblon, Terreiro do Paço 1662,
Washoe Theater, Copacabana at night, Copacabana 1927–1933) with
credit/licence lines retained. P1 vocabulary bridge splits across
columns exactly as in core (by design, readable).

## Findings

None. Zero problems in this full independent round.

## Verdict

FINAL — one full independent proofreading round with zero findings;
all fan-out gates green (freeze diff clean with only 2×U+3000 added,
p8 compare CLEAN 150/150 keydiff=[], occlusion 0 flags).
