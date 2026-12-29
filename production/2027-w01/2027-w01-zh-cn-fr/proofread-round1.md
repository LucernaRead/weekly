# proofread-round1（builder 自校，2027-w01-zh-cn-fr）

范围：8 版可见文本（text.md 全量 + cards 逐版目检）、150 题答案简析法语、家具/图注/题干说明。核心层中文未动（freeze strict-cjk 新增 CJK=0、p8 CLEAN）。
- 法语讲解逐条对照核心英文讲解层语义：日期/数字/专名（Harbin、Tmall、JD、CBA、Chen Kexin、Zhou Xun、Anastasya、Danica、Chengdu）无误；法语小数逗号 1,25、千分空格 40 000、时间 19 h 35 统一。
- 英文残留扫描：text.md 无英文讲解（page/match 为法语词）；「英语」0 处。
- 日期星期 date -d (Asia/Shanghai) 核：01-04 Mon、01-05 Tue、01-07 Thu、01-08 Fri、01-09 Sat、01-10 Sun，与版面法语星期一致。
- 自校修复 4 项（见 SYNC-LOG）：溢出/框题过宽/strict-cjk，修复后 run.py 零警告、boxtitle 0 DEFECT、occlusion 0 flags、spill 0。
- TO-FILL-1..7 字面齐全（text.md 计数 2/1/1/1/1/1/1），未编数。
结论：自校零遗留问题，待独立校对；不自认证 FINAL。
