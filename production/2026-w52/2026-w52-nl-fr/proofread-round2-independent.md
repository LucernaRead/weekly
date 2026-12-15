# FINAL — independent proofread round 2, 2026-w52-nl-fr

Verdict: **FINAL** (one complete independent round, zero findings).
Dutch target × French reader, VOL.9, week of 21–27 December 2026.
Read-only proofread: no file other than this report was changed;
no insert/commit/push.

## Scope completed
- SOP and the W52 proofreader brief read in full; WEEKLY-KIT.md,
SYNC-LOG.md and builder self-proofread round 1 read.
- Rendered edition checked on the finished product: all 8 cards
viewed full-page, `.text.md` read in full, all 150 answers
rechecked one by one against stems, articles and chart
(including 98−10=88, 88+2=90, 2000−19=1981, standings
38/35/33, 26 goals in 8 matches, 7 h 41 daylight).
Answer numbering in the corrigé is exactly 1–150 continuous;
model essay recounts to 92 words.
- French explanation layer checked against the Dutch examples:
fully French, native wording, no Dutch explanation residue
(Dutch remains only as target-language core text, quoted
examples, `— PAGINA n —` separators, `Pagina n` refs and
`Tekstmodel:` — W51 nl-fr furniture precedent). No French
gloss mistranslates its Dutch example or contradicts a
correction. Deadline/duration semantics verified:
`jusqu'au 3 jan.` (tot en met 3 januari), `dès 16 h`
(vanaf 16:00), `depuis le 1er août` (sinds 1 augustus),
`pas de billet le 31 déc.`, `fermés à 19 h` for the
24 December closing time, `en vente dès 12 ans` for the
F1 purchase age in Q90. Translation items re-aimed
correctly: 137/138 Dutch stem → French key, 139/140
French stem → Dutch key, keys correct.
- Dates/weekdays verified with `date -d` in Europe/Amsterdam:
2026-12-14 Monday, 12-15 Tuesday, 12-20 Sunday,
12-21 Monday, 12-23 Wednesday, 12-24 Thursday,
12-25 Friday, 12-26 Saturday, 12-27 Sunday,
12-28 Monday, 2027-01-04 Monday — all match print
(Dutch and French layers).

## Mechanical gates (rerun independently)
- Four SHAs recomputed, all match dispatch/KIT:
text `e281219f06f110950b0a8cab70f7f8e7e8c438b527e65a14b024a5622a108112`
50,716 B; print
`b022da4fc99c9c69beef6929ba82743122a6a18c923da54667ff41003cd6d475`
1,323,222 B; web
`d9a9055071844eeddc132f6f93929a95e6b43521f584ff7dfac0b4e86e22cc34`
526,193 B; ABSTRACT
`fde606862f8f7a3051379445e1530ec2210d255bb361be000e6e9255ecef5028`
412 B. Core four SHAs also recomputed and match dispatch.
- freeze diff (core-nl svg → edition svg): added CJK = 0 on
every page; remaining Han in the edition text is only
荷兰语周报 ×9 (masthead + 8 footers; 45 Han chars total)
plus the TO-FILL brackets. Dutch core frozen.
- TO-FILL: 9 printed markers, byte-identical blocks to core
(T1×1, T2×2, T3×2, T4, T5, T6, T7), nothing invented.
- p8 compare: CLEAN, 150/150 noted both sides, note-set
equal, keydiff exactly [137, 138].
- occlusion_audit: selftest OK, 0 flags.
- boxtitle_check: 25 titles, 231 body lines, 0 DEFECT,
0 OBSERVE, 0 marginal.
- pdftotext print == web byte-identical, 51,829 B each;
both PDFs 8 pages, 1462.5×2025 pts, text layer present.
- ABSTRACT: French, single line, no ASCII double quote;
topics (Glazen Huis 24 Dec, Top 2000 midnight 25 Dec,
Jolene 10th, gourmetten, Eredivisie MD16, Thialf,
Efteling evening, fireworks ban) all in the issue;
A2–B2 and 150 exercises stated.
- CJK↔Latin junctions (it-ja lesson): masthead
荷兰语周报 node ends before VOL.9 with positive gap;
footer De Lucerna / fullwidth-space + 荷兰语周报 / VOL.9
nodes are sequential with positive gaps, no ink overlap;
TO-FILL brackets stand clear of Latin text.
Two tight spots pixel-checked and cleared: P1 word-of-week
French gloss second line (baseline y=1871.85, cream box
top y=1874, descenders enter the cream ground but ink is
fully visible, no title collision) and P8 matching option
a. (ink ends x≈1437, model-essay line starts x≈1441,
~3 px clear; option b. clears the photo edge). No
negative gap, no covered ink.
- Print PDF 1.32 MB > 1 MB is the same class as core print
2.25 MB; print does not enter the repo — not a finding
(thin-bundle size to be measured at publish time).

## Cards
P1–P8 viewed: no overflow, overlap, footer intrusion,
clipped option, or caption/photo mismatch; French layer
visually separated; TO-FILL brackets visible at all
9 positions; chart bars/labels on P6 match the text
(Jolene 98→10 +88, Avond 8→6 +2, Black 6→5 +1,
Roller Coaster 5→7 −2).

Zero findings in a complete round: **FINAL**.
