FINAL — 2027-w01-zh-tw-nl 独立校对 round 3（修复后全轮重校）：整轮零问题。
范围：brief+SOP 全文+round2+FIX-LOG+KIT/ABSTRACT；全文精读、答案 1–150 逐题复核、
date -d (Asia/Taipei)、8 卡目检、机械门自跑。TO-FILL 31 设计内不阻塞；未参 zh-cn。

## round2 两条修复核实
1. P6 首段现印逐字「比連假前多兩天、後多一天，共多三天」（content56.py:130，
   P6 卡可见）：連假 2/4–2/10 七天、疏運 2/2–2/11 十天，前多 2 天、后多 1 天、
   共多 3 天，与 Q23/Q84 的 10−7=3 一致，病句已除。
2. 荷蘭語复合词现为 nieuwjaarsinkopen：P2 注「Nieuwjaarsinkopen beginnen
   vroeg」与 ABSTRACT「nieuwjaarsinkopen」均带连接 -s-，旧形全版零残留。
   P3 迪化街句亦已同步核心修复（商圈公布…最後一天2月4日到晚上10點半，
   出門前以市府公告為準），Q32/Q41 键不受影响。

## 全量核过无问题
- 答案 1–150 逐题对题面/正文/图表复核全对，编号连续（10/18/18/18/18/18/
  12/38），级别徽章、目录与跨版引用（第2/3–5/6版）无误；P7 金句 8 条逐字
  出自本期标题（checks.py 各 2 次）；范文实数 126 字（120–180）。
- 算术全对：7/10/11/21 天、10−7=3、21−11=10、1/23–2/4 共 13 天、
  18–23 时 5 小时、1/4–1/22 共 18 天、隔（差）与共（含首尾）口径一致。
- 日期星期全对：1/4 一、1/5 二、1/9 六、1/10 日、1/17 日、1/20 三、
  1/21 四、1/22 五–1/24 日、1/23 六、1/31 日、2/4 四–2/10 三、2/25 四。
- 讲解层全荷蘭語（注、答案注、家具、ABSTRACT），无他语讲解残留；P7 三组
  词均带荷蘭語释义且真实见于正文；图注与图相符、出处齐（train/tennis/
  concert/harbour/books/notes 均标资料照片+CC0/公版）。
- TO-FILL 实数 31（SVG 与 text.md 均 31）：[2026-12-27]×4、[2027-01-01]×6、
  [2027-01-03]×9、[2027-01-05]×2、[2027-01-10]×10，与 KIT 清单一致。
- 8 卡逐版目检：无溢出、重叠、压页脚；P1 徽章「繁體中文正文 Tekst in
  traditioneel Chinees, uitleg in het Nederlands」可见；P4 时间轴点、
  P6 长条与数字相符。

## 机械门（自跑）
- occlusion_audit（--core）：selftest OK，0 flags，NEW vs core 0。
- boxtitle_check：46 titles，576 body lines，0 DEFECT/0 OBSERVE/0 marginal。
- p8 compare --total 150：CLEAN missing=[] extra=0 uncertain=[] keydiff=[]（150/150）。
- freeze diff --strict-cjk：added CJK 0（Latin 新增为荷蘭語讲解层，预期）。
- checks.py PASS（金句各 2、SIMP_ONLY_HITS []、P4/P6 图表几何 exact）。
- pdftotext -layout print vs web 逐字节一致，105,496 B；两 PDF 均 8 页 1462.5×2025 pts。
- pdffonts：print Noto Serif/Sans CJK TC+Newsreader，web Lucerna*TC，无 SC/JP/KR 面。

## 四 SHA 复核（自算，与派单/KIT/FIX-LOG 一致）
- text b64665594678a6b407bea28daa68904009e78c252bcda6432cdba33d63dde895
  / 49,018 B
- print 2fe87f847c42d1603b125eb8374790d5157c952b556cd1fdd7a310912ac8272f
  / 893,252 B
- web de39fd9fbb36b789047bcbdbb14506985f2003a4d668d31aee8f9d830a8c77c5
  / 900,731 B
- ABSTRACT 91f023cb637e22da0d2266f9dbfc475833a7324f0bd6a69f5f3ab399c8c09399
  / 549 B
未改任何文件（本报告除外），未发布，未 git。
