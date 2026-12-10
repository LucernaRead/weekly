# SYNC-LOG — 2026-w51-fr-zh-tw (FR text · Traditional Chinese explanations)

Built from core-fr (frozen). Donor template: fr-en (layout code), W50 fr-zh-tw
(explanation values reused where the French source is byte-identical:
174/309 keys reused, 135 fresh Traditional Chinese translations written
natively from the French source).

## Registry

- Edition registry: 150/150 entries captured (`registry.json` in scratch).
- Core registry: 150/150 entries captured (`registry-core.json` in scratch).
- Registry keys vs core: 149/150 match. The single diff is Q150, the open-question
  label, translated by design:
  edition `開放式問題 — 評分要點在寫作框內，範文在旁邊框內` vs core
  `Question ouverte — les points sont dans l'encadré d'écriture, le modèle est
  dans l'encadré ci-contre`.
- Registry vs printed keys (p8.py extract): 150/150 parsed; 149/150 match,
  Q150 printed as the truncated label `開放式問題` (same pattern as fr-pt/fr-ru).
- Key-in-article check (Complete-the-sentence items): 28 checked, 0 missing.
- THREE_WAY PASS.

## Freeze (frozen-core text diff)

- TOTAL added CJK characters: 2,529 (the Traditional Chinese explanation layer).
- TOTAL added Latin strings: 262 (French terms kept inside gloss boxes and
  exercise-type labels; same class as fr-zh-cn's 259).
- Removed strings: only French furniture/instructions, each replaced by its
  Chinese translation. The 15 removed strings longer than 60 chars are all
  explanation-layer strings (band lines, date lines, instructions, the P7
  reader-letter disclosure, the P8 writing instruction). No article text,
  stem, or answer key removed.

## P8

- Noted set 121/150 (design value). Compare vs core: CLEAN, missing=[],
  extra_count=0, uncertain=[], keydiff=[150] (translated writing label).

## TO-FILL / carried notes

- No live TO-FILL markers in this edition (0 in `.text.md`, 0 in the rendered
  text layer; `checks.py` FORBIDDEN TO-FILL 0).
- Carried verbatim (editorial note, not a fill slot): P6 calendar note
  "為預定日程，可能變動——不要與結果混淆。" and the P7 reader-letter
  disclosure "編輯部說明：付印時尚未收到讀者來稿，因此本文為編輯部示例，
  已明確標明——不是讀者來信。" — both are core-fr content, translated.
