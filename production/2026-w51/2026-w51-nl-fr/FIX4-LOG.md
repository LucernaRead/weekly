# FIX4-LOG — W51 nl-fr, P7 grammar paragraph restored to text.md (slash-guard drop)

- Agent: `fix-nl-fr-slashguard-dec08`
- Tijd: 2026-12-09 ~07:00–07:10 UTC
- Aanleiding: sweep finding
  (`scratch-sweep-nl-slashguard-dec08/SWEEP-REPORT.md`, 2026-12-09) — the
  P7 B1 grammar paragraph from `content7.py:35` is printed on P7 (SVG
  `svg/p7-taal.svg`) but was missing from `2026-w51-nl-fr.text.md`
  (`hij/zij` 0× in text.md). Same defect class as nl-ru R4 issue 1,
  fixed the same way (nl-ru `FIX4-LOG.md` is the precedent).
- Scratch / logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-fr-slashguard-dec08/`
  (`textmd_nl.py` — the FIXED export tool, `append_answers.py`,
  `control-nl-ru.md` / `control-nl-ru.log` — nl-ru control re-export,
  `textmd-shipped-fix3.md` — pre-fix copy, `textmd-fix4.md` —
  installed file, `textmd-fix4.log`, `diff-shipped-fix4.txt`,
  `diff-installed.txt`).
- Werkwijze: tool fix + re-export only. No hand-edit of text.md, no
  re-render, no PDF/SVG/registry/ABSTRACT change. Geen commit, geen
  push, geen lint --write, geen index.json-edit. Core (`core-nl`)
  untouched. No disk-quota failure occurred.

## Pre-fix SHA verification (all matched FIX3's final table before any change)

| Bestand | Grootte | SHA-256 |
|---|---|---|
| `2026-w51-nl-fr.text.md` | 43,361 B | `d5e6a53aab598f6399569ed91cc097ed71fab0de145e230ffc3de0f39ae5db07` |
| `Lucerna-VOL8.pdf` (print) | 20,751,355 B | `42af1dbd3fbd981dcd92e03e95451dc2de3391f116d12489b2f5d1c936f5a103` |
| `Lucerna-VOL8.web.pdf` (web, slimmed) | 453,762 B | `2e61f8e04b2af58b4cbc526afde28ae9326a5a6e84dd61c584cfea514157df48` |
| `ABSTRACT.txt` | 292 B | `bf1db67c5f04750ef9ff8aa8f748fa054d5b4378df2e81e3185310453aefd45a` |
| `registry.json` | (FIX3) | `be2bd66bb761815ebac45e7bbf83f7f55b1dc01f3cf8fa756e0d2028a327898b` |

## Root cause (re-proven before fixing)

- `textmd_nl.py:is_prose()` rejected the paragraph because
  `_path_slash()` returned True: `hij/zij` trips the D7
  letter-flanked-slash guard (`[^\W\d_]/` matches `j/`).
- The sweep proved the shipped text.md is byte-identical to the
  unfixed-tool re-export (`diff-shipped-unfixed` empty) — the omission
  is systematic, not a stale file. Re-confirmed here: the paragraph
  is 0× in shipped text.md, 1× in `svg/p7-taal.svg`, 1× in
  `content7.py:35`.

## The fix (in the export tool, not in text.md)

- File: the export tool copy at
  `scratch-fix-nl-fr-slashguard-dec08/textmd_nl.py`, `_path_slash()`,
  lines 15–35 (docstring + 2-line guard). Byte-identical to the
  nl-ru FIX4 fixed tool
  (`scratch-fix-nl-ru-fix4-dec08/textmd_nl.py`); diff vs the unfixed
  tool (`scratch-fanout-nl-ru-dec08/textmd_nl.py`) is ONLY the
  `_path_slash` guard. The edition dir itself holds no `textmd_nl.py`.
- Change (minimal, targeted — same as nl-ru FIX4): a slash counts as
  path-like only when the stripped string contains NO whitespace at
  all — i.e. the string is a single whitespace-free token. Added
  before the existing regex:

  ```python
  if any(c.isspace() for c in s.strip()):
      return False
  return re.search(r"[^\W\d_]/|/[^\W\d_]", s) is not None
  ```

- Why this is the right line: a file path never contains whitespace,
  but a printed sentence always does. The D7 pattern the guard was
  written for — bare path/code tokens such as `/p7-taal.svg`,
  `assets/x`, `e/ou` — is still rejected exactly as before.
- Control check (this fix): re-exporting nl-ru with this exact tool
  copy + `append_answers.py` (label `Страница {}`) reproduces the
  shipped nl-ru FIX4 text.md byte-for-byte — 45,763 B, SHA
  `e8bc47aeceee3db27bd64e37367824bf837196870229f9af2b986317d3a23007`
  (`control-nl-ru.md`, `cmp` clean). The tool is proven before use.

## Re-export and the exact diff

- Re-exported `2026-w51-nl-fr.text.md` from the fixed tool
  (`textmd_nl.py` + `append_answers.py`, label `Page {}`;
  `--validate` OK, 150 entries, Answers payload 2273 chars —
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
  infinitief. …`) and the B1 bridge line (`zullen (futur) ; zullen +
  infinitif parle du futur, …`), i.e. exactly its source order
  (`content7.py:35` between the `b.para` intro and the `b.bridge`).
- Paragraph verified byte-identical to `content7.py:35` and present in
  the printed P7 SVG (`svg/p7-taal.svg`). `hij/zij` count in new
  text.md: 1. The installed file is byte-identical to the sweep's
  independent fixed re-export (`nl-fr.fixed.md`, SHA prefix
  `724715469e19c616`).
- Size delta text.md: +200 B = the paragraph line + its blank
  separator line, and nothing else. Line count 1020 → 1022.

## Answers appendix tail — preserved byte-identical

- The Answers tail (from `\n\n## Answers\n\n` to EOF) of the new
  file is byte-identical to the shipped FIX3 tail: 2273 chars in both,
  `--validate` OK, 150 entries.
- Item-150 trap (zh-cn/zh-tw): NOT affected for fr. The fr registry
  entry 150 key starts with an ASCII `(` —
  `'(exercice libre, texte modèle ci-dessous)'` — so the append
  script's `key.startswith("(")` test is True and it emits the ✓ form
  `150. ✓ Voir le texte modèle dans la partie H (98 mots)`, identical
  in shipped and new tails. No regression.

## Artifacts (final, FIX4)

| Bestand | Grootte | SHA-256 |
|---|---|---|
| `2026-w51-nl-fr.text.md` | **43,561 B** | **`724715469e19c61614c0332764a8ba60423ad9daace1c98c0ba9b568140641d6`** |
| `Lucerna-VOL8.pdf` (print) | 20,751,355 B | `42af1dbd3fbd981dcd92e03e95451dc2de3391f116d12489b2f5d1c936f5a103` |
| `Lucerna-VOL8.web.pdf` (web, slimmed) | 453,762 B | `2e61f8e04b2af58b4cbc526afde28ae9326a5a6e84dd61c584cfea514157df48` |
| `ABSTRACT.txt` (unchanged) | 292 B | `bf1db67c5f04750ef9ff8aa8f748fa054d5b4378df2e81e3185310453aefd45a` |
| `registry.json` (unchanged) | (FIX3) | `be2bd66bb761815ebac45e7bbf83f7f55b1dc01f3cf8fa756e0d2028a327898b` |

- Print/web PDF SHAs and ABSTRACT SHA are unchanged from FIX3
  (verified after installing the new text.md; installed file diffed
  identical to the scratch export).
- The pinned `text` SHA/size in the repo md/index.json must be updated
  via the normal insert/lint flow when the edition is (re-)inserted
  (new: 43,561 B, `72471546…41d6`).

## Sanity re-check (keys, no full re-proofread — R5 follows)

- Registry (`registry.json`, untouched): 150 entries. Q48 key `B`,
  note `Feyenoord perd 1–0 à l'extérieur contre Willem II`; Q124 key
  `B`, same note; Q47 key `B`, note `Le PSV gagne 2–1 à l'extérieur
  contre l'AZ`; Q62 key `Niet waar`, note `Faux : Feyenoord a perdu
  0–1, pas gagné` — all as FIX3/R4.
- New text.md Answers: `48. B`, `124. B`; zero stale `48. A` /
  `124. A`. (Lines shifted +2 vs FIX3 by the inserted paragraph, as
  expected.)
- `Marquês` 0× / `Jose Marques` 1× in new text.md — unchanged.

## What was NOT changed

Nothing in the edition dir was modified except
`2026-w51-nl-fr.text.md` (one paragraph added) and this new file
`FIX4-LOG.md`. Sources (`content*.py`), `registry.json`, SVGs, cards,
both PDFs, `ABSTRACT.txt`, `FIX-LOG.md`, `FIX2-LOG.md`, `FIX3-LOG.md`,
`WEEKLY-KIT.md` untouched (PDFs re-verified by SHA). No render, no
lock claim, no publish, commit, or push. FIX3/R4's other observations
(P2 spill, P4 boxtitle OBSERVE, Q137/Q138 reader-language keys,
Q150 marker key) stand unchanged and were not touched.
