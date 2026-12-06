# SYNC-LOG — en-zh-tw · core-en fix6 (F1) · W50 VOL.7

- Date (UTC): 2026-12-05 04:44–04:48 (render + gates).
- Sync: core-en fix6 (F1: P8 Q126 double-correct-answer). Source already synced
  before this round; this round verified + re-rendered.
- NOT a final proofread. Sync complete ≠ final. No re-proof assigned here.
- Lock: acquired 04:44:39 after ~11 min in a rotating queue (it-en-fix1b →
  core-fr-telethon-fix → en-sync-B-ru → it-sync-A → me); released 04:46:45
  after token check. No owner.txt touched.

## Source verification (before render)

- `content8.py:52` — new stem, key B, Traditional-Chinese gloss kept verbatim:
  `("B1", "B", "帳單上漲 443 英鎊", "The energy bill rises by how much money... A. 26% · B. £443 · C. £100")`
- Old stem `The energy bill rises by...` absent from source.
- Q83 (`content56.py:126`, `The bill rises by... A. £100 · B. £443 · C. £274`) untouched.
- Only `p8-test.svg` changed vs the pre-sync SVG hashes (P1–P7 byte-identical);
  vs the fix1-era repro SVG the only differing text elements are the two
  Q126 stem lines (old 2-line split → new 2-line split).

## Render (serial, under render lock; TMPDIR under workspace scratch)

- `run.py` rc=0, TOTAL exercises: 150, HEAD/FLOW/BOXTITLE 0.
- `render.py` rc=0, 8 cards + print PDF.
- `webpdf.py` rc=0, 48,193 text bytes.
- `export_text_fanout.py` rc=0, 150 exercises; registry keydiff vs core: [150]
  (Q150 translated "open question" label — pre-existing fan-out state).

## Products (re-rendered 2026-12-05 04:45–04:46 UTC)

| file | bytes | SHA-256 (first 8) |
|---|---|---|
| `The-Lucerna-VOL7-en-zh-tw.pdf` (print) | 17,889,801 | `daed0c27` |
| `The-Lucerna-VOL7-en-zh-tw.web.pdf` (web) | 2,039,586 | `4597091f` |
| `2026-w50-en-zh-tw.text.md` | 52,469 | `5064a441` |
| `svg/` 8 files, `cards/` 8 PNGs | — | re-rendered, see freeze repro 8/8 |

## Gates (all on the final artifacts)

- `gates_post.py`: rc=1 on ONE gate only — `p8_compare` SHORT, missing=[150],
  keydiff=[]. Everything else PASS: run_log_clean; p8_extract noted=95/150;
  freeze_repro 8/8; print/web text posdiff=0 msdiff=0, 8/8 pages;
  pdftotext identical 48,193 B; P8 answer-zone min 11.25pt (≥9.75pt);
  p8_chips core=edition {A2: 6, B1: 12, B2: 4}; §1.1 SVG clean
  (off-palette {}, no gold, 0 stroked rects, VOL.7=11=core).
- **`p8_compare` SHORT is a proven `tools/p8.py` artifact, NOT a content
  defect — Q150 is printed and correct:**
  - SVG `p8-test.svg` (y=2524.0/2543.5, col 4): `150. 開放題：見寫作框；
    範文在框內 (按內容要點評分)` — present, identical to fix1.
  - P8 card bottom crop: `…149. tomorrow (tomorrow = 第二天) · 150. 開放題：
    見寫作框；範文在框內 (按內容要點評分)` visible, ending above the footer.
  - Print/web PDF P8 and `.text.md:1333` carry the same note.
  - Root cause: `p8.py` `FOOTER_RE` only matches the `版` page-count footer
    (`第\s*\d+\s*版／共\s*\d+\s*版`); the zh-tw footer uses `頁`
    (`第8頁／共8頁`), so `_tail()` fails to drop the footer line, the footer
    text is swallowed into the last (150) segment, and `detect_note()` can no
    longer see its trailing paren note (method `none` → 150 un-noted →
    SHORT). zh-cn (`版`) is unaffected; ko survives via its dash-style note.
  - Proof: a patched COPY of the tool in scratch (`p8fix/p8.py`, only
    `FOOTER_RE` widened to `[版頁]`, repo tool untouched) run on the current
    SVG gives **EXTRA_ONLY, missing=[], keydiff=[150], rc=0** — exactly the
    fix1 verdict (same 22 extra numbers). Same result on the fix1-era repro
    SVG. Stock tool on the fix1-era repro SVG gives SHORT, so fix1's
    EXTRA_ONLY is not reproducible from surviving artifacts; the content
    itself is unchanged and correct either way.
  - Needed: a one-line `tools/p8.py` fix (`FOOTER_RE` → `[版頁]`) + re-run
    of `p8.py compare` to turn this gate green. That edit is outside this
    sync agent's work area (3 edition dirs + scratch) and is left for the
    parent/tool owner to authorize — the repo tool was NOT modified here.
- `freeze.py diff` core-en → en-zh-tw: rc=0. Diffs are Traditional-Chinese
  gloss strings only (added CJK 1,733; the 184 added Latin strings are
  re-chunked P8 key fragments with glosses interleaved, no English content
  change).
- `occlusion_audit.py`: 0 flags (selftest OK; NEW vs core: 0).
- `boxtitle_check.py`: 20 titles, 233 body lines, 0 DEFECT, 0 OBSERVE.
- `spill_sweep.py`: 1 SPILL, 154 OBSERVE — the 1 SPILL is the known
  core-inherited P1 +10.4px item (`Palace. (p. 5)`), recorded, not fixed.
- `verify_f1.py` (five layers): ALL PASS 17/17 with the L3/L4 fix from the
  ko round (PDF extraction interleaves the reader-language options label
  and drops gloss spacing; stem checked in two parts, note whitespace-
  squashed). New stem present / old stem absent in source, SVG, print P8,
  web P8, .text.md; key B; Q83 intact everywhere.
- QC cards: 8/8 visually checked (P1–P8 + 2 crops) — no overflow, no overlap,
  no footer intrusion; P8 Q126 shows the new stem; Q150 key visible at the
  end of the keys, above the footer.

## Logs

- `hidden_files/w50/scratch-en-sync-C/`: `build-zh-tw-rerun.log`,
  `render-zh-tw.log`, `webpdf-zh-tw.log`, `export-zh-tw.log`,
  `gates-zh-tw.log`, `freeze-diff-zh-tw.log`, `occlusion-zh-tw.log`,
  `boxtitle-zh-tw.log`, `spill-zh-tw.log`, `verify-f1-zh-tw.log`,
  `qc-zh-tw.log`, `lock-wait-zh-tw.log`, `sync-zh-tw-run.log`,
  `gates/gates-zh-tw.json`, `gates/p8-extract-zh-tw.json`,
  `gates/p8-compare-zh-tw.json`, `gates/freeze-diff-zh-tw.json`,
  `gates/occlusion-zh-tw.json`, `gates/spill/2026-w50-en-zh-tw.json`,
  `gates/qc-zh-tw/` (8 cards + 2 crops),
  `gates/p8-compare-zh-tw-patched.json` (patched-copy EXTRA_ONLY),
  `gates/p8-compare-zh-tw-fix1repro-stock.json` /
  `gates/p8-compare-zh-tw-fix1repro-patched.json` (fix1-era SVG, stock vs
  patched), `p8fix/p8.py` + `p8fix/tables.py` + `p8fix/tables.json`
  (patched tool copy, scratch only — repo `tools/p8.py` untouched).
- Prior round (attempt 19, 2026-12-05 01:06–01:07): `svg-sha256.pre-zh-tw.txt`
  (pre-sync SVG hashes, used for the P8-only diff).
