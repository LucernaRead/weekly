# SYNC-LOG — es-it VOL.11（2027-w01）

- 核心：core-es，独立校对 round3 FINAL；核心 text SHA-256
  be1c71f8238f647d14d6280e35878346d98a4b89a6fa9029b3920a7cbfe05976
  （51,131 B），与派单一致。核心层逐字节未动，只译讲解层为意大利语。
- 前任构建者已完成：拷核心、map.json+apply_map.py 两阶段替换、run.py
  （TOTAL 150 零警告）、text 导出、ABSTRACT（意语单行）、freeze
  baseline 8/8、freeze diff（新增 CJK 7 全 U+3000）、occlusion 0 flags、
  boxtitle 0 DEFECT、spill 0 SPILL。scratch：
  hidden_files/w01/scratch-fanout-es-it/（map、日志、registry）。
- 续做接手补完：全量自校（proofread-round1.md）、p8 compare 复跑
  CLEAN（keydiff=[137,138] 意语参考答案预期）、持渲染锁 render.py
  生成意语 8 卡 + print/web PDF（flate_to_jpeg q80）、style/edge/
  pdftotext/pdffonts 门、WEEKLY-KIT.md。
- TO-FILL 11 处与核心同槽位逐字保留（P1 出席天气、P3 Alcoy 氛围、
  P4 Copa/Liga 比分 6 处、P6 El Niño 号码与 rebajas 3 处），到期填数
  后须整期重渲 + 全部门复跑 + 独立校对。
- 未发布：未 insert、未 commit、未 push、未动 index.json。
