# FIX4-LOG — W51 nl-zh-cn, P7 grammar paragraph restored to text.md (slash-guard drop)

- Agent: `fix-nl-zh-cn-slashguard-dec08`
- Tijd: 2026-12-09 ~02:05–02:20 UTC
- Aanleiding: W51 nl slash-guard sweep (`SWEEP-REPORT.md`,
  `scratch-sweep-nl-slashguard-dec08/`) — the P7 B1 grammar paragraph
  from `content7.py:35` is printed on P7 (SVG `svg/p7-taal.svg`, card
  `cards/p7-taal.png`) but was missing from
  `2026-w51-nl-zh-cn.text.md` (`hij/zij zal` 0× in text.md). Same defect
  class as nl-ru R4 issue 1, fixed the same way (nl-ru `FIX4-LOG.md`).
  This edition was already FIX3+R4 FINAL for the Q48/Q124 fix — this
  is a NEW genuine defect, not a reopen of FIX3.
- Scratch / logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-zh-cn-slashguard-dec08/`
  (`textmd_nl.py` — the FIXED export tool copy, `append_answers.py`,
  `build/` — fresh copy of the edition `content*.py` + `registry.json`,
  `textmd-fix4.md` / `textmd-fix4.log`, `append-fix4.log`,
  `append-validate-fix4.log`, `textmd-final.md`,
  `diff-shipped-fixed.txt`, `diff-shipped-final.txt`,
  `diff-final-fixedreexport.txt`).
- Werkwijze: tool fix + re-export only, with the shipped Answers tail
  preserved (see §3). No hand-edit of text.md prose, no re-render, no
  PDF/SVG/registry/ABSTRACT change. Geen commit, geen push, geen lint
  --write, geen index.json-edit. Core (`core-nl`) untouched. No
  disk-quota failure occurred (45 GB free throughout).

## Pre-fix SHA verification (all 4 matched FIX3's final table before any change)

| Bestand | Grootte | SHA-256 |
|---|---|---|
| `2026-w51-nl-zh-cn.text.md` | 42,602 B | `7cd633be0efc0b13b82f14a7210476990ad9738d75b2188f984821635a80048b` |
| `Lucerna-VOL8-nl-zh-cn.pdf` (print) | 21,735,652 B | `215226737aba6182c259d6d9dbd426dd1417af463091c3ccdfe145eac44cc11c` |
| `Lucerna-VOL8-nl-zh-cn.web.pdf` (web, slimmed) | 807,276 B | `9eb7be91dbcfeecac64baea40f8bdb5eba50fd95260ecc35abd7782655ce9b3e` |
| `ABSTRACT.txt` | 381 B | `077f5d73fb40fdb546e64b1ca75e2910e68c3538f61aac337213e28a5243371c` |

## Root cause (re-proven before fixing)

- `textmd_nl.py:is_prose()` rejected the paragraph because
  `_path_slash()` returned True: `hij/zij` trips the D7
  letter-flanked-slash guard (`[^\W\d_]/` matches `j/`).
- The sweep proved the shipped prose body equals the unfixed-tool
  re-export exactly (item-set comparison: fixed-not-shipped = 1,
  shipped-not-fixed = 0, unfixed-not-shipped = 0) — the omission is
  systematic, not a stale file.
- Independent reproduction here: my fixed-tool re-export from a fresh
  build copy is byte-identical to the sweep's fixed re-export (SHA
  `f384cf1d897b7163…`, 492 items, `--validate` OK, 150 entries,
  Answers payload 2181 chars).

## The fix (in the export tool, not in text.md)

- File: the export tool copy at
  `scratch-fix-nl-zh-cn-slashguard-dec08/textmd_nl.py`, `_path_slash()`,
  lines 15–35 (docstring + 2-line guard). Byte-identical to the nl-ru
  FIX4 reference copy
  (`scratch-fix-nl-ru-fix4-dec08/textmd_nl.py`, verified by `diff`).
  The edition dir itself holds no `textmd_nl.py`; historical scratch
  copies were left untouched.
- Change (minimal, targeted — same as nl-ru FIX4): a slash counts as
  path-like only when the stripped string contains NO whitespace at
  all. Added before the existing regex:

  ```python
  if any(c.isspace() for c in s.strip()):
      return False
  return re.search(r"[^\W\d_]/|/[^\W\d_]", s) is not None
  ```

- Why this is the right line: a file path never contains whitespace,
  but a printed sentence always does. The D7 pattern the guard was
  written for — bare path/code tokens such as `/p7-taal.svg`,
  `assets/x`, `e/ou` — is still rejected exactly as before.
- Known residual (documented in the nl-ru FIX4 log, not a defect in
  this edition): a BARE single-token prose string such as a lone
  `hij/zij` exercise term would still be rejected by the guard. No
  such string exists in this edition.

## Re-export and the exact diff

- Re-exported from the fixed tool (`textmd_nl.py` + `append_answers.py`,
  label `第{}面`; `--validate` OK, 150 entries, Answers payload 2181
  chars). Items 491 → 492.
- Diff shipped text.md vs installed text.md — EXACTLY one paragraph
  added, nothing else (no other line changes, no reflow):

  ```
  762a763,764
  > Let op: zullen verandert met het onderwerp. Ik zal, jij zult, hij/zij zal, wij zullen, jullie zullen, zij zullen. En in spreektaal zeg je vaak gaan + infinitief: «Morgen ga ik naar de kerstmarkt.»
  >
  ```

  The paragraph lands at text.md line 763, between the B1 intro
  paragraph (`Nederlands vertelt over de toekomst met zullen +
  infinitief. …`, line 761) and the B1 bridge line (`zullen 将；zullen
  + 不定式讲将来，不定式在句末。…`, line 765), i.e. exactly its source
  order (`content7.py:35` between the `b.para` intro and the
  `b.bridge`).
- Paragraph verified byte-identical to `content7.py:35` (asserted in
  the build script) and present in the printed P7 SVG
  (`svg/p7-taal.svg`: `zullen verandert` 1×,
  `Morgen ga ik naar de kerstmarkt` 1×). `hij/zij zal` count in new
  text.md: 1 (was 0).

## §3 — Answers tail preserved (the item-150 trap, NOT regressed)

- A blind regeneration of the Answers appendix with the FIX4
  `append_answers.py` would have REGRESSED item 150: the script emits
  `150. （开放题，范文如下）` because `registry.json` entry 150's key
  starts with a FULLWIDTH `（`, failing its `key.startswith("(")`
  test — while the shipped file has
  `150. ✓ 范文见本版 H 区（98 词）`. The full fixed re-export diff
  vs shipped showed exactly this plus one cosmetic blank-line
  difference (see below), so the appendix was NOT regenerated.
- What was installed instead: the shipped file with ONLY the paragraph
  (+ its blank separator line) inserted after line 762. Verified:
  - Diff shipped vs installed = exactly the 2 added lines above
    (`diff-shipped-final.txt`).
  - Diff installed vs fixed re-export = exactly the 2 preserved nits
    (`diff-final-fixedreexport.txt`): the extra blank line before
    `## Answers` (shipped line 1004, preserved as-is) and the item-150
    line (`✓ 范文见本版 H 区（98 词）` vs the script's
    `（开放题，范文如下）`).
  - Answers tail (from `\n\n## Answers\n\n` to EOF) byte-identical to
    shipped: True, 2188 chars. Item 150 in the installed file:
    `150. ✓ 范文见本版 H 区（98 词）` (line 1023, shifted +2 by the
    inserted paragraph).
- Follow-up (out of scope, flagged not done): `append_answers.py`
  still has the fullwidth-paren bug (`key.startswith("(")` misses
  `（`). Any future full re-export of a zh-cn/zh-tw edition must
  either fix that test first or preserve the shipped Answers tail as
  done here. The same trap applies to nl-zh-tw (its shipped item 150
  is `150. ✓ 範文見本版 H 區（98 詞）`).

## Artifacts (final, FIX4)

| Bestand | Grootte | SHA-256 |
|---|---|---|
| `2026-w51-nl-zh-cn.text.md` | **42,802 B** | **`72496cd92773ef3e480ca1b3c4403d5b544f6316bb1ae9a3d8ad414590fd4e9d`** |
| `Lucerna-VOL8-nl-zh-cn.pdf` (print) | 21,735,652 B | `215226737aba6182c259d6d9dbd426dd1417af463091c3ccdfe145eac44cc11c` |
| `Lucerna-VOL8-nl-zh-cn.web.pdf` (web, slimmed) | 807,276 B | `9eb7be91dbcfeecac64baea40f8bdb5eba50fd95260ecc35abd7782655ce9b3e` |
| `ABSTRACT.txt` (unchanged) | 381 B | `077f5d73fb40fdb546e64b1ca75e2910e68c3538f61aac337213e28a5243371c` |

- Size delta text.md: +200 B = the paragraph line + its blank
  separator line, and nothing else. Print/web PDF SHAs and ABSTRACT
  SHA are unchanged from FIX3 (verified after installing the new
  text.md; installed file SHA matches the scratch final export).
- The pinned `text` SHA/size in the repo md/index.json must be updated
  via the normal insert/lint flow when the edition is (re-)inserted
  (new: 42,802 B, `72496cd9…fd4e9d`).

## Sanity re-check (keys, no full re-proofread — a fresh independent round follows)

- Registry (`registry.json`, untouched): 150 entries. Q48 key `B`,
  note `费耶诺德客场 1–0 负于威廉二世`; Q124 key `B`, same note;
  Q47 key `B` (`PSV 客场 2–1 战胜 AZ`); Q62 key `Niet waar`, note
  `错：费耶诺德 0–1 输了，不是赢了` (untouched, subject-first
  reading — out of scope as in FIX3). Q150 registry key
  `（开放题，范文如下）` (fullwidth paren — the trap source; the
  registry itself is correct and untouched).
- New text.md Answers: `48. B` (line 1015), `124. B` (line 1023);
  zero stale `48. A` / `124. A`. (Lines shifted +2 vs FIX3 by the
  inserted paragraph, as expected.) Q47 `47. B`, Q62 `62. Niet waar`
  in the same summary lines.
- `Marquês` 0× / `Marques` 1× in new text.md — FIX2 name fix survives.

## Deliberate keydiff [48, 124] still applies for zh-cn

- `core-nl/content34.py:161` and `core-nl/content8.py:39` still key
  Q48/Q124 `A` with the old note `费耶诺德客场 0–1 负于威廉二世`
  (verified after the fix; core untouched by design), and core-nl's
  text.md still prints `48. A`. The edition registry is untouched by
  this fix, so the FIX3 keydiff [48, 124] vs core is unchanged. (No
  [137, 138] inheritance for zh-cn: core and edition share the same
  Simplified keys, as established in FIX3-LOG.) No source, SVG, card,
  PDF, or registry file changed — only text.md gained one prose
  paragraph, and the Answers appendix is byte-identical to FIX3's.

## What was NOT changed

Nothing in the edition dir was modified except
`2026-w51-nl-zh-cn.text.md` (one paragraph added) and this new file
`FIX4-LOG.md`. Sources (`content*.py`), `registry.json`, SVGs, cards,
both PDFs, `ABSTRACT.txt`, `FIX-LOG.md`, `FIX2-LOG.md`, `FIX3-LOG.md`,
`WEEKLY-KIT.md` untouched (PDFs re-verified by SHA after install).
No render, no lock claim, no publish, commit, or push. No
`__pycache__` left in the edition dir (the export ran against a
scratch build copy).
