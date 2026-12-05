# SYNC-LOG — en-ja · core-en fix6 (F1) · W50 VOL.7

- Date (UTC): 2026-12-05 06:59–07:14 (render + gates); goals-lock acquired
  07:11:55, released 07:13:02.
- Sync: core-en fix6 (F1: P8 Q126 double-correct-answer). Source already synced
  2026-12-02 22:23 by the previous agent; this round verified + re-rendered.
- NOT a final proofread. Sync complete ≠ final. No re-proof assigned here.
- **Gates are NOT all-pass this round** (see below): two checker artifacts,
  both with the content verified correct by direct inspection —
  `p8_compare` SHORT (Q150 only) and `verify_f1` L3/L4 (stem line-wrap).
  Neither is a content defect. Detail + recommended follow-up below.

## Source verification (before render)

- `content8.py:52` — new stem, key B, Japanese gloss kept verbatim:
  `("B1", "B", "請求額：+443ポンド", "The energy bill rises by how much money... A. 26% · B. £443 · C. £100")`
- Old stem `The energy bill rises by...` absent from source (0 occurrences in
  `content8.py`).
- Q83 (`content56.py:126`, `The bill rises by... A. £100 · B. £443 · C. £274`)
  untouched; renders on P6 as before (seen on the P6 card).

## Lock waits

- Goals lock ONLY (`hidden_files/w50/render.lock.d/`), per brief — the
  `weekly-git/tools/render.lock.d/` tools lock was never checked or taken
  (the previous ja agent's 660 s wait was on the old dual-lock protocol).
- `sync_one_safe.sh` polled the goals lock at 1 s from 06:59:49; holders in
  order: `ko-it-fix1-2026-12-05T07:00:49Z` (actively rendering),
  `fr-sync-E2-ja-2026-12-05T07:04:00Z-pid15091` (rendered fr-ja 07:06–07:07),
  `de-pt-fix2 2026-12-05T07:04:05Z pid-15194`. Acquired 07:11:55 after
  ~12 min of waiting (20-min cap not hit). No lock was touched, removed,
  or modified; release was token-verified.
- Memory before render: available 531 MB at script start (≥500 MB gate);
  2,749 MB observed during the wait, 2,111 MB just before acquire — no
  MEM-WAIT triggered.

## Render (serial, under render lock; TMPDIR under workspace scratch)

- `run.py` rc=0, TOTAL exercises: 150, HEAD/FLOW/BOXTITLE 0.
- `render.py` rc=0, 8 cards + print PDF.
- `webpdf.py` rc=0, 49,825 text bytes.
- `export_text_fanout.py` rc=0, 150 exercises; registry keydiff vs core: [150]
  (Q150 translated "open question" label — pre-existing fan-out state).

## Products (re-rendered 2026-12-05 07:11–07:13 UTC)

| file | bytes | SHA-256 (first 8) |
|---|---|---|
| `The-Lucerna-VOL7-en-ja.pdf` (print) | 22,865,964 | `098f8ad5` |
| `The-Lucerna-VOL7-en-ja.web.pdf` (web) | 2,049,378 | `0162be81` |
| `2026-w50-en-ja.text.md` | 54,582 (1,333 lines) | `0e4fa12e` |
| `svg/` 8 files, `cards/` 8 PNGs (9,795,691 B total) | — | re-rendered, see freeze repro 8/8 |

Full SHAs: print
`098f8ad5e0af5968ae0670f4de7fe0924f46c2a75a2a9a393f79d560ee9520da`;
web
`0162be818b0b2e5ae7aaaa5e27cc4c280f52afcae0e1cc8894579530247462bd`;
text.md
`0e4fa12ed72b6e3fac5f92f69a234495354e7c9057d4e71291c26b99e88dd002`.
ABSTRACT.txt unchanged (`e89bad42…`, 322 B).

## Gates (all on the final artifacts)

- `gates_post.py`: 8/9 PASS, rc=1 — run_log_clean; p8_extract noted=91/150;
  **p8_compare SHORT, missing=[150], keydiff=[] (see diagnosis below)**;
  freeze_repro 8/8; print/web text posdiff=0 msdiff=0, 8/8 pages;
  pdftotext identical 49,825 B; P8 answer-zone min 11.25pt
  (≥9.75pt, median 11.25pt, spans=378); p8_chips core=edition
  {A2: 6, B1: 12, B2: 4}; §1.1 SVG clean (off-palette {}, no gold,
  0 stroked rects, VOL.7=11=core).
- Core `freeze.py baseline` 8/8 on record from 2026-12-02
  (`scratch-en-sync-B/freeze-baseline-core.log`, post-fix core build);
  this round ran the per-edition `freeze.py diff` core-en → en-ja: rc=0.
  Added CJK 2,227; added Latin strings 172 — the same count as the Dec 1
  KIT, all Japanese explanation layer (English words quoted inside
  Japanese glosses/notes, e.g. `to vote = `, `treble 20 = 60`,
  `A shortlist is short: only the final`); `VOL.8` strings occur
  identically in core and edition (NEXT WEEK teaser). No article text
  removed.
- `occlusion_audit.py`: 0 flags (selftest OK; NEW vs core: 0).
- `boxtitle_check.py`: 20 titles, 247 body lines, 0 DEFECT, 0 OBSERVE.
- `spill_sweep.py`: 1 SPILL, 159 OBSERVE — the 1 SPILL is the known
  core-inherited P1 +10.4px item (`Palace. (p. 5)`), identical to core-en
  and to nl/pt/ru; recorded, not fixed.
- `verify_f1.py` (five layers): 15/17. L1 (source), L2 (SVG), L5 (.text.md)
  ALL PASS; **L3-print-new and L4-web-new FAIL (see diagnosis below)**.
  L3/L4 note126 PASS; old stem absent in print, web, SVG, .text.md.
- New-stem / old-stem occurrence counts (whole-document, whitespace-normalised):
  print PDF new=1 old=0 (see wrap note); web PDF new=1 old=0; `.text.md`
  new=1 old=0. SVG new=1 old=0.
- `.text.md` Answers appendix: distinct 150 (1–150, missing none, extra none).
  Q150 line: `150. [B1] ライティング — 自由回答：ライティング欄のモデル文参照 (内容点で採点)`;
  Q126 line: `126. [B1] 選択問題 — B (請求額：+443ポンド)`;
  Q83 line: `83. [B2] グラフを読む — B (請求額：+443ポンド)`.
- QC cards: 8/8 visually checked (P1–P8 + p1-top-crop + p8-bottom-crop) —
  no overflow, no overlap, no footer intrusion; P8 Q126 shows the new stem;
  P8 keys end cleanly above the footer (Q150 note visible in the
  bottom crop); P1 banner/headline spacing clean. (P1/P4/P5
  `TO BE FILLED IN` boxes are core-inherited placeholders.)

## Diagnosis 1 — p8_compare SHORT, missing=[150] (checker artifact)

- What changed vs Dec 1: the Dec 1 build recorded `p8_extract` noted=92/150
  and `p8_compare` EXTRA_ONLY, missing=[] extra=[1, 3, 4, 6, 7, 9, 11, 14,
  15, 19, 46, 47, 71, 90, 92, 95, 97, 100] keydiff=[150] (preserved in
  `scratch-en-fanout-B/gates/p8-extract-ja.json` /
  `p8-compare-ja.json`, Dec 1 13:55). This render: noted=91/150, SHORT,
  missing=[150], same 18 extras, keydiff=[]. The ONLY delta is Q150's
  `has_note` flipping True → False. The Q150 note text itself is unchanged
  (source `content8.py:130`, `reg_ex("B1", "ライティング",
  "自由回答：ライティング欄のモデル文参照", "内容点で採点")`).
- Mechanism (verified by running `tools/p8.py` extract directly): the
  current P8-keys tail ends with the footer line
  `The Lucerna　英語週刊 VOL.7　英語テキスト　日本語解説8 / 8 ページ`.
  `p8.py _tail()` drops trailing footer lines only when they match
  `FOOTER_RE` (`LUCERNA|第\s*\d+\s*[版頁]／共\s*\d+\s*[版頁]`); the JA
  footer matches neither alternative (mixed-case `Lucerna`, page count as
  `8 / 8 ページ` rather than `第8版／共8版`), so it stays in the stream
  and `split_joined()` swallows it into the last entry (150). The entry
  segment is then
  `自由回答：ライティング欄のモデル文参照 (内容点で採点) The Lucerna·…`,
  so `last_paren_group()` returns None (the paren is no longer trailing),
  the dash test finds no ` — `, and the colon fallback fails on the
  full-width `：`. `detect_note()` returns `has_note=False, method=none`.
  The core's Q150 note survives the same swallow only because its dash
  (`open question — see the writing box…`) precedes the footer text.
- Content is NOT missing: Q150's answer note is present and correct in the
  source, the SVG (`keys['150']` segment), the print and web P8 text layers
  (`150. 自由回答：ライティング欄のモデル文参照 (内容点で採点)`, seen in
  the p8-bottom-crop), and the `.text.md` answers appendix (150/150).
- Follow-up (NOT done in this round — the shared tool is in active use by
  other in-flight agents, and the working tree already carries an
  unrelated uncommitted one-line `p8.py` change from 2026-12-05 04:54
  broadening `FOOTER_RE` from `[版]` to `[版頁]`, which does not cover
  this case): teach `FOOTER_RE`/`_tail` the JA footer format
  (e.g. the `英語テキスト　日本語解説… / 8 ページ` line), then re-run
  `p8.py compare` — expected return to EXTRA_ONLY / keydiff [150]. Or
  adjudicate in the full proofread round. I did not edit `tools/p8.py`.

## Diagnosis 2 — verify_f1 L3/L4 new-stem (checker artifact)

- The new stem IS in both PDFs' P8 text layers, but wrapped across two
  lines with the Japanese options label between the halves (extraction
  order, `sort=True`): `The energy bill rises by how much money...`
  at offset 1869, then ` 選択肢： `, then `A. 26% · B. £443 · C. £100`
  at offset 1917 — identical in print and web. `verify_f1.py` matches the
  whole stem as one contiguous string, so it fails; the SVG (L2) and
  `.text.md` (L5) hold it contiguously and pass. The P8 card shows the
  question rendering correctly (stem line, then the options line).
- Old stem absent from print, web, SVG, and `.text.md`; note 126
  (`126. B (請求額：+443ポンド)`) present in print and web P8 keys.

## Logs

- `hidden_files/w50/scratch-en-sync-B/`: `build-ja-rerun.log`,
  `render-ja.log`, `webpdf-ja.log`, `export-ja.log`, `gates-ja.log`,
  `freeze-diff-ja.log`, `occlusion-ja.log`, `boxtitle-ja.log`,
  `spill-ja.log`, `verify-f1-ja.log`, `qc-ja.log`, `lock-wait-ja.log`;
  JSON under `gates/` (`gates-ja.json`, `freeze-diff-ja.json`,
  `occlusion-ja.json`, `p8-extract-ja.json`, `p8-compare-ja.json`,
  `spill/`); QC images under
  `hidden_files/w50/scratch-en-fanout-B/gates/qc-ja/`.
- Dec 1 reference JSONs (pre-sync): `hidden_files/w50/scratch-en-fanout-B/
  gates/p8-extract-ja.json`, `p8-compare-ja.json` (noted 92/150,
  EXTRA_ONLY).
