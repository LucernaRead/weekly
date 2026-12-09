# Independent proofread round 5 — 2026-w51-nl-ja

**Edition:** `2026-w51-nl-ja` (target nl, reader ja, VOL.8, 2026-12-14–2026-12-20).
**Build:** 9 (FIX5 build: the Marquês→Marques in-map fix + web flate-slim, on top of FIX4's two fixes).
**Date:** 2026-12-09. **Proofreader:** independent round 5 (own scratch, own scripts, all gates re-run from scratch — builder's/fix agents' numbers not trusted).
**Scratch:** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-ja-r5-dec08/`
**Core:** core-nl round-3 FINAL, untouched (core `*.py` mtimes all 2026-12-07; freeze baseline 8/8 below is the hash proof; core-nl `content34.py:126` still reads `Marquês`).

## SHA verification (all four match the task spec exactly)

| file | bytes | sha256 | verdict |
|---|---|---|---|
| `2026-w51-nl-ja.text.md` | 57,024 | `9e2c3e73bebc1caee112d0ec274391229a275865a9533499ecee9fed864da86e` | match |
| `Lucerna-VOL8.pdf` (print) | 26,259,458 | `348705096e7c5130f06dda39b6c3b8c4fea85fe7ac06054f8c51a0d226dbd26e` | match |
| `Lucerna-VOL8.web.pdf` (web, slimmed) | 897,750 | `01fe8e72f5367a60b5e345efc8490e741588eaf777b5195870ad0fac873dafe3` | match |
| `ABSTRACT.txt` | 540 | `23cecac2ed4592a5360ec0b43bffc2e6cf8215ffe40a8f852fdf4d74f276eadb` | match |

## FIX5 verification — the Marquês fix is correct and complete

- `content34.py:126` reads `… en Michael van Gerwen tegen José Marques (vrijdag 18 december, avondsessie).` — one word, in-map, edition only.
- `Marquês` count: text.md **0**, all 8 SVGs **0**, print text layer **0**, web text layer **0**.
- `Marques` count: exactly **1** in each — text.md:479, `svg/p4-sport.svg` node x=989.0 y=661.76 `tegen José Marques (vrijdag 18`, both PDF text layers (the darts line).
- Sorted-line diff build-8→build-9 print text (build-8 text from FIX4 scratch `print8.txt`): exactly **one line changed** (`tegen José Marquês (vrijdag 18` → `tegen José Marques (vrijdag 18`), nothing else.
- SVG diff vs FIX4 build-copy (build 8): only `p4-sport.svg` differs; inside it exactly **one text node** differs (same node, same position); non-text content byte-identical.
- Core untouched: core-nl `content34.py:126` still reads `Marquês`; no other `Marquês` anywhere in the edition's `*.py`.

## FIX4 re-verification (both fixes still intact)

- **(1) Q105 spaced colon:** `content7.py:37` reads `wij + zullen: zullen horen`; `text.md:1267` reads `105. [B1] 文の完成 — zullen (wij + zullen: zullen horen)`; P8 SVG node x=989.0 y=2238.12 `105. zullen — wij + zullen: zullen horen`. 2× crop `crop-p8-q105-r5-2x.png` confirms visually. ✓
- **(2) P2 EN JIJ? kinsoku reflow:** edition-local `svglib.py` still carries the FIX4 `wrap()` patch (`_NO_START` at lines 204–240: small kana, ー, 》/〉, closing punctuation). P2 SVG prompt is 4 lines at baselines 1427.93 / 1456.33 / 1484.73 / 1513.13, ending `…文書いて` / `送ってね。` — same baselines as build 8, box height unchanged. 2× crop `crop-p2-enjij-r5-2x.png` confirms visually. No SVG was hand-edited. ✓
- **FIX2 items re-verified with corrected coordinates** (R4's `crop_r4.py` numbers were stale; mine use x=538.5 / x=1007.0): **P8 Q62** single baseline y=2055.92, `62. Niet waar — 不正解：フェイエノールトは0−1で負けた`, Q63 directly below at y=2085.58 (2× crop `crop-p8-q62-r5-2x.png`). **P5 item 3:** line 1 y=565.84 `3. Deel je Wrapped op sociale media`, line 2 y=620.40 `（SNSで年間まとめをシェアしよう）` (2× crop `crop-p5-item3-r5-2x.png`). ✓

## Kinsoku sweep (own run, corrected set — `kinsoku_r5.py`)

- CANNOT_START verified to include small kana (ぁぃぅぇぉっゃゅょゎ / ァィゥェォッャュョヮヵヶ), ー, 》 U+300B, 〉 U+3009, dashes, ellipsis, closing punctuation; OPEN_END = opening brackets.
- **Total visual lines: 1,683. Raw flags: 21. Real violations: 0.**
- The 21 raw flags are exactly the adjudicated dash-starts, same pages/lines/text as R4/FIX4/FIX5: P2/P3/P4/P6 Dutch article continuations starting with `—`/`–`, P8 `— PAGINA 1 —`…`— PAGINA 8 —` furniture, P8 Q145–149 dash-prefixed stems. All exist identically in core-nl (Dutch target layer; a leading em/en dash is normal Dutch punctuation, not a Japanese kinsoku violation).
- **The R4 finding is gone:** no line starts with small kana っ anywhere; the P2 prompt reflow holds (see FIX4 §2 above). No line ends with an opening bracket (0 OPEN-AT-END flags); line-start `（` (P5 item 4) is explicitly not a violation.

## Web slim verification (own measurement, per-image)

- Shipped web PDF: **8/8 images DCTDecode** (each XObject's `/Filter` read directly with PyMuPDF): p1 626×402, p2 303×304, p3 303×455, p4 303×185, p5 303×201, p6 303×227, p7 626×412, p8 303×227 — all `ext=jpeg`. This confirms FIX5's correction of FIX4's claim: the webpdf.py output was 8/8 FlateDecode, and `flate_to_jpeg` q80 swapped all 8.
- Print PDF control: **8/8 FlateDecode** (print untouched, as always).
- Web PDF renders (own, 100 dpi): P1 + P4 — all photos intact, P4 darts line reads `José Marques` correctly. Web PDF is 8 pages, 897,750 B (44.3% of the 2,024,331 B webpdf.py intermediate).
- `pdftotext` print vs web (final slimmed web PDF): **55,810 B each, byte-identical** (md5 `c24fbc6eb198b5f37fd1f01ac1782417` both).

## Gates re-run (all independent, this round)

| gate | result |
|---|---|
| `run.py` (scratch copy of the edition dir; edition dir untouched) | **rc=0, 0 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE**; TOTAL **150** (A2 47 / B1 71 / B2 32; per page 10/18/18/18/18/18/12/38; model essay 98 words); regenerated SVGs **8/8 byte-identical** to shipped SVGs |
| `freeze.py baseline` (core rebuild) | **8/8 SVGs byte-identical**, rc=0 (core p1 hash `27735b43…`, p8 `bf19aa8e…` — identical to builds 6–8) |
| `freeze.py diff --strict-cjk` | rc=1 (EXPECTED, ja-reader pattern); added CJK **3,303** (unchanged); added Latin **63** (was 62 — the +1 is exactly the changed line `tegen José Marques (vrijdag 18`, P4 added Latin 3, was 2) |
| `p8.py extract` | noted set **150/150** |
| `p8.py compare` vs core | **CLEAN**, missing=[] extra_count=0 uncertain=[], keydiff=**[137, 138]** (expected) |
| `occlusion_audit.py` (real run, selftest first) | selftest OK (all 6 planted classes fired); **0 flags, 0 NEW vs core** |
| `boxtitle_check.py` | 25 titles, 349 body lines, **0 DEFECT, 1 OBSERVE** (P4 `SPEELRONDE 16: NOG ONBEKEND` +40.5 px — inherited, see below) |
| `spill_sweep.py` (edition) | 26 boxes, 96 candidates, **1 SPILL, 95 OBSERVE** — the P2 SPILL only (`'lijnnummers IC, ICD en S.'` BELOW +7.77 px) |
| `style_check.py` (print PDF + svg/) | rc=0; 8 pages; P8 min font **10.12 pt** (floor 9.75); badges 144 total, 0 mismatches, Latin-only; paper #fbfaf6 present; VOL.4/5 counts 0 |
| `pdf_edge_scan.py` | rc=0; **8 pages, 0 TOUCH, 0 NEAR** |
| P8 true last-line baseline | SVG max non-footer text y **2551.30** (`38. stembus — stembus =`); print-PDF page 8 last answer span yMax 1916.16 pt, footer words yMax 1971.67 pt — **~55 pt clear** by R4's method (37.1 pt by FIX5's footer-top method); either way well clear |
| D2 re-test | **0** occurrences of `Lucernaオランダ語` / `minimumleeftijd最低年齢` / `CULTUUR文化` in the print text layer; boundary strings (`de minimumleeftijd 最低年齢`, `137. ブマは12月17日の期限に間に合わない。`, `wij + zullen: zullen horen`, `José Marques`) present with the space; `Marquês` absent |

## Freeze-diff adjudication verified independently (own scripts, fresh runs)

- **(a) Added CJK ⊆ map:** all 334 distinct added CJK chars (3,303 total) occur in the 265-pair map's Japanese values — **0 outside**. (`freeze_verify_r5.py`)
- **(b) Added Latin ⊆ core ∪ map:** all 58 distinct added Latin strings (63 total) have every word in core words or the map — **0 unexplained**. (`freeze_verify_r5.py`)
- **(c') Dutch-word multiset preserved (SVG text):** core 6,035 Latin-word tokens → edition **6,008** (was 6,009 in build 8; −1 token because the regex tokenises `Marquês` as `Marqu`+`s` = 2 tokens and `Marques` as 1). Only **15 words** changed counts; 13 map-explained. **UNEXPLAINED 2 = `Marqu` 1→0 and `Marques` 0→1 — exactly the fix itself, confirmed as the fix and nothing else.** (`freeze_words_r5.py`)
- **(d) No leftover simplified-Chinese-only characters** in added CJK. (`freeze_verify_r5.py`)
- Removed-strings list gains exactly one entry vs build 8: the core line `tegen José Marquês (vrijdag 18` — the wrap fragment this fix removes.

## Key checks (own scripts, fresh runs)

- **Key-in-article** (`key_in_article_r5.py`, own token-aware implementation): 150 registry keys parsed; of the 64 article-derived keys, **58 token-attested** and **6 derived-and-verified** — each re-derived by hand from stem + article this round:
  - Q39 `heeft geschreven` — stem `Dickens ___ (schrijven) A Christmas Carol in zes weken`, article `Dickens schreef het in zes weken` (text.md:369).
  - Q40 `heeft gewerkt` — stem `Jeroen Kramer ___ (werken) ruim twintig jaar`, article `Hij werkte met drie Sinterklazen` (text.md:365).
  - Q41 `heeft gestaan` — stem `Queen ___ (staan) vorig jaar voor de 22e keer op nummer 1`, article `Vorig jaar stond «Bohemian Rhapsody» … bovenaan` (text.md:359).
  - Q42 `hebben meegezongen` — stem `Veel kinderen ___ (zingen) mee met de liedjes van de Top 2000` (plural subject; article `onderweg een liedje zingen`, text.md:377).
  - Q46 `1981` — stem `2000 − 19 = ___`, arithmetic 2000−19=1981.
  - Q59 `scoorde` — stem `Tolu Arokodare ___ (scoren) twee keer tegen FC Utrecht`, article `twee doelpunten van Tolu Arokodare` (text.md:469).
  **0 unexplained.**
- **Three-way key check** (`three_way_r5.py`, on the tool's own p8 extraction): (a) registry vs core printed keys **147/150**, diffs only Q137/Q138 (Japanese vs Chinese translation answers) and Q150 (free writing); (b) registry vs edition printed keys **149/150**, only Q150 (registry `（自由課題、モデル文は下記）` vs printed `✓` — by design, same as pt-ja/en-ja). The p8 compare CLEAN result is the authoritative gate and it is CLEAN.
- Model essay counted **98 words** (task 80–100).

## Adjudicated items — verified, not re-litigated

1. **P2 SPILL — adjudication CONFIRMED, not overturned.** 2× crop `crop-p2-spill-r5-2x.png`: the line `lijnnummers IC, ICD en S.` sits below the cream box bottom (1099.8) at y=1107.5 on plain white paper, with a clear gap to the next box (`EN JIJ?`, top 1125.8). It overlaps NO content. Identical spill in core-nl (verified by the occlusion run's core comparison: 0 NEW vs core).
2. **freeze `--strict-cjk` rc=1 — EXPECTED, accepted.** See verification above.
3. **p8 keydiff=[137, 138] — EXPECTED, accepted.** Reader-language translation keys.
4. **Inherited items — confirmed present as described, not defects:** P4 boxtitle OBSERVE +40.5 px (title visibly runs past the box edge on the P4 card into blank margin, no overlap; 2× crop `crop-p4-darts-r5-2x.png` shows it); P8 short tails Q134 `所` / Q136 `的語` / Q98 `＋目的語` / Q140 `の動詞` — all start with normal kanji/kana (brief: short tails starting with normal characters are not violations), and the corrected-set sweep flags none of them; 5 TO-FILL items present verbatim as previews deferred to VOL.9 (Top 2000 top 10, Senate tax vote result, round-16 results, reader mail + best P8 essay; text.md:245, 355, 497/499, 893/895/897, 939); Q150 registry-vs-print by design; 21 dash-start lines (Dutch layer, not kinsoku violations).
5. **Q46/Q85 arithmetic re-verified:** Q46 2000−19=1981 (stem, above); Q85 41+29=70; Q87 41+29+18+12=100; table PSV 35 / Ajax 32 / Twente 30 / Heerenveen 30 / AZ 27 / Feyenoord 26, 35−26=9 (`negen punten verschil` ✓); Tweede Kamer vote 76+74=150 seats ✓.

## Full proofread (read of all 1,357 lines + all 8 cards)

- **All 150 answers re-verified against stems/articles** while reading (every MC option letter, Waar/Niet-waar truth value, number, and translation re-derived from the article text; key-in-article re-run above: 0 unexplained). MATCH letter assignments verified on the cards as well as in the registry: P2 D-section (25→b, 26→a, 27→d, 28→c); P8 F-section (141→c, 142→a, 143→d, 144→b).
- **Dates/weekdays:** unchanged since R4's full `date -d` verification (Europe/Amsterdam) on identical text — the build 8→9 sorted-line diff proves the only text change in the whole edition is the Marques line, so R4's date verification stands (Dec 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 24 Thu; Jan 3 Sun, Jan 4 Mon, Jan 15 Fri, Feb 28 Sun; Dec 7 Mon, 12 Sat, 13 Sun, 1 Tue, 2 Wed, 4 Fri, 6 Sun, 8 Tue; Nov 20 Fri, 23 Mon, 30 Mon; Dec 25 Fri, 30 Wed; Jan 17 Sun; Sep 1 2027 Wed; Jan 1 2027 Fri; Nov 1 Sun; Nov 12 Thu; Nov 17 Tue; Nov 29 Sun — 1st Advent, so Dec 20 is the 4th Sunday of Advent as the P8 section C passage states). No date in the text contradicts these.
- **Fact spot-checks (re-confirmed by the read):** Oxford Word of the Year 2026 = slopaganda, announced Tue 1 Dec 2026; A Christmas Carol published 19 Dec 1843, written in six weeks; Tweede Kamer 150 seats; Buma vicepresident of the Raad van State; darts final Jan 3 matches "duurt tot zondag 3 januari". No contradiction found in any spot-checked core fact. (P7 A2 "na 21 jaar Sinterklaasjournaal" is compatible with P3's "na ruim twintig jaar" — 21 is "ruim twintig", not a contradiction.)
- **P7 golden sentences:** all 8 verified verbatim against P1–P6 articles, with correct `(Pagina N)` attributions (1, 1, 2, 2, 3, 4, 5, 6). Joris letter carries the example-letter attribution + disclosure, inside its column, tight to the quote.
- **ABSTRACT.txt:** 540 B, single line, no ASCII double quotes, Japanese, real topics (Buma 17 Dec, Top 2000 14 Dec, round 17, Serious Request Arnhem, fatbike from 14, Senate vote 15 Dec, 150 questions A2–B2).
- **8-card visual check:** P1–P8 all viewed at full resolution. Clean: no overflow, overlap, truncation, orphaned 。, wrong image, or footer intrusion anywhere. P2 spill into whitespace (adjudicated), P4 boxtitle overhang (adjudicated), P5 item-3 reflow and P8 Q62 one-liner (both FIX2 items, confirmed intact above), P4 darts line reading `José Marques` (FIX5). P8 photo placed; answers end ~55 pt above the footer. Web PDF P1 + P4 renders show all photos intact.

## Notes on method

- No re-render was needed (PDFs already rendered, SHAs verified); the render lock was never claimed. `run.py` was re-run only in a scratch copy of the edition dir. (Another agent's `run.py` was running concurrently in its own scratch build dir for nl-zh-tw; it did not touch this edition.)
- No git commands, no publish, no deletions, no edits to any edition/core file except this report. No edition `content*.py` module was directly imported; `run.py` was executed as the standard build entry point in the scratch copy.
- `convert`/`magick` is absent on this VM; all crops were made with PIL (LANCZOS 2×), which is sufficient for the visual confirmations above.
- R4's `crop_r4.py` stale coordinates confirmed: Q62 is at x=538.5 (not 970) and P5 item 3 at x=1007.0 (not 1430); my crops use the corrected coordinates and the SVG node dumps confirm them.

## Issues

None.

## Verdict

**Verdict: FINAL — 0 issues.**
