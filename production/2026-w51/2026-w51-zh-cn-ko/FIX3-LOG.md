# Round-3 fix log — 2026-w51-zh-cn-ko (FIX3)

Date: 2026-12-08. Fix agent: round-3 fix agent (ABSTRACT one-word fix).
Edition: target zh-cn, native ko, VOL.8, 2026-12-14–2026-12-20.
Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-cn-ko/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-zh-cn-ko-abstract-dec08/`
Source defect report: `proofread-round3.md` §6, Defect 1 (verdict NOT FINAL — 1 issue).
SOP: §8 校对闭环（round-3 → fix → 全量再校对一轮后定稿）。

## 1. Defect

- **Location**: `ABSTRACT.txt:1` (only occurrence in the edition).
- **Text before**: `… 빙설대세계 개장 임박, 중찬의 유네스코 등재, 설상 월드컵과 CBA, …`
- **Problem**: `중찬` is not a standard Korean word for 中餐 (no entry in
  국립국어원 표준국어대사전 / 한국어기초사전); a Korean reader most
  naturally reads it as a typo for `중식`. The standard word is **중식**
  (中食; dictionary-attested, cf. 중식점 = 중국요리를 파는 식당). This
  issue itself glosses 中餐 as `중국 음식` in the body
  (content34.py:12, :58, :64). The abstract is reader-facing (md
  frontmatter `abstract` + site/SEO description at insert time), so a
  non-standard word there is a real edition-layer language error.
- **Scope check before the fix**: `중찬` appeared only in
  `ABSTRACT.txt:1` in the edition's build sources (text.md, content*.py,
  SVG, PDFs) — the only other hits in the edition dir were inside
  `proofread-round3.md` itself, which describes the defect and was not
  touched. Coordinator had verified the same.

## 2. Fix

- **Change**: `ABSTRACT.txt:1`, one word only:
  `중찬의 유네스코 등재` → `중식의 유네스코 등재`.
- **Method**: single `sed` substitution on that exact phrase; diff
  against the pre-fix line (kept in scratch as `abstract-before.txt`)
  shows exactly one word changed, line 1 only.
- **Not touched**: text.md, print PDF, web PDF, SVGs, content*.py,
  core, Q39/Q111/Q112 (adjudicated non-blocking observations), the
  词元이 fix, proofread-round3.md. No rebuild of SVG/PDF/text.md
  (ABSTRACT.txt does not enter rendering).
- **Format check after the fix**: ABSTRACT.txt is still a single line,
  contains no ASCII double quotes, and is 328 bytes (unchanged byte
  count — 중찬 → 중식 is a same-length Hangul syllable swap, 3 bytes
  each in UTF-8). Still contains 刊名 / VOL.8 / 日期 / 150题 / A2~B2.

## 3. New ABSTRACT.txt pin (for insert time)

| file | bytes | sha256 |
|---|---|---|
| `ABSTRACT.txt` | 328 | `9b58b3e8b8055a826690bd98dbc92dc4cf88ee4ed1b6db91d5cccaba4b515823` |

Old SHA (round 3, pre-fix): `ea67f0fe78c0118eb8e0c18779e6ac41aafcfde72dae3c86f98a2623c12d5460` (328 B).

## 4. Post-fix sweep

- `중찬` in the edition dir (excluding `proofread-round3.md`, which
  describes the defect): **0 occurrences**.
- `중식의 유네스코 등재` in `ABSTRACT.txt`: **1×, in place**.

## 5. Unchanged files re-verified (sha256sum after the fix)

| file | bytes | sha256 | matches round-3 pin |
|---|---|---|---|
| `2026-w51-zh-cn-ko.text.md` | 50,661 | `88686a6b6fd812828e4c40685e266289f8a29b9b1626a5faff236cd1feb4a128` | YES |
| `Lucerna-VOL8-zh-cn-ko.pdf` (print) | 26,436,519 | `7ded0df305d89c2a73f2e055a0f781bd2872374172613f11da03cf38bd42b98a` | YES |
| `Lucerna-VOL8-zh-cn-ko-web.pdf` (web) | 3,137,166 | `13ce6ac79194377d1fd771f881347be2cb8027e1ab4c21ee91d4a50ef3492cbc` | YES |

## 6. Status

Fix complete. Per SOP §8 rule 4, this edition needs one more full
proofread round after the fix before it can be FINAL — the fix is
outside the built artifacts, but the loop rule is the loop rule.

Not published, not committed, `weekly-direct` untouched, no Discord.
