# Independent proofread — W51 nl-ko, round 4 (FIX4 build)

Proofreader: independent R4 (fresh run, nothing taken on trust from builder / fix agent / R1 / R2 / R3).
Date: 2026-12-09 ~01:48–02:30 EST (06:48–07:30 UTC). Edition dir: `production/2026-w51/2026-w51-nl-ko`.
Scratch (all logs/scripts/crops): `hidden_files/w51/scratch-proof-nl-ko-r4-dec08/`.
SOP read in full first: `hidden_files/w51/SOP-2026-w51.md`. Kinsoku sweep: NOT applicable (ko reader; no Japanese line-break rules for the Korean layer).

**Verdict: FINAL — 0 issues.**

## 1. SHA verification — all 4 match exactly (checked at start AND end of run)

| File | SHA-256 | Bytes | Expected |
|---|---|---|---|
| `2026-w51-nl-ko.text.md` | `2ded511780b11cf70e4314833eba027c7d3b85741abf5981dbe293aba56bf411` | 57,121 (1,355 lines) | match |
| `Lucerna-VOL8.pdf` (print) | `741f4e6ece79c2a645e0b20dbd1c2042edca693d8571b1c646eebd2dce3cb3eb` | 22,615,054 | match |
| `Lucerna-VOL8.web.pdf` (slimmed) | `ea80c8b2121bcc526c7fab737d6a4c9c6866539c4309d150ca8e9f6a99c69f17` | 739,518 | match |
| `ABSTRACT.txt` | `a702550bafd10e697aa9ce3d90c6ed635715dc001a1e4873bceb9609988ea70c` | 544 (unchanged) | match |

ABSTRACT.txt content (SHA unchanged since R3, re-read): Korean single line, VOL.8, 14–20 Dec 2026, Buma 17 Dec, advice ~15 Jan, Top 2000 full list Mon 14 Dec, round 17 last before winter break, Serious Request Arnhem Glass House, fatbike from 14, Senate vote Tue 15 Dec, A2–B2, 150 exercises, Korean explanations, answers p. 8. All facts match the edition.

## 2. THE TWO FIXES — both VERIFIED FIXED, and nothing else changed

### Fix — Q48 + Q124: key A→B, note 0-1 → 1-0
- `content34.py:161` (Q48): key `"B"`, note `페예노르트는 원정에서 빌럼 II에게 1-0으로 졌다`; stem unchanged (`Feyenoord verloor bij Willem II met... A. 0–1 · B. 1–0 · C. 1–1`).
- `content8.py:39` (Q124): same change, `f.ex(...)` form.
- text.md:1151 (Q48) and text.md:1303 (Q124) both read `B (페예노르트는 원정에서 빌럼 II에게 1-0으로 졌다)`.
- Article support — text.md:469: `Feyenoord verloor verrassend met 1–0 bij hekkensluiter Willem II.` Home-first score (Willem II 1, Feyenoord 0), Feyenoord lost AT Willem II — key B is the only correct key for both stems.
- Diff vs the FIX4 pre-fix copy (`scratch-fix-nl-ko-q48-dec08/text-before-fix4.md`): **exactly 2 lines** — 1151 and 1303, each `A (… 0-1로 졌다)` → `B (… 1-0으로 졌다)`. Size 57,115 → 57,121 B (+6, the two `으`).
- SVG hash delta vs pre-fix: only P8 changed (`dd6d45e5…` → `b44b9d9c…`); P1–P7 byte-identical.
- Q47 stays B (PSV 2-1 at AZ — article: `PSV won pas in de slotfase bij AZ: 1–2`); Q62 untouched — `content34.py:195` still reads `틀림: 페예노르트는 0-1로 졌지 이긴 게 아니다`, and the P8 card shows the same line (see §4). The Q62 note is subject-first (Feyenoord 0–1), factually correct against the article, and was specified untouched in the brief; the convention differs from Q48/Q124 (home-first 1–0) but both readings are correct — recorded, not counted as an issue.
- `0-1로 졌다` occurs 0× in text.md, both `.py` files, and both PDF text layers; `1-0으로 졌다` occurs 2× in each.
- Core-nl untouched (verified independently): core `content34.py:126` still reads `Marquês`; core `content7.py` still carries U+FF1A ×12; both core files still dated Dec 7 15:27. The fixes are in-map, edition only.

### Fix 2 (FIX3, re-verified) — P4 darts name + Q105 colon
- `José Marques` (no circumflex) in text.md:479, P4 SVG, content34.py:126, both PDF text layers (default + `-raw`, line 1045 in each).
- `Marquês` **0×** in text.md, all 8 SVGs, all `.py`, both PDF text layers. `Marques` 1× in each of text.md / P4 SVG / content34.py / both PDF layers. (Note: one intermediate `grep -c` in this run transiently returned 0 for the web layer; re-checked twice directly — both layers contain `José Marques` at line 1045 and their md5sums are identical. Not a discrepancy.)
- Q105 note `wij + zullen: zullen horen` with the space after the ASCII colon in text.md:1265, content7.py:37, P8 SVG, both PDF layers. `zullen:zullen` 0× everywhere; U+FF1A **0** in text.md, all 8 SVGs (visible + raw files), all `.py`, both PDF layers.

### Web PDF slim — verified, not assumed
- `Lucerna-VOL8.web.pdf`: **8 DCTDecode image streams, 8 images** — all images JPEG, 0 Flate image streams. (Print PDF: 0 DCTDecode / 102 FlateDecode, as expected for the CairoSVG full render.)
- pdftotext print vs web: **byte-identical** in all three modes — default 55,639 B each, `-layout` 116,881 B each, `-raw` 54,568 B each.

## 3. Gates re-run from scratch — all green

| Gate | Result (my own run) |
|---|---|
| `run.py` (scratch copy, never in edition dir) | rc=0, **TOTAL 150**, 0 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE. Produced SVGs **8/8 byte-identical** to shipped. |
| `freeze.py baseline` (edition self-reproduction) | **8/8 SVGs byte-identical**; shipped SVGs unchanged by the run (core-integrity re-hash). P8 produced `b44b9d9c…` (the fixed one). |
| `freeze.py diff` core-nl vs nl-ko | rc=0; added CJK **3,662** (was 3,660 in R3 — +2 is exactly the two `으` in `1-0으로`); added Latin **128** (was 126 — +2 is exactly the two changed P8 answer-note strings). |
| `p8.py extract` | noted set **150/150**. |
| `p8.py compare` vs core | **CLEAN**, missing=[], extra_count=0, uncertain=[], keydiff=**[48, 124, 137, 138]** (48/124 deliberate fix + inherited 137/138). |
| `occlusion_audit.py` (real run, selftest first) | selftest OK (all 6 planted classes fired, clean controls silent); **0 flags**. |
| `boxtitle_check.py` | 39 titles, 512 body lines, **0 DEFECT, 1 OBSERVE** — P4 `SPEELRONDE 16: NOG ONBEKEND` +40.5 px (inherited; see §5). |
| `spill_sweep.py` | 26 boxes, 147 candidates, **1 SPILL, 146 OBSERVE** — the SPILL is the inherited P2 item (see §5). Tool exits 1 on any spill; the item itself is adjudicated below, not a defect. |
| `pdftotext` print vs web | **byte-identical** (default 55,639 B; `-layout` 116,881 B; `-raw` 54,568 B — each +6 vs R3, exactly the two `으`). |
| D2 `eaten_space_scan.py` | print align **1.0000**, **215** intended Latin↔CJK spaces, **0 EATEN**; web identical; sets identical. |
| P8 baseline (real PDF span origins) | last content baseline y_svg **2551.30** (`115. A —`, 10.125 pt), footer 2624.00, gap 72.70; min answer font 10.125 pt; bottom check True (2551.30 ≤ 2560). Keys-region spans 637. |
| Three-way 150-key check (fresh registries dumped by me from runcopy + corecopy) | **150/150 accounted** (see §3a). |
| `style_check.py` (print PDF vs svg) | rc=0; pages 8; min fonts P1–P7 11.62 pt, P8 10.12 pt; paper #fbfaf6 present; VOL.4/VOL.5 count 0; badges 144, **no mismatches**; badge non-ASCII hits none. "Fills outside palette" lists the same 9 pre-existing chart/photo colours as R3. |
| `pdf_edge_scan.py` | 8 pages, **0 TOUCH, 0 NEAR** (min distances ≥35.3 pt). |
| Full non-ASCII scan (visible SVG `<text>` + text.md + .py) | U+FF1A **0** everywhere. Visible non-Hangul CJK: only map-allowed `　` ×117, `｜` ×1, `『』` ×1. Raw-file-only `三色蛾` ×1 in the P1 image `<title>` (pre-existing, not rendered text). `으` count 11 → 13 (the fix). The one remaining `ê` in visible text is the legitimate Dutch word `enquête`. (Script exits 1 because it flags the 3 map-allowed chars; same as R3.) |

### 3a. Three-way 150-key check (detail)
- (a) Registry vs core registry: **145/150** identical; diffs only Q48 (B vs A — the fix), Q124 (B vs A — the fix), Q137/Q138 (Korean translation keys), Q150 (writing key, reader-language).
- (b) Registry vs printed P8 keys (p8.py extract): **149/150** exact; only Q150 `✓` by design.
- (c) Key-in-article, token-aware, body = text.md before the `## Answers` appendix: **89 Dutch-token attested + 58 letter keys OK + 1 design note (Q150)**; missing only Q46 `1981` (arithmetic, 2000−19) and Q59 `scoorde` (conjugation-derived past tense) — both adjudicated in R1/R3, keys identical in the core registry. **Total accounted 150/150.**

## 4. Full read — text.md (1,355 lines, all read) + all 8 cards viewed

- All 150 answers cross-checked against stems/article while reading; spot results: chart 41+29+18+12=100 (Q87), 41+29=70 (Q85), 2000−19=1981 (Q46); perfectum heeft geschreven/gewerkt/gestaan, hebben meegezongen; past tense won/maakte/scoorde/reed; gaan + infinitive end-position (Q76–79); als-clause inversion (Q109–111); sentence building word order (Q97–100, Q133–136); matching keys Q25–28 and Q141–144 verified against the option-letter order on the page; translation keys Q137–140 match their sources.
- P8 section A stems Q113–120 re-checked against their options on the card: 113 B (17), 114 A (15), 115 A (19), 116 A (13), 117 B (35), 118 B (15), 119 A (18), 120 A (3) — all match the registry.
- P8 card viewed in full: Q124 stem (`Feyenoord verloor bij Willem II met... A. 0–1 · B. 1–0 · C. 1–1`) and answers block both clean; 2× crops viewed — Q48 (`48. B — 페예노르트는 원정에서 빌럼 II에게 1-0으로 졌다`, one clean line, aligned with Q47/Q49) and Q124 (same, aligned with Q122/Q123); Q47 B, Q62's unchanged note, and Q105's spaced colon all confirmed on the card. Answers block ends well above the footer.
- P4 card viewed in full: article sentence (`Feyenoord verloor verrassend met 1–0 bij hekkensluiter Willem II`), `tegen José Marques (vrijdag 18 december, avondsessie)`, Q47/Q48/Q62 stems, and the `SPEELRONDE 16: NOG ONBEKEND` title extending into the blank right margin, overlapping nothing.
- Cards P1–P3, P5–P7 all viewed: no overflow, overlap, footer intrusion, or missing credit. Photos with credits on P1 (Binnenhof 1934), P2 (Westertoren), P3 (Amsterdam boat), P4 (Oranje 1912), P5 (Malaysia island), P6 (Amsterdam cyclists), P7 (bookshop), P8 (fountain pen). P6 chart bars match 41/29/18/12.
- Dates/weekdays: no date-bearing text changed in FIX4; R3's `date -d` verification (Europe/Amsterdam) stands and was spot-checked against the unchanged text (17 Dec Thu, 15 Dec Tue, 18 Dec Fri, 13 Dec Sun, 19 Dec Sat, 14 Dec Mon, 24 Dec Thu, 4 Jan 2027 Mon, 28 Feb 2027 Sun — every weekday claimed in the paper matches). Advent: 20 Dec 2026 is the 4th Sunday of Advent ✓.
- P7 sentence-of-the-week: all 8 quotes verified verbatim against their source articles, page refs correct (pp. 1, 1, 2, 2, 3, 4, 5, 6). "na 21 jaar Sinterklaasjournaal" (P7 A2 column) is core-inherited and consistent with the article's "ruim twintig jaar" — not a defect (adjudicated R3).

## 5. Inherited adjudications — verified independently, not overturned

1. **P2 SPILL +7.77 px** (`lijnnummers IC, ICD en S.`, box bottom 1099.8, y=1107.5): verified on the P2 card — the line sits on plain paper below the WIST JE DAT? box, fully legible, with a clear gap before the next box (`EN JIJ?`); overlaps nothing. Inherited core item, not a defect.
2. **P4 boxtitle OBSERVE +40.5 px** (`SPEELRONDE 16: NOG ONBEKEND`): viewed on the P4 card — the title extends into the blank right margin and overlaps nothing. Inherited, not a defect.
3. **keydiff=[137, 138]** (inherited) + [48, 124] (this fix): expected Korean translation keys + the deliberate fix (verified in §3a).
4. **5 TO-FILL items deferred to VOL.9** (KIT §TO-FILL: T1 Top 2000 top 10, T2 full list, T3 Belastingplan vote, T4 Speelronde 16 results, T5 reader letters): all presented in the paper as previews/promises with VOL.9 wording; no invented numbers; no literal `TO-FILL` string is reader-facing (0 in all 8 SVGs).
5. **Q46 `1981`** (arithmetic, 2000−19) and **Q59 `scoorde`** (conjugation-derived) — both keys identical in the core registry; not article-attested by design, as adjudicated.
6. **Q22 note**: faithful Korean translation of the core's note; article text unchanged (`9,5 procent erbij in twee jaar`). Not a defect.
7. **Q62 note convention**: subject-first `0-1로 졌지` vs home-first `1-0` in Q48/Q124 — both factually correct; Q62 specified untouched in the brief. Recorded in §2, not an issue.

## 6. Notes (non-blocking, no action for this edition)

- Render lock: never claimed by this proofreader (no rendering done — run.py ran only on a scratch copy). Lock directory was empty at start of run and is empty at end; nothing removed.
- WEEKLY-KIT.md Deliverables section still carries older build SHAs/sizes, and its prose summary still writes `Van Gerwen–Marquês`; the current build's SHAs live in FIX4-LOG.md. Production record only, not reader-facing; recorded here for the coordinator, not counted as an issue (same note as R3).
- Nothing in the edition dir was modified except this report. No git operations, no publish/commit/push, no index.json edits, no other edition touched. No EDQUOT encountered (disk 72% used at end of run).

**Verdict: FINAL — 0 issues.**
