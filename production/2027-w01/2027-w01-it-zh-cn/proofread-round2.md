FINAL — 独立校对 round 2 整轮零问题（TO-FILL 8 处设计内，不阻塞）

# Proofread round 2 (independent) — 2027-w01 it-zh-cn (VOL.11)

范围：SOP + brief-proofreader 全文、KIT、round1 自校、trend-it、W53 承诺清单；
text.md 全文精读、8 版 cards 逐版看图、150 题逐题复核、机械门自跑。
未改任何构建文件、未发布、未 git；仅写本报告。

## 四 SHA 复算（与 KIT/派单一致）
- text 50,327 B 27ec16c11ef4c4be48369b6ea60c5c814eccc57c0b972565cfa0e9d40031ca30
- print 700,999 B e2e5e5898a747f5f0272da3d5bcd465123fedda9cdf4a95d13931fdac2411783
- web 814,282 B f12533baeae948a08b5fbb08c1d2f51a9e05ee9228c9fa09999f0cae60752996
- ABSTRACT 414 B fa50aa5e40b8603bc2e6f9ed95a9028f32e39dd9407659e917273773756b1979
- 核心 it text 复算 575fa8f7…266b，与派单一致，核心未动。

## 文本与讲解层
- 意大利语核心层与核心一致（freeze diff 见下）；拼写/重音/性数/变位/标点全读无误，P7 易错点与 P8 137–140 的故意错例均当页改正。
- 讲解层全简体中文原生：报头徽章「意大利语正文　简体中文讲解」、每版页脚「正文意大利语　讲解简体中文　第N版／共8版」、译注/词表逐词带中文释义（含 il super-G 超级大回转）、题型标签、图注出处、E TU? 指示、P7 Nota/易错点/金句释义、图表标签、150 条答案简析；注释词均真实出现在同版正文。
- 意大利语讲解残留 grep（Nota —/SPIEGAZIONI/Le risposte sono/dominiopubblico/Foto:/Completa con/Leggi la pagina/Testo modello/Livello:/Pagina ）全 0；繁体专用字抽查 0，未参 zh-tw、无简繁转换痕迹。
- ABSTRACT 单行简体中文、无 ASCII 双引号，含刊名/意大利语/A2–B2/150 题与本期真实主题（主显节、打折季、意甲、圣雷莫、预算法案）。

## 答案与数字（150/150 复核）
- 编号 1–150 连续，目录/跨版引用/页码/级别徽章一致；范文复数 89 词（80–100）。
- 算术：IRPEF 节省 0/250/500（50.000 以上部分 10%）、妈妈奖金 100×12=1.200、500+1.200=1.700、500−250=250、打七折 70/打五折 50、18 场意甲（10+8）全对。
- 语法键（现在时/将来时/条件式/虚拟式/比较级）、配对 25–28/52–55/141–144、排序、判断对错、找错误、对话全对；无答案依赖 TO-FILL。

## 事实、日期、承诺
- date -d Europe/Rome：1月2日周六、4周一、5周二、6周三、7周四、8周五、9周六、10周日、13周三、2月16–20日、12月22日、2月28日/3月1日/3月5日与印出星期全合。
- 新查来源抽核：乌尔巴尼亚第30届 Befana 节 1月5–6日、市长1月5日10时交钥匙（italia.it）；打折季1月5日、瓦莱达奥斯塔1月2日（Confcommercio）；圣雷莫2027年2月16–20日、De Martino 首次主持兼艺术总监、25 位 Campioni（含 Primogenito/Santamarea 并列）——均与印出一致。其余事实与核心round3 独立校对（FINAL）及 trend-it 一致，核心层未改。
- W53 承诺 it：Epifania/打折季/Lotteria/意甲均正面报道（结果 TO-FILL）；真实来信无、P7 印编辑示例并披露、顺延 VOL.12，未编造。
- TO-FILL：text/print/web 各 8 处，与 KIT 6 组清单一致（彩票中奖、票房、意甲/滑雪/排球结果、预算法案参议院终投与公报日期），设计内不阻塞。

## 图与机械门（自跑）
- 8 cards 逐版看图：无溢出/重叠/压页脚/豆腐块；7 图图注与图相符、老照片标明老照片、出处 PD/CC0 齐（Duomo CC0、Trieste PD、Pinelli CC0、Sailer/Mina/Manzoni/Vermeer PD）；CJK↔Latin 交界无吃字重叠。
- occlusion_audit svg：selftest OK，0 flags。boxtitle_check：28 titles、331 body lines、0 DEFECT/0 OBSERVE。spill_sweep：29 boxes、0 SPILL。
- p8 compare --target it --total 150：CLEAN，150/150，missing=[]、extra=0、uncertain=[]、keydiff=[]。
- freeze diff core→edition：added CJK 3,166 = 简体讲解层；added Latin 345为 CJK 边界切分的词条/数字/家具碎片，无新意大利语核心文本。
- pdftotext -layout print vs web 逐字节一致（各 108,691 B，cmp identical）；两 PDF 均 8 页 1462.5×2025 pt；pdffonts 仅 Newsreader/UnifrakturMaguntia+ Noto Sans/Serif CJK SC 子集，无 TC/JP/KR 面。
