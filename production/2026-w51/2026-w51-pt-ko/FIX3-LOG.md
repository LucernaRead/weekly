# FIX3-LOG — 2026-w51-pt-ko (Q150 text.md export defect)

Date: 2026-12-08. Fix agent: scratch-fix-pt-ko-q150-export-dec08.
Status: FINAL 后发现的缺陷修复 (found after round-2 FINAL, while the
edition was in the publish queue). This fix touches the text.md export
only. The edition must still pass a fresh full proofread round
(SOP §8.4) before publishing.

## Defect

`2026-w51-pt-ko.text.md:1333` (Answers 区 Q150) printed the raw
Portuguese registry key to Korean readers, with no ✓ mark:

```
150. [B1] 글쓰기 — Texto modelo abaixo (아래 모범 글 (100단어))
```

Correct form (same as the core's text.md:1984, in Korean):

```
150. ✓ 아래 모범 글 (100단어)
```

Same defect class as pt-ja round-2; all 7 pt-family editions had it
in text.md:1333 and are being fixed separately.

## Root cause

The fan-out export script
(`scratch-fanout-pt-ko-dec08/export_text_fanout.py`, Answers loop)
printed every one of the 150 answers with the same format
`{n}. [{level}] {type} — {key} ({note})` and had no open-question
branch. The open question (Q150, type "글쓰기", the only occurrence of
that type in the 150-item registry) therefore exposed its raw PT
registry key `Texto modelo abaixo` instead of printing
`{n}. ✓ {note}` as the P8 answer key does.

## Fix applied

- Modified script (fixed copy in this fix's scratch):
  `scratch-fix-pt-ko-q150-export-dec08/export_text_fanout.py`
  (unmodified original kept alongside as
  `export_text_fanout.py.before`; script diff is the Answers loop only).
  When `type == "글쓰기"`, the line is now `{n}. ✓ {note}`; all other
  149 lines use the unchanged format.
- Re-exported text.md with the fixed script (run log:
  `scratch-fix-pt-ko-q150-export-dec08/run.log`; registry keydiff vs
  core still `[]`, 150 exercises, levels A2 48 / B1 71 / B2 31).
- The fan-out scratch's original script was NOT modified in place; the
  fixed copy lives in this fix's scratch. Core-pt untouched.

## Verification

- `diff` old vs new text.md: exactly one line changed, line 1333
  (diff output is 4 lines: `1333c1333` plus the old/new line).
- New text.md: 52,811 bytes (was 52,848),
  sha256 `e8707a857e1bf63f15452e563e5653386377a762e27efe4b9074bbaa42f8f7e1`
  (was `cac8981cf263205b50a6787b87ac8d9f150474e65e0752e8d280fc9d6f7c8e9d`).
- Unchanged (SHA re-checked after the fix, byte-identical to before):
  - `ABSTRACT.txt` — `b9be4fcfa2da951f0173eef92f80218913e4dacb9316babefb86643d55381fec`
  - `Lucerna-VOL8.pdf` (print) — `2f4bc6e00dd94ff46399c7c3af386315b7bb46ed05ea7175a78d049995fc551d`
  - `Lucerna-VOL8.web.pdf` — `b796f4620fdb16b5fec83484db19abbb79ac6fc7711b0635816f77c498698631`
- No PDF re-render was done (text.md does not feed the PDF).

## Observation (NOT fixed — coordinator decision needed)

### B. The shipped PDFs carry the same Q150 defect — the brief's "PDF 本身是对的" does not hold for pt-ko

Evidence (all measured 2026-12-08, after this fix):

- `pdftotext` on the shipped print PDF, P8 answers zone:
  `150. Texto modelo abaixo — 아래 모범 글 (100단어)` — no ✓, raw PT
  key exposed. The web PDF prints the identical line.
- `svg/p8-avaliacao.svg` contains exactly one `✓` in the whole file,
  and it is the P8 header note at y=1302
  ("각 문제마다 짧은 해설이 있습니다. ✓ 표시는 열린 문제입니다.") —
  the Q150 answer line has no ✓.
- Core PDF for comparison: `150. ✓ Texto modelo abaixo (100 palavras)`.
- Root cause: the P8 answer renderer in the edition's `content8.py:139`
  branches on `e_["type"] == "Escreva"`, but the fan-out registry type
  for Q150 is the Korean translation `"글쓰기"` (see
  `content8.py:111`: `f.ex("B1", "글쓰기", "Texto modelo abaixo", …)`),
  so the ✓ branch never fires. The `✓ {note}` branch exists in the
  code but is dead for this edition.
- Per the fix brief's scope, `content8.py` was NOT edited and the PDF
  was NOT re-rendered. Fixing the PDF means changing the type check in
  `content8.py` (e.g. match the translated type `"글쓰기"`, as the
  export fix does), re-rendering, and re-running the full proofread
  round — that is a coordinator decision, not part of this fix.
- Note for the fresh §8.4 re-proofread: the re-proofread must cover the
  P8 answers in the PDF, not only the text.md, since the same defect
  is live in both shipped PDFs.
