NOT FINAL — 2027-w01-zh-tw-nl 独立校对 round 2：2 条问题（见下），其余全量核过无问题。
范围：SOP+brief+本版/核心 KIT+trend-zh-tw+W53 承诺 zh-tw 条；全文精读（繁體核心+荷蘭語讲解/答案注 1–150）、
逐题复核答案与算术、日期星期 date -d (Asia/Taipei)、事实新查、8 卡逐版目检、机械门自跑。
裁决沿用派单：TO-FILL 31 处设计内不阻塞（SVG 实数 31，日期折行拆开属排版）；简繁独立，未参 zh-cn。

## 问题
1. P6 深读首段（核心层，content56.py:130）：「高鐵疏運期間2月2日到11日共十天，比連假前後各多一天多」
   病句且数字分布错：连假 2/4–2/10，疏运 2/2–2/11 是前多 2 天（2/2、2/3）、后多 1 天（2/11），共多 3 天，
   非「前後各多一天」，句尾「一天多」亦不成话。应为如「比連假前多兩天、後多一天，共多三天」。
   证据：同段自列日期；P2 练习例/Q23/Q84 均作 10−7=3。属核心层，修核心后本版须同步重渲。
2. 荷蘭語复合词缺连接 -s-，两处：P2 注「Nieuwjaarinkopen beginnen vroeg」与 ABSTRACT「nieuwjaarinkopen」
   应为 nieuwjaarsinkopen（同 nieuwjaarsdag/nieuwjaarswens/nieuwjaarskaart 的构词）。
   ABSTRACT 改动将变更其 SHA，须随重渲更新 KIT。

## 核过无问题
- 答案 1–150 逐题对题面/正文/图表复核全对：编号连续（10/18/18/18/18/18/12/38），级别徽章、目录与
  跨版引用（第2/3–5/6版）、P7 金句 8 条逐字出自本期标题（checks.py 各 2 次）、范文实数 126 字（120–180）。
  算术：7/10/11/21 天、10−7=3、21−11=10、1/23–2/4=13 天、18–23 时=5 小时、间隔口径（隔=差、共=含首尾）一致。
- 日期星期全对：1/4 一、1/5 二、1/9 六、1/10 日、1/17 日、1/20 三、1/21 四、1/22 五–1/24 日、1/23 六、
  1/31 日、2/4 四–2/10 三、2/25 四。新查事实合：學測科序（數A/自然、英文/國綜國寫、數B/社會）、
  YOASOBI 海外首站+售罄+ibon、網球魯德第18/衛冕布勃利克/賽事村免費/票價、小寒1/5 22:10、大寒1/20、立春2/4。
- 讲解层全荷蘭語、无他语讲解残留；P7 三组词均带荷蘭語释义且词真实见于正文；图注与图相符、出处齐
  （train/tennis/concert/harbour/books/notes 均标资料照片+CC0/公版）；承诺四项兑现（搶票/查試場更正/
  WinterFest 收官/读者园地编辑范例+延期披露）。
- 8 卡目检：无溢出、重叠、压页脚；P1 徽章「繁體中文正文 Tekst in traditioneel Chinees, uitleg in het
  Nederlands」可见；P4 时间轴点、P6 长条与数字相符。

## 机械门（自跑）
- occlusion_audit（--core）：selftest OK，0 flags，NEW vs core 0。
- boxtitle_check：46 titles，576 body lines，0 DEFECT/0 OBSERVE/0 marginal。
- p8 compare --total 150：CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[]（150/150）。
- freeze diff --strict-cjk：added CJK 0（Latin 新增为荷蘭語讲解层，预期）。
- checks.py PASS（金句各2、SIMP_ONLY_HITS []、P4/P6 图表几何 exact）。
- pdftotext -layout print vs web 逐字节一致，105,480 B；两 PDF 均 8 页 1462.5×2025 pts。
- pdffonts：print Noto Serif/Sans CJK TC+Newsreader，web Lucerna*TC+LucernaNewsreader，无 SC/JP/KR 面。

## 四 SHA 复核（自算，与派单/KIT 一致）
- text 44621354523315fb4749f87065b38ff77cf30882d7236b8caf22ab8cadd6266a / 48,996 B
- print 4d50e66f9af9272f0cc936f0cc97eabb35acfa9b565b1b7a1a810de9753e8218 / 893,238 B
- web a97a6e79c856fec45dcbeef2ce09248fb6abc770ecbb0568f62760d7f617a86b / 900,716 B
- ABSTRACT 92c279700925544d83911557940f211f08f64cc0f02cba1f03426fa49f15b1a8 / 548 B
- 核心 text 233cceba56ff2805a7a392db3280131826e235ab9359cf6a8be0bf6f03ef5e34 复算一致。
未改任何文件（本报告除外），未 git。
