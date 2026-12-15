# PROOFREAD-R2 — 2026-w52-de-nl 独立校对

**Verdict: FINAL**（完整一轮零问题）

独立校对员（新派、怀疑视角、只读），在渲染成品（8 cards + print/web PDF）上核；对照核心
`/home/hatch/workspace/weekly-git/production/2026-w52/core-de/`（WEEKLY-KIT.md）逐句核荷语讲解层。

## 四 SHA 复算（与派单/KIT 一致）
- text 44,421 B `307619f184e248071481d4216ec3cfa61df2bfaa1179554e743a722f6dc81979`
- print 602,268 B `4aa2f62925af043e9c5c55a34d00c0fe52b66a8f7f8f200fc3947536006a2d97`
- web q80 313,117 B `4cb8d0bc41b2802fef68b4e808886ce7ce7ee130f64dc2171de962c0826a6e6f`
- ABSTRACT 419 B `844cc682bec2bc262374242afef42d5b5235076f6518f22875ff9ab21c35ce15`

## 机械门（自跑）
- occlusion_audit（--core 对照）：selftest OK，0 flags，NEW vs core 0。
- boxtitle_check：28 titles / 234 body lines，0 DEFECT / 0 OBSERVE。
- spill_sweep：32 boxes，0 SPILL（86 OBSERVE 逐类裁定为邻栏/栏头，非溢出）。
- p8 compare：CLEAN，150/150 noted both，missing=[] extra=0 uncertain=[] **keydiff=[]**，P8 note-set 与核心相等。
- freeze diff：rc=0；新增 CJK 仅 5× U+3000 家具分隔符；新增 254 Latin 串全为讲解层/家具，删除串全为德语讲解/家具。
- pdftotext print = web 逐字节相同（45,486 B），TO-FILL 10 处。
- 右缘 ink 实测（PIL Newsreader 精确字号）：荷语盒标题/栏头/指令行最大右缘 1862.6px（版心右缘 1862，容差内，右对齐行）；无越界。

## 内容核查
- 德语正文冻结逐字照核心：core↔edition text.md 全量 diff 仅讲解层/家具差异；文章、题面/选项、答案+注释、MUSTER、图注、盒标题/条目、图表标签、P7 课文/诊所错对句、预告均未动。P3 Sternsinger「Die Zahlen 20 und 27 stehen für das neue Jahr 2027」照核心；P1 Adventskranz 图注照核心，渲染图三紫一粉四火焰全可见、与图注相符。
- 荷语讲解层逐句对核心：gloss/词表/toolbox/clinic/金句/And-you/指令/家具全核，无误译、自相矛盾或残留德语讲解（HINWEIS/Antworten auf/Ergänzen Sie 等扫查零命中）。
  - 缩写重写未丢限定：范围/分母/情态/总数/期限锚点均保留（89 mensen、gemiddeld 4,60 euro、Meer hierover op pagina 1 en pagina 7 等）。
  - 期限语义：「Pauze tot de herstart op 8 januari」以 herstart 事件为锚，无裸 tot 含当日歧义，与核心 8. Januar 2027 复赛一致。
  - Euro 双限定保留：「Na een getal krijgt Euro geen -s: ein Euro, fünf Euro. Maar: die Euros in spreektaal.」Pfand 范围保留 beker（geld dat je voor de beker terugkrijgt）。
  - geheim = niemand mag het weten（情态 mag 对 darf，未改成谁投了什么）。
  - Grundform 两处均 grondvorm（原形，非 vergrotende trap 本身；P4 指令 Vul de vergrotende trap in (de grondvorm staat tussen haakjes) 正确）。
  - 人称一致：And-you 全 u/uw + Schrijft u；gloss 通称 je；指令裸祈使（Vul/Lees/Kies/Beslis/Orden/Koppel/Herschrijf）各单元内一致。
  - 数字格式按荷语：14.00 uur、4,60 euro、8 januari、pagina's、datums；时态无误（defer zullen … verschijnen）。
- 150 题：reg.json 实测 by page 10/18/18/18/18/18/12/38、A2 69/B1 68/B2 13、类型 Invuloefening 55/Meerkeuze 52/Zinnen bouwen 13/Woorden koppelen 12/Juist of onjuist 8/Dialoog 5/Herschrijven 4/Schrijven 1，与 KIT 本版自有计数一致；编号 1–150 连续，page/level/key/note 与核心 150/150 零差异；答案逐题对题面/原文复核无误（36,5+33,8+29,7=100；14,60−13,90=70 Cent 等）。
- TO-FILL 10（1–10 各一次，text.md 与 pdftotext 均 10），与核心 KIT §5 一一对应，未编造结果。
- ABSTRACT：荷语、单行、无 ASCII 双引号，含真实主题、A2–B2、150 oefeningen。
- text.md 盒标题齐全（与核心同集）；栏头与核心栏内容对应（LEBEN Heiligabend/Reise/Ferien、KULTUR Märkte/Märchenfilm/Sternsinger、SPORT Winterpause/Handball/Vierschanze、JUGEND Ragebait/Charts/Darts、VERTIEFUNG Anpassungskrise/Haushalt/Sachsen-Anhalt、SPRACHE Sätze der Woche/Fehlerklinik、P8 ÜBUNGEN & ANTWORTEN）。
- 日期星期 date -d（Europe/Berlin）复核：21 Dec Mon、23 Dec Wed、24 Dec Thu、27 Dec Sun、29 Dec Tue、31 Dec Thu、1 Jan Fri、8 Jan Fri，与印面一致。
- 8 cards 逐版目检：无溢出/重叠/压页脚；图片与出处、图注相符。

结论：完整一轮零问题，FINAL。未 insert/commit/push，未碰 weekly-direct。
