# Proofread round 1 — builder self-check, 2026-w53-en-zh-tw (not FINAL)

Method: SOP + brief + trend-en + core-en KIT read; core FINAL verdict and four SHA
recomputed and matched before building. Full text export read P1–P8 against the frozen
English core; all 150 answers checked against registry/core (page/level identical,
p8 keydiff=[150] translated Q150 key only); all 8 cards viewed; mechanical gates run
(freeze baseline/diff, p8 compare, occlusion, boxtitle, spill, kinsoku line-level,
TC cmap, simplified probe, pdftotext, compression render diff). Weekdays verified
with date -d (Europe/London): Dec 21 Mon, 25 Fri, 26 Sat, 28 Mon, 29 Tue, 30 Wed,
31 Thu, Jan 1 Fri, 2 Sat, 3 Sun, 4 Mon, 5 Tue.

Checks:
- Explanation layer fully Traditional Chinese, native Taiwan usage, authored from the
English core (not converted from Simplified): masthead/footer furniture, bridges,
譯註 glosses, captions (credit lines verbatim), AND YOU, phrase panels, vocab list,
exercise types/instructions/notes, golden-sentence attributions, Readers' Corner
promise + disclosure, P8 options/levels/writing prompt/answers header. English kept
only where scoped (headings, bylines, contents, P7 teaching paragraphs, example
letter, model text, TO-FILL boxes, chart labels, match definitions, arrow/match notes).
- Qualifiers preserved: 約在清晨5:46, 至少60小時, 近十分之九, 練習資料不是真實搜尋次數,
授勳數字來自2026年名單（該名單於2025年12月公布）, 約1772年繪, 截稿時未公布 wording in
TO-FILL boxes verbatim. Proper nouns in Taiwan forms （奧克蘭/雪梨/愛丁堡/多倫多/溫哥華/
吉斯伯恩/里茲聯/艾佛頓/拉杜卡努/帕里/塞繆爾・詹森/約書亞・雷諾茲/亞歷山德拉宮/英吉利灣）.
- Glossed words all occur in the body (countdown/fireworks/vantage point, resolution/
challenge/bank holiday, Hogmanay/bells/first footing/ceilidh, fixture/transfer window/
quarter-final, comeback/tie/vineyard, honour/citation/medal/service, P7 words).
- Golden sentences: 8/8 exactly twice in text export, attributions 第1/2/3/4/5/6/1/3版.
- text.md clean export: build-log/model/flow/registry fragments grep 0; cloze/dialogue
stems with numbers 112–119/145–149 + 級別 line; TOC p.2–p.8 with badges; answers 150.
- TO-FILL T1–T8 verbatim, 8 in text.md and pdftotext; no answer depends on them.
- Cards: no overflow/overlap/footer intrusion; pairing visible P1 + every footer;
images and captions match; CJK↔Latin junctions clean; P8 keys above footer rule.

Defect found and fixed in this round: first p8 compare was EXTRA_ONLY — 5 Traditional
Chinese notes (Q12/Q22/Q32/Q51/Q67) were ≤12 characters and printed where the core
filters them out. Notes lengthened past the threshold, rebuilt, re-rendered under the
render lock, p8 compare now CLEAN 73=73, extra_count=0. All gates re-run green after
the fix (see WEEKLY-KIT.md Measurements).

This is a builder self-check, not a FINAL certification. Independent proofreading is
assigned separately by the coordinator. No insert/commit/push.
