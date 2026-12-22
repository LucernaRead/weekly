# FIX-LOG — 2026-w53-zh-cn-ja round2 NOT FINAL 6 项修复

Fix agent, 2026-12-22. Scope: only the 6 items in proofread-round2-independent.md
(all Japanese explanation layer / ABSTRACT) + KIT CJK count correction.
Frozen Chinese body / exercise stems / answer keys untouched (freeze pre-vs-post
diff below). Not published; awaiting a fresh full independent proofread round.

## 逐项对照

1. P7 B2 (content7.py): 「今年のことばにはいつも聞きましょう」→
   「今年のことばについては、いつも聞きましょう。誰が、どうやって選びましたか。」
2. P8 Q31 note (content34.py): 「周深の『如约』です。」whole string marker-wrapped
   to SC face (`LAYER_CORE + "周深の『如约』" + mark_reader("です。")`; kana の
   stays JP by svglib rule). SVG nodes: 周深 SC / の JP / 『如约』 SC / です。 JP.
   JP-face full scan: 753 nodes, 275 unique Han, all Japanese kanji;
   simplified-only codepoints 0 （约/词/爱/这/们/个/为/时/过/还/进/远/运/边/达/选 all 0 in JP face).
3. ABSTRACT.txt rewritten as native Japanese single line (851 B, no ASCII
   double quotes): removed unquoted simplified 「游」 (now quoted activity name
   「新年第一游」), subject error 「全国が移動中」 (now 「大みそかには多くの人が移動し」),
   non-word 「中国語学習週刊」 (now 「読んで学ぶ中国語の週刊誌」), and the
   「読む…読みます」 repetition (now 「読み解きます」 once). Keeps
   「今週の話題を素材にした150問の練習」, real topics, A2～B2, search phrases
   読んで学ぶ中国語 / 中国語を学びたい人.
4. P5 「晒」 three places → シェアする (publish/share sense kept; shàitú unchanged):
   gloss 「画像をネット上にシェアする。」(content56.py), say-yourself
   「音楽レポートをシェアしますか。」(height calc + para, 2 occurrences),
   P8 Q82 note 「画像をシェアする、a」.
5. P2 gloss 拼假 (content12.py): 「祝日に年次休暇を付ける」→
   「つまり年次休暇を祝日にくっつける」 — the edition-wide rendering
   「年次休暇を祝日にくっつける」 verbatim; つまり prefix only to keep the
   small kana っ off the line head (kinsoku) after the longer phrase re-wrapped.
6. P8 notes: Q24 「高速無料は年に4つの祝日だけです。」→
   「高速道路の無料通行は、年に4つの祝日だけです。」(consistent with Q14/Q115
   「元日には高速道路の無料通行はありません」); Q137 note prepended 「まず」
   (「まず統計の基準を確認しましょう。」, as Q92/Q149); Q40 counter fixed
   「音源信号は4万3千件です。」→「音源信号は4万3千分集まりました。」

Plus: KIT added-CJK count corrected — pre-fix measured 4,398 vs KIT-recorded
4,406 (diff 8, counting error); post-fix freeze diff measures 4,426, recorded
in KIT with the correction noted.

## Re-render
Atomic render lock (mkdir tools/render.lock.d, owner.txt verified own, only own
lock released), MemAvailable >1,000 MB (≥500 MB gate), single process, this
edition only: run.py (TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE) →
dump_reg.py --textmd → render.py → webpdf.py → flate_to_jpeg.py --quality 80 →
font_dedup.py (print + web). Scratch:
hidden_files/w53/scratch-fix-zh-cn-ja/ (crops in qc/, no f-prefix names).

## New four SHA
- text 56,099 B `631ddfc67bdb1b6d563e4ad4e6219c3f3728acbde3a75dbf2479e3e244779f14`
- print 1,167,319 B `9d846b08dae96c04d929db8b896e777361f39da78a57c663721f8b37c889662d`
- web 1,004,979 B `9ede6f9f1604b887041777e99bf922ac858c283280a2f31fb3ee8802949a7b68`
- ABSTRACT 851 B `42138776bc485fa54dc785872942e7707c870aa1167d02d56bbba5d47e60535d`

## Self-check gates (all re-run post-fix)
- freeze baseline rc=0, 8/8 core SVGs byte-identical, core integrity unchanged.
- freeze diff vs core --strict-cjk rc=1 adjudicated: added CJK 4,426 = Japanese
  explanation layer; added Latin 169 rewrap fragments. Freeze pre-vs-post diff:
  P1/P3/P4/P6 zero string changes; P2/P5/P7/P8 changes are exactly the fix
  strings above (explanation layer only, item by item) — frozen body/stems/keys
  unchanged.
- p8 compare CLEAN 150/150, missing=[] extra_count=0 uncertain=[] keydiff=[].
- occlusion_audit 0 flags (selftest OK, NEW vs core 0); boxtitle_check 65
  titles/776 body lines 0 DEFECT/0 OBSERVE/0 marginal; spill_sweep 39 boxes/182
  candidates 0 SPILL; pdf_edge_scan 0 TOUCH/0 NEAR; style_check rc=0 (P8 min
  font 9.98pt ≥9.75, badges 135, no mismatches).
- Junction scan both directions: 3,389 junctions, min advance gap −0.10
  (rounding level); P8 all printed notes top+bottom enlarged crops and Q31/P2
  gloss/P5 gloss/P7 B2 crops visually clean, no overlap/truncation.
- kinsoku: 496 visual reader lines, 0 violations (incl. small-kana line heads).
- pdffonts print+web: only Noto Sans/Serif CJK SC + JP (no TC/KR) + Newsreader
  + UnifrakturMaguntia, all embedded/subset/ToUnicode yes. pdfinfo both 8pp
  1462.5×2025pt. pdftotext print=web byte-identical, 54,718 B.
- .text.md internal-semantics grep all classes 0 (serif/sans/colour codes/font
  names/process words); TO-FILL 7 markers unchanged (1×2, 2–7×1, 8 occurrences);
  shàitú ×1, shàitu ×0.
- All 8 cards viewed: no overflow/overlap/footer strike/tofu; badge pairing
  visible; fixed strings visible in place (P2 gloss, P5 gloss + シェアしますか,
  P7 B2, P8 Q24/Q31/Q40/Q82/Q137).
