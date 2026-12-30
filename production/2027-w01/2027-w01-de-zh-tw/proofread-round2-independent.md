FINAL — 2027-w01-de-zh-tw 独立校对 round2：整轮零问题（TO-FILL 18 为设计内，不阻塞）。
四 SHA 自算复核与派单/KIT 一致：text ea86f99e…f009a/44,488B；print 9ed1cbed…20b17/875,784B；web 6296284b…95119/624,691B；ABSTRACT 637e0f14…fc2a/429B。核心 de text 1da8cb8e…0b90 亦符。

## 全量精读
- 逐版读 .text.md 全文并与 core-de 逐行 diff：德语核心层（正文/标题/题面/图表/范文）未改，差异仅讲解层与家具；无德语讲解残留（HINWEIS/ERKLÄRUNGEN AUF DEUTSCH/Antworten auf Seite 8/public domain/Foto: 均无）。
- 讲解层全繁体台湾用法：譯註、計畫、滑手機、賽程表、十六強、受詞、第二虛擬式等；简体专有字探针 text/ABSTRACT 均 {}，大陆词汇探针（视频/网络/软件/信息/质量等）零命中；词条（P1 词表、P3 FESTWÖRTER、P5 JUGENDWÖRTER、P7 工具箱）逐条带繁体释义，注释词均见于正文。
- P6 图表重点复核：DER SCHULSTART 图表标签为德语原文 8 Länder/2 Länder/5 Länder/1 Land（左右双标），无 8個邦/5個邦 误改；8+2+5+1=16 与正文、题 83–85 一致。
- 日期星期 date -d（Europe/Berlin）核：2027-01-04 Mon…01-10 Sun、01-11 Mon、01-13 Wed，与印刷一致；目录/跨版引用/页码/级别徽章（A2 69/B1 68/B2 13）无误；MUSTER 范文实数 100 词。
- ABSTRACT：繁体单行、无 ASCII 双引号，含刊名 VOL.11、A2–B2、150 题与本期真实话题，无套模板事实。

## 答案逐题复核
- reg.json 与核心 reg n/page/level/key 150/150 逐项相同，编号 1–150 连续，分版 {1:10,2:18,3:18,4:18,5:18,6:18,7:12,8:38}；102 条答案註解带繁体中文。
- 验算：16−3=13、8+2+5+1=16、66.80−63=3.80、1–31 日=31 天、14 天、55/44/41%、31−29=2 分、比较级/被动/ob/第二虛擬式/可分动词键均对题面与原文；无答案依赖 TO-FILL 值。
- TO-FILL：text.md/print/web 各 18 处，与 KIT 12 项清单 1:1（含 P7 第12项繁体句内标记），设计内保留。

## 机械门（独立重跑）
- occlusion_audit svg：selftest OK，0 flags；boxtitle_check 版目录：30 titles/301 body，0 DEFECT/0 OBSERVE/0 marginal。
- p8 compare（core vs edition，total 150）：CLEAN，150/150 noted，missing=[] extra=0 uncertain=[] keydiff=[]。
- freeze diff core→edition rc=0：added CJK 2,091（繁体讲解层），added Latin 235 为 CJK 边界切分的德语词头/数字/家具，无新增德语核心文本。
- pdftotext print/web 各 45,157B 且 cmp 逐字节一致；两 PDF 均 8 页 1462.5×2025pt，文字层非空。
- pdffonts print/web：CJK 仅 Noto Sans/Serif CJK TC（tc/TC）面，无 SC/JP/KR；拉丁 Newsreader + UnifrakturMaguntia，均 embedded subset。

## 八版看图
- cards p1–p8 逐版目检：无溢出/重叠/压页脚，繁体字形正确（週報/講解/譯註/練習），刊头配对徽章与每页页脚「正文德語　講解繁體中文 第N版／共8版」齐全。
- 图片与图注相符：P1 星歌者、P3 布蘭登堡門煙火、P4 1907 特隆赫姆跳台、P7 國會圖書館大閱覽室、P8 靶上飛鏢；出处繁体标注（照片：…公共領域/CC0）与 CREDITS.md 一致。

结论：FINAL，问题数 0。未改文件（除本报告）、未发布、未 git。
