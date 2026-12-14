# Proofread round 1 (self) — 2026-w52-nl-de

Builder self-proofread, 2026-12-14. NOT FINAL — independent
proofreading still required; this round does not certify the edition.

## Scope executed
- SOP (weekly-direct/SOP.md), fan-out brief, trend-nl, core-nl KIT and
W51 nl-de KIT read in full before building.
- Core four SHA recomputed and matched dispatch/KIT exactly; core
round-3 verdict FINAL, zero findings.
- All 8 cards viewed full-page; all German explanation text read in
source and on cards; registry notes checked (150/150 present, no
Han characters); dates/weekdays verified with
`TZ=Europe/Amsterdam date -d` (21 Mon, 24 Thu, 25 Fri, 26 Sat,
27 Sun, 28 Mon, 31 Thu; 7/14 Mon, 15 Tue — all match print).
- Answers: p8.py compare CLEAN, keydiff exactly [137, 138]
(translation keys re-aimed at German); all other printed keys
identical to core. Arithmetic notes recomputed (98−10=88,
2000−19=1981, 88+2=90).

## Findings found and fixed in this round
1. P1-headline FLOW OVERFLOW (German bridge/box longer than Chinese):
shortened bridge and box parentheticals; flow ends y=1465/1828,
zero warnings.
2. Occlusion 4 flags: P1 word-of-week German gloss spilled into the
IN HET KORT box (COVER/TEXTX), P7 letters box crossed the
golden-sentences rule (LINEX). Shortened P1 gloss and P7 col3
German; occlusion now 0 flags, P7 col3 ends 1918.5 < 1937.
3. Boxtitle 1 DEFECT: P2 box title over box edge (+26 px). Title
shortened to W51 wording `Merksatz`; boxtitle 0 DEFECT/0 OBSERVE.
4. German wording: translation key 137 / P7 quote gloss / ABSTRACT
sentence made idiomatic (`Die Niederlande hören zu Weihnachten
Radio.`); note 131 `gourmett sie` replaced; ABSTRACT `die NK
Eisschnelllauf` corrected to `die niederländische
Eisschnelllauf-Meisterschaft`; `finales` gloss `(Endspiele)`;
`streamen` gloss no longer tautological.

## Retained, with reason
- P6 chart caption second line and vuurwerk box last line sit just
below their cream boxes: identical geometry in the FINAL core
(chart content to 715.7 vs box end 692 in both), no overlap with
photo or other text; spill_sweep reports OBSERVE only, 0 SPILL.
Dutch core geometry not changed in a fan-out.
- `film = Film`, `café = Café`, `winterzonnewende =
Wintersonnenwende`: transparent cognates for German readers.
- `— PAGINA n —` separators and `Pagina N` quote refs kept Dutch
(target-language label, W51 nl-de precedent).

## Gates (final build)
- run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE
TOO WIDE; levels A2 47 / B1 71 / B2 32; pages 10/18/18/18/18/18/
12/38; model essay 92 words.
- freeze baseline 8/8 core SVGs byte-identical; freeze diff: added
CJK only U+3000 furniture spaces (13), zero Han characters in
edition SVG text (only TO-FILL brackets remain).
- p8 compare CLEAN 150/150 noted both, keydiff [137, 138].
- occlusion_audit 0 flags (selftest OK); boxtitle 0 DEFECT;
spill_sweep 0 SPILL (69 OBSERVE).
- TO-FILL 9 printed markers verbatim: T1 P1; T2 P1+P6; T3 P2+P7;
T4 P3; T5, T6, T7 P4.
