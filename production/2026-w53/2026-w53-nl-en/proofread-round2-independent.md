FINAL

# Proofread round 2 (independent) — W53 nl-en, De Lucerna VOL.10

Date: 2026-12-21. Independent proofreader, full round, zero findings.
Object: 2026-w53-nl-en (Dutch core frozen from core-nl, English
explanation layer). Read in full: SOP.md, brief-proofreader.md, this
edition's WEEKLY-KIT.md, core-nl WEEKLY-KIT.md, builder
proofread-round1.md (not FINAL), and the complete text export
(1,994 lines, P1–P8). All 8 cards viewed page by page.

## Four SHA (recomputed, all match dispatch/KIT exactly)
- text 2026-w53-nl-en.text.md 51,541 B
93b58f39aba3220b51104404d51de9768a3a74f14c7ae56619f69d254ce3cc29 ✓
- print De-Lucerna-VOL10.pdf 874,846 B
b0e356b5d26f203c62b9b449c0d87fd37f5d7085b741be7edc9d9c622390ed1b ✓
- web De-Lucerna-VOL10-web.pdf 463,545 B
c14a265b7f76e113b945d98e49ed834811bef9dc0400e26e8efb7795e5d1bbf6 ✓
- ABSTRACT.txt 520 B
9c227c0ef53af8f96167f2935c22235cb6294c82f50e4b62887e749c132b4d08 ✓
Core-nl four SHA also recomputed and match its KIT (frozen baseline
intact).

## Fan-out gates (re-run by proofreader, shared tools)
- freeze.py diff (core svg vs edition svg): added CJK characters 9,
every one U+3000 (p1 ×2, p2–p8 ×1 each); no added CJK letters.
Visible CJK letters in text export and in pdftotext: 0 (only the
TO-FILL brackets, as core). Added Latin strings 440 = English
explanation layer. Removed Latin strings adjudicated one by one:
all are furniture, gloss-line rewraps (Dutch gloss heads retained
inside the new English gloss lines), P1 figures / P5 step-4 / P6
F1–F2 lines retained with English parentheticals, and P8 answer
notes re-set in English with Dutch keys retained. No Dutch article,
stem or key text lost.
- p8.py compare --total 150: CLEAN, core 150 noted, edition 150
noted, missing=[], extra_count=0, keydiff=[137, 138] — exactly the
sanctioned translation keys. Stems 139/140 in English with Dutch
keys frozen verbatim; 150 model-text note in English (90-word model
recounted: 90 words).
- occlusion_audit.py (edition svg, --core core svg): selftest OK,
0 flags, NEW vs core 0.
- boxtitle_check.py: 25 titles, 228 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep.py: 26 boxes, 0 SPILL, 67 OBSERVE (all adjacent-column /
above-below neighbours, none a true spill; cards confirm).
- pdftotext print == web byte-identical, 52,312 B each, text layer
present; both PDFs 8 pages, 1462.5×2025 pt; pdffonts all embedded
with ToUnicode (Newsreader / UnifrakturMaguntia / Noto CJK subsets
carrying symbols only).

## Content checks
- Badge visible on P1 masthead: TEXT IN DUTCH / EXPLANATIONS IN
ENGLISH — THE EDITION FOR ENGLISH-SPEAKING READERS; footers
"Dutch text / English explanations / Page N of 8" on all 8 pages.
- Explanation layer fully English: glosses, band subs, instructions,
answer notes, golden-sentence translations; no residual Chinese or
other-language explanation. Dutch retained only as core text,
headings, gloss heads and keys.
- ABSTRACT.txt: English, single line, no ASCII double quotes; names
the real topics (fireworks ban, Erasmus Bridge/Museumplein shows,
oliebollen, carbide shooting, conferences, Top 2000, dive, NK
skating, darts, Wie is de Mol?, Dry January), VOL.10, A2–B2,
150 exercises.
- Images: archiefbeeld captions ×7 as core; credits retained —
CC0 ×7 (Hans Peters/Anefo, Rob Bogaerts/Anefo, Hugo van
Gelderen/Anefo, Nationaal Archief, Aaron Burden/Unsplash) and
Berit Wallenberg via Wikimedia Commons — publiek domein (P6).
Captions match the pictures on the cards.
- TO-FILL: 8 printed markers, verbatim as core (T1×2 P1/P6, T2×2
P1/P3, T3 P2, T4 P3, T5 P4, T6 P4); no results pre-written.
- Reader corner P7: Joris example letter + disclosure retained
(Dutch as core, English gloss added); promise to VOL.11 kept.
W52 promises as core KIT (slots where results postdate build).
- No internal-structure semantics in the printed product (no SOP /
proofread / scratch / lint / slug wording in pdftotext; the slug
line exists only in the.text.md export header, as core).

## 150 exercises, answers, dates
- All 150 stems and answer keys re-checked against articles, chart
and each other; numbering continuous 1–150 (P1 1–10 … P8 113–150),
answers grouped by page 1–150 all present; levels/badges and
contents-page levels agree; cross-references (pagina 1–8) correct.
Arithmetic re-done: 98−10=88 (45), 9 songs (46), 30+15=45 (87),
chart 30/15 mln, 200 MINI's, 25 millionaires (83–86).
- Glosses are article-level: every glossed word occurs in its page's
article (P1 jaarwisseling/vuurwerkverbod/sterretjes/Nieuwjaarsduik;
P2 oliebol/poedersuiker/carbidschieten/melkbus/loterij; P3
conference/cabaretier/podium/eindstand/laatste uur; P4
finale/titelverdediger/veldrijden/kwartfinale/uitverkocht; P5
Mol/saboteren/hint/voornemen/volhouden; P6 ontheffing/boete/
bezuiniging/jaaroverzicht/kans; P7 word-of-week sterretjes).
- Weekdays verified TZ=Europe/Amsterdam date -d: 24 Dec Thu,
25 Dec Fri, 27 Dec Sun, 28 Dec Mon, 29 Dec Tue, 30 Dec Wed,
31 Dec Thu, 1 Jan Fri, 2 Jan Sat, 3 Jan Sun, 4 Jan Mon,
8 Jan Fri, 10 Jan Sun — all as printed. Golden sentences verbatim
from P1–P6 with correct page attributions and accurate English
translations.

## Visual (8 cards)
No overflow, overlap, footer intrusion or clipped text on any page.
P7 specifically: all eight golden-sentence translations fully
visible, last translation ("Starting small beats promising big.")
clear of the VOLGENDE WEEK / Next week (VOL.11) box below it — the
builder's round-1 cover defect is fixed. P8 answers end well above
the footer rule.

## Verdict
FINAL — one full independent round, zero findings. No source files
changed, no git operations, nothing published.
