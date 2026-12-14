FINAL — 2026-w52-it-fr 独立校对 round 2，整轮零问题。

校对员：独立校对（fresh 怀疑视角），2026-12-14。对象：
/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-it-fr/
（Italian target × French reader，VOL.9，2026-12-21–27）。
先读 SOP 全文（/home/hatch/workspace/weekly-direct/SOP.md）、通用校对
brief、本版 WEEKLY-KIT.md + proofread-round1.md（构建者自校）+
SYNC-LOG.md、trend-it.md、w51-promises.md 意语条目。只校对，未改
任何文件（本报告除外），未做 insert/commit/push。机械门输出存
hidden_files/w52/scratch-proof-it-fr-r2/。

## 四 SHA 复算（开工与 KIT、派单三方全符）

核心 core-it（FINAL round3）：
- text 47,151 B ea4a36942ae634ad2b442d0d15a8a26e2c95fb589307e03daf3531b82a97332b
- print 428,296 B 83c8c4cae54be971976a5b1046be33df8517908ad6e1e517acbc2e14ff1440c4
- web 358,207 B 59f8a14f653346fd7db5ae845ee3247192fb099557a2f8818fde989a9be2d32f
- ABSTRACT 263 B 1e8f85c09390575be82e24333fce366715d6af0dec6cf3f1f0833a2de79aed07

本版：
- text 48,233 B 167b3dfba055240192cea4108cc6db48d27fe82c748c5262c43a581ea7c177c0
- print 434,759 B d49d502c5ce3d58fa08fa32a70b1a620d9563a604aad1feeb13112002a7cf345
- web 364,688 B b814386116ea45229c65f2d20ddc97da19a20c95b16c0f7d9994d28abc3f0aa0
- ABSTRACT 288 B 0c280c046fb41d0ce534b8f62c7c8087a6f2441de0e2f5b7d4f1388fcc8d9a22

## 逐项结果

1. 意语核心冻结：text.md 与核心逐行 diff 全量审完（715 行增删，
   全部为讲解层/家具/指令/答案注释的法语替换与双语标题增行）；
   文章、标题、题面、选项、配对定义、词表、图注、范文、TO-FILL
   句均未改。freeze.py baseline（core-it，scratch 副本跑）8/8 SVG
   逐字节一致，核心 SVG 前后哈希不变；freeze.py diff：added CJK
   44 字全部为 U+3000 家具分隔符（逐页 8/5/5/6/5/4/7/4），added
   Latin strings 378，removed 串逐项裁定均为讲解层。无核心正文
   被改证据。
2. 讲解层全法语：家具双语标题、页脚（HEBDOMADAIRE ITALIEN
   VOL.9 / TEXTE EN ITALIEN / EXPLICATIONS EN FRANÇAIS / Page N
   sur 8）、Note 注释、题型指令（Complète / Lis…choisis /
   Associe les mots à leur définition / Mets les mots dans le bon
   ordre / Forme des phrases / Vrai ou faux / Corrige / Écrire）、
   P6 印刷说明、P7 错误诊所与金句讲解、读者来信披露、E TU 指令
   句、P8 答案注释——逐条读过，法语原生，无残留他语讲解。
   保留意语逐条裁定（均非讲解残留）：
   - 动词形式类答案注释的意语例句（16–20、40–43、63、64、76–79、
     101–103、105–107、110 等，如 «scegliere: noi scegliamo il
     panettone»）：W51 先例，例句本身即教学内容，接受。
   - 组句类答案的意语句子（44–46、133–136）+ 法语结构说明：同上。
   - 法语注释中月份保留意语形（dicembre/gennaio/febbraio，与印刷
     核心日期一致）：W51 it-fr 先例，接受。
   - P7 金句讲解尾 «(Pagina N)» ×8：it 家族系统性保留的交叉引用
     标签（W51 it-fr 同样保留；本週 it-de/en/nl 保留 11 处含
     IN BREVE，it-fr 已把 IN BREVE 三处译为 (page N)），非漏译
     讲解，接受并记录。
   - Note 词表行（P2–P6，如 «Note — la Vigilia · gli avanzi · …»）：
     意语生词清单本身，无讲解句，词均真实出现在正文（逐词核过：
     Vigilia/avanzi/potere d'acquisto/tregua/irrinunciabile、
     botteghino/presenze/a pari merito/figurante/prenotazione、
     imbattuta/manche/in notturna/pausa/derby、tormentone/
     classifica/in assoluto/taglia/in anticipo、esercizio
     provvisorio/seduta notturna/seconda lettura/copertura/a rate），
     接受。
   - 图注与出处意语（SOP §6 目标语图说）、E TU 意语提问句（指令句
     法语）、范文意语：核心层，接受。
3. TO-FILL：text.md 11 处、8 SVG 合计 11 处，与核心 11 处位置/
   措辞逐一对应（Supercoppa 结果 P1、Dunesday bilancio P1+P3×2、
   Serie A 周一/16 轮 P4、Alta Badia/3Tre P4、Ballando P5、
   manovra 票数 P6、积分榜注 P4），原样保留、无预填。
4. 答案 150 逐题：编号 1–150 连续（脚本核验 list==1..150），
   按页 10/18/18/18/18/18/12/38，级别徽章与核心一致；逐题对
   题面/正文/图表复核全对，含图表算术（85: 39−34=5；86:
   34+34=68）、比较级（56 più/57 meno/58 più bella/59 meglio）、
   虚拟式（93–96、105–108）、条件式（109–112）、范文实测 95 词
   （与标注一致）。p8.py extract noted set 150/150；p8.py compare
   vs 核心 P8：CLEAN，missing=[] extra=[] keydiff=[]（note-set
   与核心相等，印刷键逐题相同）。
5. 几何门：occlusion_audit.py svg --core（自检 6 类阳性全触发、
   阴性对照静默）0 flags，NEW vs core 0；boxtitle_check.py 24
   titles / 203 body lines，0 DEFECT / 0 OBSERVE / 0 marginal；
   spill_sweep.py 29 boxes / 77 candidates，0 SPILL（77 OBSERVE
   均为邻栏/标题类，逐条看过无真溢出）。
6. 8 卡逐张目检（p1-prima … p8-valutazione，1950×2700）：无溢出、
   重叠、压页脚、截断；图片与意语图注相符（San Siro 五十年代
   明信片、panettone、Mina 1960、Stadio Olimpico、concerto CC0、
   Manzoni、Vermeer，出处均印，CREDITS.md 与核心相同，PD/CC0）；
   P6 积分条形图与数值成比例；P8 答案区四栏收在页脚上方，末行
   （150）不溢出。目录/跨版引用（Pag.2–8、page 3/4/6、voir
   page 1）与实际版面一致。
7. 日期星期：TZ=Europe/Rome date -d 全扫——12-21 周一 … 12-27
   周日、12-31 周四、2027-01-02 周六、01-06 周三、01-07 周四、
   01-08 周五，及正文内 12-03/07/08/09/11/13/14/16/17/18/19/20、
   2027-02-16/20，印刷星期全对；文中两处错误星期（lunedì 22、
   sabato 25）为 P7/P8 改错题题面，紧邻更正句正确。事实与
   trend-it.md 及核心 FINAL 一致，法语层未引入核心外事实。
8. ABSTRACT：法语单行（1 个换行符结尾）、无 ASCII 双引号，含
   刊名 La Lucerna、目标语 italien、真实主题（Supercoppa
   Inter–Lazio、panettone/pandoro、Noël/Santo Stefano、cinéma
   du 25 décembre、ski en nocturne、loi de finances）、8 pages、
   A2–B2、150 exercices。
9. PDF：print/web 均 8 页、1462.5×2025 pt；pdftotext plain
   49,385 B 逐字节相同，-layout 105,459 B 逐字节相同；web
   pdffonts 嵌入子集 Newsreader + UnifrakturMaguntia + Noto
   Sans/Serif CJK SC（U+3000/符号），文字层真实。
10. 承诺兑现（W51 it 5 项，继承核心）：Dunesday bilancio 以
    TO-FILL 在 P1/P3 占位待填；Natale 25 + Santo Stefano 26 全版
    覆盖；Capodanno 31 预告（P2/P7）；Serie A 一月重启预告
    （P1/P4/P7）；读者来信为编辑示例+法语披露、最佳写作承诺
    顺延 VOL.10（P7，E TU 同步）。无编造来信。

## 发现

零问题。上述保留意语各项均已逐条裁定为先例/核心层，不构成
讲解层残留。

## 裁决

FINAL。整轮全量校对零问题，可进入发布流程（TO-FILL 11 处按
核心清单在印刷前回填，回填后须按 SOP 重校受影响版面）。
