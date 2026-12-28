NOT FINAL

2027-w01 封面独立校对（2026-12-28）。依据 SOP 附则五 + tools/cover.mjs LIMITS/checkCover；核心对照 weekly-git/production/2027-w01/core-<target>/*.text.md（空白归一化）。

## 通过项
- `checkCover(cover.json)` 零问题：12 故事 × teaser/caption/alt/word gloss/more summary 12 读者语齐全，全部字段在 LIMITS 内，无占位、无标记语言。
- 12 封面块 covers/2027-w01/2027-w01-cover-<lang>/*.html 已生成，与 renderCover(cover.json) 逐字节一致（12/12）。
- 12 headline 逐字出自对应核心 P1；12 excerpt 逐字、整句、句末标点（ja/zh-cn/zh-tw 去空白后逐字命中）；72 条 more[0..5] 标题逐字出自核心，page=2..7 与版序一致；pages 每语 7 个版题（P2..P8），均见于核心；word.term 均见于核心，word.page 已填（en/it/pt=7，其余=1）。
- 84 图齐：covers/2027-w01/images/ 主图+more0/3/4/5 为 1200×800（3:2）、more1/2 为 800×800（1:1），最大 267,072 B ≤400 KB；BUILD-NOTES.md 有 84 行逐图来源+许可（PD/CC0）+裁切记录。
- cover.json 对外字段无内部结构语义：无 TO-FILL/占位/SOP/proofread/VOL./周次/语言代码外露（headline/excerpt 仅为 JSON 键名）。
- 12 读者语 teaser/caption/alt/summary/gloss 全量通读：除下列简繁问题外，整体地道、无明显语法错误；抽查事实（fr Guadeloupe 1月2日、de Ruhpolding 冬季两项、pt BBB 五区各一座玻璃屋）均出自核心，未引入核心外事实。

## 问题清单（须改后重校）
1. **简繁互译（硬伤）**：zh-tw 读者字段是 zh-cn 的逐句转码，120 对（teaser/caption/alt/gloss/more summary）句式、用词、语序几乎全同，仅繁简字形与个别本地化词不同（如悉尼→雪梨、埃德蒙顿→愛民頓、足总杯→足總盃）。例 en.teaser 简「1月4日星期一，英格兰和威尔士开学复工，苏格兰再多休息一天。」繁「1月4日星期一，英格蘭和威爾斯開學復工，蘇格蘭再多休息一天。」违反 SOP「简繁各自原生撰写，禁止互译/转码」。zh-tw 120 条须独立重写（台港用语、句式自拟），不得由 zh-cn 转换。
2. **ru excerpt 未取满整句**：现 104/165 字，下一整句「Неделя с 4 по 10 января — вторая половина каникул.」约 42 字，加入后约 146 ≤165。SOP 要求取不超过上限的最多整句，须补入该句（其余 11 语已验为取满：下一句加入均超限）。
3. **zh-tw.webp 与 zh-tw-0.webp 图内可读文字+地点错位**：主图左上站牌清晰可读「東京 / Tokyo / 新日本橋」，是东京车站，却配台铁春运抢票头条；-0 同源裁切顶部仍见 Tokyo 站牌。违反「图里无文字」。须换图或裁掉站牌（且画面不应暗示东京）。
4. **en 主图裁切空、caption/alt 与图不符**：en.webp 约四分之三是天空，桥拱只露底边，无海港、无天际线；但 caption「Sydney in summer, harbour and bridge」、alt「…with the city skyline and the arch of the harbour bridge」写了图里没有的东西。en-1（Sydney Festival）同样大半天空、天际线压底边。须重裁（主体居中）或改 caption/alt 只写图内实有。
5. **ko alt 写图里没有的云**：12 读者语 alt 均称卫星图有「clouds at the edges / 边缘云层」等，ko.webp 画面为陆地与海面，未见云层。删云的表述或换图。
6. **多张次图图题不符（逐图目检 84 张）**，须换图/重裁至与该条内容相符：
   - ko-2（KBL 篮球/V 联赛排球）、ko-3（大学志愿填报/CES）：均为老冰球场照片，与题无关；ko-5（语言页）是滑雪坡。
   - zh-cn 主图（哈尔滨冰雪节）只有烟花、无冰雪；zh-cn-2（CBA/冰雪）是无雪山景。
   - de-4（各州假期制度深读）是柏林烟花夜景，与题无关。
   - pt-0（复课/打折）、pt-2（联赛杯/转会市场）均为 Ipanema 楼群，与题无关。
   - fr-3（1月游戏）是雪山滑雪场；en-0（英格兰威尔士开学/收圣诞树）是爱丁堡城堡；en-3（埃德蒙顿青年冰球金牌/悉尼网球）是奥克兰天空塔；nl-3（Wie is de Mol? 猜人节目）是伦敦雪街老照片。
   - ru-0（两城假期庆祝）、ru-2（KHL 冰球/冰场）只见红色空建筑外墙，无庆祝人群、无冰面与球员，主体缺失。
7. 小瑕疵（随上项一并改）：fr 读者语 ru.m5「le Vieil An nouveau」不地道（应作 le Nouvel An ancien 一类说法）；拉丁/西里尔读者语 ko.m5 用转写「-buteo -kkaji」而非韩文「-부터-까지」（ja/zh 读者语已用韩文），与学习用途不符。

改完 1–7 后须整轮重校（尤其 zh-tw 独立重写后逐条复核、换图后逐图复检+caption/alt 对图），零问题才可 FINAL。未 git。
