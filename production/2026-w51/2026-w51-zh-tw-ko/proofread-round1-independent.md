# Proofread round 1 — INDEPENDENT — W51 zh-tw-ko (VOL.8)

- **Edition:** Traditional Chinese target × Korean reader native (`2026-w51-zh-tw-ko`), VOL.8, issue 2026-12-14 to 2026-12-20.
- **Proofreader:** independent subagent — did NOT build this edition, did NOT do the builder's self-proofread round 1.
- **Date:** 2026-12-07 (UTC), ~15:30–16:05 UTC.
- **Method:** verified artifact SHAs before starting; read the builder's `proofread-round1.md`, the KIT, the core's independent round-3 report, and the W51 SOP; diffed all edition sources against the FINAL core and read every changed line; ran all gates myself with `tools/venv/bin/python`; extracted both PDFs with `pdftotext -layout` and read all 8 pages' visible text end-to-end; re-derived all 150 printed keys against the exercise registry (rebuilt in-process, REG dump); reproduced the D2 render scan with glyph-level measurements and visual crops; viewed all 8 rendered cards.
- **Core reference:** `core-zh-tw` final build 5 (independent round-3, 0 issues; print 12,309,881 B SHA `3af8b7bd…`).
- **Scratch/logs:** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-ko-dec07/` (`diff-*.txt`, `checks-ind.log`, `freeze-baseline-ind.log`, `freeze-diff-ind.json`, `p8-extract-ind.log`, `p8-compare-ind.log`, `occlusion-ind.log`, `boxtitle-ind.log`, `spill-ind.log`, `reg-ko.json`, `reg-ko.log`, `print-p1..p8.txt`, `crop-p8-key52.png`, `crop-p4-gloss-wtt.png`).

## 0. Artifacts verified (SHAs match the brief exactly)

| Artifact | Bytes | SHA-256 |
|---|---|---|
| print `Lucerna-VOL8-zh-tw-ko.pdf` | 13,534,573 | `ec7771bb9802464333372b9150bee79b88f8f582bafb93cff99c6a090c11c7d7` |
| web `Lucerna-VOL8-zh-tw-ko-web.pdf` | 2,394,050 | `63c3fe56a796bc6f250f198795efcbc2111b9d05baf5d30912088578a342865d` |
| `2026-w51-zh-tw-ko.text.md` | 61,896 | `5008578ded384d049213b712cd1bc545674bf24d718987ea64cfc6b2bf8a633e` |

Both PDFs 8 pages, 1462.5 × 2025 pt. `pdftotext -layout` output byte-identical between print and web (98,851 B each, `cmp` clean). Font minima (PyMuPDF, both PDFs): per-page [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt; 0 spans below 9.75 pt — identical to the core.

## 1. Target identity — CONFIRMED byte-identical

- `diff -rq` core vs edition (excluding `svg/`, `cards/`, PDFs, `.text.md`, KIT, proofread reports, ABSTRACT): **only 7 files differ** — `bslib4.py`, `content12.py`, `content34.py`, `content56.py`, `content7.py`, `content8.py`, `render.py`. (`FIX-LOG.md`, `proofread-round2.md`, `proofread-round3.md` exist only in the core; they are core docs, not edition content.)
- Changed lines (1:1 replacements, header lines excluded): bslib4 3, content12 68, content34 79, content56 80, content7 45, content8 61, render.py 1 — **337 lines total**. I read all 7 unified diffs line by line.
- **Zero target-content differences.** Every changed line is explanation-layer only: Korean `gloss()` strings, exercise-note 4th arguments, match-list notes, box-title second lines, heads, bylines, band subtitles, `instr` labels, P7 `expl()`/error-clinic notes/sentence-frame note/readers'-corner note, P7 quote glosses + `p. N` → `N쪽`, P8 heads/keys header/`— 제{pg} —`/F-strip/`모범 답안：`, footer text, `Notes｜` → `참고｜`, plus the `OUT` path, the print-PDF filename, and header comments. All article paragraphs, headlines, exercise stems, options, keys, numbers, dates and facts are untouched (no `f.para`/`f.title`/stem/option/key argument changed anywhere).
- Independent CJK check (`freeze.py diff --strict-cjk`, my own run): 5,039 added CJK characters, **408 distinct, 0 non-Hangul** — every added character is a Hangul syllable (U+AC00–U+D7A3). The ko edition adds **0 Chinese strings** the core does not have. 54 added Latin strings are all fragments inside Korean notes (LINE, NT$, TSMC, MIRROR, TPBL, HBL, INFINITY VISION, VOL.9, P8 key-note prefixes).
- Ex. 71 key stays **周杰倫** (registry + printed key list + P8 card all agree; the 周杰倫 vs MrBeast ambiguity was already judged not-a-defect in core round 3 — I agree, no change).
- Rebuild check: re-running the content modules in one process reproduced **all 8 SVG hashes byte-identical** to the KIT §5 values (p1 `5b574aa6…` … p8 `bcfee94f…`), and REG TOTAL 150.

## 2. Explanation layer — clean

- All explanations fully in Korean. I read all 8 pages of printed text end-to-end: every gloss box (`참고｜`), key note, head, box-title tail, grey note and instruction is Korean, except quoted target words being explained (e.g. P7 `유성우(流星雨), 극대기(極大期)…`, P8 keys `法厄同`, `周杰倫`, `時間軸` — these are the target-language answers/words themselves, correct as printed).
- No Korean inside target content: the source diff shows no Hangul added to any article paragraph, title, stem or option.
- No internal labels/codes/week numbers/`cover` on reader-facing pages (greps on the full print text, all 0): `W51` 0, `w51` 0, `zh-tw-ko` 0, `cover`/`Cover` 0, `SOP` 0, `proofread` 0, `FIX-LOG` 0, `TODO`/`FIXME`/`TBD`/`XXX`/`lorem` 0, `2026-w51` 0. `VOL` appears 13× only as legitimate issue furniture (masthead VOL.8, top strip, footers, P7 disclosure VOL.7/VOL.9, VOL.9 preview). `待補` appears 1× — the P2 weather-box title, which is the carried-over TO-FILL marker (see §5).
- Prices in Korean notes are NT$ (HK$ only for Hong Kong prices: 工展會 HK$10); no 원 misuse — full-text grep for 원 shows only ordinary Korean words (원문, 원에서, 원하러, 원경이). Korean sentences end with ASCII period U+002E. Team transliterations match W50 (브레이브스/파일럿츠/팔콘스/양키 엔지니어링/디어헌터스/마스/킹스/아쿠아스/라이오니어스).

## 3. Keys — ALL 150 verified against the registry, 0 diffs

- Parsed all 150 printed keys from the P8 key list in the print PDF text (numbers 1–150, no gaps/duplicates) and compared each against the registry (REG dumped from a fresh in-process rebuild): **0 mismatches** (the writing item 150 prints as `✓ 개방형 과제 — 모범 답안… (140자)`, matching registry key `(開放題，範文如下)` per the writing display convention).
- Registry totals: TOTAL 150 — A2 44 / B1 74 / B2 32; by page P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1.
- `p8.py extract`: 150/150. `p8.py compare` vs core: **CLEAN**, missing=[], keydiff=[].
- MCQ balance (79 letter-keyed): **A 27 / B 27 / C 25** — identical to the core.
- Arithmetic keys re-derived by hand: Q23 32−17=15 (B) ✓; Q24 40+5=45 (A) ✓; Q42 500−400=100 (A) ✓; Q77 249+249=498 (B) ✓; Q78 10×5=50 (C) ✓.
- Day-gap keys re-derived (difference convention, consistent): Q41/Q84 12/15→12/16 = 1天 (B) ✓; Q60 12/16→12/20 = 4天 (B) ✓; Q86/Q126 12/14→12/20 = 6天 (A/C) ✓. Q59 12月19日 three events (勇士–領航猿, 國王–海神, 耶誕歡樂早餐跑) (C) ✓. Match sets 25–28 / 43–46 / 61–64 / 79–82 all pair correctly against the articles. T/F section A (113–118): 113 A, 114 A, 115 B, 116 A, 117 A, 118 B — all correct against stems + articles.
- Model essay ex. 150: printed "共140字" — registry note says (140자); core round 3 counted 140 chars from source. ✓

## 4. D2 render check — my own scan: 1 genuine eaten space (ISSUE 1)

I reproduced the scan independently on the print PDF text (not the coordinator's numbers):

- `comma + Hangul`: **0×**.
- `Latin letter + Hangul` abutments: **11** — `X관` ×6, `X가` ×1, `R는` ×1, `t가` ×1, `T홍` ×1, `F란` ×1 (same 11 the coordinator found).
- `Hangul + Latin`: **0×**. `digit + Hangul`: 449× — all counters/dates (`12월`, `150개`, `20회`, `140자` …), legitimate.
- Of the 11, **10 are legitimate** — no space in the source: `IMAX관` ×6 (compound noun, "IMAX hall"), `IMAX가` ×1 (particle 가 attaches), `MIRROR는` ×1 (particle 는 attaches), `MrBeast가` ×1 (particle 가 attaches), `F란` ×1 (`F란` = "the F section", 란 attaches).
- **1 is a genuine eaten space — P8 key 52, `WTT홍콩`.** Evidence:
  - Source (`content34.py:199`, the ex-note for Q52): `WTT 홍콩 총결승은 12월 9일부터 13일까지 카이탁 체육관에서 열린다.` — space present.
  - SVG (`svg/p8-test.svg`): element `x=538.5 text='52. A — WTT '` (trailing space included) and `홍콩` at x=618.7; `text_w` measures the trailing space at 2.8 px, so the SVG placement is correct.
  - Rendered PDF (print AND web, PyMuPDF char-level): last `T` ink ends x=463.2 pt, `홍` ink starts x=464.0 pt — **gap 0.8 pt, no space glyph in the content stream**, vs 2.3–2.5 pt for every other inter-word gap on the same line (홍콩→총결승은 2.4 pt, 은→1 2.3 pt, 월→9 2.3 pt, 터→1 2.3 pt, 지→카 2.5 pt).
  - Control case — the *identical phrase* in the P4 gloss (`content34.py:161`): renders WITH the space (T ends 942.0 pt, space glyph 942.0–944.1 pt, 홍 starts 944.1 pt), and `pdftotext` extracts it as `WTT 홍콩` (1×) while the P8 key extracts as `WTT홍콩` (1×). All other Latin+space+Hangul instances in the issue survive extraction with their spaces (`LINE 계정/계정은/앱/전화번호`, `HBL 남자부` ×3, `ETtoday 인기`, `TSMC 주식`).
  - Visual: cropped the P8 card around key 52 (`crop-p8-key52.png`) — `WTT홍콩` reads joined, visibly tighter than `HBL 남자부` on the line above and than `홍콩 총결승은` on the same line; cropped the P4 gloss (`crop-p4-gloss-wtt.png`) — `WTT 홍콩` shows a normal space. Both crops viewed.
  - This is the exact D2 defect class from the ko core (spaces after Latin tokens before Hangul eaten in render). The coordinator's scan counted this abutment but mis-adjudicated it as a legitimate single-letter abutment; it is not — the space exists in the source and in the SVG and is dropped in the render.
  - Korean spacing: `WTT 홍콩 총결승` requires spaces between the event name, the place and the event noun; `WTT홍콩` joined is a spacing error in a printed key note.

## 5. TO-FILL / F-MAIL / red line

- **TO-FILL: exactly 1** — P2 weather box (`本週天氣　이번 주 날씨（待補）`): verified facts only (no cold air mass yet as of Dec 7; cooling signal ~Dec 14) + "12月14日到20日逐日氣溫，待中央氣象署一週預報公布後補上" + the English TO-FILL paragraph carried over verbatim ("Daily temperatures Dec 14-20: TO-FILL after the CWA weekly forecast."). No Dec 14–20 temperature is stated anywhere in the issue (full-text check). `TO-FILL` occurs 1× in the whole print text.
- **F-MAIL:** P7 readers' corner prints the editor's example letter (clearly labelled 「編輯範例」) + the deferral disclosure (VOL.7 promised real letters; none arrived; example repeated; promise rolls to VOL.9), with the Korean grey note `편집부 예시로, 실제 편지가 아니다. 약속은 VOL.9로 이어진다.` No reader letter invented. ✓
- **Red line:** no international politics; no Chinese domestic politics. Content is meteor/films/exhibition/concerts/marathon/sports/year-in-review/weather/LINE/lucky-bag — all clear. ✓

## 6. Gates re-run by me (final artifacts)

| Gate | Result |
|---|---|
| `checks.py` | **PASS** — 8 quotes exactly 2×; SIMP_ONLY_HITS []; chart dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`) |
| `freeze.py baseline` | **8/8** SVGs byte-identical; core SVGs unchanged by the run |
| `freeze.py diff --strict-cjk` | rc=1, adjudicated **PASS** — 5,039 added CJK, all Hangul (see §1); 54 added Latin strings, all Korean-note fragments |
| `p8.py extract --total 150` | **150/150** |
| `p8.py compare` vs core | **CLEAN**, missing=[], keydiff=[] |
| `occlusion_audit.py` | selftest OK, **0 flags** |
| `boxtitle_check.py` | 57 titles, 1588 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** (builder logged 1589 body lines; 1-line count difference, 0 defects either way — see §8 O4) |
| `spill_sweep.py` | 42 boxes, 212 candidates, **0 SPILL**, 212 OBSERVE (adjudicated non-spill) |
| `run.py` rebuild (REG dump) | TOTAL 150; all 8 SVG hashes reproduced byte-identical to KIT §5 |
| Print vs web text | byte-identical (98,851 B each) |
| Font minima, both PDFs | [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt; 0 spans < 9.75 pt |

No re-render was attempted (none needed for proofreading; the render lock was not touched).

## 7. Facts re-verified

- Weekdays via `date -d` (Asia/Taipei): Dec 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 21 Mon, 24 Thu, 30 Wed, 31 Thu — all as printed (incl. LINE deadline Thu Dec 31 23:59, 50嵐 rise Wed Dec 30, 冬至 Mon Dec 21, 平安夜 Thu Dec 24).
- Cross-page consistency checked while reading all 8 pages: Geminids peak Dec 14 22:00 / ZHR 150 / moonset ~21:33 / 3200 Phaethon; Dune 3 Dec 15 TW vs Avengers Dec 16 TW, US both Dec 18, IMAX to Dune; Monet Dec 12–2027-04-13, 57 works / 53 artists, 400/500; Andy Lau 20 shows from Dec 18, MIRROR 14 shows Dec 11–26, 張杰 Dec 20, Eason 26 from Dec 12; Taipei Marathon Dec 20 06:30, 9,000/19,000/~28,000, gold label; Dec 19 breakfast run ~12,000; Braves home triple Dec 16/19/20, 4–0 #1; HBL men Dec 14–20 / women Dec 19–27 Hsinchu; WTT finals Dec 9–13; Wrapped/Recap Dec 2–3; blueberry 60k+ likes, ETtoday #1; lucky bag 249/bag, 100,000 bags, 1 TSMC share top prize, draw Feb 19 2027; cold-air-mass definition 14°C, 30-yr average first arrival Dec 8; LINE deadline Dec 31 23:59; 健康幣 1,000+ coins; spoonbills ~1/3 in Tainan (七股/學甲); German Christmas Market Taoyuan Dec 18–20, 73 booths / 15 local, 中正路1188號. All agree across every page they appear on. The underlying facts were already verified against fresh sources in core round 3 (incl. a fresh web search for the German market); this fan-out changes no fact, and my re-read found no contradiction.

## 8. Visual check — all 8 cards viewed

- **P1:** masthead, badge `繁體中文正文　한국어 설명`, kicker, headline, three rail boxes, two gloss boxes, quiz heads — all in frame, no overflow.
- **P2:** `你呢？` Korean grey para 2 lines inside its box; weather TO-FILL box intact; rain photo + credit; no spill. Bottom white space in columns 2–3 (same as core).
- **P3:** four glosses 4 lines each in frame; Monet image + caption; ex 29–32 at top of column 2 (see O1); no overflow.
- **P4:** timeline chart + Korean grey line; gloss boxes in frame; schedule box + `你呢？` box fine; HBL one-line continuation at top of column 3 (same as core).
- **P5:** glosses in frame; ex 71 stem `年度回顧本地榜單，___稱霸。` intact; harbour photo + caption; lucky-bag box Korean grey line in frame.
- **P6:** timeline chart; gloss boxes in frame; 數字一覽 / 看流星雨三問 boxes fine. P6 byline wraps `월.` onto a second line — house byline style, same as core.
- **P7:** three vocab columns with Korean glosses, error clinic, sentence frame, readers' corner (example + disclosure), 8 quotes with Korean glosses + (N쪽), VOL.9 preview — all in frame.
- **P8:** sections A–F, writing + model essay (140字), full key list with Korean notes, `— 제1 —` to `— 제8 —` separators — all in frame, no overflow or footer intrusion. Key 52's `WTT홍콩` is visibly joined (Issue 1).

## 9. Observations (non-defects, no fix)

- **O1 — P3 ex 29–32 sit 107 px higher than the core (builder's observation, confirmed).** Measured in the SVGs: ex 29 y=1612.0 (core) vs 1505.04 (ko) — 106.96 px higher; ex 33 identical (x=1061, y=231) and P3-main ends at the same y=2357. Cause is the shortened P3 glosses (16 lines vs core 18) shifting the column break. Layout is valid, no overflow, no overlap — **not a defect**.
- **O2 — P3G2 gloss drops two work titles to 「모네 《수련》 등」 (builder's observation, confirmed).** The gloss lists only Monet's 《수련》; Van Gogh 《麥田與收割者》 and Picasso 《戴黑帽的女子》 remain in the article text on the same page, and Q37 tests only 《睡蓮》. No fact lost, key unaffected — **not a defect**.
- **O3 — P5G3 gloss drops the 「홍콩 애니메이션 전시 3개:」 lead-in (builder's observation, confirmed).** All three exhibitions' facts (names, venues, dates) are kept in the gloss. **Not a defect.**
- **O4 — boxtitle body-line count 1588 (mine) vs 1589 (builder).** 0 DEFECT / 0 OBSERVE in both runs; a 1-line counting difference, immaterial. **Not a defect.**
- **O5 — P3 headline 「劉德華紅館20場，星期五開唱」 wraps with 「唱」 alone on line 2; P5 lucky-bag article splits mid-phrase across columns.** Both are the same as the core (round-3 observations 2–3). Normal flow/wrap. **Not a defect.**
- **O6 — Ex. 71 周杰倫 vs MrBeast ambiguity.** Already noted in core round 3 (observation 6): the keyed answer is the first-named, Taiwan-local artist and the natural reading. **Not a defect, no change.**

## Issues

### 1. P8 key 52 note: eaten space — `WTT홍콩` should be `WTT 홍콩`

- **Location:** P8 key list, `— 제4 —` section, key 52 (`52. A — WTT홍콩 총결승은 12월 9일부터 13일까지 카이탁 체육관에서 열린다.`); source `content34.py:199` (the ex-note for Q52, registered as key 52); rendered in both PDFs (`Lucerna-VOL8-zh-tw-ko.pdf` and `Lucerna-VOL8-zh-tw-ko-web.pdf`, page 8) and `cards/p8-test.png`.
- **Defect:** the space between `WTT` and `홍콩` is present in the source and in the SVG but missing in the render (gap 0.8 pt vs 2.3–2.5 pt normal inter-word gaps on the same line; no space glyph in the PDF content stream). The identical phrase on P4 renders with the space. This is the D2 render-defect class (Latin-token space eaten before Hangul).
- **Fix:** do NOT edit the source note — it already reads `WTT 홍콩 총결승은 …` correctly. Fix the render path so the trailing space of the SVG text element `52. A — WTT ` survives into the PDF/PNG (investigate why the P8 key-note drawing path drops it while the identical P4-gloss construction at 18 pt keeps it; e.g. restructure the note so the space is not trailing inside its run, or fix the run-splitting/measurement for the P8 keys flow). Then re-render (following the lock procedure), verify the glyph gap (T→홍 ≈ 2.3 pt at 13 pt, space glyph present) in both PDFs, re-run all gates, and run a fresh full proofread round from scratch per SOP §8 — a single-issue fix still requires a full re-proof before FINAL.

**Verdict: NOT FINAL — 1 issues.**
