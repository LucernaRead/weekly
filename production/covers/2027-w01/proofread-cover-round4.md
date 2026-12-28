NOT FINAL — 1 组问题（2 图图内可读文字）

2027-w01 封面独立校对 round4（2026-12-28，round3 换 10 图后整轮）。依据 SOP 附则五 + tools/cover.mjs LIMITS/checkCover；核心对照 weekly-git/production/2027-w01/core-<target>/*.text.md（空白归一化）；84 图逐图目检（4 张图板 + round3 新增 10 图及疑似图内文字放大）。

## 通过项
- `checkCover(cover.json)` 零问题；读者字段 1,440 条（12 故事 × teaser/caption/alt/word gloss 各 12 + more summary 72）齐全、全部在 LIMITS 内；12 封面块与 renderCover(cover.json) 逐字节一致（12/12）；对外字段无 TO-FILL/占位/SOP/proofread/VOL./周次标记。
- 12 headline、12 excerpt、72 more headline 逐字出自对应核心（空白归一化后全中）；excerpt 均为整句、句末标点且取满（下一整句加入均超 LIMITS，含 de 77/165 下一句加入超限、zh-tw 21/100 下一句 83 字加入超限）；more page=2..7 与版序一致；pages 每语 7 个（P2..P8）均见于核心；word.term 均见于核心，word.page 已填（en/it/pt=7，其余=1）。
- zh-tw 120 条与 zh-cn 无一句相同，独立台湾用语成立（週一、雪梨、哈爾濱點燈等），非转码。
- 84 图齐：主图+more0/3/4/5 为 1200×800、more1/2 为 800×800，最大 267,072 B ≤400 KB；BUILD-NOTES.md 84 行逐图来源+许可（PD/CC0）+裁切，行内字节数与盘面一致，本地源文件均存在；round3 新增 10 图均为 Wikimedia Commons PD/CC0 并附文件页 URL（抽查 fr-3 文件页：Joho345、CC0，与记录一致）。
- round3 点名 10 图已全部对题：pt-2 足球场内景对 Taça、fr-3 街机赛车机台对 1 月游戏、zh-cn 主图哈尔滨冰雪大世界冰塔对冰雪节头条、zh-cn-2 篮球球员对 CBA、ru-2 冰球球员对 KHL/冰场、ja-2 排球对高校体育、en-0 教室对开学、pt-0 商店衣物对打折、pt-5 钢笔尖对语言页、ko-5 彩色笔记本对语言页。zh-cn 主图 caption/alt 12 语重写与图相符（多层冰塔粉紫灯光、较小冰建筑、游客剪影，zh-tw 用哈爾濱/點燈）。其余 74 图与 caption/故事相符（核心素材通用配图，沿前三轮同一标准）。

## 问题清单（须改后重校）
1. **fr-3 图内可读文字**：蓝色座椅靠背的游戏 logo「…DRIVE」在原图尺寸可辨读（放大确认），BUILD-NOTES 称 marquee 已裁掉但座椅 logo 仍在；须换裁切避开 logo 或换图，并同步 BUILD-NOTES。
2. **en-0 图内可读文字**：黑板右缘竖排「月・日・曜日」粉笔字可辨读（放大确认），右上角墙贴亦入画；须左移/收紧裁切排除黑板右缘与墙贴，并同步 BUILD-NOTES。

除上述 2 图外无其他问题。改完后须整轮重校（换图逐图复检+图内文字放大复核），零问题才可 FINAL。未 git、未 --write。
