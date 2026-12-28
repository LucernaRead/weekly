NOT FINAL

2027-w01 封面独立校对 round2（2026-12-28，修复后整轮）。依据 SOP 附则五 + tools/cover.mjs LIMITS/checkCover；核心对照 weekly-git/production/2027-w01/core-<target>/*.text.md 与栏目条（空白归一化）；84 图逐图目检（图板 + 疑似图放大）。

## 通过项
- `checkCover(cover.json)` 零问题：12 故事 × teaser/caption/alt/word gloss/more summary 共 1,440 条读者语字段齐全，全部在 LIMITS 内，无占位、无标记语言；12 封面块与 renderCover(cover.json) 逐字节一致（12/12）。
- 12 headline 逐字出自对应核心 P1；12 excerpt 逐字、整句、句末标点且取满（下一整句加入均超 LIMITS；ru 已补「Неделя с 4 по 10 января — вторая половина каникул.」，现 145/165）。
- 72 条 more[0..5] 标题逐字出自核心，page=2..7 与版序一致；pages 每语 7 个版题（P2..P8）与核心栏目条对应（P8 超限者为截短，如 Exercises/Toets）；word.term 均见于核心，word.page 已填（en/it/pt=7，其余=1）。
- round1 问题 1、2、5、7 已修复：zh-tw 120 条独立重写、台湾用语成立（週一、雪梨、愛民頓、足總盃、折扣季、國王派、彩券、義大利、計畫、字彙等），句式与 zh-cn 不再逐句对应；ko alt 已删云层表述；fr ru.m5 已改 le Nouvel An ancien；ko.m5 12 读者语均用韩文 -부터-까지。
- 12 读者语 teaser/caption/alt/summary/gloss 全量通读：整体地道、无明显语法错误，事实与核心一致，未引入核心外事实；zh-tw 车站图站牌已裁掉，无东京暗示，caption/alt 与图相符。
- 84 图齐：主图+more0/3/4/5 为 1200×800（3:2）、more1/2 为 800×800（1:1），最大 267,072 B ≤400 KB；BUILD-NOTES.md 有 84 行逐图来源+许可（PD/CC0）+裁切记录；逐图未见可读图内文字（海报/招牌/手写均为不可读模糊）。
- cover.json 对外字段无内部结构语义：无 TO-FILL/占位/SOP/proofread/VOL./周次/语言代码外露。

## 问题清单（须改后重校；均为图题不符，round1 点名未真正修复者为主）
1. **en.webp 主图裁切仍空**：约八成天空，桥拱只露右下底角；caption/alt 已改对，但 BUILD-NOTES 称「bridge arch centred」不实。须真正重裁使桥拱居中成主体（源图不够宽则换图）。
2. **pt-2（联赛杯/转会市场）**仍是 Folia de Reis 戴冠人群，无足球、无球场；**fr-3（1月游戏）**仍是老佛爷玻璃穹顶，与游戏无关；**ko-5（语言页）**换成韩国半岛卫星图，仍与语言内容无关。
3. **zh-cn 主图（哈尔滨冰雪节）**换成雾中山峦+干草坡，无冰雪、无冰雕、无哈尔滨；caption/alt 虽已改写合图，但与头条题不符。**zh-cn-2（CBA/冰雪）**为山坡徒步者、仅少量残雪，无篮球、无冰雪节主体。
4. **ru-2（KHL 冰球/冰场）**仍只见红色建筑外墙+雪地，无冰面、无球员，round1 投诉原样未解；**en-0（开学/收圣诞树）**为 Alexandra Palace 建筑街景，无学校、无圣诞树；**pt-0（复课/打折）**为 Copacabana 夜景大道，与复课/打折均无关。
5. 本轮新见同类：**de-3（新年决心）**是飞镖靶特写；**es-2（国王杯）**是 Alcoy 城镇远景、**es-5（语言页）**同为城镇远景；**ja-2（高校体育决赛）**是东京夜景、**ja-5（语言页）**是御节料理盒；**pt-5（语言页）**是 Copacabana 海滩大道。均须换与该条内容相符的图（或至少同题材主体）。

其余图片为核心素材通用配图（地标/场馆/题材相关），按 round1 同一标准接受。改完 1–5 后须整轮重校（换图后逐图复检+caption/alt 对图、BUILD-NOTES 同步更新来源/许可/裁切），零问题才可 FINAL。未 git。
