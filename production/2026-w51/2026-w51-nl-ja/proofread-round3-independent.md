# Independent proofread round 3 — 2026-w51-nl-ja

**Edition:** `2026-w51-nl-ja` (target nl, reader ja, VOL.8, 2026-12-14–2026-12-20).
**Build:** 6 (FIX2 build; R2's 2 kinsoku issues fixed in-map, core-nl untouched).
**Date:** 2026-12-09. **Proofreader:** independent round 3 (own scratch, own
scripts, all gates re-run from scratch — builder's/FIX2's numbers not trusted).
**Scratch:** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-ja-r3-dec08/`
**Core:** core-nl round-3 FINAL, untouched (core `*.py` mtimes still 2026-12-07;
freeze baseline 8/8 below is the hash proof).

## SHA verification (all four match the task spec)

| file | bytes | sha256 | verdict |
|---|---|---|---|
| `2026-w51-nl-ja.text.md` | 57,026 | `184240940765fd2a33decad212e472764e00551c942ec085e7adf906d8b678a5` | match |
| `Lucerna-VOL8.pdf` (print) | 26,259,515 | `028fbb6efdcc686fc35d3bce05fa20a82e32876eab868b1e552d9736a11696fb` | match |
| `Lucerna-VOL8.web.pdf` (web) | 2,024,389 | `0ffac5da666b792b576559e8260f10ef56409f5612cf48904c358c7680707f38` | match |
| `ABSTRACT.txt` | 540 | `23cecac2ed4592a5360ec0b43bffc2e6cf8215ffe40a8f852fdf4d74f276eadb` | match |

## FIX2 verification (R2 Issues 1–2) — both fixed, visually confirmed

### Fix 1 — P8 Q62 note now one line, no line starts with 、
- **SVG dump (own):** `svg/p8-toets.svg`, col 2, single baseline y=2055.92:
  `62. Niet waar — ` + `不正解：フェイエノールトは` + `0−1` + `で負けた`;
  Q63 directly below at y=2085.58 (the core's Q63 position). No second line.
- **2× crop** `scratch-proof-nl-ja-r3-dec08/crop-p8-q62-r3-2x.png`: the note
  reads on one line, `62. Niet waar — 不正解：フェイエノールトは0−1で負けた`.
- Fact: P4 article "Feyenoord verloor verrassend met 1–0 bij hekkensluiter
  Willem II" — the shortened note ("lost 0–1") is correct; "not won" is
  carried by `Niet waar` + "lost 0–1". ✓

### Fix 2 — P5 "ZO DOE JE MEE" item 3, no line ends with （
- **SVG dump (own):** `svg/p5-jongeren.svg`, col 3:
  line 1 y=565.84 `3. Deel je Wrapped op sociale media`;
  line 2 y=620.40 `（` + `SNS` + `で年間まとめをシェアしよう）`.
  No line ends with （; no line starts with closing punctuation.
- **2× crop** `scratch-proof-nl-ja-r3-dec08/crop-p5-item3-r3-2x.png`: stem on
  line 1, whole parenthetical on line 2, inside the box, gloss box below
  with the designed 12 px gap. ✓

## Kinsoku sweep (own run, R2's method verbatim)

- Script: `kinsoku_r2.py` (copied from R2's scratch, unmodified) — every
  `<text>` node grouped by (page, column, rounded baseline y); columns by the
  real starts 88.0 / 538.5 / 989.0 / 1439.5; flags any line starting with a
  closing punctuation (。、，, etc.) or ending with an opening bracket
  (（ ([ { 「『 etc.).
- **Total visual lines: 1,683. Violations: 0.** (Build 5: 1,684 lines, 2
  violations — the count drops by 1 exactly as FIX2 predicts: Q62 2 lines → 1;
  P5 item 3 stays 2 lines.)
- Short tails of normal kana/kanji are not violations; line-start （ (P5 item 4)
  is explicitly not a violation.

## Gates re-run (all independent, this round)

| gate | result |
|---|---|
| `run.py` (scratch copy of the edition dir, assets copied in; edition dir untouched) | **rc=0, 0 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE**; TOTAL **150** (A2 47 / B1 71 / B2 32; per page 10/18/18/18/18/18/12/38); regenerated SVGs **8/8 byte-identical** to shipped SVGs |
| `freeze.py baseline` (core rebuild) | **8/8 SVGs byte-identical**, rc=0 (core p1 hash `27735b43…`, the FIX2-method value; core integrity re-hash clean) |
| `freeze.py diff --strict-cjk` | rc=1 (EXPECTED, see below); added CJK **3,303** (build 5: 3,316; −13 = the dropped Q62 note characters); added Latin **61** |
| `p8.py extract` | noted set **150/150** |
| `p8.py compare` vs core | **CLEAN**, missing=[] extra_count=0 uncertain=[], keydiff=**[137, 138]** (expected) |
| `occlusion_audit.py` (real run, selftest first) | selftest OK (all 6 planted classes fired); **0 flags** |
| `boxtitle_check.py` | 25 titles, 349 body lines, **0 DEFECT, 1 OBSERVE** (P4 `SPEELRONDE 16: NOG ONBEKEND` +40.5 px — inherited, see below) |
| `spill_sweep.py` (edition) | 26 boxes, 96 candidates, **1 SPILL, 95 OBSERVE** — the P2 SPILL only |
| core `spill_sweep.py` (own re-run) | 26 boxes, 91 candidates, **1 SPILL, 90 OBSERVE** — identical SPILL (same text/box/+7.77 px) |
| `pdftotext` print vs web | **55,812 B each, byte-identical** |
| P8 true last-line baseline | SVG max answer y **2551.30** (`38. stembus — stembus =`); print-PDF last answer span baseline y=**1913.48 pt**, footer baseline y=**1968.0 pt** — gap **54.5 pt**; P8 min font **10.12 pt** (floor 9.75) |
| D2 re-test | **0** occurrences of `Lucernaオランダ語` / `minimumleeftijd最低年齢` / `CULTUUR文化` in the print text layer; boundary strings (`de minimumleeftijd 最低年齢`, `137. ブマは12月17日の期限に間に合わない。`) present with the space |

## Freeze-diff adjudication verified independently (not trusted from builder/FIX2)

- **(a) Added CJK ⊆ map:** all 334 distinct added CJK chars (3,303 total) occur
  in the 265-pair map's Japanese values — **0 outside**. (`freeze_verify_r2.py`)
- **(b) Added Latin ⊆ core ∪ map:** all 61 added Latin strings have every word in
  core words or the map — **0 unexplained**. `DJ`/`SNS` are map-sanctioned loanwords.
- **(c') Dutch-word multiset preserved:** core 6,035 Latin-word tokens → edition
  6,009; only **12 words** changed counts, all map-explained (`LUCERNA`/`DUTCH`/
  `WEEKLY` 8→0 = masthead furniture replaced by Japanese; `Barend`/`Bruno`/`Lisa`/
  `Mars`/`Nellie`/`Wijnand` drop = names rendered in katakana in Japanese notes;
  `II` 6→8 and `DJ`/`SNS` 0→1 = map Japanese notes). **0 unexplained.**
  (Node-level removed strings on pure-Dutch lines are wrap fragments only —
  same class as R2's finding, unchanged in character.)
- **No leftover Chinese:** same check as R2 (map values except 体/化/育/青 =
  band titles 体育/文化/青年, identical in Chinese and Japanese, left as-is).

## Key checks (own re-run, token-aware)

- **Key-in-article** (`key_in_article_r2.py`, R2's script, re-run on build-6
  text.md): 150 registry keys parsed; of the 64 article-derived keys,
  **58 token-attested** and **6 derived-and-verified** (Q39–Q42 perfectum forms
  from article past tenses, Q46 arithmetic 2000−19=1981, Q59 `scoorde` by
  conjugation from stem `(scoren)`). **0 unexplained.**
- Registry-vs-core 147/150 (diffs only Q137/Q138/Q150) and registry-vs-print
  149/150 (only Q150, registry `（自由課題、モデル文は下記）` vs print `✓` —
  design, same as pt-ja/en-ja) are consistent with the builder's/FIX2's
  numbers and with the p8 compare CLEAN result; the p8 compare is the
  authoritative gate and it is CLEAN.
- Model essay counted **98 words** (task 80–100).

## Adjudicated items — verified, not re-litigated

1. **P2 SPILL — adjudication CONFIRMED, not overturned.** 2× crop
   `scratch-proof-nl-ja-r3-dec08/crop-p2-spill-r3-2x.png`: the line
   `lijnnummers IC, ICD en S.` sits below the cream box bottom (1099.8) at
   y=1107.5 on plain white paper, with a clear gap to the next box
   (`EN JIJ?`, top 1125.8). It overlaps NO content. The adjudication stands;
   the spill remains a non-blocking inherited core item (identical spill in
   core-nl, verified by my own core spill re-run).
2. **freeze `--strict-cjk` rc=1 — EXPECTED, accepted.** See verification above.
3. **p8 keydiff=[137, 138] — EXPECTED, accepted.** Reader-language translation keys.
4. **Inherited items — confirmed present as described, not defects:**
   P4 boxtitle OBSERVE +40.5 px (title visibly runs past the box edge on the P4
   card, no overlap); P8 short tails Q134 `所`, Q136 `的語`, Q98 `＋目的語`,
   Q140 `の動詞` — same Qs as core (mirror-core layout; not kinsoku
   violations, confirmed by the 0-violation sweep); 5 TO-FILL items present
   verbatim as previews (Top 2000 top 10 + full list, Senate tax vote,
   round-16 results, reader mail + best P8 essay — all deferred to VOL.9 per
   core KIT §8); P6 gloss size-19 one-off deviation fits (gloss box clean,
   4 lines on P6 card).
5. **Q150 registry-vs-print — by design.** Registry key
   `（自由課題、モデル文は下記）` vs printed `✓` (`150. ✓ モデル文は本ページ H 欄（98 語）`
   in the print text layer).

## Full proofread (read of all 1,355 lines + all 8 cards)

- **All 150 answers re-verified against stems/articles** while reading
  (every MC option letter, Waar/Niet-waar truth value, number, and translation
  re-derived from the article text; key-in-article re-run above: 0 unexplained).
- **Dates/weekdays** checked with `date -d` (Europe/Amsterdam): Dec 14 Mon, 15 Tue,
  16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 24 Thu; Jan 3 Sun, Jan 4 Mon, Jan 15 Fri,
  Feb 28 Sun; Dec 7 Mon, 12 Sat, 13 Sun, 1 Tue, 2 Wed, 4 Fri, 6 Sun, 8 Tue;
  Nov 20 Fri, 23 Mon, 30 Mon; Dec 25 Fri, 30 Wed; Jan 17 Sun; Sep 1 2027 Wed;
  Jan 1 2027 Fri; Nov 1 Sun — **all match** the Dutch article text and the
  Japanese renderings. (Spot re-checks: Dec 20 2026 is the 4th Sunday of Advent
  — Advent Sundays Nov 29, Dec 6, 13, 20 — P8 section C and the model essay agree.)
- **Arithmetic re-added:** 41+29+18+12=100 (Q87), 41+29=70 (Q85), 2000−19=1981 (Q46),
  table PSV 35 / Ajax 32 / Twente 30 / Heerenveen 30 / AZ 27 / Feyenoord 26 (35−26=9,
  "negen punten verschil" ✓).
- **Fact spot-checks (same set as R2, re-confirmed by the read):** Oxford Word of
  the Year 2026 = slopaganda, announced Tue 1 Dec 2026; A Christmas Carol
  published 19 Dec 1843, written in six weeks. No contradiction found in any
  spot-checked core fact. Darts final Jan 3 matches "duurt tot zondag 3 januari".
- **P7 golden sentences:** all 8 verified verbatim against P1–P6 articles, with
  correct `(Pagina N)` attributions (1, 1, 2, 2, 3, 4, 5, 6). Joris letter carries
  the example-letter attribution + disclosure, inside its column, tight to the quote.
- **ABSTRACT.txt:** 540 B, single line, no ASCII double quotes, Japanese, real
  topics (Buma 17 Dec, Top 2000 14 Dec, round 17, Serious Request Arnhem, fatbike
  from 14, Senate vote 15 Dec, 150 questions A2–B2).
- **8-card visual check:** P1–P8 all viewed. Clean: no overflow, overlap,
  truncation, orphaned 。, wrong image, or footer intrusion anywhere. P2 spill
  into whitespace (adjudicated), P4 boxtitle overhang (adjudicated), P5 item-3
  reflow and P8 Q62 one-liner (both FIX2 items, confirmed above). P8 photo
  placed; answers end 54.5 pt above the footer.

## Notes on method

- No re-render was needed (PDFs already rendered, SHAs verified); the render
  lock was never claimed (it was held by `fanout-nl-ko-dec08` at the time of
  this round). `run.py` was re-run only in a scratch copy of the edition dir.
- No git commands, no publish, no deletions, no edits to any edition/core file
  except this report. No edition `content*.py` module was directly imported;
  `run.py` was executed as the standard build entry point in the scratch copy.
- The first scratch-copy `run.py` attempt failed on a missing `assets/` dir
  (moth SVG); after copying `assets/` it ran clean (rc=0, 8/8 SVG match). The
  first `boxtitle_check.py`/`spill_sweep.py` invocations passed the `svg/` dir
  instead of the edition dir and errored; re-run with the edition dir gives
  the results above.

## Verdict

**Verdict: FINAL — 0 issues.**
