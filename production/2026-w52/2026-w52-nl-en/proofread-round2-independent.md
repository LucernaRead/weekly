FINAL — W52 nl-en independent proofread round 2 (2026-12-14), zero findings.

Scope: SOP and proofreader brief read in full; edition WEEKLY-KIT,
SYNC-LOG and builder round 1 read; core-nl KIT read. Full visible text
read in reading order (2026-w52-nl-en.text.md, 1,427 lines, P1–P8);
all 150 answers rechecked against stems, articles and chart; all 8
cards viewed individually; mechanical gates re-run by this proofreader.
No files changed except this report; no insert/commit/push.

## Four SHA (recomputed, all match dispatch and KIT)
Core: text 0d6a19436e56e4ec1042705b0ae423cb1ae6df8e2c8864d61865f72c108c0e40
49,537 B; print bcfa72d20dd3d09723cecc3f84f6c3c2f420d36112d1c714bba4b4f0bd31ccbe
2,245,521 B; web fcbff0771a7318386887cf22a387ffd8977b57659f56061439651f5b42c8a507
833,579 B; ABSTRACT 93bce39772fb265a945aa330058d9385d1b5e5ea5c17c452d844e8fbaca93176
506 B.
Edition: text 38d2862b8b1694dbd7090a687e74a50b2bdabb28c5d7831f712dea765e65ded0
52,133 B; print ca5b16461d24d599c285889a050729c4507c9d607f0d3bfaf09d9cc10be89ad8
842,456 B; web 68c317e4268108274c4894fe5a774672eeab5b42a42bdce061d9f1fe0da417f0
502,772 B; ABSTRACT 6c077901a26b529b73731f561fed5e4dedd4b31bbbc136aa5ebe1bf0ddcb39d8
527 B.

## Dutch core freeze
Source diff core-nl vs edition (content12/34/56/7/8.py, bslib4.py):
every removed line contains Chinese explanation text, except the P1
strap line (furniture, replaced by the English strap); no added line
contains a CJK letter; svglib.py differs only in _D5_READER latin plus
the D2 trailing-space port. Dutch articles, stems, keys, captions and
TO-FILL markers are therefore byte-identical to the FINAL core, apart
from the sanctioned translation items below. freeze.py diff re-run:
added CJK 9, all U+3000 separators, no added CJK letters; added Latin
442 strings (the English explanation layer); edition text contains
0 CJK letters.

## English explanation layer
Read in full: glosses match the Dutch words glossed and those words
occur in the text; instructions match exercise types; band subs,
furniture, figure captions, golden-sentence translations and answer
notes are native English with no residual Chinese or other-language
explanation. Golden sentences (8) verified verbatim against P1–P6
articles (each occurs in its article and on P7). ABSTRACT is English,
single line, no ASCII double quote, facts (Glazen Huis to 24 Dec,
Top 2000 from 25 Dec 00:00, Jolene 98 to 10, Groningen–Feyenoord 6–5,
NK Thialf, Winter Efteling evening, fireworks ban, A2–B2, 150
exercises) all match the issue.

## TO-FILL
9 printed markers, verbatim from core, in the same places: T1×1 (P1),
T2×2 (P1 briefs, P6), T3×2 (P2, P7), T4 (P3), T5, T6, T7 (P4).
W51 promises as recorded in the core KIT are unchanged by this fan-out
(Top 2000 top 10 and MD16 results printed; full-list Dutch-song count
is T4; Belastingplan is T2; reader letters carried to VOL.10 with the
editor example disclosed on P7 in Dutch and English).

## Registry, P8 notes and keys
Registry dumped from scratch copies of both source trees: TOTAL 150,
numbering 1–150 continuous, pages 10/18/18/18/18/18/12/38, levels
A2 47 / B1 71 / B2 32, page and level identical to core 150/150.
Registry keydiff vs core is exactly [137, 138, 150]: 137 and 138 are
the sanctioned English translation keys; 150 is the sanctioned
English registry key for the writing task (coordinator-adjudicated,
not a defect). Stems 139/140 are English with Dutch keys frozen.
p8.py compare re-run: CLEAN, core noted set 150/150, edition noted
set 150/150, sets equal, missing=[], extra=0, printed
keydiff=[137, 138], adjudicated individually: 137 printed key is the
correct English translation of the Dutch stem; 138 printed key
(PSV are top with 38 points) is correct. Printed key 150 is the
model-text check mark in both core and edition.

## Answers 1–150
Every answer rechecked against its stem and the article/chart:
all correct, including arithmetic (98−10=88, 88+2=90, 2000−19=1981,
26 goals in the eight MD16 results), perfect/past/future forms
(39–42, 57–60, 76–79), ordinals (105–108), als-inversion
(109 wordt, 110 doneer, 111 zing), matching (25–28, 141–144),
translations (137–140) and the 92-word model text for 150 (within
the 80–100 word task). Answer notes agree with keys throughout.
Contents page, cross-references (pages 1–8), level badges and page
footers agree with the registry.

## Dates and weekdays
Verified with TZ=Europe/Amsterdam date -d: 7/14/21 Dec Mon, 12 Dec
Sat, 13/20/27 Dec Sun, 15 Dec Tue, 18 Dec Fri, 19/26 Dec Sat,
22 Dec Tue, 23 Dec Wed, 24/31 Dec Thu, 25 Dec Fri, 28 Dec Mon,
3 Jan Sun, 4 Jan Mon, 8 Jan Fri, 17 Jan Sun, 28 Feb 2027 Sun;
1 Jul 2025 Tue, 1 Aug 2026 Sat, 1 Nov Sun, 12 Nov Thu, 16 Nov Mon.
All printed weekday/date pairs agree.

## Geometry and cards
occlusion_audit.py re-run: selftest OK, 0 flags, NEW vs core 0.
boxtitle_check: 25 titles, 227 body lines, 0 DEFECT / 0 OBSERVE.
spill_sweep: 26 boxes, 0 SPILL, 63 OBSERVE (adjacent-column
candidates, visually confirmed not spills). All 8 cards viewed:
no overflow, overlap, truncation, footer intrusion or caption/photo
mismatch; P1 masthead strap and word-of-week English gloss fit on
one line clear of the section rule and the IN HET KORT box; P8 answer
block ends clear of the footer. Photos and credits as in core KIT.

## PDFs
Both PDFs 8 pages, 1462.5×2025 pt. pdftotext print and web are
byte-identical (50,810 B each, same SHA-256), text layer present.

Verdict: FINAL. Zero findings in this round.
