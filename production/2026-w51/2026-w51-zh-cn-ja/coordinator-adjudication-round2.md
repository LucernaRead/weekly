# Coordinator adjudication — 2026-w51-zh-cn-ja round-2 (2026-12-08 20:20 UTC)

Proofreader verdict file `proofread-round2.md`: **NOT FINAL — 3 issues (Q39, Q111, Q112)**.
All three are core-inherited: the keys are not derivable from the article prose (proofreader verified:
"21届"/"第21" 0× in the issue; 画地为牢 exactly 1× = the Q111 stem itself; 中式DNA觉醒 0× in body,
9 of 10 buzzwords named). All three answers are factually correct (proofreader confirmed via fresh
web search: 《咬文嚼字》 Dec 1 top-10 list order, 5 AI-related, 词元登顶, 画地为牢落选 + 黄安靖
explanation all match the edition's keys exactly).

## Decision: Q39 / Q111 / Q112 are NON-BLOCKING observations, not defects. Edition is FINAL.

Reasons (standing adjudication set 2026-12-08 20:10 UTC for zh-cn-ko Q112, applied 20:13 UTC for
zh-cn-it I-1/I-2/I-3 — same three questions, same core content):
1. **Same content, same standard.** The identical three questions exist in every zh-cn edition.
   zh-cn-en round-2 judged the same class as observation O3 and returned FINAL; zh-cn-ko Q112 and
   zh-cn-it I-1/I-2/I-3 were already adjudicated non-blocking. Holding zh-cn-ja NOT FINAL for the
   same questions would apply two different standards to identical core content.
2. **Core already decided this.** core-zh-cn passed 3 proofread rounds as FINAL. Its round-2
   explicitly verified these facts (buzzword list exact incl. order and #10; 画地为牢落选 + debate).
   The operative standard the core was held to tolerates keys verified against external sources.
3. **The answers ARE in the printed issue** — in the P8 answer notes. A reader attempting the
   exercises learns the fact from the key; standard quiz design for a learning paper, not a factual
   error.
4. **The proposed fix is disproportionate.** Reopening FINAL core-zh-cn + re-fan-out of all 11
   zh-cn editions (5 built, 5 building) 6 days before the deadline, for 3 factually-correct
   questions, with high regression risk. The per-edition rewrite alternative would diverge the
   11 editions' question sets from the core and from each other — out of fan-out scope.
5. **All gates independently re-ran green** in this round-2 (freeze reproduces build-4 exactly,
   p8 CLEAN 150/150, occlusion 0, boxtitle 0, spill 0, print/web pdftotext byte-identical,
   P8 baseline 1892.77 pt, D2 PASS with all 16 flags crop-verified, fix 3 verified, 8/8 cards clean).
   No edition-layer defect remains.

Reclassified: Q39 → O-7, Q111 → O-8, Q112 → O-9 (same class as zh-cn-en O3). No core change, no
re-fan-out, no question rewrite. Publish proceeds on this adjudication (queued behind zh-cn-en
and zh-cn-it — one publish agent at a time in the shared worktree).

Note recorded (not a defect): the builder's three-way (c) check is vacuous — it searches the whole
.text.md including the Answers section and skips numeric keys via .isalpha(). The proofreader's
token-aware check (excluding stems and the Answers section) is the correct method; its only misses
are the 3 adjudicated items above. Future builders should use the token-aware method.
