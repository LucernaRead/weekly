# SYNC-LOG — 2026-w52-zh-cn-ko

- 核心：production/2026-w52/core-zh-cn（独立校对 round 4 FINAL，2026-12-14）。
  四 SHA 复算与核心 WEEKLY-KIT 一致：text 61f6a388…（44,888 B）、
  print b2a6fdb3…（889,824 B）、web df7ebce1…（739,621 B）、
  ABSTRACT a911424a…（307 B）。
- 做法：拷核心到版目录（不含 .git/__pycache__/核心校对与 KIT），
  翻译表 map.json（285 条、418 处字面替换，apply_map.py 两阶段先核次数后写，
  任一不符中止不写）只译讲解层；核心层逐字节不动（diff 纯中文删除 0 行）。
  scratch：hidden_files/w52/scratch-fanout-zh-cn-ko/（build_map.py、map.json、
  apply_map.py、patch_svglib.py、patch_paths.py、门日志、渲染中间件）。
- 韩语惯例（W51 zh-cn-ko 沿用并统一人称）：반말/평서체（너/채우라/고르라/맞추라）、
  참고｜ 前缀、页脚 제{n}면／전체 {total}면、P8 分隔 — {pg}쪽 —、모델 답안: 、
  徽章 중국어 간체 텍스트　한국어 해설 — 한국어 독자를 위한 판、Photo 署名保留英文。
- svglib：Hangul→KR 面（TTC 索引 1）、Han→SC 面、_D5_READER=cjk、
  Hangul 按词折行；D1/D2 修复为核心原有。render.py/dump_reg.py 路径重指向本版，
  text.md 节标题韩语化并加首行标题。
- 修复记录：①注中 平安/《》改谚文表记（freeze 新增 CJK 全谚文）；
  ②P1 日历副行缩短（boxtitle DEFECT 清零）。旧 cards 移 scratch/stale-cards 后干净重渲。
- 未 insert、未 commit、未 push，未碰 weekly-direct 与其他版。
