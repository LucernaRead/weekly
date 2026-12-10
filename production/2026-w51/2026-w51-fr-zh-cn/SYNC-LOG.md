# SYNC-LOG — 2026-w51-fr-zh-cn (FR text · Simplified Chinese explanations)

Built from core-fr (frozen). Donor template: fr-en (layout code), W50 fr-zh-cn
(explanation values reused where the French source is byte-identical).

## Registry

- Edition registry: 150/150 entries captured (`registry.json` in scratch).
- Core registry: 150/150 entries captured (`registry-core.json` in scratch).
- Registry keys vs core: 149/150 match. The single diff is Q150, the open-question
  label, translated by design:
  edition `开放式问题 — 评分要点在写作框内，范文在旁边框内` vs core
  `Question ouverte — les points sont dans l'encadré d'écriture, le modèle est
  dans l'encadré ci-contre`.
- Registry vs printed keys (p8.py extract): 150/150 parsed; 149/150 match,
  Q150 printed as the truncated label `开放式问题` (same pattern as fr-pt/fr-ru).
- Key-in-article check (Complete-the-sentence items): 28 checked, 0 missing.
- THREE_WAY PASS.

## Freeze (frozen-core text diff)

- TOTAL added CJK characters: 2,521 (the Simplified Chinese explanation layer).
- TOTAL added Latin strings: 259 (French terms kept inside gloss boxes and
  exercise-type labels; same class as fr-ru's 236).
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
  `参议院 12 月 9 日的投票与 12 月 17 日的决定，容后补充。`
  (the Senate's 9 Dec vote and 17 Dec decision are reported after the fact;
  same status as core-fr's `Programme prévu, susceptible de changer` note).

## Expl reuse

- 309 keys. 174 reuse the W50 fr-zh-cn Chinese value verbatim (French source
  byte-identical between W50 and W51 cores, verified by loading both cores'
  expl.py); 135 newly translated to Simplified Chinese.
- 30 W50 keys dropped (this week's core has no equivalent): date_7–13, m_don,
  m_lumignon, m_retracter, m_verglacante, m_corner, m_coupfranc, m_bonne,
  m_senateur, m_rejeter, m_vote, m_commission, teaser_note, n_rugby40,
  n_attissogbe, n_treize, n_cmp26, n_senat201, n_ligue33, n_lundi7, n_mardi8,
  n_mercredi9, n_dimanche13, n_fill9.
