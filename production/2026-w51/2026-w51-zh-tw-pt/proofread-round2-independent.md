# Proofread round 2 (INDEPENDENT) — W51 zh-tw-pt (VOL.8)

- Date: 2026-12-07 ~17:00–17:40 UTC. Proofreader: independent subagent
  (did NOT build this edition, did NOT apply the D2 fix).
- Method: verified all three artifact SHAs before starting; verified the
  D2 fix in `svglib.py` by diff against the fix agent's pre-fix copy and
  by an independent ink-gap measurement written fresh for this round
  (all 484 spaced Latin/CJK junctions across all 8 cards, not a sample);
  re-ran every gate myself on the final artifacts (edition re-run in a
  scratch copy, core freeze baseline, freeze diff --strict-cjk, p8
  extract + compare, occlusion audit + selftest, boxtitle, spill sweep,
  print-vs-web extracted text, old-vs-new extracted text); diffed all
  content sources core-vs-edition and compared those diffs with the
  round-1 proofreader's recorded diffs; re-derived keys 113–118 from the
  stems; re-counted the model essay from source via AST; re-verified
  headline facts and all three P5 dates against fresh web sources;
  viewed all 8 rendered cards full-page plus 4× crops of every junction
  below 4 px.
- Scope files: this edition dir + `core-zh-tw/` + W50 same-pair
  reference (consulted, not needed for any verdict call).
- Gate logs + crops for this round:
  `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-pt-r2-dec07/`
  (`run-r2.log`, `checks-r2.log`, `freeze-baseline-r2.log`,
  `freeze-diff-r2.log/.json`, `p8-extract-r2.log/.json`,
  `p8-compare-r2.log/.json`, `occlusion-r2.log` / `occlusion-r2b.log`,
  `boxtitle-r2.log`, `spill-r2.log`, `print-r2.txt`, `web-r2.txt`,
  `print-old.txt`, `gap-r2.log`, `gap_measure_r2.py`,
  `xshift_check.py`, `crop-p5-feira-r2-4x.png`,
  `crop-p8-bad-*-4x.png`, `strip-p8-y*.png`, `diff-*.py.txt`).
- No commit, no push. No edition source edited. Render lock never
  touched (no re-render done or needed for this round).

## §1 Products and SHA-256 (verified by me, before starting)

| Product | Bytes | SHA-256 |
|---|---|---|
| print `Lucerna-VOL8-zh-tw-pt.pdf` | 11,687,303 | `f084fee1daa37fea41edee11faf022166241cd67e21aea70ed9798c22b8bade1` |
| web `Lucerna-VOL8-zh-tw-pt-web.pdf` | 2,089,208 | `e51be0f855ca89a3a5bcc92ee90eaf6021b1db6b8456c379c8032b3435f5e11b` |
| text `2026-w51-zh-tw-pt.text.md` | 56,769 | `b2083462df2a21bd9a5005b9c54b77a2b716757d1b7e11d6dfea0f4852e305f8` |

All three match the task brief exactly. Both PDFs 8 pages.
`.text.md` SHA is unchanged from the pre-fix build (same full hash).

## §2 The D2 fix — verified, P5 target FIXED

- `svglib.py` vs the fix agent's `svglib.py.before-d2`: the ONLY
  difference is the 17 added lines (449–465) in `Page.text()` — the D2
  unkerned-advance correction for runs ending with a space. Nothing
  else in the file changed.
- **P5 target junction, measured by me on the rendered card
  (`cards/p5-youth.png`, threshold 128): `A feira` → `工展會`,
  y=400.6, 18 pt — 8 px ink gap** (last Latin ink 776, first CJK ink
  785; fix agent claimed 8 px, was 1 px — confirmed). Requirement ≥4 px
  met. My own 4× crop (`crop-p5-feira-r2-4x.png`) shows a clear space,
  matching the spaces around `A feira` and `會 é` on the same line.
- **Blast radius, checked independently against the fix agent's
  `before-fix/` SVGs** (my own `xshift_check.py`, not their script):
  **639 run x-shifts total, per-page 17/34/47/43/26/27/90/355 —
  exactly the fix log's counts; all rightward, max +7.80 (P1);
  element counts, y positions, and text content identical per page.**
  No reflow, no line-break change. The fix agent's numbers check out.
- **Content unchanged:** `.text.md` SHA matches the pre-fix value
  (§1). Old-vs-new print-PDF extracted text: the non-whitespace
  character multiset is identical; the only differences are whitespace
  from pdftotext `-layout` re-columnisation (−22 spaces, −1 newline
  net across 97,774 chars — layout emission, not content). The fix
  log's "character multiset identical" is imprecise on whitespace;
  the substance (no content character changed) holds. The P5 gloss
  now extracts as `A feira 工展會 é de 12 de` (was `A feira工展會`).
  `content56.py` byte-identical to round 1 (mtime 15:02, untouched by
  the fix). Print vs web PDF extracted text byte-identical
  (115,389 bytes each).
- **Core-vs-edition source diffs:** content12/34/7/8, bslib4, render
  diffs are byte-identical to the round-1 proofreader's recorded diffs
  (204/236/146/188/10/8 lines). content56's diff differs from round
  1's ONLY because **the core moved**: the separate core-fix agent
  already edited `core-zh-tw/content56.py` (16:26 UTC) and re-rendered
  the core SVGs (16:30–16:32 UTC) with the three P5 date corrections
  (see §8). The edition's own content56.py is unchanged. No target
  text, stem, key, or model text differs from the core except those
  three known dates.

## §3 Gates re-run by me (on the final artifacts)

- Edition re-run in a scratch copy (`r2-edition-copy`, never in the
  edition dir): `run.py` rc=0, TOTAL **150** (A2 44 / B1 74 / B2 32),
  0 FLOW OVERFLOW / HEAD TOO WIDE; **8/8 rebuilt SVGs byte-identical
  to the shipped SVGs** — the shipped product reproduces exactly from
  its sources. `checks.py`: **PASS** (8 quotes exactly 2×,
  SIMP_ONLY_HITS [], chart dots P4 `[188.0, 483.88, 1075.62, 1371.5]`,
  P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`, identical to the core).
- `freeze.py baseline` (core build dir): **8/8 SVGs byte-identical**,
  rc=0 — the core on disk is now self-consistent with its fixed
  sources (p5 hash `8b70013a7358a8cd`, new after the date fix).
- `freeze.py diff --strict-cjk`: rc=1, exactly as in round 1 — added
  CJK is still only the **29 葡萄牙語 furniture characters**
  (per-page counts identical to round 1: P5 still just 牙/語). The
  removed-string count on P5 rose 130→132: the removed fragments are
  the core's NEW-date strings (the edition keeps the old dates) plus
  the usual Chinese explanation strings. Adjudicated, same as W50:
  no article/stem/headline/key CJK added or altered by the edition.
- `p8.py extract`: **150/150**, rc=0. `p8.py compare` core-vs-edition:
  **CLEAN**, missing=[] extra_count=0 keydiff=[], rc=0.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired);
  **0 flags** on the edition SVGs.
- `boxtitle_check.py`: **0 DEFECT** (49 titles, 810 body lines,
  0 OBSERVE, 0 marginal).
- `spill_sweep.py`: **0 SPILL** (42 boxes, 171 candidates, 171 OBSERVE
  — same tool noise as build 4 / round 1).

## §4 Keys — all 150 verified

- `p8.py` extract 150/150; compare CLEAN, keydiff=[] — every printed
  key is byte-identical to the FINAL core's printed key (the core's
  P8 keys are unaffected by the P5 date fix).
- All 150 keys verified present verbatim in the rendered print PDF
  (`N. KEY` search over the full extracted print text, 0 missing).
- Ex. 71 key unchanged: 周杰倫.
- Hand re-derivation from stems + articles (same sample as round 1):
  113. A 錯 (peak 22:00, not daytime) · 114. A 錯 (bag 249元, not
  231元) · 115. B 錯 (IMAX went to 《沙丘》, not 《復聯5》) ·
  116. A 對 (cold-air-mass definition) · 117. A 錯 (marathon Dec 20;
  Dec 19 is the breakfast run) · 118. B 對 (57 works). All correct.
- Model essay ex. 150: counted from the source string in
  `content8.py` via AST (`len(MODELO.replace(" ", ""))`) = **140
  chars**; the printed `140 caracteres` is exact, and the printed
  model text matches the source string verbatim. (My first regex
  count returned 149 — it captured only part of the 4-literal
  concatenation; the AST evaluation is the correct count.)
- `.text.md` contains the full P8 key list (1–150) and the model text;
  1 TO-FILL line, same as the PDF (SHA unchanged, §1).

## §5 TO-FILL and F-MAIL

- Exactly **1 TO-FILL**, P2 weather box: title `O tempo　Weather
  （待補）`, Chinese body unchanged from the core, grey line ends
  `TO-FILL após a previsão semanal da CWA.` No Dec 14–20 daily
  temperature is stated anywhere in the issue (the only temperature
  mentions are the 31–32 °C early-December readings and the
  "降溫訊號" forecast statement, no numbers). No invented
  temperatures.
- F-MAIL (P7 readers' corner): editor's example letter in Chinese,
  carried over unchanged; disclosure in Portuguese
  (`Aviso: o VOL.7 prometeu… A promessa passa para o VOL.9.`).
  No letter invented.
- Red line: no international politics anywhere in the issue.

## §6 Facts re-verified against fresh sources (2026-12-07)

- Weekdays via `date -d` (Asia/Taipei): Dec 14 Mon – Dec 20 Sun;
  Dec 21 Mon, Dec 24 Thu, Dec 30 Wed, Dec 31 Thu; Jan 3 2027 Sun,
  Jan 4 2027 Mon, Feb 19 2027 Fri — all as printed.
- Geminids: peak Dec 14 ~22:00, ZHR up to 150, moonset ~21:33, best
  until 02:00 Dec 15, parent asteroid 3200 Phaethon, naked-eye
  visible — confirmed fresh against Taipei Astronomical Museum via
  travel.taipei and tiandiren.tw (same facts as core round 3).
- Dune 3 Taiwan Dec 15 / Avengers Dec 16 / both US Dec 18; IMAX to
  Dune; Avengers first non-IMAX with INFINITY VISION; Villeneuve
  disappointed — confirmed fresh against managertoday (2026-12-04)
  and Wikipedia.
- Taipei Marathon: Sun Dec 20, 06:30, City Hall Plaza, 9,000 full /
  19,000 half, ~28,000 total; breakfast run Dec 19, ~12,000 —
  confirmed fresh against the organiser's regulations via
  taiwanwhatson.com / trip.com.
- Monet: Fubon, Dec 12 2026 – Apr 13 2027, 57 works by 53 artists,
  presale 400 / full 500 — confirmed fresh against 工商時報 and
  travel.taipei.
- All other facts are byte-identical to the core (see §2) and were
  verified fresh by core round 3 / round 1; no fact in this edition
  differs from the core except the three P5 dates (§8).
- Reader-facing sweep of the full extracted text: no internal labels,
  codes, week numbers, "cover", language·country kickers, or process
  language. Title free of the masthead name (masthead "Lucerna"
  appears only as the paper's nameplate, as in every edition).

## §7 Visual check — all 8 cards viewed

Viewed `cards/p1-front.png` … `p8-test.png` full-page. No overflow,
overlap, clipping, footer intrusion, or missing credit on any page.
Timeline dots align with date labels on P4/P6. P8 keys end well above
the footer. The P2 TO-FILL box is boxed and unfilled. The P5 gloss
line reads `Towers de Kai Tak. A feira 工展會 é de 12 de dezembro…`
with a clear space (see §2).

- Core round-3 observations carried over, not defects: P4 HBL
  paragraph flows across columns 2→3 leaving `到27日也在新竹。`
  atop column 3; P5 lucky-bag article splits `福袋一袋` / `袋249元`
  across columns; P1/P6 bylines end in a bare date fragment
  (`12月初`, `2026年12月`) — house byline style.
- One junction class is NOT fixed — see §9 (the single issue).

## §8 P5 dates (known, cascade pending) — verified fresh by me

The three dates below are wrong in THIS edition exactly as briefed.
They are core-inherited, already corrected in `core-zh-tw/`
(content56.py edited 16:26 UTC, core SVGs re-rendered 16:30–16:32
UTC — I verified the core now carries the corrected dates), and will
reach this edition via the re-fan-out cascade. They are recorded
here and NOT folded into the verdict.

1. **Bocchi the Rock! exhibition start — edition says 12月4日,
   correct is Nov 13, 2026.** CONFIRMED by fresh sources: The Beat
   Asia ("taking over SOGO Kai Tak Store, The Twins from Nov. 13 to
   Dec. 13, 2026"), UHK 港生活 Dec-2026 exhibition guide
   (2026年11月13日至12月13日, 啟德雙子匯1期SOGO啟德店9/F), GNN
   (11/13 香港啟德 SOGO 開幕). Run: Nov 13 – Dec 13, 2026. The
   edition's "12月4日起" (article, gloss, and Ficha anime file box)
   is wrong; the core now says 11月13日起. Note: Dec 4 is the
   DoReMi start at the same Mong Kok venue — the likely source of
   the mix-up.
2. **Leslie Cheung 「風華70・設計共鳴」 end — edition says
   展到12月13日, correct is Jan 4, 2027.** CONFIRMED by fresh
   sources: HKDI official news ("'Leslie・Grace at 70 Exhibition'
   Extended Until 4 January 2027", 12 September 2026 to 4 January
   2027), iplayhk ("展期延長至2027年1月4日"). The original run
   ended Nov 15 and was extended to Jan 4. Dec 13 is a Sunday the
   exhibition is CLOSED (booking form: 6/13/20 Dec closed), so the
   edition's date is wrong twice over. The core now says
   展到2027年1月4日. (Do not confuse with the Heritage Museum's
   separate 「繼續寵愛」 show, which runs to May 10, 2027.)
3. **Hi-Life 2027 lucky bag on-sale — edition says 12月1日開賣,
   correct is Dec 9, 2026. The dispute resolves FOR Dec 9.**
   CONFIRMED by fresh sources: WalkerLand (Dec 4 article — "12月9
   日起走進住家附近的萊爾富就能搶先開搶"; sale period
   2026年12月9日至2027年2月14日; the 249元福袋 is explicitly
   "同步開賣"), Gooo News ("限量100萬張12月9日開賣"), wear.com
   ("將於12月9日開賣"). The 249元福袋, the 100元發財卡 and the
   3C福袋 all launch Dec 9. The edition's own article already says
   registration runs Dec 9 – Feb 17, 2027 with the draw Feb 19, 2027
   — consistent with a Dec 9 on-sale, not Dec 1. Dec 1 is most
   likely confusion with the 健康幣 Dec 1 start (same page). The
   core now says 12月9日開賣 (article, gloss, and file box).
   Other P5 dates in the same article check out fresh and are NOT
   errors: Frieren Nov 24 – Jan 3, 2027; DoReMi Dec 4; 工展會
   Dec 12 – Jan 4, 2027, 900+ stalls, $10; 大館 tree Dec 1 –
   Jan 3, 2027 (all per the same UHK guide).

## §9 Issue — 1

### Issue 1 — Three P8 key-note junctions still have no space on the rendered card (same defect class as round-1 Issue 1; D2 fix insufficient at 13 pt)

- **What:** my independent full scan of ALL 484 spaced
  Latin→CJK junctions across the 8 cards (fresh script,
  `gap_measure_r2.py`, threshold 128) finds exactly 4 junctions below
  4 px, all on P8 at 13 pt. Three of them have no visible space at
  all — the glyphs touch. The D2 fix widened each of them by only
  +0.7 to +3.2 px (their runs' kerned-vs-unkerned deltas are small at
  13 pt), so they remain collapsed. These are NOT regressions — the
  old x-positions show they were even tighter before the fix — but
  they are the same defect round 1 flagged on P5, which round 1's
  8-junction sample did not reach (its only P8 sample was the feira
  junction, 2 px, deemed within tolerance). P1–P7 minimum is 6 px;
  the P8 feira control junction is 4 px (matches the fix log).
- **Locations (all in the P8 key-note list, 13 pt, source has the
  space):**
  - (a) y=2271.1, key 103 note: `— Nos Gémeos aparecem muitas
    vezes 火流星 brilhantes.` — **0 px** (x2 1291.1 → 1292.8,
    +1.7). 4× crop `crop-p8-bad-huoliuxing-4x.png`: the `s` of
    `vezes` touches 火; no space visible, while `流星 brilhante`
    on the same line has a clear space.
  - (b) y=1986.1, key 56 note: `— A 19 de dezembro, os Braves
    defrontam os 領航猿.` — **1 px** (x2 871.3 → 874.5, +3.2).
    4× crop `crop-p8-bad-linghangyuan-4x.png`: the `s` of `os`
    touches 領; no visible space.
  - (c) y=2214.0, key 141 note: `— Na manhã de 20 de dezembro,
    小美 vê a maratona arrancar.` — **1 px** (x2 1677.8 →
    1679.1, +1.3). 4× crop `crop-p8-bad-xiaomei-4x.png`: the comma
    after `dezembro` nearly touches 小; reads as no space, unlike
    the clear space after `小美`.
- **Fix:** the same D2 mechanism needs to cover these runs — the
  unkerned-advance correction under-measures at 13 pt for these
  short runs (their deltas are 0.7–3.2 px against a ~4–5 px normal
  space on the same page). Widen the advance at these three
  junctions until the ink gap is ≥4 px on the rendered card
  (or re-flow the three key notes so the CJK word starts a line),
  re-render P8 (and the PDFs), and verify on the rendered card.
  Then run a fresh full proofread round (per SOP §8).
- **Marginal, NOT flagged:** y=1514.0, key 79 note
  (`— sai de 2 a 3 de dezembro; 周杰倫 lidera.`) — 3 px. A small
  but visible gap; within the 13 pt tolerance round 1 applied to
  the P8 feira junction (2 px, not flagged). Recorded here so the
  next round can re-measure it; it is not a defect.

## §10 Observations (not defects, no fix)

1. The fix log's "character multiset identical" (old-vs-new
   extracted text) is imprecise: the non-whitespace multiset is
   identical, but pdftotext `-layout` whitespace differs by −22
   spaces / −1 newline net (re-columnisation after the rightward
   shifts). No content character changed; the claim's substance
   holds.
2. `export_zhtw_textmd.py` bare-command KIT doc bug noted in core
   round 3 (needs 3 args) also applies to this edition's KIT — doc
   only, shipped `.text.md` is complete and correct.

## Verdict

**Verdict: NOT FINAL — 1 issue.**

1. Three P8 key-note junctions (13 pt) still have no space on the
   rendered card — `muitas vezes火流星` (0 px, glyphs touching),
   `defrontam os領航猿` (1 px), `de dezembro,小美` (1 px). Same
   defect class as round-1 Issue 1; the D2 fix widened them by only
   +0.7 to +3.2 px, not enough at 13 pt. Fix the advance at these
   three junctions to ≥4 px ink gap, re-render, verify on the card,
   then run a fresh full proofread round. (The three known P5 date
   errors are recorded in §8 and excluded from this verdict; they
   are already fixed in the core and await the re-fan-out cascade.)
