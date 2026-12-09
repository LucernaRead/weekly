# FIX4-LOG — W51 nl-ru, P7 grammar paragraph restored to text.md (R4 issue 1)

- Agent: `fix-nl-ru-fix4-dec08`
- Tijd: 2026-12-09 ~07:00–07:15 UTC
- Aanleiding: R4 verdict NOT FINAL — 1 issue (`proofread-round4.md`).
  The P7 B1 grammar paragraph from `content7.py:35` is printed on P7
  (SVG `svg/p7-taal.svg`, card `cards/p7-taal.png`) but was missing from
  `2026-w51-nl-ru.text.md` (`hij/zij` 0× in text.md).
- Scratch / logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-ru-fix4-dec08/`
  (`textmd_nl.py` — the FIXED export tool, `append_answers.py`,
  `build/` — fresh copy of the edition `content*.py` + `registry.json`,
  `textmd-baseline.md` / `textmd-fix4.md`,
  `textmd-baseline.log`, `textmd-fix4.log`,
  `append-baseline.log`, `append-fix4.log`,
  `append-validate-baseline.log`, `append-validate-fix4.log`,
  `slash-probe-fix4.log`, `registry-fix4.json`).
- Werkwijze: tool fix + re-export only. No hand-edit of text.md, no
  re-render, no PDF/SVG/registry/ABSTRACT change. Geen commit, geen push,
  geen lint --write, geen index.json-edit. Core (`core-nl`) untouched.
  No disk-quota failure occurred.

## Pre-fix SHA verification (all 4 matched FIX3's final table before any change)

| Bestand | Grootte | SHA-256 |
|---|---|---|
| `2026-w51-nl-ru.text.md` | 45,563 B | `4c63445302e97d708534df2a7fde96e6664993e95d0a8e699441d234e5b62ffb` |
| `Lucerna-VOL8.pdf` (print) | 20,908,302 B | `93c019e156081ae11a08b5a4ca48a77316b89bc01bf4937741bcc73b6a7507e6` |
| `Lucerna-VOL8.web.pdf` (web, slimmed) | 591,706 B | `30240546e847282b8484b637f490422cb7a142a3a4ccec0a95d87ddc0f10f398` |
| `ABSTRACT.txt` | 495 B | `9823c544375cbb1967243730cfa7c307d68609ced3ccd320b56d45d7b5b85495` |

## Root cause (re-proven before fixing)

- `textmd_nl.py:is_prose()` rejected the paragraph because
  `_path_slash()` returned True: `hij/zij` trips the D7
  letter-flanked-slash guard (`[^\W\d_]/` matches `j/`). Removing
  `hij/zij` makes the same paragraph pass; `is_prose()` returns False
  only because of the guard.
- Baseline check: re-export with the UNFIXED tool (FIX3 scratch copy)
  from a fresh build copy reproduces the shipped text.md
  **byte-for-byte** (diff empty) — the omission is systematic, not a
  stale file. Baseline export: 491 items, Answers payload 2299 chars,
  `--validate` OK, 150 entries.

## The fix (in the export tool, not in text.md)

- File: the edition's export tool copy at
  `scratch-fix-nl-ru-fix4-dec08/textmd_nl.py`, `_path_slash()`,
  lines 15–35 (docstring + 2-line guard). The edition dir itself holds
  no `textmd_nl.py`; every scratch copy of it for this edition
  (fanout / FIX2 / FIX3 / R4 build) is byte-identical to the unfixed
  version, so the fixed copy in the FIX4 scratch is the one R5 must
  use to reproduce this export. Historical scratch copies were left
  untouched.
- Change (minimal, targeted): a slash counts as path-like only when
  the stripped string contains NO whitespace at all — i.e. the string
  is a single whitespace-free token. Added before the existing regex:

  ```python
  if any(c.isspace() for c in s.strip()):
      return False
  return re.search(r"[^\W\d_]/|/[^\W\d_]", s) is not None
  ```

- Why this is the right line: a file path never contains whitespace,
  but a printed sentence always does. The D7 pattern the guard was
  written for — bare path/code tokens such as `/p7-taal.svg`,
  `assets/x`, `e/ou` — is still rejected exactly as before.
  Digit-flanked slashes (`PLN 24/2026`, `1/2`, fix3/M7) are unaffected.
- Proof the change is surgical: of all 27 slash-containing string
  constants in this edition's `content*.py`, exactly ONE verdict flips
  — `content7.py:35` (the target paragraph, OLD=True → NEW=False).
  All 8 `/pN-*.svg` path strings still rejected; `assets/x` and `e/ou`
  still rejected (`slash-probe-fix4.log`). `is_prose()` on the
  paragraph: False → True.
- Known residual (documented, not a defect in this edition): a BARE
  single-token prose string such as a lone `hij/zij` exercise term
  would still be rejected by the guard. No such string exists in this
  edition (probe: 0 bare-token prose slashes). If a future edition
  needs bare `x/y` prose tokens admitted, the guard needs a
  segment-shape rule instead — that is a wider change, deliberately
  not made here.

## Re-export and the exact diff

- Re-exported `2026-w51-nl-ru.text.md` from the fixed tool
  (`textmd_nl.py` + `append_answers.py`, label `Страница {}`;
  `--validate` OK, 150 entries, Answers payload 2299 chars —
  identical to FIX3). Items 491 → 492.
- Diff shipped text.md vs new text.md — EXACTLY one paragraph added,
  nothing else (no other line changes, no reflow):

  ```
  762a763,764
  > Let op: zullen verandert met het onderwerp. Ik zal, jij zult, hij/zij zal, wij zullen, jullie zullen, zij zullen. En in spreektaal zeg je vaak gaan + infinitief: «Morgen ga ik naar de kerstmarkt.»
  >
  ```

  The paragraph lands at text.md line 763, between the B1 intro
  paragraph (`Nederlands vertelt over de toekomst met zullen +
  infinitief. …`) and the B1 bridge line (`zullen (будущее время); …`),
  i.e. exactly its source order (`content7.py:35` between the
  `b.para` intro and the `b.bridge`).
- Paragraph verified byte-identical to `content7.py:35` and present in
  the printed P7 SVG (`svg/p7-taal.svg`, whitespace-normalised match).
  `hij/zij` count in new text.md: 1.

## Artifacts (final, FIX4)

| Bestand | Grootte | SHA-256 |
|---|---|---|
| `2026-w51-nl-ru.text.md` | **45,763 B** | **`e8bc47aeceee3db27bd64e37367824bf837196870229f9af2b986317d3a23007`** |
| `Lucerna-VOL8.pdf` (print) | 20,908,302 B | `93c019e156081ae11a08b5a4ca48a77316b89bc01bf4937741bcc73b6a7507e6` |
| `Lucerna-VOL8.web.pdf` (web, slimmed) | 591,706 B | `30240546e847282b8484b637f490422cb7a142a3a4ccec0a95d87ddc0f10f398` |
| `ABSTRACT.txt` (unchanged) | 495 B | `9823c544375cbb1967243730cfa7c307d68609ced3ccd320b56d45d7b5b85495` |

- Size delta text.md: +200 B = the paragraph line + its blank
  separator line, and nothing else. Print/web PDF SHAs and ABSTRACT
  SHA are unchanged from FIX3 (verified after installing the new
  text.md; installed file diffed identical to the scratch export).
- The pinned `text` SHA/size in the repo md/index.json must be updated
  via the normal insert/lint flow when the edition is (re-)inserted
  (new: 45,763 B, `e8bc47ae…3007`).

## Sanity re-check (keys, no full re-proofread — R5 follows)

- Registry (`registry.json`, untouched, mtime still FIX3 06:25):
  150 entries. Q48 key `B`, note `«Фейеноорд» — 1:0 на выезде`;
  Q124 key `B`, same note; Q47 key `B`; Q62 key `Niet waar`;
  Q137/Q138 reader-language keys; Q150 marker key. All as FIX3/R4.
- New text.md Answers: `48. B` (line 1014), `124. B` (line 1022);
  zero stale `48. A` / `124. A`. (Lines shifted +2 vs FIX3 by the
  inserted paragraph, as expected.) Answers payload re-validated
  against the registry: `--validate` OK, 150 entries.
- `Marquês` 0× / `José Marques` 1× in new text.md — unchanged.

## Deliberate keydiff [48, 124] + inherited [137, 138] still applies

- `p8.py compare` vs core was CLEAN in FIX3/R4 with keydiff
  [48, 124, 137, 138] and is unaffected by this fix: no source, SVG,
  card, PDF, or registry file changed — only text.md gained one prose
  paragraph, and the Answers appendix is byte-identical to FIX3's
  (same 2299-char payload). 48/124 are the FIX3 deliberate divergence
  (core still keys them A — core untouched by design); 137/138 are the
  inherited reader-language key conversions. Registry compare vs core
  remains keydiff [48, 124, 137, 138, 150] (150 = converted Q150
  marker key, never printed). These are deliberate, documented
  divergences — not regressions.

## What was NOT changed

Nothing in the edition dir was modified except `2026-w51-nl-ru.text.md`
(one paragraph added) and this new file `FIX4-LOG.md`. Sources
(`content*.py`), `registry.json`, SVGs, cards, both PDFs, `ABSTRACT.txt`,
`FIX-LOG.md`, `FIX2-LOG.md`, `FIX3-LOG.md`, `WEEKLY-KIT.md` untouched
(all mtimes pre-date this fix; PDFs re-verified by SHA). No render,
no lock claim, no publish, commit, or push. R4's other observations
(P2 spill, P4 boxtitle OBSERVE, Q105 spaced colon, 10 adjudicated keys)
stand unchanged and were not touched.

## Follow-up (out of scope for this fix, flagged not done)

- R4's sweep note: the same guard class could drop paragraphs in OTHER
  W51 editions (any `hij/zij` / `zijn/haar` / `en/of` paragraph in any
  nl-* export). This fix only touched the nl-ru export copy; other
  editions were not checked or touched per brief. Worth a sweep by the
  coordinator: re-export each W51 nl-* text.md with the fixed guard
  and diff.
