FINAL

# proofread-round2-independent — 2026-w53-it-ko

Independent proofread (fresh, skeptical, full round on the rendered
product), 2026-12-22. Italian target, Korean reader native,
La Lucerna VOL.10, 2026-12-28–2027-01-03, 8 pages. Zero findings.
No edition files changed, nothing published. Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-proof-it-ko/`
(crops in `qc/`, no f-prefix names).

## Four SHA-256 recomputed — verbatim match with dispatch and KIT §5

- `2026-w53-it-ko.text.md` 54,267 B
  `e08599f7d93a9303e0fd745f61fcb140839442af8c7843674773457ded9947a2`
- `La-Lucerna-VOL10-it-ko.pdf` 518,303 B
  `037e3397fbb3433b2a8282ed126c41d390ee3aa60811b194d9360d63cab265fd`
- `La-Lucerna-VOL10-it-ko-web.pdf` 789,221 B
  `86aa8a6bb1c4cc7f9e5850716ed2ffe6ed960130db3c0b06cc07efca51d3a33d`
- `ABSTRACT.txt` 425 B
  `a8792a9fb1b096f53678d00318d9ce6cbd77b2afb8959484923294b2dcfce141`

Core four SHA also recomputed and match core KIT (text 50,453 B
`b1adebf2…a2ff9a`, print 449,679 B `85482253…86bc`, web 371,943 B
`a8111222…82ec7`, ABSTRACT 314 B `f1ca4158…56f`).

## Global-map collision sites — all five core lines verbatim restored

Checked in normalized text.md against core, occurrence by occurrence:

1. `a mezzanotte si alza il bicchiere` — P1 word box and P7 word box
   both present verbatim (core 3 occurrences incl. P8 Abbina
   definition; edition 2, the definition is the Korean
   `자정에 잔을 들어요`).
2. `piccole e rotonde come monete` — P2 article paragraph verbatim
   (the second core occurrence is the Abbina definition, Korean
   `동전처럼 작고 둥글어요`).
3. `La Stelvio è lunga 3.442 metri` — P4 article paragraph verbatim
   (second core occurrence is P8 note #48, Korean).
4. `La Serie A riprende sabato 2 gennaio` — P4 article paragraph
   verbatim (second core occurrence is P8 note #128, Korean).
5. `Tre film nuovi escono il 1 gennaio` — Riordina key #46 verbatim
   in P8 answers (second core occurrence is P8 note #120, Korean).

Same-class sweep of the whole book, two independent ways:
(a) AST string-literal multiset diff core→edition over
content12/34/56/7/8 + bslib4: 270 unique removed literals, every
one adjudicated explanation layer (glosses, captions/credits,
bridges, E TU prompts, furniture, Abbina definitions, P8 notes,
type labels); the 17 longest are all captions/glosses/E TU, no
article sentence among them. 276 unique added literals, every one
contains Hangul. (b) Source line diff: every changed block in the
five content files + bslib4 contains Hangul; svglib/render diffs are
the KR-face/junction-guard port and output filenames only.
No other core Italian text was touched.

## Korean explanation layer — read in full, page by page

All 8 pages read on the rendered cards and in text.md: furniture,
badge, glosses, bridges, instructions, type labels, captions/
credits, chart label/caption, P7 clinic/frasi/letters, P8 notes
1–150, ABSTRACT. 해요체 throughout (gloss lists and Abbina
definitions are noun/fragment style as in the core and the de-ko
precedent). Every gloss headword occurs in the body (checked all
28: conto alla rovescia, cenone, portata, botti, lenticchie,
cotechino, saldi, calza, direttore d'orchestra, soprano, tenore,
coro, brindisi, discesa libera, super-G, quarti di finale, gara
unica, ripresa, Campione, titolo, risparmio, obiettivo, pensione
integrativa, fiducia, maxiemendamento, esercizio provvisorio,
Gazzetta Ufficiale, entrare in vigore). Qualifiers preserved:
91% notes read `연휴 전체에 떠나는 사람의 91%는 이탈리아에
남아요` (#14/#87/#123, holidays as a whole, not Capodanno-only);
#86 keeps `(서로 다른 두 평균의 합이에요)`; #51 keeps the
expected/atteso qualifier (`예정돼 있어요`); chart caption keeps
both sources and the single-scale statement; numbers keep Italian
decimal comma / thousands style (57,78유로, 20.000개, 3.442미터).
No residual non-Korean explanation; no new facts introduced.
Furniture matches W52 it-ko + W53 de-ko Korean-column precedent
(top strip, edition line, badge, footer, page line `제 {n} 면 /
총 {total} 면`, gloss prefix `해설 — `, answers pointer).

## Answers — three-way 150/150

Registry rebuilt in scratch copies (never in the edition dir) for
core and edition: 150 each, pages 10/18/18/18/18/18/12/38, levels
A2 46 / B1 71 / B2 33, model text 88 words. Keys identical
core↔edition 150/150 except #150 open-task label translated.
Printed P8 keys (p8 extract) = registry 149/149 exact + #150 `✓`.
Every answer re-verified against its question/article/chart,
including arithmetic (57,78−33,27=24,51; 582+679=1.261), the three
Abbina sets (25b/26a/27d/28c; 52b/53d/54a/55c; 141b/142d/143a/
144c), comparatives, futuro, congiuntivo, periodo ipotetico.
Numbering continuous 1–150, badges and cross-page references
correct (contents P1, frasi page tags P7, answers pointer).

## Mechanical gates re-run independently

- occlusion_audit: selftest fired, **0 flags**.
- boxtitle_check: 33 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
- p8 compare core→edition: CLEAN, noted **150/150**, missing=[],
  extra_count=0, uncertain=[], keydiff=[] (note-set equality).
- freeze baseline (core): 8/8 SVGs byte-identical, core integrity
  re-hashed unchanged.
- freeze diff core→edition: added CJK 3,937 chars, all Hangul +
  U+3000, zero Han ideographs (text.md CJK inventory: 3,897 Hangul,
  0 Han, 0 kana); removed strings all explanation layer (longest
  the 97-char Politeama caption); added Latin = quoted Italian
  headwords/fragments inside Korean notes. Italian core frozen,
  zero drift.
- checks.py: PASS (8 golden frasi with counts, footer ×8, badge ×1,
  TO-FILL 11, forbidden 0, page lines 1–8).
- PDFs: 8 pages, 1462.5×2025 pt both. pdftotext print vs web
  byte-identical plain (55,002 B) and layout (113,590 B).
- pdffonts both PDFs: KR CJK faces only (Noto Serif/Sans CJK KR)
  + Newsreader/UnifrakturMaguntia, emb/sub/uni all yes/yes/yes,
  **no SC/TC/JP face**.
- Seam scan bidirectional (PDF char origins + PIL true-ink
  bearings): 770 Hangul↔Latin/digit/punct junctions, min true-ink
  gap 0.829 pt, none below 0.5 pt, none negative. Tightest
  junctions cropped and inspected (`qc/seam-p1/p3/p4/p7.png`):
  no touching. P8 notes crop (`qc/p8-notes.png`) inspected:
  notes 1–150 complete, no footer intrusion; answer min font
  9.75 pt, last answer bbox bottom 1905.1 pt (footer ~1968 pt).
- Visual: all 8 cards inspected full-page — no overflow, overlap,
  footer intrusion; 7 photos match captions/credits (Politeama,
  spumante, Fenice/Capecchi, Bormio stands CC0, Mina 1960,
  Manzoni/Hayez, Vermeer), chart bars on one scale with sources.

## TO-FILL, excerpt, dates, internal semantics

- TO-FILL: 11 occurrences in text.md, print and web pdftotext;
  contexts identical to core in value and order (P1 cast, P1
  pubblico/ascolti, P3 classifica, P4 risultati sci, P4
  semifinaliste, P4 risultati/classifica Serie A, P4 giornata box,
  P4 programma box, P5 classifica, P6 esito/Gazzetta, P6 messaggio
  Presidente). Nothing pre-written; reader-letter disclosure and
  VOL.11 rollover preserved in Korean on P7.
- Insert seed: excerpt verbatim from published it-de frontmatter
  and present verbatim in P1 lead; exercises = 150.
- ABSTRACT: single line, no ASCII double quote, Korean, exercise-
  frame phrasing, topics/dates/A2–B2/150 all match the issue.
- Dates/weekdays re-verified with `date -d` Europe/Rome:
  2026-12-28 Mon, 29 Tue, 30 Wed, 31 Thu; 2027-01-01 Fri, 02 Sat,
  03 Sun, 04 Mon, 05 Tue, 06 Wed, 07 Thu; 02-06 Sat, 02-07 Sun,
  02-16 Tue, 02-20 Sat, 10-04 Mon; 2026-12-11 Fri, 21 Mon, 22 Tue
  — all match print (incl. Fenice/Serie A/volley schedules,
  Epifania, Sanremo window, ponte arithmetic 2 days → 6 days).
- .text.md internal-semantics grep, all classes 0: week code
  (2026-W53/W53), TODO, standalone cover, SOP/proofread/lint/
  scratch/registry, font names (incl. standalone serif/sans),
  colour codes, build-log strings, svg/html, placeholder/lorem.
  VOL. appears only as VOL.10 (×9, plus masthead `VOL. 10`) and
  VOL.11 rollover (×3).

## Verdict

Zero findings in one full independent round. **FINAL.**
