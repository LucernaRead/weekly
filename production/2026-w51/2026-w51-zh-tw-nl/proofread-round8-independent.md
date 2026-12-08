# Independent proofread round 8 — W51 zh-tw-nl build 10 (Hi-Life 10-share mechanism split)

- Agent: proof-zh-tw-nl-b10-r8-dec08 (independent; did not build this edition)
- Date: 2026-12-08
- Edition: `2026-w51-zh-tw-nl`, build 10, in `production/2026-w51/2026-w51-zh-tw-nl/`
- Basis: core-zh-tw build 10 (independent proofread round 8 FINAL, 0 issues) + this build's FIX-LOG + WEEKLY-KIT, all re-verified from scratch. The builder's round-7 self-proofread was NOT trusted; every check below was re-run by this round.
- Scratch: `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-nl-b10-r8-dec08/` (run-copy, gates, p1–p8 text dumps, string-check and measurement scripts, logs)
- Method: fresh scratch rebuild of all 8 SVGs from the edition sources (OUT repointed to the scratch copy, per the task note — the edition SVG dir was never written through); full text read of all 8 pages from the print PDF; all 150 keys re-verified against their stems; all gates re-run with the shared tools; facts re-checked against live sources; all 8 cards viewed.

## 1. SHA verification (measured with sha256sum, not copied)

| File | Bytes | SHA-256 | Claimed | Result |
|---|---|---|---|---|
| `Lucerna-VOL8-zh-tw-nl.pdf` (print) | 11,705,431 | `48fcdb52c3822a84df53bc60935bdc03a090c61879422f8e9b29e975eefa1e08` | same | MATCH |
| `Lucerna-VOL8-zh-tw-nl-web.pdf` (web) | 2,119,785 | `ec963ca2c69a6e95d4a01bf1c2f03d173faa4b0e42dc07490833183021d46362` | same | MATCH |
| `2026-w51-zh-tw-nl.text.md` | 56,099 | `f00fb73526d9acb8d997ceaff90776248758f7a2c692295dc51fc5f78988ed14` | same | MATCH |
| `ABSTRACT.txt` | 341 | `084c0e87b0305708a253895835fcaa331ae24e49ac65cb321619bbf261e7ef3f` | `084c0e87…` (unchanged) | MATCH |

SVG hashes (first 16) also match the KIT build-10 table exactly on all 8 pages
(p1 `9ae9baa07f03149e`, p2 `3c0c13744fdea872`, p3 `020d8b8bdf0b6c73`, p4 `067ef868cf69d34d`,
p5 `033cedcb2482b329`, p6 `137ceca9b804e0b1`, p7 `d464ce9cf82fa56a`, p8 `28ce6c484d7e7020`).

## 2. Gates re-run from scratch (real outputs, logs in scratch/gates/)

- **run.py: rc=0, TOTAL 150** (by level A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38;
  by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1); 0 `FLOW OVERFLOW` /
  `HEAD TOO WIDE`. Flow ends: P3-main y=2357, P5-main y=2507, P7-b1 y=1543 (≤1560),
  P8-keys y=2301 (≤2560). Scratch rebuild SVGs are **byte-identical 8/8** to the edition SVGs.
- **checks.py: PASS, rc=0** (run in the scratch copy against the freshly rebuilt SVGs):
  all 8 quotes exactly 2×; `SIMP_ONLY_HITS []`; p4 chart dots `[188.0, 483.88, 1075.62, 1371.5]`
  and p6 dots `[188.0, 385.25, 582.5, 977.0, 1371.5]` exact.
- **freeze.py baseline: 8/8, rc=0** — all 8 SVGs byte-identical on re-run; core SVGs unchanged by the run.
- **freeze.py diff vs build-9 SVGs (cascade scratch freeze-baseline/svg): ONLY p5 changed** —
  p5 +28/−8 strings, +46 CJK, +5 Latin; p1–p4/p6–p8 +0/−0. Exactly as claimed.
- **freeze.py diff vs core build-10 SVGs, --strict-cjk: rc=1, STRICT-CJK FAIL** — the standing
  fan-out adjudication, unchanged: only added CJK are 荷/蘭/語 (P1 badge/footer
  "繁體中文正文　荷蘭語講解"); added Latin strings 592 = the Dutch explanation layer.
  (My 592 matches the builder's own build-10 freeze-diff.log total exactly; the 589 in the
  FIX-LOG build-9 section was the pre-split count.)
- **p8.py extract: 150/150, rc=0. p8.py compare vs core build-10 P8: CLEAN, rc=0**
  (`missing=[] extra_count=0 uncertain=[] keydiff=[]`). No key changed in build 10.
- **occlusion_audit.py: selftest OK, 0 flags, rc=0.**
- **boxtitle_check.py: 49 titles, 837 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal, rc=0.**
- **spill_sweep.py: 42 boxes, 0 SPILL, 172 OBSERVE, rc=0** (same 172 as the builder; the +4 vs
  build 9 are reflow re-appearances of the same adjudicated edge-proximity classes).
- **D2 scan v2 (builder's d2-scan2-build10.py, re-run): print 1,366 / web 1,366 junctions,
  identical sets; 798 NOSPACE / 568 UNMATCHED; 0 SPACE verdicts.** Matches the builder exactly.
- **Print/web text identity:** `pdftotext -layout` 110,131 B each; raw byte-diff is one line only
  (the known P1 masthead spacing artifact, `Lucerna   VOL.8` vs `Lucerna  VOL.8`, same as round 1);
  whitespace-normalised identical. Plain `pdftotext` 51,335 / 51,336 B, identical after
  blank-line normalisation. Font minima per page identical on both PDFs:
  [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt; 0 spans below 9.75 pt.

## 3. P8 last baseline — measured by me from PDF span origins (never the flow cursor)

Print AND web PDFs agree exactly: lowest key-span origin **y=1907.0 pt** (key 38 row:
`38. 20 —` at x=66.0, with ` 劉德華` and the Dutch note on the same row; keys 78/117 at
y=1906.6); footer baseline **y=1968.0 pt** (`Lucerna … Pagina 8 van 8` spans at 12.75 pt).
**61.0 pt clear.** SVG p8 max text y 2624.0 px = footer. Identical to build 9 (P8 SVG byte-identical).

## 4. Build-10 split wording — verified in sources, SVGs, .text.md, and both PDF text layers

- Para `content56.py:32` is **byte-identical to core build 10**: "登錄序號抽台積電股票1張
  （2名，約231萬元）及現金1萬元（20名），2027年2月19日開獎；開卡立即抽台積電股票10股
  （300名），當場揭曉。" Fiche lines `:126–128` byte-identical to core:
  "現金獎：1萬元，20名" / "二獎：台積電10股，300名，開卡立即抽" / "登錄抽開獎：2027年2月19日".
- Dutch gloss `:34` carries the split: "Met het serienummer maak je kans op 1 aandeel TSMC
  (2 winnaars) en 10.000 dollar contant (20 winnaars); de trekking is op 19 februari 2027.
  Bij het openen van de kaart maak je meteen kans op 10 aandelen TSMC (300 winnaars)."
- Fiche box measured in SVG: rect y=1841.6, h=570, bottom=2411.6; Dutch grey para last line
  y=2388.5 → **23.1 px inside the box**. All 6 fiche lines + grey para render inside it on the P5 card.
- Untouched as required: para `:33` (registration Dec 9–Feb 17, Feb 19 draw); ex. 70 key C
  ("De hoofdprijs is 1 aandeel TSMC."); ex. 76 key 2月19日 (note "De trekking van de
  gelukszakjes is op 19 februari 2027." — the registration draw). Fiche grey para
  ("Hoofdprijs: 1 aandeel TSMC (2 winnaars). Trekking 19 februari 2027.") states the top prize
  + its Feb 19 draw only — still true, mirrors the core's untouched line.
- Whole-edition negatives (sources + SVGs + .text.md + both PDF text layers):
  `登錄序號可以抽台積電股票1張` 0×; old Dutch "of 10 aandelen (300 winnaars); de trekking
  is op 19 februari 2027" 0×; old fiche adjacency (二獎 line directly followed by 登錄抽開獎)
  0×; `een derde` / `Een derde` 0×; `zwartmasker*` / `zwartkop*` / `Zwarte lepelaars` /
  `zwarte lepelaars` 0×; `冬至12月21日` 0×; `12月9日開賣` 0×.
- Counts (both PDFs and .text.md): 四分之一 ×5, 三分之一 ×2 (the two MCQ distractors only),
  `Een kwart` ×3, `冬至12月22日` ×1, `12月1日開賣` ×1.
- **Check-method note (my own run, for the record):** my first string-check script collapsed
  whitespace to single spaces and "failed" 4 long strings — a check-method artifact: PyMuPDF
  `get_text()` breaks lines mid-word ("登錄序號抽台\n積電股票"), so the collapsed text contains
  a space the check string does not. Re-running with all whitespace stripped, all checks PASS
  in both PDFs (27/28 in my 28-check set; the one remaining "FAIL" was my own malformed
  negative — "二獎：台積電10股，300名" with a trailing newline becomes a substring of the NEW
  line once whitespace is stripped; the corrected negatives — old adjacency and old
  "開獎：2027年2月19日" — are absent in both PDFs). This is the same `-layout` column-interleaving
  artifact class the builder noted; it is not a content defect.

## 5. Full text read (all 8 pages, print PDF) + all 150 keys re-verified against stems

Read every page's text in full and checked every key against its stem/options/article.
Spot results (full key list is in the P8 section of the edition; all 150 match):

- P1: Geminid maximum Dec 14 (Mon) 22:00, ZHR up to 150, moonset 21:33; Dune Dec 15 (Tue),
  Avengers Dec 16 (Wed), NA Dec 18; keys 1–10 all correct (1 B, 2 C, 3 A, 4 B, 5 150,
  6 法厄同, 7 極大期, 8 IMAX, 9 18, 10 2).
- P2: warm winter 31–32 °C, cold-front threshold Taipei <14 °C, 30-yr average first front Dec 8;
  LINE deadline Dec 31 (Thu) 23:59; 健康幣 from Dec 1, 1,000 coins, 15,000+ outlets;
  50嵐 north from Dec 30 (Wed), +5元; keys 11–28 all correct (23 B 15 °C = 32−17; 24 A 45元).
  Weather box still carries the **TO-FILL marker** — see §8, carried open item.
- P3: Monet caption corrected (AIC 1906, "圖中這幅並非富邦美術館展出的版本"); 57 works / 53 artists;
  劉德華 20 shows Dec 18 (Fri) onward, dates sum to 20 (4+4+4+4+4); 台中耶誕嘉年華 Dec 14 (Mon);
  德國耶誕市集 Dec 18 (Fri)–20 (Sun); keys 29–46 all correct (41 B 1天; 42 A 100元).
  Pre-existing flow orphan "過。" at column-2 top — identical to the core, see §8.
- P4: marathon Dec 20 (Sun) 06:30, 9,000 + 19,000 = 28,000; timeline dots on Dec 16/17/19/20,
  none on Dec 18 (checks.py coordinates exact); keys 47–64 all correct (59 C 3場 on Dec 19:
  2 basketball + breakfast run; 60 B 4天).
- P5: split para/gloss/fiche render correctly (see §4); ex. 70 C, ex. 76 2月19日; keys 65–82 all
  correct (77 B 498; 78 C 50; matching 79–82 a/b/c/d). Ex. 71 key 周杰倫 — the carried
  周杰倫-vs-MrBeast ambiguity, not a defect (core round 3).
- P6: band header `Kleine lepelaars`; para/gloss/fiche 四分之一 / een kwart; keys 83–100 all
  correct (84 B 1天; 86 A 6天; 90 C; 97 四分之一; 98 七股).
- P7: three language columns; error clinic (incl. the Dec 19 breakfast-run vs Dec 20 marathon
  correction); 8 phrases of the week verbatim from this issue's articles (checks.py 2× each);
  VOL.9 preview "冬至12月22日、平安夜8年最大滿月12月24日"; keys 101–112 all correct.
- P8: true/false 113–118 (113 A, 114 A, 115 B, 116 A, 117 A, 118 B); quiz 119–128 (incl. 128 C);
  fills 129–138 (133 四); reading 139–143 (139 C, 140 C, 141 C, 142 A, 143 C); dialogue
  144–149 (144 B, 145 A, 146 B, 147 B, 148 A, 149 B); writing 150 with model answer.
  **Model answer independently counted: 140 chars** (matches the "140 tekens" key note and the
  120–180字 task range).
- Weekdays verified with `date -d` (Asia/Taipei): Dec 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri,
  19 Sat, 20 Sun, Dec 31 Thu — every weekday label in the edition matches. Feb 19, 2027 is a
  Friday (no weekday stated for it in the edition).

## 6. Facts re-checked fresh against sources (not the builder's citations)

- **(a) 10-share split — CONFIRMED.** applealmond.com/posts/334947: "抽獎分為「序號登錄抽大獎」
  及「開卡立即抽」兩種方式。第一重：登錄序號抽台積電股票、萬元現金 — 頭獎 台積電股票1張
  (1,000股) 2名; 神秘大獎 現金10,000元 20名; 這兩項大獎都必須在指定期限內完成抽獎序號登錄，
  並等到2027年2月19日統一抽出。第二重：開卡立即抽 — 台積電股票10股 300名; "與登錄序號抽出的
  整張台積電股票是不同獎項". Registration 2026/12/9–2027/2/17 23:59; draw 2027/2/19 15:00.
  Corroborated by WalkerLand and blocktempo. The edition's split wording matches exactly.
  Side check: "約231萬元" for 1張 — TWSE official data: TSMC close Dec 2 = 2,310 (= exactly
  231萬元 per 1,000-share lot), Dec 3 = 2,315; the 226萬 figure in blocktempo uses the Dec 4
  close. 約231萬元 is correct for the news window.
- **(b) 冬至 Dec 22, 2026 — CONFIRMED.** Solstice instant 2026-12-21 20:50 UTC = Dec 22 04:50
  Taiwan time (CWA; Taipei Astronomical Museum 2026 almanac likewise Dec 22 04:50). Dec 21 is
  the UTC date.
- **(c) Hi-Life 249元福袋 on sale Dec 1 — CONFIRMED.** applealmond table: 羊年福袋 249元 12/1
  開賣, 10萬袋; 發財卡 100元 12/9. (Dec 9 is the card, not the bag.)
- **(d) Spoonbill 四分之一 — CONFIRMED.** HKBWS 2026 International Black-faced Spoonbill Census
  (released Mar 20, 2026): global 7,746; Taiwan 4,719; Tainan 2,034. 2,034 ÷ 7,746 = 26.3% ≈
  四分之一 ("roughly one in four winters in Tainan" — bird.org.tw / Wild Bird Federation Taiwan).
- **(e) 平安夜滿月 Dec 24 — CONFIRMED.** Taipei Astronomical Museum (via CNA/PTS, Dec 3):
  full moon Dec 24, 09:28 Taiwan time, ~356,738 km, "自2018年以來的最大滿月" — 2018→2026 = 8 years.
  The same release confirms the Geminid maximum Dec 14 with ZHR up to 150 (P1).

## 7. KIT §5 MCQ key balance — recounted from the live registry

Ran the five content modules in one process in the scratch copy and counted the registry
(79 MCQs: 單選 67 + 完形單選 12): **A 27 / B 25 / C 27** — matches the KIT claim exactly.
A keys: 3, 11, 14, 24, 29, 32, 42, 48, 52, 65, 69, 83, 86, 89, 92, 102, 108, 113, 114, 116,
117, 119, 120, 124, 142, 145, 148. B keys: 1, 4, 12, 15, 23, 30, 33, 41, 49, 51, 60, 66, 68,
77, 84, 87, 106, 111, 115, 118, 121, 144, 146, 147, 149. C keys: 2, 13, 16, 31, 34, 47, 50,
59, 67, 70, 78, 85, 88, 90, 91, 104, 109, 122, 123, 125, 126, 127, 128, 139, 140, 141, 143.
Spot keys: ex. 70 = C, ex. 76 = 2月19日, ex. 90 = C, ex. 97 = 四分之一, ex. 98 = 七股,
ex. 128 = C — all correct. The KIT balance line added in build 10 is present and accurate.

## 8. Carried open item (not a defect) and adjudicated observations (not defects)

- **Carried open item: P2 weather-box TO-FILL.** The box still reads "12月14日到20日逐日氣溫，
  待中央氣象署一週預報公布後補上" / "TO-FILL nadat het weekbericht van het CWA is verschenen."
  The CWA 1-week forecast is not published until ~Dec 13 (today is Dec 8); no temperatures were
  invented. This is the same carried item as in every prior FINAL round (core round 6, this
  edition's rounds 4/6), filled by the core's fill round. It does not block this verdict.
- **Adjudicated: .text.md export header.** The export opens with the title line and
  "## Page N" headings; per the settled adjudication this is the shared export template,
  not a defect for this edition. Not rewritten, not blocking.
- **Adjudicated: P3 "過。" flow orphan** at column-2 top — the tail of the Dune article flowing
  across columns; pre-existing standard flow, identical to the core. Not a defect.
- **Adjudicated: D2 NOSPACE/UNMATCHED classes** (798/568, 0 SPACE). The "七股en" / "工展會samen"
  joins seen in raw PyMuPDF extraction are line-break join artifacts: the source strings contain
  the spaces ("de wetlands van 七股 en 學甲 zijn…", "voor de 工展會 samen?"), the D2 scan
  measures real glyph gaps (0 SPACE verdicts), and the P5/P6 cards show the spaces. The P8 key-91
  note "Wetlands七股/學甲" renders with a measured 1.39 pt gap (UNMATCHED, not SPACE) — the same
  junction as in build 9, P8 SVG byte-identical, accepted in prior FINAL rounds.
- **No other observations.** No overflow, overlap, cut-off, footer intrusion, or clipped line on
  any of the 8 cards; no spelling/grammar error found in the Dutch layer beyond the above
  (Dutch notes were read in full against the Chinese text they explain); no stale Dutch wording
  remains anywhere (full grep of all five content modules).

## 9. What build 10 changed vs build 9 — confirmed minimal

Only `content56.py` changed (para :32, gloss :34, fiche :126–128, fiche box 470→570). Freeze
diff vs build-9 SVGs proves only p5 changed; p8 compare proves no key changed; the KIT balance
line is the only KIT addition. No commit, no push, no lint run, no other edition or the core
touched by this round.

**Verdict: FINAL — 0 issues.**
