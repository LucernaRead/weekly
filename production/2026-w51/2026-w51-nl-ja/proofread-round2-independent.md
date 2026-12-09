# Independent proofread round 2 — 2026-w51-nl-ja

**Edition:** `2026-w51-nl-ja` (target nl, reader ja, VOL.8, 2026-12-14–2026-12-20).
**Build:** 5. **Date:** 2026-12-08/09. **Proofreader:** independent round 2 (own scratch,
own scripts, all gates re-run from scratch — builder's numbers not trusted).
**Scratch:** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-ja-r2-dec08/`
**Core:** core-nl round-3 FINAL, untouched.

## SHA verification (all four match the task spec)

| file | bytes | sha256 | verdict |
|---|---|---|---|
| `Lucerna-VOL8.pdf` (print) | 26,259,528 | `d008ad42269fb005f7569e56222f7e00909625cec04b502f03e55ea0d4765b6e` | match |
| `Lucerna-VOL8.web.pdf` (web) | 2,024,405 | `c1ddf2c545369b2728f8da79ba1f97a346b59356ee821c37599275e99a3d5150` | match |
| `2026-w51-nl-ja.text.md` | 57,066 | `b0ff1846c6478b2f5fd4b160c77af2ba20e549d6331e0f30601f463d8ac32732` | match |
| `ABSTRACT.txt` | 540 | `23cecac2ed4592a5360ec0b43bffc2e6cf8215ffe40a8f852fdf4d74f276eadb` | match |

Note on line count: `wc -l` on the text file is 1,355 (file ends with a newline);
the "1,356 lines" in the KIT/task is the `split('\n')` count including the trailing
empty element. The SHA matches, so file identity is confirmed; this is a counting
convention, not a defect.

## Issues (2)

### Issue 1 — Kinsoku: P8 Q62 answer note starts its continuation line with 、 (NEW, fan-out-introduced)

- **Location:** `svg/p8-toets.svg`, P8 answers, Q62 note, column 2, baselines
  y=2055.92 (line 1) / y=2071.58 (line 2); rendered card `cards/p8-toets.png`.
- **SVG line dump (own dump):**
  - `x=538.5 y=2055.92 fs=13.5 '62. Niet waar — '` + `'不正解：フェイエノールトは'` + `'0−1'` + `'で負けたのであって'`
  - `x=538.5 y=2071.58 fs=13.5 '、勝ったのではない'`
- **Evidence:** 2× crop `scratch-proof-nl-ja-r2-dec08/crop-p8-q62-kinsoku-2x.png`
  shows the continuation line beginning with 、. 行頭禁則: 、 must not open a line.
- **Not inherited:** core-nl's Q62 note fits on ONE line
  (`62. Niet waar — 错：费耶诺德0–1输了，不是赢了`, y=2055.92, next item Q63 at
  y=2085.58). The Japanese note is longer, wrapped to two lines, and the wrap put
  、 at the head of line 2. The same defect class (orphaned closing punctuation)
  was fixed in builds 4–5 for 。 elsewhere (FIX-LOG Fix 4); this 、 instance was missed.
- **Fix suggestion:** shorten the note so it fits one line at 13.5 pt / 422.5 px,
  e.g. `不正解：フェイエノールトは0−1で負けた` (the "not won" is already carried by
  `Niet waar` + "lost 0–1"). Re-run the kinsoku sweep after the fix.

### Issue 2 — Kinsoku: P5 "ZO DOE JE MEE" item 3 line ends with （ (inherited-pattern wrap)

- **Location:** `svg/p5-jongeren.svg`, P5, column 3, baseline y=565.84; rendered card
  `cards/p5-jongeren.png`.
- **SVG line dump (own dump):**
  - `x=1007.0 y=565.84 fs=21 '3. Deel je Wrapped op sociale media'` + `x=1353.8 y=565.84 '（'`
  - `x=1007.0 y=594.40 fs=21 'SNS'` + `'で年間まとめをシェアしよう）'`
- **Evidence:** 2× crop `scratch-proof-nl-ja-r2-dec08/crop-p5-kinsoku-2x.png`
  shows line 1 ending with the opening bracket （ and line 2 starting `SNS…`.
  行末禁則: an opening bracket must not close a line.
- **Provenance — identical wrap in FINAL core-nl:** the core's own P5 SVG has the
  same wrap at the same coordinates (`x=1353.8 y=537.28 '（'`, next line
  `x=1007.0 y=565.84 '在社交媒体分享你的年度回顾）'`). The wrap point is fixed by the
  shared Dutch stem text, which the fan-out cannot change. This is the same
  *class* as the adjudicated P2 SPILL / P4 boxtitle / P8-tail items (mirror-core
  layout), but it is NOT listed in the round-1 adjudication, and the kinsoku
  brief states any violation is NOT FINAL — so it is reported here as an issue
  and left to the coordinator to adjudicate (accept as inherited like the SPILL,
  or fix in-map).
- **Fix suggestion (if fixed):** force the break BEFORE the （ so the whole
  parenthetical `(SNSで年間まとめをシェアしよう)` sits on line 2; do not touch the
  Dutch stem (core layer).

## Gates re-run (all independent, this round)

| gate | result |
|---|---|
| `freeze.py baseline` | **8/8 SVGs byte-identical**, rc=0 |
| `freeze.py diff --strict-cjk` | rc=1 (EXPECTED, see below); added CJK **3,316**; added Latin **61** |
| `p8.py extract` | noted set **150/150** |
| `p8.py compare` vs core | **CLEAN**, missing=[] extra_count=0 uncertain=[], keydiff=**[137, 138]** (expected) |
| `occlusion_audit.py` (real run, selftest first) | selftest OK (all 6 planted classes fired); **0 flags, 0 NEW vs core** |
| `boxtitle_check.py` | 25 titles, 349 body lines, **0 DEFECT, 1 OBSERVE** (P4 `SPEELRONDE 16: NOG ONBEKEND` +40.5 px — inherited, see below) |
| `spill_sweep.py` | 26 boxes, 96 candidates, **1 SPILL, 95 OBSERVE** — the P2 SPILL only |
| core `spill_sweep.py` (own re-run) | 26 boxes, 91 candidates, **1 SPILL, 90 OBSERVE** — identical SPILL (same text/box/+7.77 px) |
| `pdftotext` print vs web | **55,836 B each, byte-identical** |
| P8 true last-line baseline | SVG max answer y **2551.30** (`投票バス`); print-PDF last answer span y0=**1906.03**, y1=1916.16, size 10.12 (`38. stembus — stembus =`); footer baseline y0=**1958.63**; gap 42.26 pt; P8 min font **10.12 pt** (floor 9.75) |

## Freeze-diff adjudication verified independently (not trusted from builder)

- **(a) Added CJK ⊆ map:** all 334 distinct added CJK chars (3,316 total) occur in
  the 265-pair map's Japanese values — **0 outside**. (`freeze_verify_r2.py`)
- **(b) Added Latin ⊆ core ∪ map:** all 61 added Latin strings have every word in
  core words or the map — **0 unexplained**. `DJ`/`SNS` are map-sanctioned loanwords.
- **(c') Dutch-word multiset preserved:** core 6,035 Latin-word tokens → edition
  6,009; only **12 words** changed counts, all map-explained (`LUCERNA`/`DUTCH`/
  `WEEKLY` 8→0 = masthead furniture replaced by Japanese; `Barend`/`Bruno`/`Lisa`/
  `Mars`/`Nellie`/`Wijnand` drop = names rendered in katakana in Japanese notes;
  `II` 6→8 and `DJ`/`SNS` 0→1 = map Japanese notes). **0 unexplained.**
  (Node-level removed strings on pure-Dutch lines are wrap fragments only.)
- **No leftover Chinese:** all 407 distinct CJK chars in the edition SVGs occur in
  map Japanese values except 体/化/育/青, which are the band titles 体育/文化/青年
  (identical in Chinese and Japanese, left as-is per KIT).

## Kinsoku sweep (own script, own method)

- Method: `kinsoku_r2.py` — every `<text>` node grouped by (page, column, rounded
  baseline y); columns by the real starts 88.0 / 538.5 / 989.0 / 1439.5; flag any
  line starting with a closing punctuation (。、，, etc.) or ending with an opening
  bracket (（ ([ { 「『 etc.).
- **Total visual lines: 1,684. Violations: 2** (Issues 1–2 above, each confirmed by
  SVG dump + 2× crop).
- One false positive was found and eliminated during the sweep: an early version
  used midpoint column boundaries (506/924/1342) which cut through the P7 golden
  sentences spanning columns 3–4 and produced a spurious `。(Pagina 5)` flag — the
  。 is mid-line (x=1423.5, after `3FM Serious Request`); fixed boundaries removed it.
- Short tails of normal kana/kanji are not violations; line-start `（` (P5 item 4)
  is explicitly not a violation.

## Adjudicated items — verified, not re-litigated

1. **P2 SPILL — adjudication CONFIRMED.** 2× crop
   `scratch-proof-nl-ja-r2-dec08/crop-p2-spill-2x.png`: the line
   `lijnnummers IC, ICD en S.` sits below the cream box bottom (1099.8) at y=1107.5
   on plain white paper, with a clear gap to the next box (`EN JIJ?`, top 1125.8).
   It overlaps NO content. The adjudication stands; the spill remains a
   non-blocking inherited core item (identical spill in core-nl, verified by my
   own core spill re-run).
2. **freeze `--strict-cjk` rc=1 — EXPECTED, accepted.** See verification above.
3. **p8 keydiff=[137, 138] — EXPECTED, accepted.** Reader-language translation keys.
4. **Inherited items — confirmed present as described, not defects:**
   P4 boxtitle OBSERVE +40.5 px (title visibly runs past the box edge on the P4
   card, no overlap); P8 short tails Q134 `所` (y=1936.36), Q136 `的語` (y=2011.34),
   Q98 `＋目的語` (y=1998.26), Q140 `の動詞` (y=2192.62) — core leaves `点`/`语`/
   `+ 宾语`/`词` at the same Qs (verified in core SVG); 5 TO-FILL items present
   verbatim as previews (Top 2000 top 10 + full list, Belastingplan vote, round-16
   results, reader mail + best P8 essay — all deferred to VOL.9 per core KIT §8);
   P6 gloss size-19 one-off deviation fits (gloss box clean, 4 lines on P6 card).
5. **Q150 registry-vs-print — by design.** Registry key
   `（自由課題、モデル文は下記）` vs printed `✓` (`150. ✓ モデル文は本ページ H 欄（98 語）`
   in the print text layer); model essay counted **98 words** (task 80–100).

## Full proofread (read of all 1,355 lines + all 8 cards)

- **All 150 answers re-verified against stems/articles** (own token-aware
  key-in-article check, `key_in_article_r2.py`, NOT the builder's 43/44):
  150 registry keys parsed; classified 66 letter keys / 7 Waar keys / 8
  sentence-building keys / 4 translation keys / 1 Q150 — all verified by the
  manual read-through; of the 64 article-derived keys, **58 token-attested** and
  **6 derived-and-verified** (Q39–Q42 perfectum forms from article past tenses,
  Q46 arithmetic 2000−19=1981, Q59 `scoorde` by conjugation from stem `(scoren)`).
  **0 unexplained.** Every MC option letter, Waar/Niet-waar truth value, number,
  and translation was re-derived from the article text while reading.
- **Dates/weekdays** checked with `date -d` (Europe/Amsterdam): Dec 14 Mon, 15 Tue,
  16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 24 Thu; Jan 3 Sun, Jan 4 Mon, Jan 15 Fri,
  Feb 28 Sun; Dec 7 Mon, 12 Sat, 13 Sun, 1 Tue, 2 Wed, 4 Fri, 6 Sun, 8 Tue;
  Nov 20 Fri, 23 Mon, 30 Mon; Dec 25 Fri, 30 Wed; Jan 17 Sun; Sep 1 2027 Wed;
  Jan 1 2027 Fri — **all match** the Dutch article text and the Japanese renderings.
- **Arithmetic re-added:** 41+29+18+12=100 (Q87), 41+29=70 (Q85), 2000−19=1981 (Q46),
  table PSV 35 / Ajax 32 / Twente 30 / Heerenveen 30 / AZ 27 / Feyenoord 26 (35−26=9,
  "negen punten verschil" ✓).
- **Fact spot-checks against live sources:** Oxford Word of the Year 2026 =
  **slopaganda**, announced **Tue 1 Dec 2026**, usage **+1300%** — matches the issue
  exactly (AP via WCIA, The Register, Gizmodo, OUP LinkedIn). A Christmas Carol
  published 19 Dec 1843, written in six weeks — correct. No contradiction found in
  any spot-checked core fact.
- **P7 golden sentences:** all 8 verified verbatim against P1–P6 articles, with
  correct `(Pagina N)` attributions (1, 1, 2, 2, 3, 4, 5, 6). Joris letter carries
  the example-letter attribution + disclosure, inside its column, tight to the quote.
- **D2 re-test:** no `Lucernaオランダ語` / `minimumleeftijd最低年齢` / `CULTUUR文化`
  in the print text layer; boundary strings (`de minimumleeftijd 最低年齢`,
  `137. ブマは12月17日の期限に間に合わない。`) present with the space.
- **ABSTRACT.txt:** 540 B, single line, no ASCII double quotes, Japanese, real
  topics (Buma 17 Dec, Top 2000 14 Dec, round 17, Serious Request Arnhem, fatbike
  from 14, Senate vote 15 Dec, 150 questions A2–B2).
- **8-card visual check:** P1–P8 all viewed. Clean except the two kinsoku items
  and the adjudicated inherited items (P2 spill into whitespace, P4 boxtitle
  overhang). No overflow, overlap, truncation, orphaned 。, wrong image, or footer
  intrusion found elsewhere. P7 attribution lines inside columns, tight to quotes.
  P8 photo placed; answers end 42.26 pt above the footer.

## Verdict

**Verdict: NOT FINAL — 2 issues.**

Both issues are kinsoku violations found by the mandatory Japanese-reader sweep.
Issue 1 (P8 Q62 、 at line start) is new in this fan-out and must be fixed in-map;
Issue 2 (P5 item 3 （ at line end) mirrors the FINAL core's identical wrap and is
for the coordinator to adjudicate. Per SOP §8, after any fix the edition must be
re-rendered and given a fresh full proofread round.
