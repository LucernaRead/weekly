NOT FINAL

# W53 zh-tw-es 独立校对 round 2（繁體中文目标 × 西班牙语读者，VOL.10，2026-12-28–2027-01-03）

全量校对：8 版可见文本逐版精读、150 答案逐题复核、事实与日期星期新查来源、8 卡逐版看图（含 P1 报头 zoom、P7 VOL.11 预告行）、机械门自跑。发现 3 条问题（均为西班牙语讲解层），故 NOT FINAL。

## 问题清单

### 1. P1 讲解 + P8 第122题答案注：把「我最喜愛的歌曲」即場投票说成全部奖项投票
- 位置：P1 第二篇 Notas；P8 答案 122。
- 原文：「Hong Kong celebra los premios Ultimate Song Chart, votados en directo por el público.」／「122. C — Premios votados en directo.」
- 应为：只有「我最喜愛的歌曲」由现场观众即場投票，如「con My Favourite Song votada en directo por el público」。
- 证据：正文 P1「『我最喜愛的歌曲』由現場觀眾即場投票」、P5「最後五強在元旦夜由現場觀眾即場表決」；本版 P5 讲解与第66题答案注本身写对（「My Favourite Song se vota en directo」「Canción favorita votada en directo」），与上述两处自相矛盾。新查商台/媒体：最终结果 2027-01-01 晚由现场观众即場投票决定，指该歌曲奖。

### 2. P3 讲解：香港烟花句语法残缺且观赏位置被写成施放位置
- 位置：P3「兩座城市的煙火，兩種看法」Notas。
- 原文：「Hong Kong es en el puerto: 15 minutos desde 23 embarcaciones en total, gabarras con pontones, a lo largo de 1,3 km, desde ocho puntos recomendados en la orilla.」
- 应为：「El de Hong Kong es en el puerto: … con ocho puntos recomendados para mirarlo desde la orilla.」（或同等意思）
- 证据：「es en el puerto」缺表语名词（前句为「Taipei 101 es un espectáculo en la pared de la torre」）；正文「香港兩岸設八大推薦觀賞位置」是观赏位置，原文第二个「desde」使八个位置读作烟花施放处。新查 HKTB 2026-12-15 发布：15 分钟、逾 50,000 枚、躉船联同浮船共 23 艘、前后双层、横跨 1.3 km、两岸八个推荐观赏位置——数字无误，错在西语介词结构。

### 3. P7 金句讲解 + P8 第11/132/148题答案注：「請四天假」译成「四天假期」
- 位置：P7 本週金句「請四天假，可以連放十天」西语行；P8 答案 11、132、148。
- 原文：「Cuatro días libres hacen diez.」（四处同）
- 应为：「Pedir cuatro días de permiso hace diez días libres.」（或同等意思）
- 证据：正文 P2「請四天假，可以連放十天」「12月28日到31日請假」——四天是请的假（permiso），十天才是连放；「cuatro días libres」把请假天数说成放假天数，算式读不通。本版第25题答案注「cuatro días, diez libres」与 P2 讲解「Pide del 28 al 31 dic. y el descanso llega a diez días」写法正确，与上述四处不一致。

## Ambiguity（不替协调员裁决，附两边证据）

- A. P1/P4/P6 报头来源行以「，2026年」收尾（「本報訊　資料來源：…，2026年」），下接正文 P1「12月31日…」、P4「元旦連假…」、P6「2027年1月1日起…」。一面：字面是截断半句，P4 连读成「2026年元旦連假」（元旦连假在 2027 年）、P6 年份重复。另一面：这是核心冻结的 byline 家族格式，W52 zh-tw-es 三处同式（「資料來源：…，2026年」）且已出厂；freeze diff 证本版与核心逐字同位。是否改属核心层裁定，本轮不单独判。
- B. P6「2025年1月1日起依《最低工資法》改稱『最低工資』」及西语讲解同。法本身 2024-01-01 施行；2025-01-01 是依法订定的首个最低工资金额生效日，劳动部/媒体亦有「114年起由最低工資取代基本工資」的表述。两种读法并存。
- C. P5 五月天电影片长 106 分钟：官方预告/片商信息有 106 分与 105 分 45 秒两种标示，106 为取整，正文与题目（68/77/123）内部一致。
- D. P3「20場指標晚會」：不同整理口径有 20/21/23 場之别，属收录定义差异，未见与所引口径矛盾的证据。

## 四 SHA 复核（自算，与构建者自报及 KIT 一致）

- text `2026-w53-zh-tw-es.text.md` 52ca4b1766abf1319e7fffda33ced0fb426b190a6f760774874e2daa88a5e512，50,507 B ✓
- print `Lucerna-VOL10-zh-tw-es.pdf` c6c06c5f82c9c3dae8d57274c4f99522e8d653a33d673e9cddb04f486021af3a，1,198,033 B ✓
- web `Lucerna-VOL10-zh-tw-es-web.pdf` 5eb21bb7f0cdb6c7991702d646ea42d0a69ec700b60484726760b200cdf090ac，962,246 B ✓
- ABSTRACT `ABSTRACT.txt` 1a3cc1cf9d91f227763164443cc46afb01ffe321ada9b735199fd72da23f8f59，606 B ✓

## 各门结果（自跑）

- occlusion_audit svg：0 flags（阳性对照 fired）✓
- boxtitle_check：46 titles，0 DEFECT / 0 OBSERVE / 0 marginal ✓
- p8 compare（对 core-zh-tw）：CLEAN，150/150 noted，missing=[]，extra=0，keydiff=[] ✓
- freeze diff --strict-cjk：新增 CJK 恰 36 字，全为西/班/牙/語（8 页脚注+P1 副行西班牙語講解家具，KIT Exceptions 已裁定），无其他新增；繁體正文/matching/cloze 题干冻结逐字，未被译成西语 ✓
- pdftotext -layout print vs web：各 106,086 B，逐字节一致；两 PDF 均 8 页 1462.5×2025 pts ✓
- checks.py：PASS（8 金句各恰 2 次、SIMP_ONLY_HITS []、P4 时间轴点与 P6 长条几何精确）✓
- pdffonts：print 仅 NotoSerif/SansCJKtc，web 仅 LucernaNoto*TC 子集，无 SC/JP 面，全部 emb/sub/uni ✓；卡上错字形抽查无异面字形。
- kinsoku：按行分组扫描中文层无行首禁则标点/行末孤开括号/纯标点行（与核心同位）；西语讲解层无新断行问题。CJK↔Latin 交界无吃空格（SVG 节点扫描无黏连，卡上目检一致）。
- .text.md 内部语义 grep 全套 0（standalone serif/sans、hex 色值、字体名、build-log/registry、saved,/exercises so far/TOTAL exercises/MODEL words、flow tags 含 P*-col*、wrap 字面量重复行、SOP/proofread/lint/scratch）；cloze 题干（___ 共 62）、dialogue 题干（6）、金句来源 p.1–6（8 条）、TOC Página 1–8 齐全 ✓
- TO-FILL 24 与 KIT 清单逐字一致：P1×2、P2×2、P3×1 [2027-01-01]、P4×13（[2027-01-03] 周末比分 + [2026-12-27] W52 补报）、P5×6（[2027-01-01] 得奖 + [2027-01-03] 票房），与核心同页同日期，未预填 ✓
- excerpt 与 donor zh-tw-de frontmatter 逐字一致，exercises=150 ✓
- ABSTRACT：西语单行，框架「150 ejercicios hechos a partir de los temas de esta semana」，限定词保留（por encima de 30.000 NT$），千位分隔 30.000 正确 ✓
- 8 卡逐版看图：无溢出/重叠/压页脚；图与出处、图注相符（P2 日出资料照片、P3 约1920年维港旧照、P4 骑马篮球、P5/P8 笔记、P7 旧书）；P1 报头顶行/徽章/日期串 zoom 裁图无文字-文字碰撞；P7「La próxima semana (VOL.11)」预告行不断行 ✓
- 编号 1–150 连续，目录/跨版引用（詳見第2版、第3版到第5版）、页码 Página N de 8、级别徽章（A2/B1/B2）逐处核对无误；150 答案逐题对题面/原文/图表复核全对（含 999−360=639、13分14秒=794秒、30.900−29.500=1.400、30.900−20.008=10.892、106分=1时46分、12/28→1/22=25天、12/30→1/3=4天、12/31→1/3=3天、范文 136 字在 120–180 内）。
- 日期星期 `date -d` Asia/Taipei 全核：12/25 五、12/28 一、12/30 三、12/31 四、1/1 五、1/2 六、1/3 日、1/4 一、1/5 二、1/21 四、1/22 五、1/24 日、2/4 四、2/10 三、2/25 四、3/27 六，与正文一致。
- 事实新查来源（不信 KIT 自述）：台北101「一起點亮未來」360秒五章 A-Lin 音乐总顾问、市府晚会 19:00–01:00 卡司；HKTB 维港 15 分钟逾五万枚 23 艘 1.3 km 八观赏位、文化中心观景台舞台、会展倒数时钟、中环/尖沙咀光影；新北1314 20:27/13分14秒/逾2公里/市集16:00/双岸十大观赏点；北捷 42 小时、南京三民/臺北小巨蛋 00:00–06:00 免费、信义三阶段管制、市府转运站停搭、接驳专车；曙光 6:28 马西山/6:33 龙磐/6:39 台北/民用曙光早约24分/阿里山音乐会 5:30–7:30 祝山约7:05/三仙台八拱桥封桥；义大999/剑湖山888+600无人机/东港540 与各城卡司；WinterFest 铜锣湾至1/3、中环尖沙咀至1/5、22米树/40米精灵酒吧、跨年夜中环延长至1:30；TPBL 12/30、1/2、1/3 五场与 P. LEAGUE+ 同周末两场；叱咤 1/1 19:00 亚博、售罄、我最喜愛即場投票；五月天电影 12/31 上映、162场、第二部 2027-03-27、12/15 大巨蛋 3.1 万人、休团两年；学测 1/22–24、1/5 查试场、1/21 看试场、2/25 成绩；春節连假 2/4–10、台铁东部 1/4/西部与高铁 1/5 开卖；最低工資 29,500→30,900（+1,400，官方调幅 4.745%）、时薪 196→205、连11年、约261万劳工、劳保费率 12.5%→13%、投保第一级 30,900、历年月薪 2007/2016/2026/2027；台港 1/1 同日放假三天、拼假十天。来源限定半句逐处保留（「戰績排名以聯盟官方公告為準」「個別項目以公告狀態為準，未定案者不與已核定項目混寫」「首週票房有公布才寫」等）。
- 繁體正文无简体残留（SIMP_ONLY 专项空），简繁未互译渗入；西语讲解全西语（专名/拼音/场馆英文名除外），注释词均真实出现在正文；西语重音/性数/变位除上述 3 条外逐处核无误。

结论：NOT FINAL，3 条问题（如上，含 4 处 ambiguity 供协调员裁定）。未改任何文件、未发布；QC 裁图在 hidden_files/w53/scratch-proof-zh-tw-es/qc/。
