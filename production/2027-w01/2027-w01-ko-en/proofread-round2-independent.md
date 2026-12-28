FINAL

# Independent proofread round 2 — 2027-w01-ko-en (VOL.11, Korean core × English explanations)

2026-12-28. Independent full round (fresh, sceptical pass) per
`hidden_files/w01/brief-proofreader.md` and SOP
`/home/hatch/workspace/weekly-direct/SOP.md` (read in full). Object:
`production/2027-w01/2027-w01-ko-en/`, fan-out of core-ko round-3
independent FINAL (core text
`18286ecc5904a2b7f6edbe825c0f2ff114c18d8870d73f722b91c210ac00362b`,
recomputed in `core-ko/` and matched). No files changed except this
report; no publish, no git. Rebuild run only in scratch copy
(`scratch-proof-ko-en/build/`, OUT/ED/BASE repointed to scratch).

## Verdict basis — zero findings

### Four SHA recomputed (match dispatch and KIT exactly)
- text.md 40,241 B `f18404d6b835faa551e4cc49b5fecfccad9784b449a2ce680f4b384c18a355b7`
- print PDF 658,642 B `12ad655cba541a1d07bdb4079902a457cd29640635c30d30f65ddf09b959b56c`
- web PDF 1,204,745 B `2f357b632b2ccbd321db965b11c18b3eb25c81fda9f2590f277d299f15a2715a`
- ABSTRACT.txt 438 B `b5b9121b59b73e2ebd89f8eef68e48232ae99c1bc9c8421cdf671b8d6b1e7309`
  (English, single line, no ASCII double quotes; carries VOL.11,
  Korean, A2–B2, 150 exercises, real topics, search phrase.)

### Full text read (all 8 pages, text.md + pdftotext + cards)
- Korean core read page by page: spelling, particles, spacing,
  punctuation, repeated words, truncated sentences — none found.
  Headline/contents/cross-references (2면–8면), level badges
  (P1 A2, P2 A2, P3 A2→B1, P4–P5 B1, P6 B2, P7 A2/B1/B2, P8 mixed),
  pairing badge `Korean text　English explanations`, page lines
  `Page n of 8`, VOL.11 furniture all consistent.
- English explanation layer read in full (glosses, band/box glosses,
  Note boxes, And-you prompts, clinic/pattern/letter notes, P7 quote
  translations, answer notes, ABSTRACT): no mistranslation, no
  residual Chinese explanation (Han ideographs 0, U+FFFD 0, leakage
  scan 译注/VOL.10/2026-w53/ko-zh-cn/TODO/FIXME/SOP/proofread/
  occlusion/core-ko all 0), romanisation consistent
  (Hongcheon/Pyeongchang/Hwacheon/Gwanghwamun/Cheonggyecheon/
  Seollal/Sohan/Daehan/Golden Disc/jeongsi). Glossed words all occur
  in the body (`check_core.py`/`check_gloss.py` gloss fails 0).
- P7 eight verbatim lines checked against their source pages
  (check_core 8/8 verbatim; English translations accurate); error
  clinic and `-기 전에` pattern notes correct; editor's-example
  letter disclosed in Korean and English, carried to VOL.12.

### All 150 answers recomputed against stems/articles/chart
- Numbering continuous 1–150 (10/18/18/18/18/18/12/38; A2 50 /
  B1 73 / B2 27), every key re-derived: P1 dates/prices/quiz B-C-A-B;
  P2 Sohan/lights/Seollal/four-day break/matching b-d-c-a; P3 Golden
  Disc dates, Hanoi, 22/11/8/41/3/6, matching c-d-b-a; P4 KBL and
  V-League matchups, past-tense rewrites 열렸어요/모였어요/늦어졌어요/
  마감됐어요, matching b-d-c-a; P5 jeongsi Jan 4–7, three choices,
  Samsung noon Jan 5, LG 01:00 Jan 6, CLOiD, sentence building;
  P6 chart 4.58/3.77/2.5/1.25, gap 0.81 points, prepay Jan 16–Feb 1,
  saving 519,740−495,950=23,790 won, true/false 틀리다/맞다/맞다/틀리다;
  P7 -에/-부터/-까지/-회/-팀 (Q110 A unique); P8 timeline/general/
  reading/sentence-building/translation/matching b-c-d-a/dialogue.
  Q137–139 KO→EN English keys correct; Q140 EN→KO key
  축제는 금요일부터 일요일까지예요 correct (direction change as
  flagged in KIT, parallel to W53 ko-en). Writing model 154 chars
  excluding spaces, inside the printed 150–200 range; Q150 prints
  `150. ✓ …` by design. No wrong, ambiguous, or duplicate-correct key.

### Facts and dates re-verified from fresh sources (not KIT)
- Weekdays `date -d` Asia/Seoul: Jan 3 Sun, 4 Mon … 10 Sun, Jan 15
  Fri, 16 Sat, 20 Wed, 24 Sun, 31 Sun, Feb 1 Mon, 5 Fri, 6 Sat,
  7 Sun, 9 Tue — all printed weekdays correct.
- Ice festivals: Hongcheon Jan 8–24, Pyeongchang Jan 8–Feb 9
  (postponed from Jan 1, river unfrozen), Hwacheon Jan 9–31,
  Hwacheon ice fishing 25,000 won with 15,000 won voucher,
  Hongcheon 20,000 won — corroborated by fresh web search
  2026-12-28.
- 41st Golden Disc: Jan 9–10, 20:00 KST / 18:00 Hanoi, Vietnam
  Exposition Center outdoor stage, first time in Vietnam, hosts
  Sung Si-kyung and Moon Ga-young, 22 acts (11 per night; ZEROBASEONE
  and CORTIS day 1, IVE/Hwasa/Jay Park day 2), popularity vote closed
  Jan 3 23:30 — corroborated.
- Sohan Jan 5 23:10, Daehan Jan 20, Seollal Feb 7 (Sun) with
  Feb 6–9 break and Feb 9 substitute holiday — corroborated
  (KASI calendar data as cited in trend-ko).
- Car-tax prepay: 5% × 334/365 ≈ 4.58% (Jan), 3.77% (Mar), 2.50%
  (Jun), 1.25% (Sep); Jan 16–Feb 1 window (Jan 31 Sunday) —
  corroborated against the statutory formula.
- Remaining facts (jeongsi Jan 4–7 / three choices / results by
  Feb 5; Samsung Jan 5 noon, LG Jan 6 01:00, CES Jan 6–9 local;
  KBL/V-League fixtures; light festivals ending Jan 10 / Jan 31;
  weather outlook 40/40/20; year-end tax service Jan 15) match
  trend-ko.md sources; future results are TO-FILL, not asserted.

### Visual check, 8/8 cards
No overflow, overlap, truncation, footer intrusion, tofu, or wrong
image. Six printed images match captions and credits (P1 MODIS
Feb 2017 public domain; P2 DDP CC0; P3 concert CC0; P4 Siena
basketball 2004 public domain; P7 Montreal Victoria Rink 1893
public domain; P8 Yongpyong ski slope Mar 2013 CC0), each labelled
자료 사진. TO-FILL markers sit in flow. CJK↔Latin boundaries intact
(`(DDP)의`, `KBL 경기`, `CES는`, `LG전자`, `25,000원`).

### Mechanical gates re-run by proofreader (scratch outputs)
- Scratch rebuild `run.py`: rc 0, zero warnings, TOTAL 150;
  rebuilt 8 SVGs byte-identical to the edition `svg/`.
- `occlusion_audit.py svg/ --core core-ko/svg`: 0 flags, NEW vs core 0
  (selftest fired).
- `boxtitle_check.py`: 97 titles, 1079 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal.
- `spill_sweep.py`: 53 boxes, 0 SPILL (403 OBSERVE, non-spill).
- `p8.py compare` vs core: CLEAN, 150/150 noted, missing=[],
  extra=0, keydiff=[137, 138, 139] (the sanctioned translation keys).
- `freeze.py diff` vs core: added CJK = 5 chars, all P7 Korean words
  quoted inside English clinic/pattern notes (날/에/기/팀/전) —
  legitimate; removed CJK is the Chinese explanation layer.
- `check_core.py` / `check_gloss.py`: gloss fails 0, P7 quotes 8/8
  verbatim, orphan 0, dates verified.
- pdftotext print = web byte-identical, 50,386 B (>0); both PDFs
  8 pages, 1462.5×2025 pt. pdffonts: Newsreader, Noto Serif/Sans
  CJK KR, UnifrakturMaguntia only — KR face, no SC face, no tofu.

### TO-FILL and promises
- 11 TO-FILL markers / 10 items, exactly the KIT list (P2 Inje
  2027-01-04, P5 Samsung 01-05, P5 LG 01-06, P2 forecast 01-08,
  P3 broadcast channel and stage order 01-09, P2+P6 Seollal trains
  01-10 ×2, P3 winners 01-10, P4 KBL and V-League 01-10).
- W53 promise (reader letters / best page-8 writing): disclosed on
  P3 and P7 in Korean and English, editor's example printed, carried
  to VOL.12; no fabricated letter. Next-issue preview (VOL.12)
  printed on P7.

## Findings
None. This is a full independent round with zero problems.
