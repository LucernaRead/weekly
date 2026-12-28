# SYNC-LOG — 2027-w01-ko-ja

- 2026-12-28: fan-out built from core-ko round-3 independent FINAL.
  Core four SHA recomputed and matched dispatch before work
  (text 18286ecc…, print 71892fa6…, web 296d4a5d…, ABSTRACT 2ecbed05…).
  Predecessor (restart-interrupted) had copied the core and drafted
  `scratch-fanout-ko-ja/translations.py` (259 entries); this run fixed
  two values (mojibake 日曜日, redundant writing glossline), generated
  count-verified `map.json` + two-phase `apply_map.py`
  (520 literal replacements incl. structural edits), and applied it.
- Explanation layer translated to native Japanese: glosses (訳注｜),
  exercise instructions/type names, box/band glosses, furniture,
  foot/page lines, P7 quote translations, clinic/pattern notes,
  reader-letter disclosures, And-you prompts, answer-key notes,
  ABSTRACT.txt. Korean core byte-identical except Q137–139 keys
  (Japanese) and Q140 stem direction (JA→KO), as in W53 ko-ja slots.
- CJK font layering: Hangul → Noto Serif/Sans CJK KR; Japanese
  Han/kana (sans and serif) → Noto Sans/Serif CJK JP (index 0);
  no SC face remains. JP runs measured kern-off; small-kana kinsoku
  added; D2 trailing-space fix retained and retested on cards.
- Boxtitle gate caught 2 over-wide P2 titles; shortened
  (今週のカレンダー / 旧正月の休み), rebuilt, all gates green
  (see WEEKLY-KIT.md Measurements and Gate results).
- Builder self-proofread round 1 done (`proofread-round1.md`);
  independent proofread pending. Not FINAL.
- No insert, no commit, no push, no index.json change.
