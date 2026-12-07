# FIX-LOG — 2026-w51-ja-en (fan-out build, 2026-12-07)

Fixes made during the fan-out build (round 1, before self-proofread).
Japanese target content is byte-identical to core-ja in all cases; only the
English explanation layer was changed.

## Fix 1 — P8 answer notes overflow (build 1)

- Found: `flow[P8-keys]` ended y=2569 vs bottom 2540 (29 px over);
  two `FLOW OVERFLOW [P8-keys]` warnings. Cause: English P8 answer notes
  are longer than the Chinese ones they replace.
- Fix: shortened 12 P8 answer notes (note-role translations) so each
  wraps to one line at 13.3 pt serif in 422.5 px (verified with
  `svglib.wrap()` before/after):
  - #21 "The year-end adjustment cuts ¥30,000–60,000 per person"
    → "Year-end adjustment: ¥30,000–60,000 per person"
  - #22 "The support payment is up to about ¥25,000 a year per person"
    → "Support payment up to ¥25,000 a year per person"
  - #59 "The mixed team is a new event at the 2028 Los Angeles Olympics"
    → "Mixed team: new at the 2028 Los Angeles Olympics"
  - #87 "The background is dearer oil and a weak yen pushing prices up"
    → "Dearer oil and a weak yen push prices up"
  - #93 "The Chiikawa film is still 4th in the weekend admissions chart"
    → "Chiikawa is still 4th in the weekend admissions chart"
  - #98 "The rate rise is not decided yet — only the plan has been shared"
    → "The rate rise is undecided — only the plan is shared"
  - #111 "物価の上振れリスク means the worry that prices rise too much"
    → "物価の上振れリスク means prices may rise too much"
  - #114 "The postponed matchday 16 games are on 16 December (Wednesday)"
    → "Postponed matchday 16 games: 16 December (Wednesday)"
  - #115 "The Bank of Japan’s meeting starts on 17 December (Thursday)"
    → "Bank of Japan meeting starts 17 December (Thursday)"
  - #116 "The Bank of Japan’s decision is announced on 18 December (Friday)"
    → "Bank of Japan’s decision is out on 18 December (Friday)"
  - #118 "The M-1 final and the high-school ekiden are on 20 December (Sunday)"
    → "M-1 final and ekiden: 20 December (Sunday)"
  - #119 "The Emperor’s Cup quarter-finals are on 23 December (Wednesday)"
    → "Emperor’s Cup quarter-finals: 23 December (Wednesday)"
  - Deliberately NOT shortened: #133/#135/#136 (2-line notes with long
    frozen Japanese keys) and #137/#139 (E-section keys, kept identical
    to the P7 quote translations).
- Verified (build 2): `flow[P8-keys]` ends y=2444 (bottom 2540), zero
  overflow warnings. Core P8-keys ends 2397; the +47 px is the English
  layer, within the 96 px margin.

## Fix 2 — P7 teaser crossing the footer line (build 1)

- Found: P7 col 3 ended 1851.94 (core: 1793.94, +58 px) because the
  English letter note (lcn) wrapped to 5 lines at 20 pt sans in 378.5 px
  vs 3 lines for the Chinese. The teaser (drawn with absolute
  `p.rect`/`p.text`, no flow warning) then ended 2611.94, past the 2560
  content bottom and across the footer hline at 2596.
- Fix: shortened the lcn to 3 lines (verified with `svglib.wrap()`):
  - Before: "An editor’s example letter, not a real reader’s letter. No
    real letters or best compositions from last issue arrived; both will
    appear in VOL.9. New theme: “My kanji of the year”."
  - After: "An editor’s example letter, not a real one. Nothing arrived;
    both in VOL.9. New theme: “My kanji of the year”."
  - Wording mirrors the W50 ja-en precedent ("Nothing arrived by the
    deadline; both in VOL.8"). Disclosure meaning unchanged: no real
    reader letters and no best compositions arrived; both will appear
    in VOL.9.
- Verified (build 2): P7 col 3 ends 1793.94, teaser ends 2553.94 —
  exactly the core values.

## Not a defect — P1-geminids 8 px over nominal bottom

- `flow[P1-geminids]` ends y=2298 vs bottom 2290 in BOTH the edition
  and the core (verified by running core run.py in a scratch copy).
  Japanese content is byte-identical to the core; the quiz hline at
  2346 leaves 48 px clearance. No action taken.

## Fix 3 — P1 word-of-week para crossed the section rule (build 2)

- Found: `occlusion_audit.py` flagged 1 NEW [LINEX] flag on P1: the
  English word-of-week para wrapped to 2 lines and its last line
  ("ticket sales.", baseline y=1896.05, glyph tops ~1882) crossed the
  section rule at y=1884. In the core the same para is one line
  (y=1870.4), ending above the rule.
- Fix: shortened the para to one line at 19 pt sans in 422.5 px
  (verified with `svglib.wrap()`):
  - Before: "興行収入 = box-office takings, the money from ticket sales."
  - After: "興行収入 = box-office takings, ticket sales."
- Verified (build 3): para is one line at y=1870.4 (visually confirmed
  on the rendered card: clean gap above the rule); occlusion audit
  0 flags, 0 new vs core.

## Fix 4 — P7 golden-phrase page refs left in Japanese (build 3)

- Found in self-proofread round 1 (visual read of the rendered P7
  card): the last two golden phrases rendered "(第7面)" instead of
  "(p. 7)". The W50 reuse table carried 第1面–第5面 → "p. 1"–"p. 5"
  (W50's phrases only needed those), but W51's phrases 7–8 point at
  page 7, and "第7面" was never added to the translation table — it
  sat among the residual Japanese literals, misread as frozen text.
  (W50 ja-en's own quotes confirm the rule: all its page refs are
  "p. 1"–"p. 6".)
- Fix: added "第7面" → "p. 7" to the translation table (var + common,
  matching the 第1面–第5面 entries). Both occurrences in content7.py
  now read "p. 7".
- Verified (build 4): only p7-kotoba.svg changed vs build 3; re-render
  + full gate re-run + visual re-read of P7 (see proofread-round1.md).
- Investigated and NOT changed: the P8 band subtitle
  "第8面　週の大きなテスト + 全ての答え" stays in Japanese. It is
  Japanese target-language furniture (no Chinese source string exists
  for it, unlike the P2–P6 band subs, whose Chinese tails were
  replaced); W50 ja-en kept it byte-identical too, and the build
  verifier requires no translation-table source to remain in the
  edition files. The English explanations on P8 are the answer notes.

## Recovery note — 20:29 UTC cross-agent rebuild (build 4 products)

- At ~20:29 UTC, after build 4 had rendered and gated (build 3 gates
  ALL PASS) and while the build 4 gate re-run was starting, the
  edition directory was rebuilt by a stray run of a verbatim copy of
  this build's apply script:
  `hidden_files/w51/scratch-fanout-ja-it-dec07/apply_fanout_ja_en.py`
  (ED still points at this edition, LANG "en"). The run wiped the
  rendered products (svg/*.svg, cards/*.png, both PDFs, FIX-LOG.md,
  ABSTRACT.txt, .text.md) and rewrote the .py sources. All 11 .py
  files came out byte-identical to the build 4 copies (verified with
  `cmp` against the scratch build copy), so no content was lost — only
  the rendered products had to be regenerated.
- Recovery: SVGs restored from the scratch build copy (SHA-256 checked
  against svg-hashes-build4.txt); FIX-LOG.md restored from backup +
  Fixes 3–4 re-appended; ABSTRACT.txt restored from backup; .text.md
  re-exported (SHA matches the build 4 value); cards + PDFs re-rendered
  under the lock and re-gated from scratch. If the ja-it copy runs
  again it will wipe this edition a second time — it must be repointed
  or removed before its next run.

---

# FIX-LOG — 2026-w51-ja-en, cascade rebuild (2026-12-07, from fixed core-ja r5/r7)

Cascade fix agent, build-only (no commit/push — the correction commit
goes through the publish flow after a fresh independent round FINAL).
Re-fan-out from core-ja round-7 FINAL (print SHA
`1c5d6e60350f0652275f269232ced38d27e68f2ab8e9252f9fb3c641b76c1b2c`,
930,374 B; web SHA
`989f5da1ba4330770be22adf1bda16bec5cf2b3ec9f6bb585fd98ff5c38bab99`,
2,626,490 B). Scratch:
`hidden_files/w51/scratch-cascade-ja-en-dec07/`.

## Method

- Copied the original fan-out script + `translations.json` +
  `gates_w51.py` + `export_textmd.py` to the cascade scratch dir and
  repointed every path to the cascade scratch (verified 0 remaining
  `scratch-fanout-ja-en-dec07` references before running). The script
  wipes the edition dir (`shutil.rmtree(ED)`), so the whole edition
  was backed up first (`edition-backup-pre-cascade/`, verified
  byte-identical with `diff -rq`); FIX-LOG.md, WEEKLY-KIT.md,
  proofread-round1.md, proofread-round2-independent.md and
  ABSTRACT.txt were restored from the backup after the apply (the
  apply excludes them from the copy). No content modules were
  imported directly; no SVG was hand-edited.
- Apply result: `replaced=466 missing-role-literals=255 problems=0`,
  `ALL BUILT OK` — same 466 replacements as the original build.
- Source diff vs the pre-cascade backup is exactly the two fixes
  (plus the ja-core-checks.py dump-path repoint to the cascade
  scratch, which only affects where `ja-core-text.txt` is dumped):
  - `content12.py:122` caption `映画館の客席` → `映画館の外観。`
  - `assets/CREDITS.md:6` "Cinema auditorium" →
    "Cinema facade (exterior)"
  - `assets/kiyomizu-red-house.jpg` 960×720 → 960×668, SHA
    `4c0b0aced0fc008934e85a0247b26436d5964127341d8da27adcbc0d7266b7e6`
  - All other .py files byte-identical.
- Scratch rebuild (`run.py` in a scratch copy only): TOTAL 150
  (A2 48 / B1 75 / B2 27; per page 10/18/18/18/18/18/12/38),
  0 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE warnings.
  SVG hash comparison vs build 4: only `p1-hyoushi.svg` and
  `p3-bunka.svg` changed; the other 6 are byte-identical. Only the
  two changed SVGs were copied from the rebuild; the other 6 were
  restored from the rebuild output at their verified-identical hashes.
  P7 col 3 ends 1793.94, teaser ends 2553.94, P8-keys ends 2444/2540 —
  exactly the build-4 values.
- `.text.md` re-exported from the SVGs: 53,449 B, 3833 lines — the
  only diff vs the pre-cascade file is the caption line
  (`客席` → `外観`).

## Cascade Fix 1 — P1 caption (core Fix 3 ported)

- `映画館の客席。` → `映画館の外観。` (content12.py:122; CREDITS.md
  "Cinema facade (exterior)"). Verified in the rendered output:
  caption reads `映画館の外観。` on the P1 card; `映画館の外観` 1×
  and `客席` 0× in both rendered PDFs' text layers and in all 8 SVGs.

## Cascade Fix 2 — Kiyomizu watermark (core Fix 4 ported)

- Cropped asset (960×668) flows through: the JPEG embedded in
  `svg/p3-bunka.svg` hashes to the cropped-asset SHA
  `4c0b0aced0fc008934e85a0247b26436d5964127341d8da27adcbc0d7266b7e6`
  (189,926 B), placement unchanged (x=1439.5 y=200 w=422.5 h=290).
  Verified on the rendered P3 card at 2× (full photo + bottom
  strip): no "REDMI NOTE 13 PRO", no "2026.06.18 06:49", no
  watermark remnant; temple subject intact.

## Re-render (cascade, 2026-12-07 23:01–23:02 UTC)

- Render lock: heavily contended (it-fr, ja-es, ja-fr, en-ru, ja-it,
  ja-nl, ja-pt, ja-ko, ja-ru, ja-it proof, ja-de, ja-zh-cn in turn).
  The first waiter ran ~40 min on the `free`-memory gate (free
  121–392 MB while `available` sat ~1.2 GB); the gate was switched
  to `available` per the core r4/r5 precedent ("claimed … with
  2,109 MB available (≥500 MB gate)") and the lock was claimed on
  the first poll at 23:01:54Z with 1,226 MB available. Single
  `&&`-chained claim → `render.py` → `webpdf.py` → release;
  chain rc=0, lock verified released afterwards. No other agent's
  lock was touched. (Note: the dangerous ja-it copy of the ja-en
  apply script noted in the recovery section above has since been
  neutralized — renamed to
  `apply_fanout_ja_en.py.DISABLED-WIPES-JA-EN-DO-NOT-RUN`.)
- Print PDF slimming (wired `run_build.py` path: JPEG passthrough +
  font dedup, A4 × 150 PPI q80; font dedup on the print PDF only,
  never the web PDF): raw render 14,763,121 B → passthrough
  9,586,518 B → dedup **797,219 B (<1 MB)**. (The pre-cascade print
  PDF shipped raw at 14,897,098 B; this cascade is the first slimmed
  print build for this edition.) Text byte-identical raw vs dedup
  (51,331 B) and dedup print vs web PDF (51,331 B each).
- Print PDF: `Lucerna-VOL8-JA-EN.pdf`, 797,219 bytes, 8 pages,
  1462.5 × 2025 pts,
  SHA-256 `4d80bc13c782f82112fd5c075578b407a50afd6e00a03a0997627a66bd030a7b`
  (was `caa392b688670cf787f12c1ebc77513aab13656c4b3e16c5c071d37908508bb3`,
  14,897,098 bytes).
- Web PDF: `Lucerna-VOL8-JA-EN-web.pdf`, 2,363,776 bytes, 8 pages,
  SHA-256 `6c649574372cfb5428676aa73503c3964db9d9ed8d21b1e57542ebd451a81c50`
  (was `a4dc0154680de4bbf8e6c94aeeea810f2352c890cfe50e65d9a969c754eb28b5`,
  2,376,638 bytes). The 12,862-byte difference is font-subset
  non-determinism across webpdf.py runs (same class as the 19-byte
  difference in the recovery build); the text layer is verified
  byte-identical to the print PDF (51,331 B each).
- `.text.md`: 53,449 B, SHA-256
  `4b4b8bc9b952df27eea6bce09ac29a3aad69b7593c5cbfde8cff3a6e30ac9d1d`
  (was `f3d0e4917123e59350583556204cb82ed40b9ff02dffe91ad6f0db1e6f919ef9`).
- ABSTRACT.txt unchanged (SHA-256
  `dcf074028c5ba80f13369983e2eaef8ad04573b818849036fe389ceec99b4e68`).

## Gates (cascade, `cascade-gates.log`, 2026-12-07 — 17/17 PASS)

- run log clean: HEAD=0 FLOW=0 BOXTITLE=0, TOTAL 150.
- freeze repro: 8/8 SVGs byte-identical.
- freeze diff vs core: CJK added 22, Latin added 422 — identical to
  the adjudicated build-4 baseline.
- p8 extract 150/150; p8 compare CLEAN, keydiff [137, 138, 139, 140]
  (E-section translation stems, expected).
- single-letter key distribution 64 (A24 / B23 / C17).
- print vs web extracted text: 8/8 pages, posdiff=0, msdiff=0
  (P1 266/266 … P8 1886/1886).
- pdftotext print = web: 51,331 B each, byte-identical.
- P8 answer-zone min font size 9.98 pt (median 9.98 pt, 283 spans).
- P8 last printed key baseline 2518.4 card px (gates-script
  bbox-bottom proxy, guide 2560); true SVG `<text y>` measure
  2514.92 (footer at 2624 excluded), inside the 2560 guide.
- P8 level chips vs core: A2 9 / B1 24 / B2 2, both sides identical.
- §1.1 SVG audit: off-palette 0, no gold, no stroked rects, VOL.8 10
  (= core), paper fills 8, footer dot 0.
- spill_sweep.py: 0 SPILL.
- occlusion_audit.py: core 0 flags; NEW vs core 0.
- boxtitle_check.py: 0 DEFECT (41 titles, 477 body lines).
- ja-core-checks.py: PASS (8 golden phrases ×1 each, kinsoku [],
  P6 chart rects verified).
- ja-core-bandscan.py: PASS (collisions ok ok; chart labels
  『VIVANT』 ink end 221.08 / 『鬼滅の刃』無限城編 308.0 vs bar
  start 338).

## Self-proofread

Round 3 (`proofread-round3.md` in this dir — rounds 1–2 already
exist, so this round is numbered 3): all 8 cards read visually from
scratch; both cascade fixes verified in the rendered output (P1
caption on the card; P3 photo at 2×); exercises spot-checked
(7–150, all present in order). **Verdict: FINAL — 0 issues.**
(A fresh independent round follows this fix per SOP §8.)

## What was NOT done

- Nothing committed or pushed. Nothing under
  `production/2026-w50/`, `issues/`, `covers/`, or `index.json`
  touched. No content changed besides the two cascade fixes above
  (plus the KIT §3/§4/§5/§7 updates for this rebuild).
