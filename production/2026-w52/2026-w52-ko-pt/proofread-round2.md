NOT FINAL — 独立校对 round 2（2026-w52-ko-pt，VOL.9，目标 ko、读者 pt）

日期：2026-12-14。范围：SOP 全文 + 校对 brief 已读；本版 text.md 全文逐版精读并对照核心；150 题答案键与葡语注逐题复核（reg.json + P8 渲染）；cards p1–p8 逐版看图；机械门自跑（occlusion / boxtitle / spill / p8 compare / freeze diff / check_core / check_gloss / pdftotext / pdffonts / Hangul↔Latin 间隙扫）；日期 date -d；TO-FILL 与核心逐字比对；W51 ko 承诺 4 条核。版目录内复制的核心文档（ko-zh-cn.text.md、FIX-LOG.md、core proofread-round2/3）按 SYNC-LOG 注明非本版文件，未误判。只读，未改任何文件（除本报告），未 insert/commit/push，未碰 weekly-direct。

## 问题清单（5 条，须修后整轮重校）

1. **P8 几何重叠（occlusion TEXTX 1，目检确认真缺陷）**：F 节题干
   「141–144. Ligue a palavra ao significado」墨迹压进 H 栏范文行
   「가요대전을 봐요…」，occlusion_audit 报
   `1 flags {'TEXTX': 1}`，重叠 10.2×12.1px；裁图目检
   「significado」的 o 与「가요대전을」的 가 叠字。KIT 自述
   「occlusion 0 / TEXTX 0, no overlap」与实测不符。应缩短题干
   （如「Ligue a palavra ao sentido」）或折行，修后 occlusion 须为 0。
2. **P3 确认框时态/宾语错**：原文「Contamos o SBS Gayo Daejeon
   depois das duas noites.」核心为 공연 뒤에 전해요（演出后才报，
   将来）；Contamos 是现在时，且宾语丢了「两晚」。应为
   「Contaremos as duas noites do SBS Gayo Daejeon depois do
   espetáculo.」（ko-es Contaremos / ko-fr raconterons /
   ko-it Racconteremo 皆将来时。）
3. **Q32 注时态错**：「Dois grandes filmes estreiam a 16 de
   dezembro.」12 月 16 日在本期（12 月 21–27 日）之前已开映，
   核心 개봉한 영화；同串 Q40 已作「estrearam」。应改 estrearam。
4. **Q30/Q44 注缺 em**：「Prémios de Entretenimento da KBS: direto
   a 26 dez., 21h20.」/「연예대상=direto a 26 dez., 21h20 c」。
   생방송 词表义项为 em direto，注里裸 direto 语法不完整、与词表
   不一致。应作「em direto a 26 dez., 21h20」。
5. **Q90 注缺分母名词**：「7 a 12 anos: taxa de casos suspeitos de
   125,9/1.000, a mais alta.」의사환자 분율 须率+分母齐全；
   Q89/Q95/Q127 皆作「54,1/1.000 doentes em ambulatório」，
   Q90 独缺。应补「doentes em ambulatório」。

## 观察项裁定（接受，非阻塞）

- P6 横幅「Gripe: máximo em 7 anos」忠实核心 독감, 7년 만의 최다
  口径；P8 注 Q110/Q111 与 ABSTRACT 用精确口径「máximo desde o
  pico de jan. de 2020 / o valor mais alto desde o pico de janeiro
  de 2020」。两口径并存可接受。
- 作品原题韩语保留（«천천히 강렬하게»、«에밀리, 파리에 가다»、
  «기프트»）及配对题词头韩语保留：接受；人名地名已罗马化
  （An Yu-jin、Jisoo、Ha-eun、Gwangju、Seoul E-Land、
  Muju Deogyusan、Idail），葡语句中无未译韩语残留
  （팥죽→papa de feijão vermelho 等已译）。
- 汉江集市 오후 1시（13:00）P2/P3 与核心逐字一致，已知歧义非阻塞。

## 核过无误

- 缺陷类逐项：연휴 全程 fim de semana prolongado，feriado 仅
  공휴일 feriado oficial 一处；截止语义 Q15「fecha a 23 dez.」、
  마감 prazo final 正确；의사환자 분율 Q89/Q95/Q127 率+分母齐
  （Q90 见问题 5）；접종률 词表与 Q92/Q100 皆 taxa de vacinação；
  首次主持范围 Q74/Q112 皆 gala musical de fim de ano，An Yu-jin
  注保留 Gayo Daejeon + pelo quinto ano；词表义项（진행 apresentação
  do programa、생방송 em direto、열기 entusiasmo、공개 lançamento、
  당부 apelo urgente、챙기다 levar consigo、오래간만 depois de muito
  tempo、풍경 paisagem）正确且词皆见于正文（check_core gloss
  fails 0、P7 金句 8/8 逐字、orphan 0）；葡语数字格式 1.738 /
  1.000 / 54,1 / 68,4% / 21h20 / 1h00 da madrugada 正确（韩语
  核心数字与答案键原样）；同串映射一致（무대 palco、계획 plano 等，
  例外见问题 3/4）。
- 150 题编号连续，键逐题对题面/原文/图表复核无误（keydiff 仅
  137–139 葡语翻译键，Q140 葡语题干+韩语键）；算术
  1,738−441=1,297、1,188/1,738=68.4%、1,738>2×708、86≈1.83×47；
  范文去空格 158 字；级别分布与页码/目录/跨版引用无误。
- 日期 date -d 全对：2026-12-21 Mon … 12-22 Tue、12-24 Thu、
  12-25 Fri、12-26 Sat、12-27 Sun；12-09 Wed、12-11 Fri、
  12-12 Sat、12-18 Fri、12-31 Thu、2027-01-01 Fri。
- TO-FILL 7 处与核心逐字一致（2026-12-25×4、12-26、12-20、
  12-18 各 1），与 KIT 清单一致。
- 承诺兑现：SBS 가요대전（TO-FILL 待演出后）、圣诞、冬至皆覆盖；
  读者来信葡语披露「até ao fecho não chegaram cartas reais…passa
  para o VOL.10」在 P7。
- 徽章 P1「TEXTOS EM COREANO　EXPLICAÇÕES EM PORTUGUÊS — /
  A EDIÇÃO PARA LEITORES DE PORTUGUÊS」避蛾清晰；页脚每页
  「Lucerna　SEMANÁRIO COREANO VOL.9　TEXTO EM COREANO
  EXPLICAÇÕES EM PORTUGUÊS」+「Página {n} de 8」；P8 分隔
  「— PÁGINA {pg} —」。
- ABSTRACT 葡语单行、无 ASCII 双引号，含刊名/目标语/A2–B2/150 题
  与本期主题，流感口径精确（见观察项）。
- 机械门自跑：occlusion 1 TEXTX（问题 1，其余 0，selftest 六类
  全触发）；boxtitle 102 titles / 975 body lines，0 DEFECT /
  0 OBSERVE / 0 marginal；spill 52 boxes / 377 candidates，
  0 SPILL；p8 compare CLEAN，150 noted = 150 noted，missing=[],
  extra=0, uncertain=[], keydiff=[137,138,139]；freeze diff
  added Han 0、added CJK 59 全为葡语层引用韩字（P7 诊所/框架词、
  P8 作品名与配对词头）、added Latin 478；check_gloss 11 misses
  全为韩语题干保留 + -부터/-까지/-이래 附着误报；pdftotext
  print = web 逐字节一致，各 52,973 B（>0）；pdfinfo 双 8 页
  1462.5×2025 pt；pdffonts 双 KR 面（Noto Serif/Sans CJK KR +
  Newsreader + UnifrakturMaguntia），无 SC 面；Hangul↔Latin
  行内交界 101、gap<1 共 14，全为合法复合词（KBS홀、CL와、
  KBS의、광주FC、FC가、K리그，负间隙 ≤0.39pt），释义交界无吃空格；
  assets 与核心 diff -rq 一致（6 图 PD/CC0，出处印出）；cards
  p1–p8 逐版看图，除 P8 重叠外无溢出/压页脚/错图，P6 图表柱
  441/460/930/1,361/1,738 正确。KIT 本版、自校 round1 与实测
  基本一致（occlusion 自述除外，见问题 1）。

## 四 SHA 复核（与派单/KIT 一致，核心未改）

核心 core-ko：
- text cd5d874757e20fedde99efbab9fa42847d0923f518ef88490987cc37b962f1ef 39,888 B
- print 13fff154091eda55fbbd9ada58011da399c8a573bb76b862c12d28349d8db958 725,160 B
- web ac66fdc60cffc3306ece7fa757b86e25b67e755af794c26f333e48b7c02f68e6 1,494,217 B
- ABSTRACT 491789d0e15820131185c8e086c2ac6e005faadc0554f2aa454f3810d5565dd1 320 B

本版 2026-w52-ko-pt：
- text dfea5b9de6cce999db2cfd737b945facbeebd32ae5c89effca48273ef18d3f35 40,738 B
- print 3769889658f24fe0a953a7eb05dab457bac0cde94e76c3c0c9d88742e8bf93d1 598,759 B
- web 172b76b2133100355f9b1b6a2244654682d4a23d3c1e7dfbeb21e95449b59d63 1,203,501 B
- ABSTRACT c9bd70684f0f4dd706b4ce5fa410ceadb45c6365884a50186707d2564162a94e 541 B

Verdict: NOT FINAL — 上列 5 条修毕、重渲染后须从头再做一整轮
全量校对，零问题才可 FINAL。
