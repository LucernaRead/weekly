# FIX2-LOG — 2026-w51-nl-zh-cn (round-2 fix, 2026-12-09)

Fix agent for the independent round-2 proofread
(`proofread-round2-independent.md`, verdict NOT FINAL — 1 issue).
The one issue is fixed, in-map, edition dir only. No git commands
run, nothing published, nothing committed or pushed.

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-zh-cn-r2-dec08/`
(all logs, scripts, gate outputs, the P4 crop there).

## Pre-fix SHAs (verified = R2 report, before any edit)

| File | Size | SHA-256 |
|---|---|---|
| Text `2026-w51-nl-zh-cn.text.md` | 42,603 B | `31293079563273a2abbb897bde9ebde29f00cb26e3cb8d02b3a00ee19931075a` |
| Print `Lucerna-VOL8-nl-zh-cn.pdf` | 21,735,712 B | `5d54040892f59fe83a84bb29e6b9e9557793f3f3f2d28bb649fc46bf94e2bc77` |
| Web `Lucerna-VOL8-nl-zh-cn.web.pdf` | 1,933,923 B | `1901a7412e8f58ee57a607f1d80c3d0dc9db046e3ff701058b90dfdb51a4c101` |
| `ABSTRACT.txt` | 381 B | `077f5d73fb40fdb546e64b1ca75e2910e68c3538f61aac337213e28a5243371c` |

## Fix — P4 darts paragraph misspells a player's surname

`content34.py:126`: `José Marquês` → `José Marques` (circumflex
dropped; `José` kept as printed). Rendered sentence now reads:
`Michael van Gerwen tegen José Marques (vrijdag 18 december, avondsessie)`.
Pairing, date and session unchanged, as are the other two pairings
in the sentence. Evidence is R2's, accepted as verified: the PDC's
own official field list (tv.pdc.tv, 30 Nov 2026) says
`Jose Marques (Portugal)`; the full first-round draw and dartsnews /
dartrankings / Sky Sports / Sportradar / NOS / DutchNews all use
`Marques`; the only `Marquês` source is brifing.si, an AI-news
aggregator.

In-map fix in this edition only. Inherited from core-nl (identical
spelling at `core-nl/content34.py:126`) — core untouched: core
`content34.py` SHA is `3803f9a4cdb3085c239a6d0265d7745e7dc40072a1f9bea6e8f39eab5cad8d53`
before and after, and `diff` of the edition's `content34.py` against
core's shows exactly this one word. The same one-word change was
applied to the builder's build copy
(`scratch-fanout-nl-zh-cn-dec08/build/content34.py:126`) so the
re-render came from the fixed source; the build copy was otherwise
verified in sync with the edition dir before the fix.

No reflow: P4-feature flow end is still y=1481 (bottom 1560), and
only `p4-sport.svg` differs among the 8 regenerated SVGs.

## Re-export of text.md

Regenerated with the builder's exporter (`textmd_nl.py`, same title
line `De Lucerna — 荷兰语周报 VOL.8`) + `append_answers.py`
(`第{}面`, `--validate` OK, 2188 chars, 150 entries). Diff vs the
shipped file is exactly one line (445, the darts sentence). One
cosmetic note: the fresh export dropped one blank line before
`## Answers` (1021 → 1020 lines); I restored that blank line so the
shipped diff is exactly the one-word fix, then re-validated
(`VALIDATE OK`). Final text.md: 1021 lines, 42,602 B (one byte less:
`ê` → `e`).

## Re-render (render 2)

- `run.py` was run in the build copy BEFORE claiming the lock (brief:
  never run `run.py` while holding the lock): exit 0, **TOTAL 150,
  0 `!!` overflow markers**, registry byte-identical to the edition's.
- Render driver (`render_driver_fix2.sh`, log `render-fix2.log`):
  waited for the lock (held by `fanout-nl-zh-tw-dec08`, then
  `fix-nl-ko-r2-dec08`), claimed it as `fix-nl-zh-cn-r2-dec08` at
  02:15:54Z, `render.py` exit 0 (02:16:41Z), `webpdf.py` exit 0
  (02:17:43Z), products copied to the edition dir, lock released
  02:17:44Z by deleting ONLY `owner.txt` (trap; the lock directory
  was left in place). Memory gate passed (1406 MB available).
- Web PDF re-slimmed with the builder's method (`tools/webpdf.py` —
  downscaled images + subset fonts): 1,933,864 B (was 1,933,923 B).

## Verification after the re-render

- `Marquês` is **0×** in `2026-w51-nl-zh-cn.text.md`, in
  `svg/p4-sport.svg`, and in both PDF text layers
  (`print-fix2.txt`, `web-fix2.txt`); `José Marques` appears exactly
  once in each of the text.md, the P4 SVG, and each PDF text layer.
- P4 crop (`qc-p4-darts.png` in scratch, 150 dpi from the print PDF):
  `…tegen José Marques (vrijdag 18 december, avondsessie).` — clean,
  same wrap points, no collision with the SPEELRONDE 16 box.

## Gates re-run after the fix (all in fix scratch)

| Gate | Result |
|---|---|
| run.py in a scratch copy of the edition dir | exit 0, **TOTAL 150**, 0 `!!`; all 8 regenerated SVGs **byte-identical** to the edition SVGs |
| check_nl.py (builder's, source-based) | **CHECKS: PASS** — 137 PASS, 0 MISS, 2 COMPUTED, 10 ADJUDICATED, EXEMPT [150]; same cross-page items [32, 33, 45, 77] as R1/R2 |
| freeze baseline (core re-render) | **8/8 SVGs byte-identical**, rc=0; shipped core SVGs unchanged |
| freeze diff `--strict-cjk` | rc=1 (expected for a zh-cn reader). Added CJK **144** = 18/page × 8, all the footer map rule, 0 unexplained. Added Latin **10** (was 9 in R2): the +1 is exactly the renamed P4 node — added `tegen José Marques (vrijdag 18`, removed `tegen José Marquês (vrijdag 18`. All other pages identical to R2's JSON. P8 Q105 merge unchanged. |
| p8 extract (core + edition) | **150/150 both**, rc=0 |
| p8 compare | **CLEAN**, missing=[] extra_count=0 uncertain=[] **keydiff=[]** |
| occlusion selftest | OK (all 6 planted classes fired, clean controls silent) |
| occlusion real run | **0 flags, NEW vs core: 0** |
| boxtitle_check (edition) | **0 DEFECT, 1 OBSERVE** — P4 `SPEELRONDE 16: NOG ONBEKEND` +40.5 px, inherited |
| boxtitle_check (core-nl itself) | **1 DEFECT, 0 OBSERVE** — the identical item, same +40.5 px. Confirms R2's classification: the DEFECT/OBSERVE difference is a tool-baseline artifact, not a page difference. NOT fixed, per adjudication. |
| spill_sweep (edition) | **1 SPILL, 90 OBSERVE** — the SPILL is the adjudicated P2 `lijnnummers IC, ICD en S.` +7.77 px, identical in core |
| spill_sweep (core-nl) | same SPILL at identical coordinates |
| pdftotext `-layout` print vs web | **byte-identical, 113,174 bytes each** (was 113,175 — the one-byte `ê`→`e`); 8 pages each |
| D2 eaten-space scan | print align 1.0000, **0 EATEN**; web align 1.0000, **0 EATEN**; sets identical; 324 intended Latin↔CJK spaces |
| P8 baseline (PyMuPDF span origins) | last content baseline y_svg **2551.30** px (`115. A —`), ≤2560 (8.70 px clearance); footer 2624.00 px; gap 72.70 px; min key font 10.125 pt — identical to R2 |
| R2 independent checks, re-run (`my_checks.py` + `my_mc_check.py`, re-pointed at this scratch + the fresh p8 extract) | `my_checks-fix2.log` is **byte-identical to R2's `my_checks-r2.log`** (same script behaviour: its crude appendix regex undercounts to 143 entries / 14 mismatches; the proper per-line parse in `my_mc_check` gives **appendix 150 entries, 0 mismatches vs P8**). KEYCHECK: 61 PASS, 2 COMPUTED, 86 ADJUDICATED (incl. the 58 MC + 7 TF + 8 matching keys R2 breaks out in its §6), 1 EXEMPT, **0 MISS**. MC option-grounding checked 33, 0 problems. |
| style_check.py | exit 0. P8 min font 10.12 pt; paper #fbfaf6 present; VOL.4/VOL.5 counts 0; badges 144, 0 mismatches, Latin-only. (`fills outside palette` lists chart/photo colours only — informational, exit 0.) |
| pdf_edge_scan.py | exit 0. **8 pages, 0 TOUCH, 0 NEAR** |
| Q105 (untouched) | P8 SVG has `wij + zullen: zullen horen` 1×, fullwidth form 0× |
| Q150 appendix (untouched) | text.md:1021 ends `150. ✓ 范文见本版 H 区（98 词）`; appendix 150/150, 0 mismatches vs P8 |
| Registry vs core | **keydiff=[]** (verified against the builder scratch's `core-reg/registry.json`; core-nl itself holds no `registry.json` — the inline one-liner in the gate script errored on that path, so the comparison was done against the dumped core registry instead). Only Q105's note differs. |

Process note: the first gates run (`run_gates_fix2.sh`) was killed
by a runtime restart just as step 8 (D2) started — `d2-fix2.log`
was 0 bytes and steps 1–7 were already logged complete. Steps 8–12
were re-run cleanly by `run_gates_fix2_cont.sh` (exit 0); no gate
was skipped and nothing was re-run that had already written
edition-dir files (gates are read-only against the edition dir).
A `__pycache__` created in the edition dir during the gates run
(`svglib.cpython-312.pyc`, 02:20:13Z) was removed again afterwards.

## Post-fix SHAs

| File | Size | SHA-256 |
|---|---|---|
| Text `2026-w51-nl-zh-cn.text.md` | 42,602 B | `2e0e0bd35b49df7e419ea9a5fa1ebab90bf6f7bcbdc4cba614e6affcf8878155` |
| Print `Lucerna-VOL8-nl-zh-cn.pdf` | 21,735,659 B | `e160e33a607d08857beee069f3c6432646d697b90c6bf01a22c4230ee024055d` |
| Web `Lucerna-VOL8-nl-zh-cn.web.pdf` | 1,933,864 B | `c52fcadbe45625bff27e6b36db6c9e50a7a87e9c42de749d9e4803a5d77a5ef8` |
| `ABSTRACT.txt` | 381 B (unchanged) | `077f5d73fb40fdb546e64b1ca75e2910e68c3538f61aac337213e28a5243371c` |

## Changed files (edition dir)

`content34.py:126` (the one word), `2026-w51-nl-zh-cn.text.md`
(re-exported), `svg/p4-sport.svg` + `cards/p4-sport.png`
(re-rendered; other 7 SVGs/cards byte-identical to before),
`Lucerna-VOL8-nl-zh-cn.pdf`, `Lucerna-VOL8-nl-zh-cn.web.pdf`,
this log. `registry.json`, `ABSTRACT.txt`, core-nl: untouched.
