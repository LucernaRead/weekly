FINAL — W52 ja-en (target Japanese, reader English), VOL.9, independent proofread round 3 (fresh full round after fixes, sceptical view). Zero problems found in this complete round.

Scope read in full: SOP (/home/hatch/workspace/weekly-direct/SOP.md), generic proofreader brief, this edition (KIT/FIX-LOG/prior reports treated as untrusted and re-verified item by item), core-ja (Japanese + Simplified Chinese explanations), W51 ja-en KIT as furniture reference. Read-only except this report; no source edit, no insert/commit/push.

## Four SHA recomputed (match dispatch and KIT fix section)
- text 2026-w52-ja-en.text.md 38,468 B `0d469708bbf3c8b82709473032b711dc15667ee51727d51206fd8a82c95f3acd`
- print Lucerna-VOL9-JA-EN.pdf 702,898 B `68ee8c9c1747be1f9e0b284e1e4306bdf99313d3bd258273b01ec1cba6eae8a1`
- web Lucerna-VOL9-JA-EN-web.pdf 1,347,028 B `47cceb6186e2f20852de721604b63ee951ea7ca573f7262e84ac0667873e0cd1`
- ABSTRACT.txt 307 B `881f7fe4fed0c0f7b3859fba28516bfebff7f96a7e9b2c56bfc8ac8a56a9d44a`
- Core-ja four SHA also recomputed and match dispatch (text 38,325 B 2350bdcd…; print 916,947 B 26867896…; web 1,732,763 B 74f12d2b…; ABSTRACT 357 B 6552c768…).

## Prior defects independently confirmed fixed
1. P1 trend-box footer now reads "Sources and dates in each article; figures not exact." (core: 来源与日期见各篇文章，非精确统计), wrapping to two lines inside the cream box on the P1 card, no overflow.
2. P8 answer note 96 now reads "4,144 rises known through April 2027" (までに bounds the rises, not the knowing; core: 2027年到4月已知涨价4,144个品目).

## Japanese frozen
- text.md diff vs core: every differing line is explanation-layer only; Japanese body, headlines, exercises, options identical.
- Source-literal alignment (content12/34/56/7/8, equal literal counts per file): all differences are Chinese-explanation → English; no Japanese string altered.
- 150 exercises, A2 48 / B1 75 / B2 27, per page 10/18/18/18/18/18/12/38; answer keys identical to core except translation keys 137–140 (English, expected); Q31 key A = 42 (21 red + 21 white, 2 specials extra) verified.
- TO-FILL = 5, verbatim Japanese bridges (P1 M-1 champion, P3 Kohaku song list, P4 skating champions, P4 ekiden winners, P4 Emperor's Cup results). Kohaku red 21 + white 21 + 2 special acts as in core.
- Arithmetic rechecked: 45,473/218,570 = 20.8%; 45,473/17,076 ≈ 2.7; 21+21 = 42.
- Dates/weekdays verified with date -d (Asia/Tokyo): 20 Sun, 21 Mon, 22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon, 31 Thu, 1 Jan Fri, 2 Jan Sat, 3 Jan Sun — all pairings in text, calendar, chronicle Q113–120 correct.

## English layer checked item by item against core Chinese + Japanese
- All glosses, band subtitles, box titles, instructions, Your-turn prompts, error-clinic lines, pattern line, editor's-example disclosure, 8 golden phrases with page refs, and all 150 answer notes read against the core layer.
- Modality/range: by 27 December (までに), please do … by …, lights until 25 Dec (25日まで/で終わります), over 30 million (超えた), over 20,000, about 570,000 lights / about 200 trees / About 560 million cards (約), 7 first-time acts (初めて), first in line for 2027 Worlds (優先して選ばれます), 42 acts with 2 specials extra (另计) — all faithful, no weakening or strengthening.
- Deadline semantics, first-time vs order, tense (went on sale Mar 2024, opened 24 July, won Olympic gold in February, card issuing fell, Nationals start 24 December), same-string mappings consistent across notes/glosses (divergent renderings only where role differs: answer note vs translation key, both faithful).
- Number formats: ¥10 million = 1,000万円, ¥19.38 billion = 193.8億円, 13.28 million admissions = 1,328万人, 560 million = 5.6億, ¥85 — correct.
- No Simplified Chinese explanation residue (品目 hits are the Japanese word itself); glossed words all occur in the body.
- ABSTRACT: English, single line, no ASCII double quotes, names Lucerna Japanese Weekly VOL.9, A2–B2, 150 exercises, and this issue's real topics only.
- KIT is this edition's own (ja-en VOL.9, contents/TO-FILL/furniture match the edition; superseding post-fix SHA recorded).

## Mechanical gates re-run by this proofreader
- occlusion_audit (selftest OK): 0 flags, NEW vs core 0.
- boxtitle_check: 35 titles, 442 body lines, 0 DEFECT.
- p8.py compare: CLEAN, 150/150 noted both sides, keydiff [137, 138, 139, 140].
- freeze diff vs core: added CJK 14 (Japanese core vocabulary quoted inside English notes + 2 ideographic furniture spaces; adjudicated, no new target content), added Latin 401.
- Scratch rebuild (copy in scratch, run.py never in edition dir): TOTAL 150, zero warnings, all 8 SVGs byte-identical to shipped.
- pdftotext print = web byte-identical; 8 pages both.
- pdffonts print + web: Noto Sans/Serif CJK JP + Newsreader + UnifrakturMaguntia only, no SC face.
- ja-core-checks: golden PHRASE = 1 each (8/8), kinsoku [], TO-FILL 5, VOL.9 = 10, VOL.8 = 0.
- CJK↔Latin junctions (PyMuPDF span gaps): negative gaps are core-inherited Japanese-punctuation advance overlaps, worst items identical to core; no new English-layer junction defect.
- All 8 cards viewed full-size: no overflow, overlap, footer intrusion; images match captions and CC0 credits (microphone, osechi, Kiyomizu-dera, Tokyo Tower); P1 footer wraps inside its box; P8 note 96 correct in situ.

Verdict: FINAL. Scratch cleaned after reporting.
