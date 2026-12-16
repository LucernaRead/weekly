# SYNC-LOG — 2026-w52-zh-cn-ja

- 核心：/home/hatch/workspace/weekly-git/production/2026-w52/core-zh-cn
  （独立校对 round 4 FINAL，2026-12-14）。四 SHA 复算与核心 WEEKLY-KIT
  一致（见本版 WEEKLY-KIT.md）。
- 做法：拷核心到版目录，翻译表 map.json（apply_map.py 两阶段先核次数
  后写，任一不符中止不写）只译讲解层为日语原生撰写；简中正文冻结，
  简繁不互译（未参考繁体版）。scratch：
  /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-zh-cn-ja/
- CJK 分层：SC 面（简中正文）+ JP 面（日语讲解）双层，〜/－ 路由 JP，
  中文例句（张、越…越…）留 SC；D2 尾空格修复为核心原有。
- 修复记录：①P6 盒标题缩短 ニュースの三問（boxtitle DEFECT 清零）；
  ②双面路由补 U+301C/U+FF0D；③takeover 补完 web PDF font_dedup
  （前任死于该步）、text.md 首行补刊名/VOL.9/主题并重导出。
- 未 insert、未 commit、未 push，未碰 weekly-direct 与其他版。
