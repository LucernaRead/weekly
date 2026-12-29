FINAL — 0 问题

# Independent proofread round 2 — 2027-w01-zh-tw-fr (VOL.11, 2027-01-04–01-10)

2026-12-28. Independent proofreader, full round per SOP §8 + brief-proofreader.md.
No files changed except this report; no publish/insert/commit.

## Verdict basis (all re-run / re-read by this proofreader)
- Four SHA recomputed, match dispatch + KIT exactly:
  - text 789b8439073a2697c7e2058d8c8c839d0c44dea03e494e376061cf5b26541f90 (50,382 B)
  - print ec1c91e8c5e6ac6755df257d5da8cedb266bb1f18925f998ebe42cd08fc57771 (1,102,211 B)
  - web f8ea6d0473a21b2a17d0a843835d4f668ca2ff5b05d0cbcb0ac0f271e575293c (904,850 B)
  - ABSTRACT d92771a51c8b165df6d258e5c651884584d0c7e16183cf17d2d2a4e4ea24ea3f (550 B)
  - Core zh-tw text baseline recomputed: 233cceba56ff2805a7a392db3280131826e235ab9359cf6a8be0bf6f03ef5e34 (48,133 B), matches frozen baseline.
- Full visible text read page by page (text.md + all 8 cards viewed): Traditional
  Chinese core intact (Taiwan usage), explanation layer natively French throughout
  (glosses, furniture, Complète/Associe instructions, captions/credits, P8 notes);
  no English explanation residue; pairing badge on masthead
  （繁體中文正文 / Texte en chinois traditionnel, notes en français) and every footer
  (Notes en français). French spelling/accents/agreement/punctuation checked, no
  repeated-word or truncated-sentence findings in the French layer.
- All 150 answers rechecked against questions/articles/chart: continuous 1–150,
  10/18/18/18/18/18/12/38 by page; arithmetic re-verified (10−7=3, 21−11=10,
  Feb 1–11=11, Jan 23–Feb 4=13, 18:00–23:00=5 h, 15:00→18:00=3 h,
  Jan 4→10=6 days, Jan 4→22=18 days, Jan 5→20=15 days; writing model in range).
- Dates/weekdays verified with date -d (Asia/Taipei): Jan 4 Mon – Jan 10 Sun;
  Jan 17 Sun, Jan 20 Wed, Jan 21 Thu, Jan 22 Fri–24 Sun, Jan 23 Sat, Jan 31 Sun,
  Feb 4 Thu – Feb 10 Wed — all as printed.
- Mechanical gates re-run by this proofreader:
  - freeze.py diff --strict-cjk: added CJK 0 on all 8 pages (rc 0).
  - p8.py compare: CLEAN, 150/150 noted, missing=[] extra=0 keydiff=[] (rc 0).
  - occlusion_audit.py (selftest fired): 0 flags, NEW vs core 0 (rc 0).
  - boxtitle_check.py: 46 titles, 578 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal (rc 0).
  - checks.py: PASS, SIMP_ONLY_HITS [], P4 timeline dots and P6 bars exact.
  - pdftotext -layout print vs web: byte-identical, 107,360 B each; 8 pages both,
    1462.5×2025 pts.
- CJK font faces: pdffonts print + web show Noto Serif/Sans CJK TC (tc/TC) only,
  plus Newsreader/UnifrakturMaguntia/DejaVu; no SC (or JP/KR) face. No wrong-glyph
  findings on the 8 cards; no line-start punctuation, overflow, overlap or footer
  intrusion seen; photo captions state 資料照片 with not-the-named-venue disclaimers
  and CC0/PD credits as core; P6 bars 7/10/11/21 match labels.
- ABSTRACT.txt: French single line, no ASCII double quote, real topics, VOL.11,
  A2–B2, 150 exercices.

## Adjudicated items applied (not defects)
- TO-FILL 31 markers in text (same count as core), by design, no answer depends on
  them; does not block FINAL.
- Simplified/Traditional independent, no conversion: French explanation layer native,
  Traditional core frozen (added CJK 0, SIMP_ONLY_HITS []), TC face correct, no SC face.
- Print PDF 1,102,211 B (>1 MB from CJK font subsets) recorded in KIT; not a defect.

## Findings
None. One full independent round, zero problems — FINAL.
