# Independent proofread — W51 nl-ko, round 2 (FIX2 build)

Proofreader: independent R2 (fresh run, nothing taken on trust from builder / fix agent / R1).
Date: 2026-12-09 ~02:00 UTC. Edition dir: `production/2026-w51/2026-w51-nl-ko`.
Scratch (all logs/scripts/crops): `hidden_files/w51/scratch-proof-nl-ko-r2-dec08/`.
Kinsoku sweep: NOT applicable (ko reader; no Japanese line-break rules for the Korean layer).

## 1. SHA verification — all 4 match exactly

| File | SHA-256 | Bytes | Expected |
|---|---|---|---|
| `2026-w51-nl-ko.text.md` | `4e3bc018cc9341c556c4528010d45229ffb3f6eec9fa6e25b2d842977e1ac35e` | 57,115 (1,355 lines) | match |
| `Lucerna-VOL8.pdf` (print) | `7f369bf2f1fbae24a90b5bc393c5ea022567106476d8f9c8a7471dc3cd22817d` | 22,615,111 | match |
| `Lucerna-VOL8.web.pdf` | `6147cbabf993ac6ebf89b1a474d01da5dbf01dd82482ccae21e0cc67db915a85` | 1,866,136 | match |
| `ABSTRACT.txt` | `a702550bafd10e697aa9ce3d90c6ed635715dc001a1e4873bceb9609988ea70c` | 544 (unchanged) | match |

ABSTRACT.txt read: Korean single line, VOL.8, 14–20 Dec 2026, Buma 17 Dec, advice ~15 Jan,
Top 2000 14 Dec (Monday), round 17 last before winter break, Serious Request Arnhem,
fatbike from 14, Senate vote Tue 15 Dec, A2–B2, 150 exercises, answers p. 8. All facts match the edition.

## 2. THE FIX (R1 defect: fullwidth colon U+FF1A in P8 Q105 note) — VERIFIED FIXED

- `：` count = **0** in text.md, in all 8 SVGs, in all 5 `content*.py`, and in both PDFs'
  text layers (default + `-raw` pdftotext).
- text.md diff vs pre-fix copy (`scratch-fix-nl-ko-dec08/text-before-fix2.md`): **exactly one line** —
  line 1265, `：` → `:`.
- Q105 note now reads `wij + zullen:zullen horen` (text.md:1265, content7.py:37, p8-toets.svg
  `105. zullen — wij + zullen:zullen horen`, both PDF text layers, P8 card 2× crop viewed:
  one clean line, ASCII colon, no overlap/truncation, aligned with Q104/Q106/Q107).
- Only P8 changed vs build 4 (text level, verified independently): my freeze diff
  (core vs FIX2) vs the fix agent's build-4 freeze diff differ ONLY in the Q105 strings
  (added: `'105. zullen — wij + zullen:zullen horen'`; removed: `'105. zullen — wij + zullen'`,
  `'zullen horen'`); P1–P7 added/removed string sets identical. Note: no build-4 SVG copy
  was retained anywhere, so byte-level P1–P7 hash equality vs build 4 could not be
  re-derived by me; the text-multiset proof above is the substantive check, and my own
  freeze baseline reproduces all 8 current SVGs byte-identically (see §3).
- Non-ASCII sweep (my own script, visible SVG `<text>` + text.md + .py): only map-allowed
  non-Hangul characters remain — `｜` ×1 (`설명｜`, P1), `『』` ×1, U+3000 separator.
  Raw-file-only `三色蛾` ×1 is the masthead moth logo `<title>`, not rendered text (same as nl-es).

## 3. Gates re-run from scratch — all green

| Gate | Result (my own run) |
|---|---|
| `run.py` (scratch copy, never in edition dir) | rc=0, **TOTAL 150**, 0 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE. Flow ends identical to FIX2 (P1-headline 1408, P8-ex 884, P8-keys 2444, P7 col3 1918.0). Produced SVGs byte-identical to shipped 8/8. |
| `freeze.py baseline` (edition self-reproduction) | **8/8 SVGs byte-identical**; shipped SVGs unchanged by the run. P8 hash `bf94fe51…` (= FIX2 claim). |
| `freeze.py diff` core-nl vs nl-ko | rc=0; added CJK **3,660** (unchanged from build 4), all Hangul + map chars only (verified per-char from the JSON: zero non-Hangul outside `　『』｜`); added Latin **125** — the +1 vs build 4 is exactly the fixed Q105 string `'105. zullen — wij + zullen:zullen horen'` (p8, unexpected-Latin set diff 122 vs 121). |
| `p8.py extract` | noted set **150/150**. |
| `p8.py compare` vs core | **CLEAN**, missing=[], extra_count=0, uncertain=[], keydiff=**[137, 138]** (expected). |
| `occlusion_audit.py` (real run, selftest first) | selftest OK (all 6 planted classes fired, clean controls silent); **0 flags**. |
| `boxtitle_check.py` | 39 titles, 512 body lines, **0 DEFECT, 1 OBSERVE** — P4 `SPEELRONDE 16: NOG ONBEKEND` +40.5 px (inherited; see §5). |
| `spill_sweep.py` | 26 boxes, 147 candidates, **1 SPILL, 146 OBSERVE** — the SPILL is the inherited P2 item (see §5). Core run for comparison: same 1 SPILL at identical coordinates. |
| `pdftotext` print vs web | **byte-identical** (default 55,633 B each; `-raw` 54,562 B each). |
| D2 `eaten_space_scan.py` | print align 1.0000, 8 intended Latin↔CJK spaces, **0 EATEN**; web identical; sets identical. |
| P8 baseline (real PDF span origins) | last content baseline y_svg **2551.30**, footer 2624.00, gap 72.70; min answer font 10.125 pt; bottom check True (2551.30 ≤ 2560). |
| My own 150-key three-way check (`three_way_r2.py`, written fresh for R2) | **150/150 accounted**: (a) registry vs core diffs ONLY Q137/Q138/Q150 (expected translation/writing keys); (b) registry vs printed P8 keys 150/150, 0 mismatches (Q150 prints `✓` by design); (c) key-in-article, token-aware, body = text.md before the `## Answers` appendix: 147 directly attested + Q46/Q59 adjudicated (see §5) + Q150 model answer present and exactly **98 words**. |

## 4. Full read — text.md (1,355 lines, all read) + all 8 cards viewed

- All 150 answers cross-checked against stems/article while reading; spot results:
  chart 41+29+18+12=100 (Q87), 41+29=70 (Q85), 2000−19=1981 (Q46); perfectum
  heeft geschreven/gewerkt/gestaan, hebben meegezongen; past tense won/maakte/scoorde/reed;
  gaan + infinitive end-position (Q76–79); als-clause inversion (Q109–111); sentence
  building word order (Q97–100, Q133–136); matching keys Q25–28 and Q141–144 verified
  against the option-letter order on the page; translation keys Q137–140 match their sources.
- Dates/weekdays verified with `date -d` (Europe/Amsterdam): 7 Dec Mon, 12–13 Dec Sat–Sun,
  14 Dec Mon, 15 Dec Tue, 16 Dec Wed, 17 Dec Thu, 18 Dec Fri, 19 Dec Sat, 20 Dec Sun,
  3 Jan 2027 Sun, 4 Jan 2027 Mon — every weekday claimed in the paper matches.
  Advent: 20 Dec 2026 is the 4th Sunday of Advent ✓. Dickens Festijn 34th edition
  (1991 start, 2020–21 COVID cancellations) ✓.
- Facts spot-checked against live sources (search, 2026-12-09): Eredivisie round 15 —
  AZ–PSV 1–2 (Mijnans 9′, Meerdink 90+1′, 90+8′ own goal), Willem II–Feyenoord 1–0
  (Haen 39′), Ajax–Utrecht 4–0 (Arokodare ×2), all other round-15 scores, table
  PSV 35 / Ajax 32 / Feyenoord 26 (9-point gap), Feyenoord 9 matches without a win,
  Twente–Sparta postponed to 6 Feb 2027 — all match the paper. Oxford Word of the Year
  2026 = **slopaganda**, announced Tue 1 Dec 2026, definition matches the paper's gloss.
- Korean reader layer spot-checked (glosses, bridges, notes, instructions): correct
  (e.g. minderheidskabinet=소수 내각, lijnnummer=노선 번호, zullen-bridge, als-bridge,
  Q146 note 바인란트). Weekday+date combos in Korean notes all consistent with `date -d`.
- Cards P1–P8 all viewed: no overflow, overlap, footer intrusion, or missing credit.
  Photos with credits on P1 (Binnenhof 1934), P2 (Westertoren), P3 (Amsterdam boat),
  P4 (Oranje 1912), P5 (Malaysia island), P6 (Amsterdam cyclists), P7 (bookshop),
  P8 (fountain pen). P7 sentence-of-the-week page refs correct (pp. 1, 1, 2, 2, 3, 4, 5, 6).

## 5. Inherited adjudications — verified independently, not overturned

1. **P2 SPILL +7.77 px** (`lijnnummers IC, ICD en S.`, box bottom 1099.8, y=1107.5):
   verified on a 2× crop AND from SVG draw order — the line sits on plain paper below
   the WIST JE DAT? box, fully legible, with a clear gap before the next box
   (`<rect y=1125.75>` drawn after the text); overlaps nothing. Inherited core item, not a defect.
2. **P4 boxtitle OBSERVE +40.5 px** (`SPEELRONDE 16: NOG ONBEKEND`): viewed on the P4 card —
   the title extends into the blank right margin and overlaps nothing. Inherited, not a defect.
3. **keydiff=[137, 138]**: expected Korean translation keys (verified in §3a).
4. **5 TO-FILL items deferred to VOL.9** (KIT §TO-FILL: T1 Top 2000 top 10, T2 full list,
   T3 Belastingplan vote, T4 Speelronde 16 results, T5 reader letters): all presented in
   the paper as previews/promises with result-to-VOL.9 wording; no invented numbers;
   no literal `TO-FILL` string is reader-facing (0 in all 8 SVGs).
5. **Q46 `1981`** (note: `2000 빼기 19는 1981`, arithmetic) and **Q59 `scoorde`**
   (note: `scoren의 과거형: scoorde`, conjugation-derived): both keys identical in the
   core registry; not article-attested by design, as adjudicated.
6. **Q22 note**: faithful Korean translation of the core's note
   (`地区公交工资两年涨 9.5%` → `지역 대중교통 임금은 2년에 9.5% 오른다`); article text
   unchanged (`9,5 procent erbij in twee jaar`). Not a defect.

## 6. ISSUE — 1 (adjudication item, decided)

### Issue 1 — Q105 note: missing space after the ASCII colon (`zullen:zullen`)

- **Location:** content7.py:37; text.md:1265; p8-toets.svg (`105. zullen — wij + zullen:zullen horen`,
  y=2222.46); both PDFs' text layers; P8 printed answers (visible on the card).
- **Evidence:** the fixed note reads `wij + zullen:zullen horen` — no space after the colon.
  (a) The coordinator's R1 adjudication explicitly specified the expected fixed string as
  `wij + zullen: zullen horen` (WITH a space); the delivered build does not match the
  adjudication's own stated check. (b) Dutch typography puts a space after a colon.
  (c) In-edition inconsistency: the two sibling notes in the same B1 column, Q106
  (`de Eerste Kamer는 단수: zal stemmen`) and Q107 (`de kerstvakantie는 단수: zal beginnen`),
  both use `: ` with a space — on the P8 card the jammed `zullen:zullen` sits directly
  above the spaced `: zal` lines, visible to the naked eye. (d) Cross-edition: 5 of 7
  nl siblings use `: ` with a space (nl-de, nl-es, nl-pt, nl-it, nl-ru); only nl-ko
  and nl-ja have the jammed form (nl-fr uses French ` : ` spacing). The core's own
  literal had no space after its fullwidth colon, but fidelity to that spacing is not
  a virtue: the defect being fixed was the punctuation, and this edition's own Q106/Q107
  already show the spaced form. The "compact stem→answer fragment" reading does not save it —
  the colon here separates stem from answer, exactly the role it plays in Q106/Q107.
- **Fix suggestion (one character):** content7.py:37, `wij + zullen:zullen horen` →
  `wij + zullen: zullen horen`; re-export text.md; re-render P8 + both PDFs; re-run all
  gates (the note stays on one line — the added space is ~3.4 px at 13.5 pt — but p8
  extract must still read 150/150). Then a full R3 re-proofread per SOP §8 loop rule.

## 7. Notes

- Render lock: never claimed (no rendering was done by this proofreader); lock directory
  `tools/render.lock.d/` intact, no owner.txt at end of run.
- Nothing in the edition dir was modified except this report. No git operations, no publish/commit/push.

**Verdict: NOT FINAL — 1 issue.**
