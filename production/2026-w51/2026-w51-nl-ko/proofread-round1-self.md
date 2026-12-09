# Self-proofread round 1 — 2026-w51-nl-ko

**Scope:** full read of the exported `2026-w51-nl-ko.text.md` (1,355 lines,
all 8 pages + Answers appendix 1–150) and visual check of all 8 rendered
cards (build-4 print PDF, 100 dpi PNGs). Date: 2026-12-09.

**Verdict: CLEAN — no new issues found.** This is a self-proofread only,
NOT a FINAL certification; an independent proofread round follows.

## What was checked

1. **Dutch body text (frozen from core):** headlines, article paragraphs,
   stems, options, keys, captions, credits — read in full; no Dutch
   typo, no dropped line, no wrong number spotted. Spot-verified against
   the article body: all 150 keys (see three-way check) — MCQ letters,
   numbers (incl. Q46 1981 = 2000−19, Q85 70 = 41+29, Q87 100 = 41+29+18+12),
   verb forms (Q57 won / Q58 maakte / Q59 scoorde / Q60 reed; Q39–42
   perfectum; Q105–107 zullen/zal; Q109–111 geldt/weet/kies je),
   true/false (Q61–64, Q80–82), matching (Q141–144), translations
   (Q133–140), writing model (98 words).
2. **Korean explanation layer:** glosses, notes, furniture, section
   instructions, answer notes — read in full. No Chinese character or
   kana left anywhere in the edition sources or text.md (only the two
   intentional fullwidth punctuation tokens `｜` in bridge prefix
   `설명｜` and `：` in Q105 note `wij + zullen：zullen horen`, both
   carried over from core's own punctuation style). No wrong Korean
   spotted: Q137/Q138 translation keys are correct Dutch→Korean;
   Q139/Q140 keys are correct Korean→Dutch; Wijnand = 바인란트
   (Fix 2 verified in the P5 article and Q146 note); the P6 gloss
   shortenings (신분증 의무, 헬멧 의무) and the P1 title (이번 주 숫자)
   are faithful.
3. **Cards P1–P8 viewed:** no overflow, overlap, truncation, orphan,
   wrong image, or footer intrusion. P1 numbers-box title now fits
   inside its box (Fix 3 verified visually); P2 WIST JE DAT? spill line
   visible just below its box edge (inherited item, see below);
   P4 `SPEELRONDE 16: NOG ONBEKEND` title tight to its box edge
   (inherited item); P7 attribution lines inside columns, tight to
   quotes; P7 col3 vs golden-sentences gap clean; P8 photo placed;
   P8 answers end with Q150 `150. ✓ 모범 답안은 이 페이지 H란에
   있습니다(98단어)` with a clean gap above the footer.
4. **Furniture:** footer `De Lucerna　네덜란드어 주간지 VOL.8　본문은
   네덜란드어　해설은 한국어` on all pages; page lines `제 {n}면 / 총 8면`
   correct on all pages; band titles (톱 기사/생활/문화/체육/청년/심층
   읽기/언어) correct; section instructions in Korean; answer notes
   in Korean with Dutch keys intact.

## Findings

- **New issues: none.**
- **Inherited observations (not defects, no fix in-map):**
  - P2 SPILL (`'lijnnummers IC, ICD en S.'` BELOW +7.77 px) and P4
    boxtitle OBSERVE (`SPEELRONDE 16: NOG ONBEKEND` +40.5 px) — both
    identical in core-nl, already adjudicated non-blocking by the
    coordinator. Reproduced faithfully; see FIX-LOG.md.
  - Q22 answer note «지역 대중교통 임금은 2년에 9.5% 오른다» is a
    faithful translation of the core's own note «地区公交工资两年涨
    9.5%»; the article text (loonakkoord for the NS cleaners) is
    unchanged from core. Flagged for the independent proofreader.
  - Q46 `1981` and Q59 `scoorde` are derived answers (arithmetic /
    conjugation), not printed verbatim in the article body — same as
    core/nl-ja. Not defects.

## Gates (final build 4, 2026-12-09)

- run.py: 0 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE warnings; TOTAL 150.
- freeze baseline 8/8 byte-identical; core SVGs unchanged.
- freeze diff rc=0; added CJK 3660 chars, all ⊆ map, all Hangul.
- p8 extract 150/150; compare CLEAN, keydiff=[137, 138].
- occlusion 0 flags (selftest OK); boxtitle 0 DEFECT, 1 OBSERVE (inherited);
  spill 1 SPILL (inherited), 146 OBSERVE.
- Three-way key check: (a) 147/150 vs core (diffs Q137/Q138/Q150 only);
  (b) 149/150 vs printed keys (only Q150 ✓ by design); (c) 89 attested +
  58 letter keys OK + 1 design note; missing Q46/Q59 only (derived).
- P8 last content baseline y_svg 2551.30 ≤ 2560; min font 10.125 pt.
- D2 eaten-space scan: 0 eaten (print and web identical).
- pdftotext print vs web: 54,564 B each, byte-identical.
