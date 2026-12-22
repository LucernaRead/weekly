# SYNC-LOG — W53 zh-tw-en fan-out (2026-12-22)

- Core: `/home/hatch/workspace/weekly-git/production/2026-w53/core-zh-tw/`,
  FINAL (independent proofread round 4, verdict FINAL, 0 findings).
  Core four SHA re-verified at start and end, all matching the core KIT:
  text `c9fc505a4c7303d3599d828a5f2ef2307297a435b465e65ce39e65f1a599fea8`
  48,810 B; print
  `ff50ce7906e163a23c01415dcf8ee6d4ae875179d2c8eba3bcc2e2ff564f680a`
  1,193,368 B; web
  `778530007bce05ddeaee061ce3b11fdbb491359927cae93bbc1d1a3304fcb43e`
  957,561 B; ABSTRACT
  `c087605bec285e5a7542188d95471aba0b1f78a67ef43cc9d9c52422285f691b` 494 B.
- The core is already the zh-tw-en form (Traditional Chinese body,
  English explanation layer, badge `繁體中文正文　英文講解　Traditional
  Chinese text, English notes`, footer `Lucerna　繁體中文週報 VOL.10
  繁體中文正文　英文講解`), so no translation map and no issue-text
  change of any kind was applied. Sources (`content12/34/56/7/8.py`,
  `bslib4.py`, `svglib.py`, `run.py`, `render.py`, `checks.py`,
  `dump_reg.py`, `export_zhtw_textmd.py`) and `assets/` copied verbatim
  into `/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-tw-en/`;
  SVG, cards, print PDF, web PDF and text.md regenerated in the edition
  directory (independent rebuild, not copied outputs). Matching/cloze
  stems stay Traditional Chinese frozen; source-qualifier half-sentences
  (資料來源 lines, 資料照片非實景 captions) retained verbatim.
- Sole deviation: ABSTRACT.txt ending rephrased from core "150
  exercises." to the framework wording "150 exercises built from this
  week's topics." (English, single line, no ASCII double quote).
- Excerpt seed for publisher (exercises=150), copied verbatim from donor
  zh-tw-de frontmatter:
  「12月31日星期四午夜，台北101放360秒煙火，香港維港放15分鐘。一個午夜，兩座城市用兩種煙火迎接2027年；倒數結束，台灣和香港一起放三天連假。」
- Sync proof: 8/8 edition SVGs byte-identical to core SVGs;
  `freeze.py diff --strict-cjk` +0/−0 strings, added CJK 0, added
  Latin 0; text.md byte-identical to core; `p8.py compare` CLEAN
  (missing=[] extra=0 keydiff=[], 150/150 noted both sides);
  TO-FILL 24 markers in the same positions (P1×2, P2×2, P3×1, P4×13,
  P5×6), none pre-filled.
- Edition four SHA: text
  `c9fc505a4c7303d3599d828a5f2ef2307297a435b465e65ce39e65f1a599fea8`
  48,810 B; print `Lucerna-VOL10.pdf`
  `a7409c02248220552078b01b7e0f16ff086d54de26a3698f52cfada8a6f4e377`
  1,193,368 B; web `Lucerna-VOL10-web.pdf`
  `adfad304d8a0f0291a16bef3ca95afcef0f8a9ec167f513e588a59f5b0806ab2`
  957,561 B; ABSTRACT
  `2a0c12e02cda0cf02e85888384f0931f3edc421b65365254e7871364d6648c17` 524 B.
  PDF byte differences vs core are rebuild metadata only.
- No git operation, no insert/commit/push, `index.json` untouched,
  core untouched. Logs in
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-zh-tw-en/`.
