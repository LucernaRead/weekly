FINAL

# Independent proofread round 6 — 2027-w01-zh-tw-de, VOL.11

核心句同步后全轮重校（无抽查）。零问题。
## 同步句与既往修复
- P6 同步句逐字在位：「比連假前多兩天、後多一天，共多三天」
  （content56.py:130，与 core 同行逐字一致；text.md/svg 归一化在位，P6 折行干净）。算术：連假2月4–10日7天，疏運2月2–11日10天，前多2、後多1、共多3，正确。旧句无残留。
- 既往三修复仍在：Festkartei、Menschenmengen beim Feuerwerk、Vorabend des Frühlingsfests；旧误词无残留。

## 四 SHA 自算复核（与派单/KIT 一致）
- text 50,035 B a2f4f712d7385f91e307676dd2054ff06ab6733a57893ef5ccf16ee2553562e3
- print 1,104,263 B f9a9728200267741ccef7ae22a7020924485e6254c155ee448fa28820719a416
- web 906,907 B a8267f8b9b553b76fc8887880ee5445e2690f9beebd387e1913eb552b4a6816c
- ABSTRACT 603 B 5306483c1c545fd9bfa33a26ddc5d5d7a6d231aacab2d8933fdd4b94c5cfacb3

## 全量核验
- 8 版逐版读完；德语讲解层逐项对 core 英文（freeze 新增串全读，含 P8 150 条简析）：无误译、无英文残留（仅专名/GSAT/YOASOBI/ibon/DEA/ATP）、无重复词；家具德语一致。
- 答案 1–150 连续（10/18/18/18/18/18/12/38），逐题对题面/原文/图表复核；算术 7/10/11/21、10−7=3、21−11=10、1月5→20日15天、1月23日–2月4日13天、燈5小時、入場→開演3小時、1月4→22日18天、差6天均对。
- 日期星期 date -d Asia/Taipei 复核 1月3/4/5/9/10/17/20/21/22/23/24/31日与2月4/5/6/10/11/25日，均如印。

## 机械门（自跑）
- freeze diff --strict-cjk：8 版 added CJK 0（简繁独立，未参 zh-cn；讲解层德语）。
- p8 compare CLEAN，150/150 noted，missing=[] extra=0 keydiff=[]。
- occlusion_audit 0 flags，NEW vs core 0（阳性对照触发）。
- boxtitle_check 46/587，0 DEFECT/0 OBSERVE/0 marginal；spill_sweep 46 boxes，0 SPILL。
- checks.py PASS（金句各2次、SIMP_ONLY_HITS []、P4 点/P6 条精确）。
- pdftotext -layout print vs web 逐字节一致，各 105,080 B；
  双 PDF 均 8 页、1462.5×2025 pts。
- pdffonts TC 面 only（print Noto CJK tc，web Lucerna*TC），无 SC/JP/KR；D2 交界 0 处。
- 8 张卡片全看（含 P6 全页）：无溢出/重叠/压页脚，图注出处相符，图表正确。
- TO-FILL 31 处原样保留（2026-12-27×4、2027-01-01×6、
  2027-01-03×9、2027-01-05×2、2027-01-10×10），设计内不阻塞。
- ABSTRACT 德语单行，事实与本期一致。未发布、未 git。
