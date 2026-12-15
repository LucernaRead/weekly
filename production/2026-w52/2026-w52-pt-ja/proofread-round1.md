# Proofread round 1 (builder self-check, NOT FINAL) — 2026-w52-pt-ja

Takeover builder, 2026-12-14. Not self-certification: an independent
round follows (SOP §8.4).

Scope read in full: every Japanese string in content12/34/56/7/8.py and
bslib4.py (extracted by AST), ABSTRACT.txt, registry notes 1–150 against
core keys, and the identical-to-core string list (Portuguese remnants).

Findings fixed (14 replacements, see FIX-LOG.md): P1 subtitle leak
`Vamos praticar` → 練習しましょう; `feriado prolongado` gloss unified to
長い週末 (gloss, P7 bridge, P8 note); ano letivo 学年 → 学年度;
gratuito gloss de-duplicated to 入場無料; acima da média → 平均より上;
55 mil comparison unit restored; P4 prompt subject あなたの restored;
transfer-window deadline subject 移籍期間は restored; Confins voos
extras 臨時便 → 増便.

Verified clean:
- Registry: TOTAL 150 (A2 48 / B1 71 / B2 31; pages 10/18/18/18/18/18/
  12/38; types 文の完成 74 / 選択 49 / 語彙 12 / 文を作る 7 / 正誤 3 /
  書きかえ 4 / 作文 1; model 86 words). Keys identical strings to core
  150/150, page/level identical; p8 compare CLEAN keydiff [].
- Explanation layer fully Japanese; Portuguese remnants are core layer
  only (articles, stems, options, box titles, byline, credits, TO-FILL
  ×2 verbatim). Five formula-only notes identical to core by design.
- Tense/modal: 16/17 Dec premieres 公開されました (past); 4 Jan school
  return 再開します; Mega prize 超える見込みです; retail figures
  足してはいけません; transfer window 1月4日に始まり、3月2日まで.
- Dates/weekdays `date -d`: 2026-12-21 Mon, 25 Fri, 26 Sat, 27 Sun,
  2027-01-01 Fri — all match the Japanese notes.
- Gates after fixes: run zero warnings; kinsoku 0; occlusion 0 flags;
  boxtitle 0 DEFECT/0 OBSERVE; spill 0 SPILL (73 OBSERVE, core class);
  freeze baseline (core) 8/8 byte-identical; freeze diff added CJK
  3,928 chars (Japanese explanation layer).
- ABSTRACT.txt: Japanese, single line, 521 B, no ASCII double quotes,
  VOL.9, 21–27 Dec, 150 exercises, A2–B2, answers p.8.

Visual/PDF checks after render: see WEEKLY-KIT.md Measurements.
