# Independent proofread round 2 — W51 zh-tw-nl (VOL.8, Traditional Chinese target / Dutch reader native)

Independent proofreader (round 2). I did NOT build this edition and did NOT run the round-1 fix. Everything below was re-measured by me on disk and against fresh sources on 2026-12-07. The fix agent's numbers were treated as claims only — every SHA, gate, and fact below is my own run.

Work log and gate outputs: `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-nl-r2-dec07/` (gates/, d2-scan2.py, d2v2-*.json, ast-target-report.json, svg-hashes-before.txt).

## SHAs verified (match the claimed artifacts exactly)

- Print `Lucerna-VOL8-zh-tw-nl.pdf`: 11,701,294 B, SHA-256 `6c5402cfff63e65564cf1ce6315c0abaa10fff4592bed4f61e383100e9fcec65`
- Web `Lucerna-VOL8-zh-tw-nl-web.pdf`: 2,113,350 B, SHA-256 `a2f0baf4846540443f20debf5a0850dbacc59d941f12e704b0208997e2931a14`
- `2026-w51-zh-tw-nl.text.md`: 55,775 B, SHA-256 `7a70be6a42fc61d0d44a35c0a9fa70c5e09726b7d9c8e28de26fcb8ae00d99fa`

## The lepelaar fix — VERIFIED on the rendered product

- P6 gloss (`content56.py:149`) renders as: "Ongeveer een derde van alle kleine lepelaars ter wereld overwintert in Tainan; de wetlands van 七股 en 學甲 zijn de plek om ze te zien. …" — seen on the P6 card and in `pdftotext` of the print PDF. Plural + lowercase correct in context ("alle kleine lepelaars", "om ze te zien").
- P8 key 91 (`content56.py:192`) and key 98 (`content56.py:212`) both render as "Wetlands 七股/學甲: dé plek voor kleine lepelaars." — seen on the P8 card and in `pdftotext` (print.txt:852, :866). Plural after "voor" correct.
- "Kleine Lepelaar" confirmed independently as the standard Dutch name for 黑面琵鷺 / *Platalea minor*: Avibase lists Dutch "Kleine Lepelaar"; GBIF lists "Kleine Lepelaar in holandština". My own quoted search for "zwarte lepelaar" returns no species name — there is no such bird in Dutch.
- Sweep of the whole edition (content*.py, all 8 SVGs, .text.md): **zero** occurrences of `zwartmaskerlepelaars`, `zwarte lepelaars`, or `zwartkopplepelaars` — **except** the P6 band header (see Issue 1).
- `hoofdlantaarn` intact, 2× in `content34.py` (:37 gloss, :70 key note); P8 key 39/127 print it; seen on the P3 card.
- Translation-table cascade verified by reading both scripts: `apply_nl.py` :239 (gloss), :251/:252 (quiz notes), :376 (P8 note) all say `kleine lepelaars`; `fix_keys1.py` :52 OLD = apply_nl.py :251 NEW, :54 OLD = :252 NEW, :55 NEW is the keys 91/98 note, :70 OLD = :376 NEW. Chain holds; no `zwartkopplepelaars` / `zwarte lepelaars` remains in either script. One carryover gap: `apply_nl.py:235` still says "Zwarte lepelaars" (band header) — see Issue 1.

## Gates re-run (all with the shared `tools/`, `tools/venv/bin/python`)

- Freeze baseline: rc=0, **8/8 SVGs byte-identical** (repointed files: all 5 content modules; run in a scratch copy). NOTE: my first gates run was killed mid-rebuild by a runtime/VM restart at ~17:47 UTC (uptime 8 min on re-check; rebuild had reached p7 of 8). I re-ran the full gates script from scratch; the edition SVGs were verified byte-identical before and after (sha256sum -c against my pre-run hashes, OK on all 8, twice).
- Freeze diff `--strict-cjk` core vs edition: rc=1, adjudicated — added CJK is 23 chars total, exactly 荷/蘭/語 (footer furniture `荷蘭語講解`, 3 chars/page, p7 2). Added Latin strings 589 (= Dutch translation; round 1 said 590 — the 1-string difference is exactly P6, +57→+56 strings, the gloss reflow merging one Latin string after the fix; P5 core CJK 1467→1468 is the core P5 fix landing between round 1 and round 2). CJK totals drop per page because core P8 key notes/glosses are Chinese and the edition's are Dutch. Not a defect.
- `p8.py` extract: 150/150. `p8.py` compare vs core: **CLEAN**, `keydiff=[]`, missing=[], extra=0.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired), **0 flags**.
- `checks.py`: **PASS** — 8 quotes exactly 2×, SIMP_ONLY_HITS [], chart dots P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`.
- `boxtitle_check.py`: 49 titles, 828 body lines, **0 DEFECT, 0 OBSERVE**, 0 marginal.
- `spill_sweep.py`: 42 boxes, 168 candidates, **0 SPILL**, 168 OBSERVE — including the `zin te maken.` ABOVE candidate: verified on the P7 card, it sits inside its own sentence-frame box. Not a defect.
- Print vs web text (`pdftotext -layout`, both 109,562 B): differ only in line 7 — the same masthead spacing artifact as round 1 (`Lucerna   VOL.8` vs `Lucerna  VOL.8`). Content identical.
- Target identity (AST check, 1,328 target strings, my own run of the round-1 script): TARGET mismatches are exactly the 3 P5-date paragraphs in `content56.py` (see separate P5 section below) — nothing else. The 8 `content7.py` strings are the P7 A2/B1/B2 teaching paragraphs translated into Dutch (established fan-out method, all W51 siblings); `content8.py` has 1 string, `— Page ` → `— Pagina ` (furniture). All other diffs are explanation-layer/furniture.
- CJK-only print-text diff (core 10,533 vs edition 7,375 chars, 338 opcodes): adjudicated — the opcodes are removed explanation-layer CJK (core Chinese glosses/notes replaced by Dutch) plus `pdftotext` reading-order differences. The AST source check above is the decisive target-identity evidence, not this text diff. (Note: the `run-gates.sh` GATE 10 inline script crashed on a `SequenceMatcher(autocompute=...)` TypeError under this Python; I re-ran the corrected diff manually and saved it as `gates/cjk-diff-corrected.txt`.)

## D2 scan (Latin+CJK junctions) — CLEAN, fix claim verified

- Re-ran the round-1 v2 scanner (`d2-scan2.py`) on the shipped PDFs: print **1,361** / web **1,361** small-gap (<2 pt) adjacencies, identical sets; **799 NOSPACE / 562 UNMATCHED, 0 SPACE verdicts**. Matches the fix agent's claim exactly.
- The old P6 `van七股` junction (gap 0.89 in round 1) is **gone**: no P6 junction with 七股 appears anywhere in the <2 pt set, and on the P6 card `van 七股` shows a full, clear visible space. The gloss reflow left a ≥2 pt gap as claimed.
- Gap-0.0 entries are Chinese-internal date junctions with no space intended (e.g. `12月14日晚上10點`), rendered identically in the core. No junction anywhere has gap ≤ 0 at a space-intended position.

## Facts re-checked against fresh sources (2026-12-07, my own searches)

- Geminids: IMO 2026 calendar — active Dec 4–20, maximum Dec 14, 14h UT (= 22:00 Taiwan), ZHR 150, parent 3200 Phaethon. Edition confirmed ("12月14日22:00極大，每小時150顆").
- Dune 3 Taiwan Dec 15 (moved from Dec 16), Avengers Dec 16; both North America Dec 18; IMAX to Dune, Avengers INFINITY VISION. Confirmed.
- Taipei Marathon: Sun Dec 20 2026, 06:30 start, City Hall Plaza, caps 9,000 full / 19,000 half, ~28,000 total, Gold Label. Confirmed.
- Monet: Fubon Art Museum, Dec 12 2026–Apr 13 2027, 57 works / 53 artists, presale NT$400, full price NT$500. Confirmed.
- Weekdays (`date -d`, Asia/Taipei): Dec 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun; Dec 21 Mon, Dec 23 Wed, Dec 24 Thu, Dec 30 Wed, Dec 31 Thu; Feb 19 2027 Fri; Jan 3 2027 Sun; Apr 13 2027 Tue. All match the edition (incl. "12月30日（週三）" for the 50嵐 price rise and "12月31日（週四）" for the LINE deadline).
- Key arithmetic re-verified by hand from the P8 card: 23 B (32−17=15), 24 A (40+5=45), 42 A (500−400=100), 77 B (249+249=498), 78 C (10×5=50). Day counts: 41 B (Dec 15→16 = 1), 60 B (Dec 16→20 = 4), 84 B (Dec 14→15 = 1), 86 A (Dec 14→20 = 6), 126 C (Dec 14→20 = 6). Ex. 71 key unchanged: `周杰倫` ("71. C — 周杰倫 — 周杰倫 staat bovenaan de lokale lijst.").
- Dutch explanation layer agrees factually with the target stems (P7 teaching paragraphs: 50嵐 Dec 30, LINE Dec 31, marathon Dec 20 06:30 / 9,000 cap — all correct). The Dutch P5 glosses repeat the wrong P5 dates from the stems (see separate P5 section); that is the same cascade defect, not a separate translation error.

## Cards — all 8 viewed

P1–P8 (`cards/*.png`, 1950×2700): no overflow, overlap, cut-off, or footer intrusion. P1 headline/subhead, P2 weather box + `En jij?` box, P3 Monet image + caption + `hoofdlantaarn` gloss, P4 timeline + Speelschema, P5 lucky-bag file, P6 timeline + Cijfers + corrected gloss, P7 error clinic / sentence frame / readers' corner, P8 test + all 150 keys (end well above the footer) — all render cleanly. The one-character flow orphans (`週。` at P3 column 2 top) are standard multi-column flow breaks, identical to the core. White space at the bottom of P2/P4/P6 is the core's layout.

## TO-FILL ×1 (P2 weather box) — verified

Verbatim Dutch: "Dagtemperaturen 14–20 december: TO-FILL nadat het weekbericht van het CWA is verschenen." Boxed under `Weer　Weather（待補）`, unfilled, no temperatures invented. TO-FILL appears exactly 1× in the PDF text.

## F-MAIL (P7 readers' corner) — verified

Editor's example letter + disclosure carried over verbatim ("編輯範例，不是真實來信。承諾順延至 VOL.9。" / "Voorbeeld van de redactie, geen echte brief. De belofte schuift door naar VOL.9."). No reader letter invented; the note that no publishable real letter arrived is carried over.

## Red line / reader-facing rules — verified

- No international politics (grep for 烏克蘭/俄烏/以巴/加薩/戰爭/普亭/川普/習近平/民進黨/國民黨: zero hits).
- No internal labels/codes/week numbers/`cover`/language-country kickers in visible reader-facing text or `.text.md` (grep for w51/proofread/SOP/lint/TODO/cover: zero hits in visible text; the `w51` hits in raw SVGs are inside base64 image data, not text). Title free of the masthead name. Badge `繁體中文正文　荷蘭語講解` on all 8 footers (`Pagina N van 8`).
- Explanation layer fully Dutch: no leftover English furniture beyond the intentional W50-precedent keeps (heads' English second halves, named entities/brand names).

## Observations (not issues, not counted)

- Currency rendered as `dollar` in Dutch notes (`249 dollar`, `500 dollar`, `10 dollar`, `5 dollar`, `40 dollar`); values correct, same pattern as pt/it siblings; fr/de/es use `NT$`. Defensible — Taiwan's currency is the Taiwan dollar, context is all-Taiwan prices, stems/options keep 元.
- P7 A2/B1/B2 teaching paragraphs are translated into Dutch (established fan-out method, all W51 siblings).
- The `run-gates.sh` GATE 10 inline script crashed on `SequenceMatcher(autocompute=...)` (kwarg not accepted by this Python); corrected diff re-run manually, saved as `gates/cjk-diff-corrected.txt`.

## P5 dates (known, cascade pending)

These three dates are wrong in this edition. They are NOT counted as issues in the verdict, per the brief. I verified each against live sources myself; the settled values in the brief are correct. Note: the current core on disk (`core-zh-tw/content56.py`) already has all three correct — the core was fixed at ~16:26 UTC on 2026-12-07, after this edition was fanned out — so these are inherited-from-an-older-core divergences, and the cascade re-fan-out must carry the core's values.

1. **Bocchi start — edition "12月4日起", correct Nov 13, 2026.** Edition `content56.py:28` (para), `:30` (Dutch gloss "vanaf 4 december"), `:114` (Anime file "孤獨搖滾：12月4日起，啟德雙子匯"). My verdict: WRONG. Evidence: UHK 港生活 Dec-exhibition table — "《孤獨搖滾！》動畫展 香港 2026年11月13日至12月13日 啟德雙子匯"; GNN — "「《孤獨搖滾！》動畫展」11/13 香港啟德 SOGO 開幕"; The Beat Asia — "taking over SOGO Kai Tak Store, The Twins from Nov. 13 to Dec. 13, 2026". Dec 4 is the 小魔女DoReMi start — the two exhibitions were conflated. Core on disk already says "11月13日起".
2. **Leslie end — edition "展到12月13日", correct Jan 4, 2027.** Edition `content56.py:29`. My verdict: WRONG. Evidence: HKDI official news — "'Leslie・Grace at 70 Exhibition' Extended Until 4 January 2027", "12 September 2026 to 4 January 2027"; booking form "12.9.2026 – 4.1.2027". Dec 13 is only a closed Sunday (6/13/20 Dec closed). Core on disk already says "展到2027年1月4日".
3. **Hi-Life on-sale — edition "12月1日開賣", correct Dec 9, 2026.** Edition `content56.py:32` (para), `:34` (Dutch gloss "sinds 1 december te koop"), `:123` (Lucky-bag file "開賣：12月1日"). My verdict: WRONG. Evidence: WalkerLand — "於2026年12月9日起在全台門市開賣「羊年發財卡」… 249元「羊年福袋」… 12月9日起…開搶", "活動期間：2026年12月9日至2027年2月14日"; 工商時報 — "自2026年12月9日起至2027年2月14日於全台門市限量販售", "2027羊年福袋即開賣，售價249元…全台限量10萬袋". No source states Dec 1. Note the edition is internally inconsistent on this point: its own P5 para says "序號登錄12月9日到2027年2月17日" (registration from Dec 9, correct) while claiming on-sale Dec 1. Core on disk already says "12月9日開賣".

## Issues

### Issue 1 — P6 band header still uses the wrong species name "Zwarte lepelaars"

- **Location:** P6 band header, `content56.py:138` — `p.band("Diepgaand lezen　Deep read", "Lucerna", "Pagina 6　Warme winter in cijfers　Zwarte lepelaars　Lees de tijdlijn　Warm winter, spoonbills and the timeline")`. Visible at the top of the P6 card and in `2026-w51-zh-tw-nl.text.md:4654` and in `pdftotext` of both PDFs (print.txt:552). Also present in the cascade table `apply_nl.py:235` (scratch-fanout-zh-tw-nl-dec07/).
- **Adjudication (independent):** this IS a defect, not an acceptable topic label. Reasons: (1) It names the bird, not a topic — it sits in the page-contents list as the label for the story titled "黑面琵鷺選台南過冬", exactly as the gloss and keys 91/98 name it; a Dutch reader cannot tell it is meant "descriptively" rather than as the species name. (2) It is the same wrong name round 1 already condemned in the gloss ("zwarte lepelaars" as a name for *Platalea minor* appears in no dictionary and no source; the standard Dutch name is "Kleine Lepelaar" — Avibase, GBIF, confirmed by my own search above). A reader looking up "zwarte lepelaar" finds nothing, exactly the defect that made `zwartmaskerlepelaars` an issue. (3) It is now internally inconsistent: the same page's gloss and keys 91/98 say "kleine lepelaars" after the fix, while the header directly above them says "Zwarte lepelaars". Round 1 itself said the keys' descriptive use "should match the corrected name for consistency" — and the fix changed them. The header is the fourth and now only remaining spot, and the same consistency argument applies to it. The fix agent's "descriptive topic label" framing does not survive these three points.
- **Fix:** In `content56.py:138`, replace `Zwarte lepelaars` with `Kleine lepelaars` (title case, as a header label): "Pagina 6　Warme winter in cijfers　Kleine lepelaars　Lees de tijdlijn　Warm winter, spoonbills and the timeline". In `apply_nl.py:235` (scratch-fanout-zh-tw-nl-dec07/), make the same replacement so the coming P5 cascade re-fan-out does not re-introduce it. Then rebuild the print/web PDFs and `.text.md` and re-run this proofread (freeze baseline, p8 compare, cards) before the edition can be FINAL.

**Verdict: NOT FINAL — 1 issue.**
