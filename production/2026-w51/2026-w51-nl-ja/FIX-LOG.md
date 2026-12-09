# FIX-LOG — W51 nl-ja fan-out edition (VOL.8), 2026-12-08/09

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-nl-ja/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-nl-ja-dec08/`
Basis: core-nl round-3 independent proofread FINAL, 0 issues (2026-12-07).
Translation: 265-entry ZH→JA explanation-layer map (`map.json`, 509 replacements);
core layer verified byte-identical modulo the map (core + map + D2 == edition
sources, except the one deliberate deviation in Fix 4 below).
No commit, no push (fan-out build only).

## Pre-build 1 — two missed translations caught by the remaining-CJK audit

1. Quiz note `少数派内阁由 D66、VVD 与 CDA 组成` → `少数派内閣はD66・VVD・CDAで構成される`.
2. Gloss span `时刻表` → `時刻表`.
Both fixed in the map before build 1; the remaining-CJK audit then found
zero untranslated Chinese strings.

## Fix 1 — P6-main FLOW OVERFLOW (build 1 → build 2)

- Build 1: Japanese P6 gloss wrapped to 5 lines at size 20.5 (core Chinese:
  4 lines); the box needed 221 px but only 208 px remained (pre-gloss y 1352,
  bottom 1560) → flow ended y=1781.
- Fix: shortened glosses `身分証携帯義務` → `身分証義務`,
  `ヘルメット着用義務` → `ヘルメット義務` (same terms used consistently in
  the two P6 notes and the under-18 note) + render this ONE gloss box at
  size 19 via a direct `f.box` call (`scratch/fix_p6_gloss.py`, applied
  post-map): 4 lines, total+gap 181.2 px, 26.8 px margin.
- Build 2: P6-main ended 1534 (bottom 1560).
- **Deliberate deviation from core+map:** after this fix, the edition's
  `content56.py` differs from (core + map + D2) by exactly this one call
  (verified by re-applying map + D2 to a pristine core copy and diffing).
  Flagged to the coordinator.

## Fix 2 — P8 photo NOT placed (build 1 → build 2)

- Build 1: P8-ex flow ended y=970.1 (core 854.5); the photo needs y ≤ 958.
  Causes measured: E4 body wrapped to 2 lines at 13.8 (core 1 line,
  +20.0 px) and bridge H wrapped to 2 lines at 20.5 (core 1, +29.7 px).
- Fix (map targets): E4 body →
  `上院は税制案を可決・否決するだけで、修正はできない。→ ___` (1 line,
  392.2 px); bridge H → `作文は自由課題。モデル文は下記。` (1 line,
  328.0 px; `自由課題` matches the Q150 key wording).
- Build 2: P8-ex ended 854.5 (identical to core), photo placed at 870.5,
  ends 1167.97.

## Fix 3 — P1/P6 boxtitle + P1 body line (build 2 → build 3)

Gates on build 2 found: boxtitle 2 DEFECT, occlusion 1 TEXTX flag.

1. **P1 numbers-box title** `DE WEEK IN CIJFERS　数字で見る今週` +38.2 px
   past the box (core −7.8) and caused the 1 occlusion TEXTX flag (overlap
   with quiz text `op ___ december.`).
   Fix: title → `DE WEEK IN CIJFERS　今週の数字` (advance width 396.7 px =
   the core's exactly).
2. **P1 body line** `今週の予定は2〜6ページの記事にも載っています。` +37.3 px
   (core −22.0). Fix: → `今週の予定は2〜6ページにも載っています。`
   (380.6 px ≤ 400.5 available).
3. **P6 chart title** `DE GRAFIEK　グラフ（練習用データ）` +49.6 px
   (core −22.0). Fix: title → `DE GRAFIEK　グラフ（練習用）` (378.1 px =
   the core's exactly); P6 bridge kept consistent →
   `6ページのグラフ（練習用）を見て答えよう。`.
- Build 3: boxtitle 0 DEFECT (1 OBSERVE, P4, inherited — see below);
  occlusion 0 flags.

## Fix 4 — visual review: verb-less note, orphaned 。, short key tails (build 3 → build 4)

Full visual read of all 8 rendered cards (build 3) found 10 items.
All are map-target changes (in-map, core untouched); the map went
269 → 265 pairs (509 replacements) — the P3-gloss literal pair replaced
5 bare-word pairs that lost their last occurrence to longer pairs.

1. **Head note / P1 quiz note missing verb** — `答えは8ページに` ends on
   the particle に (the Chinese `答案见第8版` carries the verb 见).
   Fix: → `答えは8ページに載っています。` (6 places: P1 quiz note + the
   P2–P6 exercise head notes). Measured: head note 748 px at 20 pt,
   left edge x=1137, clear of the OEFENINGEN head; P1 quiz note 706.4 px,
   left edge x=1178.6, clear of the BLIKSEMQUIZ head.
2. **Orphaned 。 on 5 bridges** — `Nページの記事を読んで、正しい答えを選ぼう。`
   wrapped with the 。 alone on line 2 (P2–P5 A-bridges, P6 B-bridge).
   Fix: → `Nページを読んで、正しい答えを選ぼう。` (1 line at 20.5/422.5,
   verified with the edition's own `wrap()`).
3. **Orphaned 。 on the P3 gloss** — `… de stembus 投票バス。` wrapped
   with the 。 alone on a 4th line at 20.5/386.5 (gloss `訳注｜` prefix
   + box pad 18). Fix: new whole-literal map pair for the P3 gloss,
   trailing 。 dropped (precedent: the core's own fix round 3 dropped the
   trailing 。 from the P2 gloss and the P7 PAS OP #1 gloss for the same
   orphan; the P2 gloss in this edition has no trailing 。). 3 lines now.
4. **Short tails in the P8 answers** — Q89 note left a lone `ク`
   (`…ファットバイ` / `ク`); Q63 note left a lone `った`
   (`…中止にな` / `った`). Fix: Q89 note →
   `3つの特徴のうち2つ以上当てはまればファットバイク` (`2つ以上` =
   `少なくとも2つ`, 1 line at 13.5/422.5); Q63 note →
   `正解：デン・ハーグ対エクセルシオール戦は中止になった`
   (`エクセルシオール戦` = the match against Excelsior, 1 line).
- Build 4 re-gate: run.py TOTAL 150, 0 overflow/head/box-title defects;
  freeze baseline 8/8 byte-identical; freeze diff adjudicated (added CJK
  3317, zero chars outside the map; added Latin 61 strings, zero words
  outside core words ∪ map news); p8 extract 150/150, compare CLEAN
  (keydiff=[137, 138]); occlusion 0 flags; boxtitle 0 DEFECT;
  spill 1 SPILL (inherited P2, below); orphan scan: no lone 。 anywhere,
  no 1–2-char CJK tails except the two inherited ones in §"Left as-is".
  P8-keys ended 2505 (was 2535), 55 px margin.

## Fix 5 — P4 results-box note missing verb (build 4 → build 5)

- The full-text self-proofread (read of the exported `.text.md`) caught
  one more verb-less note of the same class as Fix 4 item 1 — the only
  remaining Japanese sentence ending on a bare particle in the whole
  edition (verified by grepping the text and all edition sources for
  `に。/へ。/で。/を。/は。/が。/と。/から。/まで。` at string end):
  the P4 "SPEELRONDE 16: NOG ONBEKEND" box note
  `締め切り時点で第16節はまだ始まっておらず、結果は次号VOL.9に。`
  (Chinese `结果见下期 VOL.9` — the verb 见 was dropped, as in Fix 4.1).
- Fix (map target): → `締め切り時点で第16節は未開幕、結果は次号VOL.9に載っています。`
  (`第16節は未開幕` = round 16 hasn't kicked off yet; full verb
  載っています kept; VOL.9 kept). Measured with the edition's own
  `wrap()` at the box's 21.5 pt / 378.5 px: 2 lines, clean break after
  `結果` (the plain `に載っています` version wrapped to 3 lines with a
  `ます。` tail). Box height unchanged (P4 col3 ends 1219.9, as build 4);
  only `p4-sport.svg` changed between build 4 and build 5 (freeze
  baseline hash comparison).
- Build 5 re-gate: identical to build 4 except freeze diff added CJK
  3316 (build 4: 3317; the multiset difference — `未` already occurs in
  the core's Chinese note `尚未`, so it does not count as added) and the
  `.text.md` stays 57,066 bytes (the new note has the same character
  count as the old one). All other gates identical (see §"Build + gates
  (build 5, final)").

## Left as-is (inherited from the core, NOT fixed)

These wrap the same way in the core's own Chinese text; fixing them would
mean changing the core's notes, not the translation. Coordinator to adjudicate.

1. **P2 SPILL** — `'lijnnummers IC, ICD en S.'` BELOW +7.77 px of the
   P2 facts box (1439.5, 644.7, 422.5, 455.0), bottom 1099.8, at y=1107.5.
   Identical SPILL exists in core-nl (same text, same box, same +7.77 px).
   Cause: the `sh` height formula in `content12.py` ("WIST JE DAT?" facts
   box) undercounts by 7.77 px — a core layout bug in Dutch text, not
   caused by the fan-out. Fix would be +8 px to the `sh` formula — a
   core-layout change, not a translation change.
2. **P4 boxtitle OBSERVE** — `SPEELRONDE 16: NOG ONBEKEND` +40.5 px,
   inherited from core (the core's own boxtitle run: 1 DEFECT, same line).
3. **P8 short tails, same Qs as the core** — Q134 leaves `所` alone
   (core leaves `点` alone, same wrap, same position); Q136 leaves `的語`
   (core leaves `语`); Q98 leaves `＋目的語` (core leaves `+ 宾语`);
   Q140 leaves `の動詞` (core leaves `词`). The core ships with these
   lone-char tails in its P8 answers; the Japanese mirrors the core's own
   layout behaviour.
4. **P5 C-bridge tail `置く。`** — 3-char tail (`gaan＋不定詞で未来を表す。
   不定詞は文末に置く。`), a complete word + 。, not a lone punctuation.
   Left (shortening would weaken the instruction).

## Build + gates (build 5, final)

- `run.py`: rc=0, TOTAL 150 (A2 47 / B1 71 / B2 32; per page
  10/18/18/18/18/18/12/38; model essay 98 words); 0 FLOW OVERFLOW /
  HEAD TOO WIDE / BOX TITLE TOO WIDE. P6-main 1534, P8-ex 854.5,
  P8 photo placed 870.5, P8-keys 2505 (bottom 2560).
- `freeze.py baseline`: **8/8 SVGs byte-identical**.
- `freeze.py diff --strict-cjk`: added CJK 3316 (build 4: 3317; see Fix 5),
  adjudicated ⊆ map news; added Latin 61, adjudicated ⊆ core ∪ map.
  The tool prints STRICT-CJK FAIL (exit 1) — the expected zh→ja pattern.
- `p8.py extract`: noted set **150/150**; `p8.py compare`: **CLEAN**
  (missing=[] extra_count=0 keydiff=[137, 138] — the two translation keys).
- `occlusion_audit.py`: **0 flags, 0 NEW vs core** (selftest OK).
- `boxtitle_check.py`: **0 DEFECT, 1 OBSERVE** (P4, inherited).
- `spill_sweep.py`: **1 SPILL, 95 OBSERVE** (the inherited P2 SPILL).
- Three-way key check: (a) registry vs core 147/150, diffs only
  Q137/Q138/Q150; (b) registry vs printed keys 149/150, only Q150 by
  design (prints `✓`); (c) key-in-article 43/44 attested + 1 conjugation
  item (Q59 `scoorde`, derived by conjugation — the article says
  "twee doelpunten van Tolu Arokodare", the stem gives "(scoren)").
- Orphan scan (SVG baselines, CJK ≤2 chars): only the two inherited
  P8 tails (Q134 `所`, Q136 `的語`).
- Render (build 5): lock claimed 00:46:51Z (memory available 1927 MB,
  gate ≥ 500 MB; queue: dead nl-it holder + 3 other waiters before me),
  `render.py` rc=0, print PDF renamed to `Lucerna-VOL8.pdf`
  26,259,528 B, `webpdf.py` rc=0, web PDF 2,024,405 B, lock released
  00:48:09Z, driver exit 0. `pdftotext` print vs web: 55,836 B each,
  byte-identical.
- P8 true last-line baseline (build 5): SVG text max y 2551.30
  (`投票バス`); print-PDF page 8 (1462.5×2025 pt) last answer span
  y0=1906.03, y1=1916.16, size 10.12 (`38. stembus — stembus =`); footer
  baseline y0=1958.63. D2 re-test PASS: no `Lucernaオランダ語` /
  `minimumleeftijd最低年齢` / `CULTUUR文化` in the text layer; footer
  runs at x=88.0/178.3/314.3/318.5/369.5 and P3 kicker `CULTUUR`
  x=118.0 / `　文化` x=361.7 — identical to build 3.
- 8-card visual check (build 5, all pages): **8/8 viewed clean** — no
  overflow, overlap, truncation, orphan, wrong image or footer
  intrusion. P4 box note now reads as two clean lines with the verb;
  P1 quiz note + P2–P6 head notes read with `載っています。`; no lone
  。 anywhere; the two inherited P8 tails (Q134 `所` / Q136 `的語`)
  match the core's own tails at the same Qs.
