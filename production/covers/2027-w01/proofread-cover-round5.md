NOT FINAL — 1 组问题（1 图图内可读文字：zh-tw-0 站牌「Tokyo」）

2027-w01 封面独立校对 round5（2026-12-28，round4 换 fr-3、重裁 en-0 后整轮全量）。依据 SOP 附则五「网站封面内容规范」+ tools/cover.mjs LIMITS/checkCover/renderCover；核心对照 weekly-git/production/2027-w01/core-<target>/*.text.md（空白归一化）；84 图逐图目检（12 张按语种图板 + 疑似图内文字原图/放大复核）。

## 通过项
- `checkCover(cover.json)` 零问题；读者字段 1,440 条（12 故事 × teaser/caption/alt/word gloss 各 12 = 576 + more summary 864）齐全、全部在 LIMITS 内；12 封面块与 renderCover(cover.json) 逐字节一致（12/12）；对外字段无 TO-FILL/占位/SOP/proofread/VOL./周次标记。
- 12 headline、12 excerpt、72 more headline 逐字出自对应核心（空白归一化后全中）；excerpt 均为整句、句末标点且取满（下一整句加入均超 LIMITS，如 de 77/165、es 44/165、zh-tw 21/100 下一句加入均超限）；more page=2..7 与版序一致；pages 每语 7 个（P2..P8，大小写不敏感核对均见于核心栏目名）；word.term 均见于核心，word.page 已填（en/it/pt=7，其余=1）。
- zh-tw 120 条读者字段与 zh-cn 无一句相同，独立台湾用语成立（週一、雪梨、哈爾濱點燈、台鐵/高鐵等），非转码。
- 84 图齐：主图+more0/3/4/5 为 1200×800、more1/2 为 800×800，最大 267,072 B ≤400 KB；BUILD-NOTES.md 84 行逐图来源+许可（PD/CC0）+裁切，行内字节数与盘面逐一一致，本地源文件均存在，Commons 图均附文件页 URL；fr-3 文件页 File:FightStick!.jpg 尺寸 1920×1280 与记录一致。
- round4 两图已修：fr-3 新图为街机摇杆+按钮特写（紫色球头摇杆），原图尺寸无任何可读文字/logo，对「Jeux de janvier」游戏条；en-0 重裁后黑板空白、黑板右缘粉笔字与右侧墙贴已排除，左侧小墙贴/椅背标签均不可辨读，教室课桌对开学条。
- 其余图与 caption/故事相符：12 主图 caption/alt 与画面一致（悉尼港湾大桥钢拱、星歌者、老佛爷百货玻璃穹顶、Velázquez 三王朝拜、米兰大教堂广场旧照、里斯本 Terreiro 旧画、阿姆斯特丹冰封运河、雪中圣瓦西里、东京夜景塔楼、韩国卫星图、哈尔滨冰塔、车站红行李箱旅客）；次图逐图对题（教室/球场/肖像、阅览室/跳台/烟花、穹顶/国王饼/港口/摇杆、Alcoy/手抄本纹饰/钢笔尖、商店/贝法纳/滑雪/歌手、衣物/球场/剧场/钢笔、油炸圈/自行车轮/猫与电视/内庭、冰球/莫罗兹科插图、御节料理/神社/排球/麦克风、DDP/演唱会人群/篮球/彩色笔记本、上海夜景/爆米花/篮球/书写/毛笔、车站/香港山景/网球场/演唱会/笔记），沿前四轮同一标准（核心素材通用配图）。

## 问题清单（须改后重校）
1. **zh-tw-0 图内可读文字**：图顶站牌下缘「Tokyo」在原图尺寸（1200×800）可辨读（全图与顶部放大均确认），BUILD-NOTES 称「station sign excluded」与盘面不符；且该图配 zh-tw more[0] 台铁/高铁抢票条，Tokyo 站牌与故事地点亦相悖。须下移/收紧裁切排除站牌（同源 zh-tw 主图裁切已做到站牌文字不可辨读，可参照），或换图，并同步 BUILD-NOTES。

除上述 1 图外无其他问题。改完后须整轮重校（换图逐图复检+图内文字放大复核），零问题才可 FINAL。未 git、未 --write。
