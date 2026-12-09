# FIX4-LOG — W51 nl-zh-tw, P7 grammar paragraph restored to text.md (slash-guard drop)

- Agent: `fix-nl-zh-tw-slashguard-dec08`
- Tijd: 2026-12-09 ~07:05–07:15 UTC
- Aanleiding: W51 nl slash-guard sweep
  (`hidden_files/w51/scratch-sweep-nl-slashguard-dec08/SWEEP-REPORT.md`,
  2026-12-09 ~02:00–02:30 UTC) found this edition DROPPED the P7 B1
  grammar paragraph from `content7.py:35` — printed on P7 (SVG
  `svg/p7-taal.svg`) but missing from `2026-w51-nl-zh-tw.text.md`
  (`hij/zij` 0× in shipped text.md). Same defect class as nl-ru R4
  issue 1 (fixed there as FIX4); the sweep proved the omission is
  systematic, not a stale file. This edition was already FIX3 + R3
  FINAL for the Q48/Q124 fix — this is a NEW genuine defect, fixed
  the same way.
- Scratch / logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-zh-tw-slashguard-dec08/`
  (`textmd_nl.py` — the FIXED export tool, `append_answers.py`,
  `textmd-fix4.md` / `textmd-fix4-final.md`,
  `textmd-fix4.log`, `append-fix4.log`, `append-validate-fix4.log`,
  `append-validate-final.log`, `append-validate-shipped.log`,
  `diff-shipped-fixed.txt`, `diff-shipped-final.txt`).
- Werkwijze: tool fix + re-export only. No hand-edit of text.md
  (the one deliberate exception is documented below: restoring the
  shipped item-150 wording that the append script would regress —
  that is a preservation of shipped bytes, not a content edit),
  no re-render, no PDF/SVG/registry/ABSTRACT change. Geen commit,
  geen push, geen lint --write, geen index.json-edit. Core
  (`core-nl`) untouched. No disk-quota failure occurred.

## Pre-fix SHA verification (all 4 matched FIX3's final table before any change)

| Bestand | Grootte | SHA-256 |
|---|---|---|
| `2026-w51-nl-zh-tw.text.md` | 42,601 B | `700caee7bf69b5a750cd31b3ca9a96dfc2d84d48ef2b8ff9f52fe4e4bfad7842` |
| `Lucerna-VOL8-nl-zh-tw.pdf` (print) | 21,796,880 B | `f12dc45f7beabbe81f2359682e2fa1d6656c6a9002f8863a0d7a14f4996a0d34` |
| `Lucerna-VOL8-nl-zh-tw.web.pdf` (web, slimmed) | 937,025 B | `728a5793b284e904d61957a176917b1c0cc367ad2c8d617bfd7acef41fdfb8ca` |
| `ABSTRACT.txt` | 381 B | `0d94c8a563e464b5e17f29ac95ab63aa752a26fc7281e691499e9706c76b692a` |

## Root cause (re-proven before fixing)

- `textmd_nl.py:is_prose()` rejected the paragraph because
  `_path_slash()` returned True: `hij/zij` trips the D7
  letter-flanked-slash guard (`[^\W\d_]/` matches `j/`).
- The paragraph is printed in `svg/p7-taal.svg` (fragments
  `zullen verandert` and `Morgen ga ik naar de kerstmarkt` each
  1×) and present in `content7.py:35`, but `hij/zij zal` was 0× in
  the shipped text.md.
- Baseline: the sweep's UNFIXED-tool re-export differs from the
  shipped file ONLY in the Answers nits of §2 below — i.e. the
  prose body of shipped == unfixed prose body exactly, proving the
  export ran with the buggy guard.

## The fix (in the export tool, not in text.md)

- File: the FIXED export tool copy at
  `scratch-fix-nl-zh-tw-slashguard-dec08/textmd_nl.py`,
  `_path_slash()`, lines 15–35 (docstring + 2-line guard). It is
  byte-identical to the fixed copy used for nl-ru FIX4
  (`scratch-fix-nl-ru-fix4-dec08/textmd_nl.py`, verified by `diff`).
  The edition dir itself holds no `textmd_nl.py`.
- Change (minimal, targeted — same as nl-ru FIX4): a slash counts
  as path-like only when the stripped string contains NO whitespace
  at all — i.e. the string is a single whitespace-free token.
  Added before the existing regex:

  ```python
  if any(c.isspace() for c in s.strip()):
      return False
  return re.search(r"[^\W\d_]/|/[^\W\d_]", s) is not None
  ```

- Why this is the right line: a file path never contains
  whitespace, but a printed sentence always does. The D7 pattern
  the guard was written for — bare path/code tokens such as
  `/p7-taal.svg`, `assets/x`, `e/ou` — is still rejected exactly
  as before. Digit-flanked slashes (`PLN 24/2026`, `1/2`) are
  unaffected.
- Proof the change is surgical: the sweep's fixed-vs-unfixed
  re-export diff for this edition is exactly the one paragraph
  (492 vs 491 items); the fixed re-export reproduced here is
  byte-identical to the sweep's (`8156f2ddedf53c36…`, 42,794 B
  before the item-150 restoration below).

## Re-export and the exact diff

- Re-exported `2026-w51-nl-zh-tw.text.md` from the fixed tool
  (`textmd_nl.py` + `append_answers.py`, label `第{}面`;
  `--validate` OK on the raw re-export, 150 entries, Answers
  payload 2181 chars). Items 491 → 492.
- Diff shipped text.md vs raw fixed re-export — the paragraph
  plus the item-150 regression (see § Answers tail trap):

  ```
  762a763,764
  > Let op: zullen verandert met het onderwerp. Ik zal, jij zult, hij/zij zal, wij zullen, jullie zullen, zij zullen. En in spreektaal zeg je vaak gaan + infinitief: «Morgen ga ik naar de kerstmarkt.»
  >
  1020c1022
  < ... 150. ✓ 範文見本版 H 區（98 詞）
  ---
  > ... 150. （開放題，範文如下）
  ```

  The paragraph lands at text.md line 763, between the B1 intro
  paragraph (`Nederlands vertelt over de toekomst met zullen +
  infinitief. …`) and the B1 bridge line (`zullen 將；zullen +
  不定式講將來，…`), i.e. exactly its source order
  (`content7.py:35` between the `b.para` intro and the `b.bridge`).
- Paragraph verified byte-identical to `content7.py:35` (198 bytes)
  and present in the printed P7 SVG (`svg/p7-taal.svg`).
  `hij/zij` count in new text.md: 1.

## Answers tail trap — item 150 preserved (NOT regenerated)

- Shipped item 150: `150. ✓ 範文見本版 H 區（98 詞）`
  (Traditional form, text.md line 1020).
- Regenerating the Answers appendix with the FIX4
  `append_answers.py` emits `150. （開放題，範文如下）` instead.
  Cause: `registry.json` entry 150's `key` is
  `（開放題，範文如下）` — it starts with a FULLWIDTH `（`, so
  the script's `key.startswith("(")` test is False and it emits
  the key instead of `✓ <note>` (note =
  `範文見本版 H 區（98 詞）`). The shipped file was produced with
  the ✓ form; re-running the append step would REGRESS item 150.
- Action taken: in the re-export, the single regressed fragment
  `150. （開放題，範文如下）` was restored to the shipped wording
  `150. ✓ 範文見本版 H 區（98 詞）` (exact string replace, count
  asserted == 1). Nothing else in the file was touched.
- Proof of preservation:
  - Diff shipped vs FINAL installed text.md is EXACTLY the one
    paragraph hunk (`762a763,764`), nothing else — no other line
    changes, no reflow (`diff-shipped-final.txt`).
  - The Answers tail (from `\n\n## Answers\n\n` to EOF) of the
    final file is byte-identical to the shipped tail: 2188 chars
    both, `identical: True`.
  - `--validate` on the final file FAILs with first diff at item
    150 only (expected tail 2181 chars vs actual 2188) — and it
    fails IDENTICALLY on the shipped FIX3 file
    (`append-validate-shipped.log` vs `append-validate-final.log`:
    same first-diff position and text). This is the pre-existing
    script limitation (fullwidth-paren test), not a regression
    introduced by this fix. The raw fixed re-export validated OK
    before the restoration, confirming the append step itself is
    correct.
  - The script's fullwidth-paren test is left unfixed here by
    design (out of this fix's scope; the coordinator may fix the
    append script separately — the shipped ✓ form is the correct
    one either way).

## Artifacts (final, FIX4)

| Bestand | Grootte | SHA-256 |
|---|---|---|
| `2026-w51-nl-zh-tw.text.md` | **42,801 B** | **`08f95cc8882ab39d9f61780745e4ca4a9fdcd73b9aa4575d8ff5b91a3fdc4c59`** |
| `Lucerna-VOL8-nl-zh-tw.pdf` (print) | 21,796,880 B | `f12dc45f7beabbe81f2359682e2fa1d6656c6a9002f8863a0d7a14f4996a0d34` |
| `Lucerna-VOL8-nl-zh-tw.web.pdf` (web, slimmed) | 937,025 B | `728a5793b284e904d61957a176917b1c0cc367ad2c8d617bfd7acef41fdfb8ca` |
| `ABSTRACT.txt` (unchanged) | 381 B | `0d94c8a563e464b5e17f29ac95ab63aa752a26fc7281e691499e9706c76b692a` |

- Size delta text.md: +200 B = the paragraph line (198 B) + its
  blank separator line, and nothing else. Print/web PDF SHAs and
  ABSTRACT SHA are unchanged from FIX3 (verified after installing
  the new text.md; installed file diffed identical to the scratch
  export).
- The pinned `text` SHA/size in the repo md/index.json must be
  updated via the normal insert/lint flow when the edition is
  (re-)inserted (new: 42,801 B, `08f95cc8…4c59`).

## Sanity re-check (keys, no full re-proofread — a fresh independent round follows)

- Registry (`registry.json`, untouched, mtime still FIX3 03:09):
  150 entries. Q48 key `B`, note `費耶諾德客場 1–0 負於威廉二世`;
  Q124 key `B`, same note; Q47 key `B`; Q62 key `Niet waar`
  (note `錯：費耶諾德 0–1 輸了，不是贏了`, untouched); Q137/Q138
  reader-language keys; Q150 marker key. All as FIX3/R3.
- New text.md Answers (lines shifted +2 vs FIX3 by the inserted
  paragraph, as expected): `47. B · 48. B` (line 1014),
  `124. B` and `150. ✓ 範文見本版 H 區（98 詞）` (line 1022);
  zero stale `48. A` / `124. A`.
- `Marquês` 0× / `José Marques` 1× in new text.md — unchanged
  (FIX2 Marquês fix survives).

## Deliberate keydiff [48, 124] + inherited [137, 138] still applies

- `p8.py compare` vs core was CLEAN in FIX3/R3 with keydiff
  [48, 124, 137, 138] and is unaffected by this fix: no source,
  SVG, card, PDF, or registry file changed — only text.md gained
  one prose paragraph, and the Answers appendix is byte-identical
  to FIX3's (same 2188-char tail). 48/124 are the FIX3 deliberate
  divergence (core still keys them A — core untouched by design);
  137/138 are the inherited reader-language key conversions.
  Registry compare vs core remains keydiff [48, 124, 137, 138,
  150] (150 = converted Q150 marker key, never printed). These are
  deliberate, documented divergences — not regressions.

## What was NOT changed

Nothing in the edition dir was modified except
`2026-w51-nl-zh-tw.text.md` (one paragraph added) and this new
file `FIX4-LOG.md`. Sources (`content*.py`), `registry.json`,
SVGs, cards, both PDFs, `ABSTRACT.txt`, `FIX-LOG.md`,
`FIX3-LOG.md`, `WEEKLY-KIT.md` untouched (all mtimes pre-date
this fix; PDFs re-verified by SHA). No render, no lock claim, no
publish, commit, or push. FIX3/R3's other observations stand
unchanged and were not touched.

## Follow-up (out of scope for this fix, flagged not done)

- The sweep found the same genuine drop in nl-fr and nl-zh-cn;
  those editions need the same FIX4 treatment by their own fix
  agents (nl-ru FIX4 and this FIX4 are the precedent).
- `append_answers.py`'s `key.startswith("(")` test misses
  fullwidth `（` (registry entry 150). If the append script is ever
  re-run for this edition without first fixing that test, item 150
  regresses to `（開放題，範文如下）`. Worth a one-line fix in the
  shared tool (accept fullwidth `（` as an open-question marker),
  for the coordinator to decide.
