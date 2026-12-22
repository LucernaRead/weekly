FINAL

# W53 nl-fr 独立校对报告（round 3，怀疑视角，全量）

对象：`/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-nl-fr/`（荷兰语目标 × 法语读者，De Lucerna VOL.10，刊期 2026-12-28 至 2027-01-03）。校对日期 2026-12-22。本轮只读核查，未改任何生产文件、未发布；`run.py` 与 registry dump 只在 scratch 副本 `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-proof-nl-fr-r3/` 运行，QC 裁图在该目录 `qc/` 子目录（非 f 前缀名）。

结论：整轮零问题。round 2 的 4 条确定问题 + 2 条 ambiguity 的 7 项裁定全部正确落地、旧文零残留、fix 未引入新问题；荷兰语冻结层、150 答案、事实、TO-FILL、机械门、版面几何、内部语义 grep 均无问题。

## 7 项裁定逐项核验（旧文零残留、新文在位、无新问题）

1. P1 顶行：`ELKE WEEK IN HET NEDERLANDS　CHAQUE SEMAINE　WEEK VAN 28 DECEMBER 2026 TOT EN MET 3 JANUARI 2027` 在位（text/SVG 各 1）；`PAR SEMAINE` 残留 0。zoom 裁图（`qc/p1-top.png`）目检：CHAQUE SEMAINE 与 WEEK 行之间间距清楚，无粘连/重叠；徽章行 `TEXTE EN NÉERLANDAIS　EXPLICATIONS EN FRANÇAIS — L'ÉDITION POUR LES LECTEURS FRANCOPHONES` 无 text-text 碰撞。
2. P7 栏头：`Gros plan sur la langue　Drie niveaus, drie gereedschappen　Trois niveaux, trois outils` 在位；独立行 `Langue` 只剩左题 `TAAL Langue` 一处，不再重复。
3. P2 四词框：`Oliebol : beignet rond, on fait la queue` 在位（跨行排版，卡面目检确认）；`Oliebol : sucre glace` 残留 0；与 P2 Note 及答案 20/130 的 `de oliebol beignet rond · de poedersuiker sucre glace` 一致。
4. knalerwten/trektouwtjes + 全年：P6 图表框 `F1: sterretjes en knalerwten (cierges magiques, pois fulminants)` 在位；P7 金句译文 `F1 seulement : cierges magiques, pois fulminants, tirettes, petites fontaines, toute l'année, dès 12 ans. (Pagina 6)` 在位（两行排版完整显示）；`cierges magiques, pétards`、`cierges, pétards, ficelles` 残留 0。
5. ABSTRACT：`sans feux d'artifice privés`、`les Pays-Bas changent d'année avec` 在位；`feux d'artifice à soi`、`passent l'année` 残留 0。框架句 `150 exercices à partir des thèmes de cette semaine` 保留，单行、无 ASCII 双引号、含刊名 VOL.10、目标语名、A2–B2、题数，事实限定未夸大。
6. P7 金句恢复：`Lundi 28 décembre : jour des finales du NK Allround & Sprint à Thialf, Heerenveen. (Pagina 4)`、`Commencer petit vaut mieux que promettre grand. (Pagina 5)`、`Un humoriste seul sur scène raconte des blagues sur l'année écoulée. (Pagina 3)` 均在位；旧缩略版残留 0。P7 全页 + 底部 zoom（`qc/p7-bottom.png`）目检：8 条金句条间距均匀，末条译文在 VOLGENDE WEEK 绿框上方、间距干净、无覆盖；`VOLGENDE WEEK　La semaine prochaine (VOL.11)` 标题单行未破行。
7. KIT added-Latin：本轮 freeze diff 实测 **450**（见下），与 KIT 记录一致，round 2 的 449/450 差 1 已消除。

## 四 SHA 复核（本轮自己复算，与声称/KIT 一致）

| 文件 | 大小 | SHA-256 |
|---|---|---|
| `2026-w53-nl-fr.text.md` | 53,217 B | `9dccf2e62dcb38346f482e2e9585c644632250450c5482a0aceb592e40ab889c` |
| `De-Lucerna-VOL10.pdf`（print） | 878,820 B | `33a5c6d1079a15de0dd73b9b2a7bff7ead7ec4d1350be24277b27dd0bffbab03` |
| `De-Lucerna-VOL10-web.pdf`（web） | 467,527 B | `a0b34635c8467930858bd9d247cce6af3c566cd4ca3d5f080844852c736d88f1` |
| `ABSTRACT.txt` | 657 B | `9689554778ec65b95d347f6cea6d471d137ed2f123937f0e049b59b4a216959e` |

## 机械门（本轮自己重跑，2026-12-22）

- freeze baseline：core-nl 8/8 SVG byte-identical，core integrity OK；RC=0。
- freeze diff：added CJK 共 9，全部 U+3000（P1 ×2、P2–P8 各 ×1），无新增 CJK 字母；**added Latin 450**（P1 36 / P2 43 / P3 31 / P4 32 / P5 40 / P6 42 / P7 47 / P8 179），与 KIT 一致。已通读 added/removed 全表：新增均为法语讲解/家具/答案注释及与法语合并的荷兰语词行，无中文或英文讲解残留；removed 为核心中文讲解层与合并碎片，未见荷兰语正文被删改（P1 荷兰语标语行由法语徽章家具替换，属既定例外）。matching（25–28、141–144）与 cloze/dialogue 题干荷兰语冻结未译。
- p8 compare：core 150 noted，edition 150 noted；`status: CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[137, 138]`；RC=0。P8 note-set equality 成立。
- registry（scratch 副本 `run.py` + dump，与 core 逐题比）：TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE；编号 1–150 连续；级别 A2 46 / B1 72 / B2 32；页分布 10/18/18/18/18/18/12/38；题型 Compléter les phrases 64、Choix unique 45、Texte à trous 13、Associer les mots 8、Faire des phrases 8、Vrai ou faux 7、Traduction 4、Écriture 1；keydiff 恰为 `[137, 138, 150]`（137/138 法语译文、150 写作注，既定例外），级别/页码与 core 零不一致；model 90 词。scratch 重跑的 8 张 SVG 与版目录 SVG 逐字节一致（构建可复现）。
- occlusion_audit：selftest OK；edition 0 flags；core 0 flags；NEW vs core 0；RC=0。
- boxtitle_check：25 titles，232 body lines，0 DEFECT，0 OBSERVE，0 marginal；RC=0。
- spill_sweep：26 boxes，68 candidates，0 SPILL，68 OBSERVE；RC=0。
- pdftotext：print 与 web 提取文本逐字节一致，各 53,873 B；两 PDF 均 8 页，1462.5×2025 pt；web 字体 Newsreader / UnifrakturMaguntia / Noto Serif+Sans CJK SC subsets 均 embedded、subset、ToUnicode yes。

## 文本与答案全量核查

- `.text.md` 全文 2003 行逐版精读并对照 8 版 cards：荷兰语正文/标题/题干/选项/图注与核心冻结一致（freeze diff 佐证），未发现拼写、重复词、截断句；法语讲解层全法语，语法/重音/性数未发现错误；各版 Note 注释词均真实出现在正文（P1 jaarwisseling/vuurwerkverbod/sterretjes/Nieuwjaarsduik、P2 oliebol/poedersuiker/carbidschieten/melkbus/loterij、P3 oudejaarsconference/cabaretier/podium/eindstand/laatste uur、P4 finale/titelverdediger/veldrijden/kwartfinale/uitverkocht、P5 Mol/saboteren/hint/voornemen/volhouden、P6 ontheffing/boete/bezuiniging/jaaroverzicht/kans）。
- 源行限定语保留：P2 单店油球价正文 `Bij één bakkerij kostte een oliebol dit jaar 1,50 euro; … Dat is één bakkerij, geen landelijke prijs.`，答案 23 注 `à cet endroit`；P6 NOS 正文 `volgens mediaberichten`，答案 91 注 `(selon la presse)`；carbid 市镇规则带市镇名（Zutphen / Hof van Twente / Terschelling），未写成全国统一。
- 150 答案逐题对题面/原文/图表复核（含计算：45 题 98−10=88、46 题 9 首、87 题 30+15=45），未发现答案键错误。137 译文 `Cette année, les Pays-Bas ne tirent pas leurs propres feux d'artifice.` 正确；138 `Les cierges magiques sont permis, les fusées non.` 正确；139/140 法语题干、荷兰语答案正确；150 模型作文 90 词，题干要求 80–100。
- 目录 Pag. 2–8 齐全且与各版内容/级别一致；金句 8 条荷兰语原文逐字摘自本期、来源 Pagina 1,1,2,3,4,5,6,5 齐全；VOL.10 ×11、VOL.11 ×5；级别徽章、跨版引用（pagina 1–8、P.3/P.4、Réponses page 8）一致。cloze（34–46 等）与 dialogue（145–149）题干完整在位。
- excerpt 与 KIT 所记 donor 逐字一致（`Dit jaar steekt Nederland zelf geen vuurwerk af. …`），exercises=150。

## `.text.md` 内部语义 grep

- standalone serif 0；standalone sans 1 处，为合法法语 `Sans feux d'artifice à nous`（P1 副题），非字体语义泄漏。
- hex 色值 0；字体名（Newsreader/Unifraktur/Noto Sans/Serif/CairoSVG/font-family）0；build-log/registry/FLOW OVERFLOW/HEAD TOO WIDE/scratch/proofread/SOP/lint 0；`saved,`/`exercises so far`/`TOTAL exercises`/`MODEL words` 0；flow tags（含 P*-col*）0；wrap 字面量 0。
- CJK letters 0；U+3000 在 `.text.md` 中 0（freeze 的 U+3000 在 SVG）。
- 重复行检查：重复均为正常家具/页脚/题型标签/照片出处及核心既定的 16/101 同题干（core 亦 3 处），未见 wrap 重复行类缺陷；round 2 的 `Langue` ×2 已消除。

## 看图（8 版 cards 逐版 + zoom 裁图）

- 8 版未见溢出、重叠、压页脚；图片与图注/出处相符，archiefbeeld 标注保留（P1 冰封运河、P2 面包师、P3 cabaret、P4 泥地 veldrijden 1987、P5 伦敦雪景、P6 Binnenhof 1934、P7 猫与 oliebollen、P8 钢笔 Unsplash CC0）；P8 答案区底部与页脚间距正常。
- P1 zoom（`qc/p1-top.png`）：顶行三段与日期/WEEK 行间距清楚、无粘连；徽章行无碰撞。
- P7 zoom（`qc/p7-band.png`、`qc/p7-bottom.png`）：栏头 `Gros plan sur la langue` 在位不挤；金句框底部无覆盖、条间距均匀、VOL.11 标题单行。
- P2 四词框、P6 VUURWERK 框卡面目检：`beignet rond`、`pois fulminants` 排版正常，无溢出。

## TO-FILL（8 处，与 KIT 清单逐字一致，未编造结果）

计数 T1×2、T2×2、T3、T4、T5、T6；位置 P1 T1/T2、P2 T3、P3 T4/T2、P4 T5/T6、P6 T1。到期信息正确：T1 1 Jan gemeenten/politie，T2 24 Dec 20:00 NPO 3FM，T3 31 Dec middernacht nederlandseloterij.nl，T4 31 Dec programmagids，T5 28 Dec schaatsen.nl，T6 30 Dec。

## 事实与日期星期（本轮新查）

- 日期星期用 `TZ=Europe/Amsterdam date -d` 新查：2026-12-24 Thursday、2026-12-28 Monday、2026-12-31 Thursday、2027-01-01 Friday、2027-01-02 Saturday、2027-01-03 Sunday、2027-01-04 Monday、2027-01-08 Friday，与版面全部一致（maandag 28 / donderdag 31 / vrijdag 1 / zaterdag 2 / zondag 3 / maandag 4 / vrijdag 8）。
- 烟花法：Wet veilige jaarwisseling 2026-08-01 生效，F2/F3/F4 私人禁买/持有/燃放，F1（sterretjes、knalerwten、trektouwtjes、kleine fonteintjes）全年、12 岁起，Eerste Kamer 2025-07-01 通过，市镇可给本地协会 ontheffing、部分市镇（如 Diemen）不给：https://www.diemen.nl/Onderwerpen/Nieuwspagina_s/Nieuws/Nieuwsberichten_per_maand/December/Vuurwerkvrije_jaarwisseling_2026_2027 、https://en.wikipedia.org/wiki/Fireworks_policy_in_the_Netherlands
- Staatsloterij Oudejaarstrekking：整票头奖 30M、半票 15M、200 辆电动 MINI、今年已 25 位百万富翁、31 Dec 午夜结果：https://www.nederlandseloterij.nl/nieuws/2026/staatsloterij-maakte-dit-jaar-al-25-spelers-miljonair
- Wie is de Mol? 第 27 季 2027-01-02 20:30 NPO 1、英格兰 London/Brighton/Cornwall、代号 0027、10 位候选人名单与版面一致、MolTalk 新主持 Geraldine Kemper / Quinty Misiedjan：https://www.ziggo.nl/entertainment/series/wie-is-de-mol/wie-is-de-mol-2027 、https://podcastluisteren.nl/artikelen/wie-is-de-mol-hints-en-podcasts
- 其余版面事实（双 oudejaarsconference、Top 2000 最后一小时与 Jolene 98→10、NK schaatsen/shorttrack、WK darts 128 人/18 名荷兰人/决赛 01-03 21:00、veldrijden kerstperiode、NOS Jaaroverzicht 停播带 `volgens mediaberichten` 限定、Rotterdam/Amsterdam 两秀、Nieuwjaarsduik、carbid 市镇规则、Dry January/IkPas 学生版、Serious Request）荷兰语冻结层与 core 一致，round 2 已逐簇 web 核过，本轮精读未发现与趋势文件 `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/trend-nl.md` 口径冲突之处，来源限定半句均保留。

本轮零问题、零 ambiguity，verdict FINAL。
