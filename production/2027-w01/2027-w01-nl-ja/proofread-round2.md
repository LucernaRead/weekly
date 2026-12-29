NOT FINAL — 2027-w01-nl-ja round 2 独立校对：1类缺陷（cards PNG 的 CJK↔Latin/数字交界字形重叠，D2）
问题1（P8 cards/p8-toets.png 答案区，多处）：49「フェイエノールト対PSV」対与P重叠、50「日曜日にGemert」に与G重叠、51「各部門3枠」門与3重叠、61「全国選手権もThialf」も与T重叠、64「決勝は1月3日」は与1重叠、89「月最大140ユーロ」大与1重叠、128「自己負担額は400ユーロ」は与4重叠、133「動詞は2番目」は与2重叠。原生像素裁图确认非缩放伪影。
证据对照：同处 print/web PDF（pdftoppm 渲染）交界干净（如50「に Gemert」）；SVG 坐标亦正确（50题 CJK run x=587.5、16字×13.5=803.5，Gemert x=806.8）。即缺陷在 cards PNG 渲染层（CJK 字宽大于排版 advance），不在正文/PDF。SOP §1 交付含8张整版PNG、brief §4/§6 要求逐版看图查D2，故不能 FINAL；须重渲 cards（或修 junction pad/字体度量）后复校该项。
其余全量核查零问题：
- 四SHA自算与派单/KIT一致：text 0e902ea79da248fc4e047677aae8c857f354a71edb8f423ef461798a3173b612/53513B；print 5bc3ae958c649636af9fa7746d4681e83c9eb526a0c8eebb6fc4e6596fbff16e/1068191B；web 54004c7680bfa019cdaa51f974d7942f53a19cf225d7d1227c2379d499c5d7f8/907105B；ABSTRACT a30ef1ebdd2284c981eb6e70e26f67dbae3bff0b55e1582d3005a2fdfbac1a10/654B。核心text 6de5e3af08aeb7beab07b16c9bf789f1cb7360fce7db798bd8f640a2ee41b7ee 一致。
- TO-FILL 9处（text/print/web 各9），按裁决设计内不阻塞；无答案依赖之。
- 全文P1-P8精读：荷语拼写/配合/标点无误；解説全日語、无他语残留，注词（wekker/voornemen/ster/kroon/boon/gracht/Mol/saboteren/minimumloon等）均真实见于正文；徽章配对（オランダ語テキスト・日本語解説）与页脚每页可见，VOL.11、目录页码/级别/跨版引用一致。
- 答案1-150逐题复核：编号连续；计算45=11、46=6,5、19歳10h=114,70（旧8,99×10=89,90）、范文81語（80-100内）均对；137/138日译、139/140荷译对；141-144配对对。
- 事实新查（不信KIT）：Serious Request 18.647.121（NPO 3FM官方页）；最低賃金15,29/13,38/11,47・75%・旧14,99、自己負担385→400、手当140、169为raming；salderen 2027-01-01終了・2030まで50%；交通費0,25遡及2026-01-01——搜索源均吻合。星期 date -d Europe/Amsterdam：2027-01-04 Mon、06 Wed、08 Fri、09 Sat、10 Sun、17/31 Sun，2026-12-24 Thu、27 Sun，均与正文一致。
- 机械门自跑：occlusion_audit 0 flags（selftest OK）；boxtitle 25题/341行 0 DEFECT/0 OBSERVE；p8 compare CLEAN 150/150 missing=[] extra=0 keydiff=[137,138]（日译题，预期）；freeze added CJK 2978（日語解説层）、added Latin 57串（CJK交界重排碎片）；pdftotext print=web 54284B逐字节同；双PDF 8页1462.5x2025pt；pdffonts仅CJK JP面（无SC/TC/KR）emb/sub/uni全yes。
- 8版看图：除问题1外无溢出/压页脚/截断；图注与图相符、出处CC0/公版行齐（运河/oliebollen/veldrijden/Londen/Binnenhof/poes/pen）；kinsoku无行首闭标点。
- ABSTRACT日語单行、无ASCII双引号，主题/150問/A2-B2/VOL.11齐，事实与正文一致。
结论：修复 cards PNG 交界重叠并复校后方可 FINAL；正文与双PDF本身未发现问题。未改任何文件（除本报告），未 git。
