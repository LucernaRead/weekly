# FIX2-LOG — W51 nl-pt, Marquês → Marques sweep (parent-ordered)

- Agent: `fix-nl-pt-marques-dec08`
- Time: 2026-12-09 ~02:37–03:01 UTC
- Scope: ONE word. The P4 darts paragraph read "Michael van Gerwen tegen
  José Marquês (vrijdag 18 december, avondsessie)" — the player is
  José Marques (no circumflex), parent-verified against Sportradar,
  eventmasters draw coverage, livescore, Wikipedia's 2027 PDC draw table,
  freetips, bazeonline and dartsreport. The core-nl text is a genuine
  misspelling of a real person's surname. Fix IN-MAP in this edition only;
  core untouched.
- Why this round exists: R2 returned FINAL without flagging it — its brief
  was dispatched before the discovery, and its live fact-checks did not
  verify the name against the PDC list.
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-pt-marques-dec08/`
  (`run-fix2.log`, `export-text-fix2.log`, `render-fix2.log`,
  `render_driver_fix2.sh`/`render_driver_fix2b.sh`, `slim.log`,
  `slim-verify.txt`, `freeze-*`, `p8-*`, `occlusion-*`, `boxtitle-*`,
  `spill-*`, `style-*`, `edge-*`, `d2_fix2.py`, `threeway_fix2.py`,
  `p8_measure_fix2.py`, `dump_registry_fix2.py`, `registry-ed/core-fix2.json`,
  `print.txt`/`web.txt` (+ `-layout`), `p4-darts-crop.png`,
  `Lucerna-VOL8.web.unslimmed.pdf`, `sha-before/after-render/final.txt`).
  Nothing written to the edition dir except the fix itself, the re-exported
  text.md, the re-rendered PDFs/cards/SVGs, and this log.

## Pre-fix verification (SHAs matched the brief exactly)

| File | Bytes | SHA-256 |
|---|---|---|
| `2026-w51-nl-pt.text.md` | 56,870 | `50afee2fd2f941258b7c4d98b8145f010df0575116b41b0e7f38dee5b7105320` |
| `Lucerna-VOL8.pdf` (print) | 20,279,833 | `81756e150670ff649439c649d036d337d97fb3ead8f7654926180f2ee47ac6ee` |
| `Lucerna-VOL8.web.pdf` | 1,566,406 | `dc34caea3d0e386b2b8f9f3c49ce622871423991e8e8d0b09ecd04f543a48176` |
| `ABSTRACT.txt` | 582 | `3325e89dd3018148227b8fd58b9dd23fdb706509bc8876bbb538e08ccf9c1841` |

Occurrences before the fix: `Marquês` 1× in `content34.py:126`, 1× in
`text.md:479`, 1× in the P4 SVG (coordinator's grep confirmed); core-nl
`content34.py:126` also 1× (left alone).

## The fix

- `content34.py:126`: `José Marquês` → `José Marques` (asserted exact 1×
  before replacing; 0× after). No other file hand-edited.
- `run.py` re-run: rc=0, TOTAL 150 (A2 47 / B1 71 / B2 32; per page
  10/18/18/18/18/18/12/38; model essay 98 words), zero `!!`. Flow ends
  byte-identical to run5 (P4-feature 1511, P4-ex 2435, P8-keys 2551/2560,
  P8 photo placed ends 1253.8) — no reflow anywhere.
- `text.md` re-exported with the fan-out export script (copy in scratch):
  56,869 B (one byte less: ê → e), 150 exercises; registry keydiff vs core
  [137, 138, 150], typediff 150 — unchanged.

## Render

- Lock: waited in queue behind `fanout-nl-zh-tw-dec08`, `fix-nl-en-`,
  `fix-nl-es-`, `fix-nl-de-r3-`, `fix-nl-ru-marques-dec08` (Marquês sweep
  agents); claimed 02:50:43 UTC, `render.py` rc=0 (02:52:51), `webpdf.py`
  rc=0 (02:53:59). Released by deleting ONLY `owner.txt`; the lock
  directory was left in place (verified still present afterwards).
- Web PDF slimmed with `flate_to_jpeg.py` q80: 8/8 images swapped,
  1,566,401 B → 439,820 B (28.1%). Unslimmed copy kept in scratch only.
- Slim verification: all 8 images `/DCTDecode`, 0 Flate; `pdftotext`
  print vs web byte-identical both ways (`-layout` 117,932 B each,
  no-layout 54,406 B each — 1 byte less than R2 in each mode, the ê→e);
  both PDFs 8 pages.

## Post-fix spelling verification (after re-render)

| Location | `Marquês` | `José Marques` |
|---|---|---|
| `text.md` | 0× | 1× |
| P4 SVG (`p4-sport.svg`) | 0× | 1× |
| all edition SVGs / build sources | 0× | — |
| print PDF text layer | 0× | 1× |
| web PDF text layer | 0× | 1× |

- P4 card visually confirmed (crop in scratch): "tegen José Marques
  (vrijdag 18 december, avondsessie)." renders cleanly, no circumflex.
- Core untouched: `core-nl/content34.py` still reads `Marquês` 1×
  (sha256 `3803f9a4cdb3085c239a6d0265d7745e7dc40072a1f9bea6e8f39eab5cad8d53`).

## Gates re-run from scratch (all my own runs)

- `run.py`: rc=0, TOTAL 150, zero `!!` (above).
- `freeze.py baseline`: **8/8 byte-identical**, core SVGs re-hashed unchanged.
- `freeze.py diff`: rc=0 without `--strict-cjk` (with the flag it exits 1
  on the 9 added U+3000 separators — same 9 as R2; the flag was not used by
  the builder/R2 either). Per page +/− strings 47/73, 54/76, 38/59,
  **41/67**, 50/76, 46/69, 60/148, 193/793. P4 is +41/−67 vs R2's +40/−66:
  exactly the one-word fix (edition string now differs from core's
  `Marquês` string). Added CJK total 9, all U+3000; added Latin 461
  (R2: 460 — same +1 for the fixed string).
- `p8.py extract`: noted set **150/150**. `p8.py compare`: **CLEAN**,
  missing=[] extra_count=0 uncertain=[] keydiff=[137, 138].
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  real run **0 flags**.
- `boxtitle_check.py`: **0 DEFECT, 1 OBSERVE** — P4 `SPEELRONDE 16: NOG
  ONBEKEND` +40.5 px (inherited, confirmed same in core).
- `spill_sweep.py`: **1 SPILL, 73 OBSERVE** — P2 `lijnnummers IC, ICD en
  S.` +7.77 px (inherited, confirmed same in core). rc=1 is the tool's
  SPILL-found exit code, expected.
- `pdftotext` print vs web: **byte-identical** both ways (above).
- D2 junctions — own PyMuPDF span-bbox method on the new print PDF
  (gap = PT span x0 − Dutch span x1; 1em = 0.75 × font size; the P1 top
  line measured via its per-word spans, Dutch last word ends 769.2 pt,
  PT starts 783.3 pt): **9/9 ok, 0 eaten** — gaps 14.10 / 12.77 / 16.20 /
  12.24 / 10.85 / 16.16 / 17.82 / 15.71 / 17.96 pt (ratios 0.85–1.11 em,
  identical to R2's independent measurement).
- `style_check.py` (print PDF + svg dir): rc=0; P8 min font 10.12 pt;
  CJK in visible text 0; badges 144, no mismatches. The "fills outside
  palette" list is byte-identical to core-nl's own style_check output
  (chart/photo colours, not a regression).
- `pdf_edge_scan.py`: **8 pages, 0 TOUCH, 0 NEAR** (min distances
  ≥35.3 pt).
- P8 measurements (own SVG + PDF): last key baseline **2551.3** (SVG and
  PDF span origin agree; bottom 2560, **8.7 px spare**); last key
  `38. stembus — stembus = autocarro do voto`; min answer font
  **10.12 pt** (floor 9.75); the 5 spans below the footer line are the
  footer text itself.
- Three-way (own script, own registry dumps for edition + core):
  (a) registry keydiff vs core **[137, 138, 150]**, typediff 150;
  (b) printed keys **149/149** in the answers block (no-layout extraction);
  (c) key-in-article **60/64**, missing exactly the 4 adjudicated
  exceptions Q45 `34` / Q46 `1981` / Q59 `scoorde` / Q85 `70`.
- Q105: `content7.py:37` `wij + zullen: zullen horen` (ASCII `:`);
  fullwidth colon `：` count **0** in all 7 build sources and text.md.
- CJK inventory of edition SVGs (own scan): only U+3000 separators plus
  the 3 moth-title ideographs 三色蛾 on P1 (non-rendered `<title>`,
  byte-identical to core). No other CJK anywhere.
- Stale strings absent from print text (`Uma forma de memorizar`,
  `NEERLANDÊS A SÉRIO, TODA A SEMANA`, `Os grandes acontecimentos da
  semana`, `O gráfico (dados de treino)`, `A semana em números` all 0×);
  new strings present (`Lembrar`, `Os grandes eventos`, `Gráfico
  (treino)`, `Palavra da semana` all 1×).

## Inherited adjudications — confirmed, NOT touched

- P2 SPILL +7.77 px, P4 boxtitle OBSERVE +40.5 px (core design).
- keydiff=[137, 138] (+Q150 registry-only), three-way (c) exceptions
  Q45/Q46/Q59/Q85, Q105 ASCII colon.
- 5 TO-FILL inherited from core (KIT §8, VOL.9) — not filled.
- P1 moth-title ideographs 三色蛾 — non-rendered `<title>`, byte-identical
  to core.

## Final SHAs

| File | Bytes | SHA-256 |
|---|---|---|
| `2026-w51-nl-pt.text.md` | 56,869 | `90906ab3abe4dd2052c701b30cb88c3afd0eb9610fd68b94b5cce9052128f0a5` |
| `Lucerna-VOL8.pdf` (print) | 20,279,831 | `cc8b5d1dd0a5ffa7fe05057068a12957ac6fbac048c1f3cb465370d352cbe096` |
| `Lucerna-VOL8.web.pdf` (slimmed) | 439,820 | `73a3d820265a924e1770022d0b7a447c6f1e0bd597142736287a56da3cb9610a` |
| `ABSTRACT.txt` | 582 | `3325e89dd3018148227b8fd58b9dd23fdb706509bc8876bbb538e08ccf9c1841` (unchanged) |

Nothing published, committed, or pushed.
