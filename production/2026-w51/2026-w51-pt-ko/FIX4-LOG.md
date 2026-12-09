# FIX4-LOG — 2026-w51-pt-ko (Q150 PDF-layer defect)

Date: 2026-12-08. Fix agent: scratch-fix-pt-ko-q150-pdf-dec08.
Status: PDF-layer fix for the Q150 defect found after round-2 FINAL
(FIX3 fixed the text.md layer only; the shipped PDFs carried the same
defect — see FIX3-LOG §Observation B). This fix touches `content8.py`
(one condition) and re-renders P8 + both PDFs. The edition must still
pass a fresh full proofread round (SOP §8.4) before publishing.

## Defect

Print PDF P8 answers zone (and identical web PDF) printed:

```
150. Texto modelo abaixo — 아래 모범 글 (100단어)
```

No ✓ mark, raw Portuguese registry key `Texto modelo abaixo` exposed
to Korean readers. Correct form (same as text.md:1333 after FIX3):

```
150. ✓ 아래 모범 글 (100단어)
```

## Root cause

`content8.py:139` — the ✓ branch in the P8 answers renderer tested
`e_["type"] == "Escreva"`, but this edition's registry type for Q150
is the Korean translation `"글쓰기"` (`content8.py:111`:
`f.ex("B1", "글쓰기", "Texto modelo abaixo", …)`), so the branch
never fired. Same defect class as the text.md export (FIX3); pt-de /
pt-fr / pt-it / pt-ja / pt-nl had already synced their conditions,
pt-ko (like pt-es, fixed in a parallel round) had not.

## Fix applied

- `content8.py:139` only: `== "Escreva"` → `== "글쓰기"`. No type
  change, no other line touched. The remaining `Escreva` at line 112
  is inside the Portuguese exercise body text and stays.
- Re-ran `run.py` (registry 150, levels A2 48 / B1 71 / B2 31,
  types 문장 완성 74 / 객관식 49 / 단어 연결하기 12 / 문장 만들기 7 /
  참/거짓 3 / 다시 쓰기 4 / 글쓰기 1 — identical to round 2).
  SVG hash check vs pre-fix: exactly 1 SVG changed, p8 only
  (`575402bf…` → `4e818cdd00f96c3964a1f3b8b295f315c9b7ef7b902d695c218bef96fc5f14ae`).
- Re-rendered under the render lock (waiter protocol, atomic noclobber
  claim, released my own lock; memory 1113 MB available at render
  start): `render.py` (exit 0) + `tools/webpdf.py` (exit 0).
- text.md NOT re-exported (FIX3 version already correct); core-pt
  untouched (all 8 core SVGs re-verified against the core KIT §4
  hashes after the fix — identical).

## New SHAs (verified after render)

| File | sha256 | Bytes |
|---|---|---|
| `2026-w51-pt-ko.text.md` | `e8707a857e1bf63f15452e563e5653386377a762e27efe4b9074bbaa42f8f7e1` | 52,811 — UNCHANGED (FIX3 value) |
| `Lucerna-VOL8.pdf` (print) | `ae294d3c3024ee09a3d4f2b03f938dd45cfbdfb051300350376d82e31e6e1948` | 13,158,606 — NEW |
| `Lucerna-VOL8.web.pdf` | `350a0d8b07439204b73c30600201f31ca2fac75455a8cf506db2545aeb35566e` | 1,312,743 — NEW |
| `ABSTRACT.txt` | `b9be4fcfa2da951f0173eef92f80218913e4dacb9316babefb86643d55381fec` | 403 — UNCHANGED |

## Verification (all gates re-run on the new render; logs in scratch-fix-pt-ko-q150-pdf-dec08)

- P8 SVG (XML parse — lines split per font run, raw grep cannot see
  them): Q150 answers line at y=2371.8 is exactly
  `150. ✓ 아래 모범 글 (100단어)`; the P8 SVG now carries 2 ✓
  (y=1302 header note + y=2371.8 Q150).
- `freeze.py baseline` (edition): **8/8 SVGs byte-identical**
  (repointed files: dump_reg.py only).
- `freeze.py diff` core-vs-edition: added CJK **3,540** (same as
  round 2), added Latin **282** (round 2: 283, −1 = the Q150 key
  string), removed 367 (round 2: 369). Delta vs the round-2 diff,
  computed entry-by-entry: P1–P7 zero change; P8 only the Q150 line
  (`150. Texto modelo abaixo — ` gone from added; `150. ` and `✓`
  no longer in removed — they now match the core exactly).
- `p8.py compare` core-p8 vs edition-p8: **CLEAN**, core 150 noted,
  edition 150 noted, missing=[], extra_count=0, **keydiff=[]**
  (round 2 had keydiff=[150]; the open-question line now matches).
  Independent `p8.py extract` on the edition P8: noted set **150/150**.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  **0 flags**.
- `boxtitle_check.py`: 20 titles, 467 body lines, **0 DEFECT,
  0 OBSERVE, 0 marginal** (same as round 2).
- `spill_sweep.py`: 31 boxes, 94 candidates, **0 SPILL, 94 OBSERVE**
  (same adjudication as round 2).
- `pdftotext` print vs web: **byte-identical** raw (51,294 bytes;
  round 2: 51,314 — exactly −20: `Texto modelo abaixo — ` (22 chars)
  replaced by `✓ ` (2 chars)) and `-layout` (108,435 bytes). Both
  PDFs 8 pages, 1462.5 × 2025 pts. Raw key `Texto modelo abaixo`
  occurs **0** times in print pdftotext; the fixed Q150 line occurs
  once.
- P8 true last baseline: SVG max non-footer text y **2537.09**
  (22.91 inside the 2560 guide; identical to round 2), PDF last
  content span origin 1902.82 pt; P8 min font **10.125 pt** (same as
  core; above the §1.1 concession floor 9.75 pt).
- D2 junctions re-measured on the final render cards: **163
  junctions, 0 at ≤1 px, 0 unmeasured; min gap 4 px** (p8
  `«Pai Natal», ` → `브라질에서는`). Round 2 had 164: the one lost
  junction is the Q150 answers line itself, which no longer has a
  Latin→Korean run boundary. Plain D2 still effective.
- Registry re-dumped in a separate process: 150 entries, key
  mismatches vs core **[]**, all 150 notes contain Hangul; Q150
  `{n: 150, page: 8, level: B1, type: 글쓰기, key: Texto modelo
  abaixo, note: 아래 모범 글 (100단어)}`. The dump re-saved the SVGs
  byte-identical (hashes verified before/after).

## Notes

- First driver run aborted before any rendering: its grep-based Q150
  check assumed one `<text>` node per line, but the SVG splits lines
  into per-font-run `<text>` elements (`150. ` / `✓` / Korean note
  are separate runs). Replaced with an XML-parse verifier
  (`verify_p8_q150.py` in scratch); no render had happened yet, so
  the re-run was clean and deterministic (same p8 hash `4e818cdd…`
  both runs).
- Render lock was held by fix-pt-ja-q150-dec08, then fanout-pt-ru-dec08
  at driver start; the driver waited per the waiter protocol and
  claimed the free lock on attempt 1 of its second run. Lock released
  after webpdf; it is now held by fix-ko-fr-r2-dec08 (not mine).
- No git operations, no publish, no weekly-direct contact, nothing
  deleted. Only `content8.py` (1 line), the 8 regenerated SVGs
  (p8 content-changed, p1–p7 byte-identical), the 8 PNG cards and the
  2 PDFs changed in the edition dir.
