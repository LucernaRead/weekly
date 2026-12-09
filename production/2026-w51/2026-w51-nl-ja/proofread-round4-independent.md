# Independent proofread round 4 — 2026-w51-nl-ja

**Edition:** `2026-w51-nl-ja` (target nl, reader ja, VOL.8, 2026-12-14–2026-12-20).
**Build:** 7 (FIX3 build; R3 FINAL 0 issues, then one-character Q105 colon fix).
**Date:** 2026-12-09. **Proofreader:** independent round 4 (own scratch, own
scripts, all gates re-run from scratch — builder's/fix agents' numbers not trusted).
**Scratch:** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-ja-r4-dec08/`
**Core:** core-nl round-3 FINAL, untouched (core `*.py` mtimes still 2026-12-07;
freeze baseline 8/8 below is the hash proof).

## SHA verification (all four match the task spec exactly)

| file | bytes | sha256 | verdict |
|---|---|---|---|
| `2026-w51-nl-ja.text.md` | 57,024 | `c070960bfb36aee2336ea1916e215a8fb850404231b979f87d16672b0c36ccd0` | match |
| `Lucerna-VOL8.pdf` (print) | 26,259,510 | `c061b29017e181fc58a35db05258a232d49bd5639a7d62ec3654107ca5e324dd` | match |
| `Lucerna-VOL8.web.pdf` (web) | 2,024,378 | `9b67b86fae2837c0378f953697656d84d8d02e2ab2645f0a2f3624aae9de5834` | match |
| `ABSTRACT.txt` | 540 | `23cecac2ed4592a5360ec0b43bffc2e6cf8215ffe40a8f852fdf4d74f276eadb` | match |

## FIX3 verification — the Q105 colon fix is correct and complete

- `content7.py:37` reads `wij + zullen:zullen horen` (ASCII `:`); only line 37
  changed (`content7.py` U+FF1A count 11, was 12).
- `text.md:1267` reads `105. [B1] 文の完成 — zullen (wij + zullen:zullen horen)`;
  text.md U+FF1A count **43** (was 44).
- `svg/p8-toets.svg`: Q105 is ONE node,
  `105. zullen — wij + zullen:zullen horen` (x=989.0, y=2238.12); the
  standalone Dutch-fragment `>：<` node is **gone** (count 0); page total
  U+FF1A **27** (was 28); the remaining 27 are all Japanese-layer
  (`正解：`, `の複数形：`, `の現在形：`, etc.).
- Neighbouring Q106 keeps its Japanese colon: `106. zal — de Eerste Kamer は単数：zal stemmen`
  (content7.py:39, SVG y=2267.78). 2× crop
  `scratch-proof-nl-ja-r4-dec08/crop-p8-q105-r4-2x.png` confirms all of the above
  visually. **The FIX3 fix itself is verified; the defect it leaves behind is
  Issue 1 below (missing space), not a failure of the colon change.**

## Issue 1 — Q105 note missing space after the ASCII colon (adjudication item, DECIDED: defect)

- **Location:** `content7.py:37`, `text.md:1267`, `svg/p8-toets.svg` y=2238.12,
  printed as `105. zullen — wij + zullen:zullen horen`.
- **Evidence:** the Dutch fragment reads `zullen:zullen` — two identical words
  jammed together with a colon and no space. 2× crop `crop-p8-q105-r4-2x.png`
  shows it plainly next to Q106/Q107, whose Japanese fullwidth colons are
  followed by Japanese text (where no space is the norm — a different layer,
  different convention).
- **Reasoning (decided independently, coordinator flag not taken on trust):**
  (1) Dutch typography puts a space after a colon; the colon here introduces
  the answer (`stem: answer`), and `zullen:zullen` reads as a typesetting error
  to a Dutch reader. (2) The family norm is the space: sibling editions
  nl-es and nl-de print the identical fragment as `wij + zullen: zullen horen`
  WITH a space; only nl-ja and nl-ko lack it. (3) The compact-fragment
  defence fails on the family's own evidence — the intended rendering, as
  shown by two of the four siblings, has the space. (4) The cause is visible:
  FIX3 converted a fullwidth colon (Japanese spacing: no space) to an ASCII
  colon without adding the space Dutch requires — the wrong-character defect
  was fixed, a spacing defect was left in the same fragment.
- **Fix suggestion (one character):** `content7.py:37`
  `wij + zullen:zullen horen` → `wij + zullen: zullen horen`. Rewrap risk is
  nil: measured with the builder's own font metrics, the line with the space
  is 238.2 px against a 422.5 px column. FIX4 must still re-run run.py and
  confirm the P8 SVG diff is only this line plus the answers-appendix Q105 line.
- **Note:** nl-ko carries the same no-space form; its parallel adjudication
  should reach the same verdict so both are fixed consistently.

## Issue 2 — NEW kinsoku violation: P2 "EN JIJ?" box, line starts with small kana っ

- **Location:** `svg/p2-leven.svg`, col 4 (x=1461.5), baseline y=1513.13;
  source `content12.py:211` (the Japanese prompt string).
- **Evidence (SVG dump, own):** the prompt wraps as 4 lines —
  `クリスマス休暇に何をする？ クリスマス` / `マーケットに行く？ それとも電車で家族` /
  `に会いに行く？ オランダ語で2文書いて送` / `ってね。` — the verb `送って` is
  split across the break and the last line is the 3-character tail `ってね。`,
  starting with small kana っ (U+3063). 2× crop
  `scratch-proof-nl-ja-r4-dec08/crop-p2-enjij-r4-2x.png` confirms it visually.
- **Why this is a violation (not a short tail):** the corrected kinsoku set
  (parent 2026-12-09) forbids small kana at line start, and the brief's
  short-tail exemption covers lines starting with *normal* kana/kanji — っ is
  not normal, it is a line-start-forbidden small kana. R2/R3 missed it only
  because their sweep set lacked small kana (the known gap in FIX1's sweep
  and in `wrap()`'s NO_START). This is the same defect class R2 judged
  NOT FINAL for (2 kinsoku issues), found now only because R4 used the
  corrected set.
- **Fix suggestion:** re-flow the prompt (simulation-first with the edition's
  own `wrap()`, 20 pt sans, width CW−44) so no line starts with っ — e.g. the
  break before `送` (line 3 ends `…文書いて`, line 4 = `送ってね。`, still 4
  lines, box height unchanged). If `wrap()` gains small kana in its NO_START
  (closing the known gap), verify the re-run shows no other reflows anywhere
  in the edition. Constraint: the box bottom is 1518.8 and the next box
  (`KERSTVAKANTIE IN VIER WOORDEN`) starts at y=1618, so one extra line
  (+29 px) would still fit if the reflow needs 5 lines — but keep 4 lines if
  possible. Re-run the kinsoku sweep + a 2× crop after the fix. (Contrast:
  the P5 EN JIJ? box ends with the same `送ってね。` but wraps cleanly — no
  flag there.)

## Kinsoku sweep (own script, CORRECTED set — `kinsoku_r4.py`, written fresh)

- CANNOT_START includes 》 (U+300B), 〉 (U+3009), —/–/―/…, small kana
  (ぁぃぅぇぉっゃゅょゎ / ァィゥェォッャュョヮヵヶ) and ー, plus the closing
  punctuation of the old set; OPEN_END is the opening brackets.
- **Total visual lines: 1,683. Raw flags: 22. Real violations: 1 (Issue 2 above).**
- **21 raw flags adjudicated as non-violations, each verified in core-nl:**
  every dash-starting line exists identically in core-nl (same page, same y):
  - P2/P3/P4/P6 Dutch article continuations starting with `—`/`–`
    (e.g. `— en overal brandt licht in de`, `– NEC (16:45 uur) en Ajax – SC`) —
    Dutch target-layer text; kinsoku is a Japanese typesetting rule and a
    leading em/en dash is normal Dutch punctuation, not a Japanese violation.
  - P8 `— PAGINA 1 —` … `— PAGINA 8 —` furniture lines — deliberate design,
    identical in core.
  - P8 Q145–149 question stems (`— Waar staat het Glazen Huis dit jaar?`,
    `— Wie zijn de dj's?`, `— Wanneer begint Serious Request?`,
    `— Voor wie is het geld?`, `— Hoe lang maken de dj's radio per dag?`) —
    deliberate dash prefix before Dutch question stems, identical in core.
  - Line-start `（` (P5 item 4) is explicitly not a violation; no line ends
    with an opening bracket anywhere (0 OPEN-AT-END flags).

## FIX2 re-verification (both fixes still intact)

- **P8 Q62:** single baseline y=2055.92,
  `62. Niet waar — 不正解：フェイエノールトは0−1で負けた`; Q63 directly below
  at y=2085.58. 2× crop `crop-p8-q62-r4-2x.png` confirms. ✓
- **P5 item 3:** line 1 y=565.84 `3. Deel je Wrapped op sociale media`;
  line 2 y=620.40 `（SNSで年間まとめをシェアしよう）`. No line ends with （.
  2× crop `crop-p5-item3-r4-2x.png` confirms. ✓

## Gates re-run (all independent, this round)

| gate | result |
|---|---|
| `run.py` (scratch copy of the edition dir, assets copied in; edition dir untouched) | **rc=0, 0 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE**; TOTAL **150** (A2 47 / B1 71 / B2 32; per page 10/18/18/18/18/18/12/38; model essay 98 words); regenerated SVGs **8/8 byte-identical** to shipped SVGs |
| `freeze.py baseline` (core rebuild) | **8/8 SVGs byte-identical**, rc=0 (core p1 hash `27735b43…`, p8 `bf19aa8e…` — identical to build 6) |
| `freeze.py diff --strict-cjk` | rc=1 (EXPECTED, see below); added CJK **3,303**; added Latin **62** |
| `p8.py extract` | noted set **150/150** |
| `p8.py compare` vs core | **CLEAN**, missing=[] extra_count=0 uncertain=[], keydiff=**[137, 138]** (expected) |
| `occlusion_audit.py` (real run, selftest first) | selftest OK (all 6 planted classes fired); **0 flags** |
| `boxtitle_check.py` | 25 titles, 349 body lines, **0 DEFECT, 1 OBSERVE** (P4 `SPEELRONDE 16: NOG ONBEKEND` +40.5 px — inherited, see below) |
| `spill_sweep.py` (edition) | 26 boxes, 96 candidates, **1 SPILL, 95 OBSERVE** — the P2 SPILL only |
| core `spill_sweep.py` (own re-run) | 26 boxes, 91 candidates, **1 SPILL, 90 OBSERVE** — identical SPILL (same text/box/+7.77 px) |
| `pdftotext` print vs web | **55,810 B each, byte-identical** |
| P8 true last-line baseline | SVG max answer y **2551.30** (`38. stembus — stembus =`); print-PDF last answer span yMax 1916.16 pt, footer yMax 1971.67 pt — **~55 pt clear** (R3's baseline method: 54.5 pt); P8 min font 13.5 pt SVG = 10.12 pt print (floor 9.75) |
| D2 re-test | **0** occurrences of `Lucernaオランダ語` / `minimumleeftijd最低年齢` / `CULTUUR文化` in the print text layer; boundary strings (`de minimumleeftijd 最低年齢`, `137. ブマは12月17日の期限に間に合わない。`) present with the space; fixed line `wij + zullen:zullen horen` present in the text layer |

## Freeze-diff adjudication verified independently (own scripts, fresh code)

- **(a) Added CJK ⊆ map:** all 334 distinct added CJK chars (3,303 total) occur
  in the 265-pair map's Japanese values — **0 outside**. (`freeze_verify_r4.py`)
- **(b) Added Latin ⊆ core ∪ map:** all 57 distinct added Latin strings (62 total)
  have every word in core words or the map — **0 unexplained**. `DJ`/`SNS` are
  map-sanctioned loanwords.
- **(c') Dutch-word multiset preserved (SVG text):** core 6,035 Latin-word tokens →
  edition 6,009; only **12 words** changed counts, all map-explained
  (`LUCERNA`/`DUTCH`/`WEEKLY` 8→0 = masthead furniture replaced by Japanese;
  `Barend`/`Bruno`/`Lisa`/`Mars`/`Nellie`/`Wijnand` drop = names rendered in
  katakana in Japanese notes; `II` 6→8 and `DJ`/`SNS` 0→1 = map Japanese notes).
  **0 unexplained.** (`freeze_words_r4.py`)
- **No leftover Chinese:** all 407 CJK chars in the edition text.md are in the
  map or the core text — 0 outside either. (The only simplified-marker char
  present is 学, a shared kanji in Japanese words.)

## Key checks (own scripts, fresh code)

- **Key-in-article** (`key_in_article_r4.py`, own token-aware implementation):
  150 registry keys parsed; of the 64 article-derived keys,
  **58 token-attested** and **6 derived-and-verified** (Q39–Q42 perfectum forms
  from article past tenses — `schreef→heeft geschreven`, `werkte→heeft gewerkt`,
  `stond→heeft gestaan`, `zingen mee→hebben meegezongen`; Q46 arithmetic
  2000−19=1981; Q59 `scoorde` by conjugation from stem `(scoren)` with article
  `twee doelpunten van Tolu Arokodare`). **0 unexplained.**
- **Three-way key check** (`three_way_r4.py`, on the tool's own p8 extraction):
  (a) registry vs core printed keys **147/150**, diffs only Q137/Q138
  (Japanese vs Chinese translation answers) and Q150 (free writing);
  (b) registry vs edition printed keys **149/150**, only Q150 (registry
  `（自由課題、モデル文は下記）` vs printed `✓` — by design, same as pt-ja/en-ja).
  The p8 compare CLEAN result is the authoritative gate and it is CLEAN.
- Model essay counted **98 words** (task 80–100; 96 excluding the two em-dash
  tokens — in range either way).

## Adjudicated items — verified, not re-litigated

1. **P2 SPILL — adjudication CONFIRMED, not overturned.** 2× crop
   `scratch-proof-nl-ja-r4-dec08/crop-p2-spill-r4-2x.png`: the line
   `lijnnummers IC, ICD en S.` sits below the cream box bottom (1099.8) at
   y=1107.5 on plain white paper, with a clear gap to the next box
   (`EN JIJ?`, top 1125.8). It overlaps NO content. The adjudication stands;
   the spill remains a non-blocking inherited core item (identical spill in
   core-nl, verified by my own core spill re-run).
2. **freeze `--strict-cjk` rc=1 — EXPECTED, accepted.** See verification above.
3. **p8 keydiff=[137, 138] — EXPECTED, accepted.** Reader-language translation keys.
4. **Inherited items — confirmed present as described, not defects:**
   P4 boxtitle OBSERVE +40.5 px (title visibly runs past the box edge on the P4
   card, into blank margin, no overlap); P8 short tails Q134 `所`, Q136 `的語`,
   Q98 `＋目的語`, Q140 `の動詞` — same Qs as core (mirror-core layout; not
   kinsoku violations, confirmed by the corrected-set sweep); 5 TO-FILL items
   present verbatim as previews (Top 2000 top 10 + full list, Senate tax vote
   result, round-16 results, reader mail + best P8 essay — all deferred to
   VOL.9 per core KIT §8; VOL.9 mentions at text.md:245, 355, 497/499, 893/895/897,
   939); P6 gloss size-19 one-off deviation fits (gloss box clean on P6 card).
5. **Q150 registry-vs-print — by design.** Registry key
   `（自由課題、モデル文は下記）` vs printed `✓` (`150. ✓ モデル文は本ページ H 欄（98 語）`
   in the print text layer).

## Full proofread (read of all 1,357 lines + all 8 cards)

- **All 150 answers re-verified against stems/articles** while reading
  (every MC option letter, Waar/Niet-waar truth value, number, and translation
  re-derived from the article text; key-in-article re-run above: 0 unexplained).
  MATCH letter assignments verified on the cards, not just in the registry:
  P2 D-section definitions print in order a/b/c/d as assumed (25→b, 26→a,
  27→d, 28→c); P8 F-section likewise (141→c, 142→a, 143→d, 144→b).
- **Dates/weekdays** checked with `date -d` (Europe/Amsterdam): Dec 14 Mon, 15 Tue,
  16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 24 Thu; Jan 3 Sun, Jan 4 Mon, Jan 15 Fri,
  Feb 28 Sun; Dec 7 Mon, 12 Sat, 13 Sun, 1 Tue, 2 Wed, 4 Fri, 6 Sun, 8 Tue;
  Nov 20 Fri, 23 Mon, 30 Mon; Dec 25 Fri, 30 Wed; Jan 17 Sun; Sep 1 2027 Wed;
  Jan 1 2027 Fri; Nov 1 Sun; Nov 12 Thu; Nov 17 Tue; Nov 29 Sun (1st Advent —
  Advent Sundays Nov 29, Dec 6, 13, 20, so Dec 20 is the 4th Sunday of Advent
  as the P8 section C passage states) — **all match** the Dutch article text
  and the Japanese renderings.
- **Arithmetic re-added:** 41+29+18+12=100 (Q87), 41+29=70 (Q85), 2000−19=1981 (Q46),
  table PSV 35 / Ajax 32 / Twente 30 / Heerenveen 30 / AZ 27 / Feyenoord 26 (35−26=9,
  "negen punten verschil" ✓); Tweede Kamer vote 76+74=150 seats ✓.
- **Fact spot-checks (re-confirmed by the read):** Oxford Word of the Year 2026 =
  slopaganda, announced Tue 1 Dec 2026; A Christmas Carol published 19 Dec 1843,
  written in six weeks; Tweede Kamer 150 seats; Buma vicepresident of the Raad
  van State. No contradiction found in any spot-checked core fact. Darts final
  Jan 3 matches "duurt tot zondag 3 januari".
- **P7 golden sentences:** all 8 verified verbatim against P1–P6 articles, with
  correct `(Pagina N)` attributions (1, 1, 2, 2, 3, 4, 5, 6). Joris letter carries
  the example-letter attribution + disclosure, inside its column, tight to the quote.
- **ABSTRACT.txt:** 540 B, single line, no ASCII double quotes, Japanese, real
  topics (Buma 17 Dec, Top 2000 14 Dec, round 17, Serious Request Arnhem, fatbike
  from 14, Senate vote 15 Dec, 150 questions A2–B2).
- **8-card visual check:** P1–P8 all viewed. Clean except the two issues above:
  no other overflow, overlap, truncation, orphaned 。, wrong image, or footer
  intrusion anywhere. P2 spill into whitespace (adjudicated), P4 boxtitle
  overhang (adjudicated), P5 item-3 reflow and P8 Q62 one-liner (both FIX2 items,
  confirmed intact above). P8 photo placed; answers end ~55 pt above the footer.

## Notes on method

- No re-render was needed (PDFs already rendered, SHAs verified); the render
  lock was never claimed. `run.py` was re-run only in a scratch copy of the
  edition dir.
- No git commands, no publish, no deletions, no edits to any edition/core file
  except this report. No edition `content*.py` module was directly imported;
  `run.py` was executed as the standard build entry point in the scratch copy.
- The first `boxtitle_check.py`/`spill_sweep.py` invocations passed the `svg/`
  dir instead of the edition dir and errored; re-run with the edition dir gives
  the results above. The first three-way script parsed the core text.md (an SVG
  dump with no Answers appendix) and reconstructed printed keys by hand — both
  were wrong; the corrected version uses the tool's own p8 extraction for both
  printed key sets.
- The kinsoku sweep is genuinely new work this round: written fresh with the
  corrected set (small kana, 》/〉, dashes, ellipsis). It is the first sweep of
  this edition to include small kana — which is why Issue 2 was never caught
  in R1–R3.

## Issues

1. **Q105 missing space after ASCII colon** — `content7.py:37`, `text.md:1267`,
   `svg/p8-toets.svg` y=2238.12. Fix: add one space (`wij + zullen: zullen horen`).
2. **P2 EN JIJ? box line starts with small kana っ** — `content12.py:211`,
   `svg/p2-leven.svg` y=1513.13. Fix: re-flow the prompt so no line starts with っ.

## Verdict

**Verdict: NOT FINAL — 2 issues.**
