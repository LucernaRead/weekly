FINAL — 2026-w53-fr-en VOL.10 独立校对（round 2）：整轮零问题。

## 四 SHA 复核（与派单/KIT 一致，全部对上）
- text 2026-w53-fr-en.text.md 47,158 B sha256 3d0a0699fd785167aa86cfb874c9e86389436dd6f3a5e3a07981113467997ee3 ✓
- print La-Lucerna-VOL10-fr-en.pdf 570,258 B sha256 20b215e9b6d150f5cf33cead13ba1a37aebf86c1b61081f4825566a4a83175f1 ✓
- web La-Lucerna-VOL10-fr-en.web.pdf 317,294 B sha256 a5e63cae04c91d68316f38af2cc23274e85152a4536041f8d6aa50c8f693cc4f ✓
- ABSTRACT.txt 312 B sha256 2862ddf2c42e514eb0d42e1d09ea8deb2ec441c8274a688d6c19c3fe7c41ecb7 ✓
- core-fr 四 SHA 亦复算，与 core KIT 一致（text d1243f2e…、print 6092964d…、web f9138649…、ABSTRACT a212249a…）。

## 逐项清单
- 全文精读：text.md 8 版逐版读完（法语正文拼写/重音/性数/变位/标点无误，与冻结 core 一致；讲解层全英语，无残留法语讲解——残留法语均为 core 层正文/题面/图注/配对选项/双语栏名）。expl.py 309 键与 core 键集相等，20 个未改值逐一核过（空注记、法语 reformulation 题干 stem_e1–e5、箭头注记、专名），均为设计保留。
- 冻结差分（自跑 freeze.py diff core→edition）：added CJK 26 字，全部 U+3000 全角分隔符，无 CJK 字形新增；added 串为英语讲解层，removed 串为法语讲解层。content12/34/56/7/8.py、bslib4.py、run.py、dump_reg.py 与 core 逐字节一致（cmp SAME）；svglib.py 仅 _D5_READER cjk→latin，render.py 仅 print PDF 文件名。
- P8 note-set（自跑 p8.py compare --total 150）：CLEAN，core 与 edition 均 noted 121/150，missing=[]、extra=0、uncertain=[]，keydiff=[150]（仅写作题标签英译）。121/150 为 core PRINT_NOTES 设计，两边集合相等。
- 150 题逐题复核：1–150 题面/原文/图表逐题对答案键复核（日期、时刻、百分比、比较级性数、ne…jamais、futur proche、si+conditionnel、il est prévu que+indicatif、配对 a–e、对话 145–149、写作 150 模型 86 词在 80–100 内），编号连续无缺重，级别徽章与目录/跨版引用（page 2–8）无误，答案键与 core 一致。
- 日期星期：TZ='Europe/Paris' date -d 复核 2026-12-28 周一 … 12-31 周四、2027-01-01 周五、01-02 周六、01-03 周日、01-04 周一、01-06 周三、01-15 周五、01-28 周四、02-01 周一、02-02 周二、04-18 周日、05-02 周日，与印出英法日期全部相符。
- 几何门（自跑）：occlusion_audit.py 0 flags（selftest 六类阳性对照 fired）；boxtitle_check 38 titles / 284 body lines，0 DEFECT / 0 OBSERVE / 0 marginal。8 张 cards 逐版目检：无溢出、重叠、压页脚、豆腐块；图片与图注相符，出处齐全。
- 徽章/家具：P1 报头下 TEXT IN FRENCH / EXPLANATIONS IN ENGLISH — THE EDITION FOR ENGLISH-SPEAKING READERS 可见，每页页脚同配对 + Page N of 8；Serre Chevalier 图注保留「Domaine public, via Wikimedia Commons」PD 署名（P2）。
- ABSTRACT：英语单行、无 ASCII 双引号，含刊名语种/150 题/A2–B2/日期，事实取本期内容。
- gloss 文章级：g1–g6 及各版词表逐项对正文，注释词均真实出现在正文（Saint-Sylvestre、bouchon、essai、petit poucet、barème、en vigueur 等逐词计数核过），英译与 core 法语释义同义（如 un feu d'artifice: lights in the sky、une retraite: after working life）。
- TO-FILL：14 处标记照 core 原样印出（text.md 14、pdftotext print 14），与 core KIT 11 项清单一致，无一预写、无一丢失；P6 时间线 Budget promulgation 英译标签下标记保留。
- 事实区分保持：46% 意向（CSA，envisagent）与约 12% 实际参与（2024，parmi les buveurs）全程区分（P1/P2/题 5/9/30/94 注记均作 considering / not yet done）。
- 对外无内部语义：正文无 SOP/proofread/语言代码/仓库链接等内部标记（TO-FILL 为既定印出标记，照 core）；读者园地示例明确标注为编辑部示例、非读者来信，承诺 VOL.11 兑现。
- PDF：print/web 均 8 页 1462.5×2025 pt；pdftotext print 与 web 逐字节一致（47,773 B）；web pdffonts 字体子集嵌入（Newsreader/UnifrakturMaguntia/CJK 分隔符面/DejaVu），文字层正常。

## 问题清单
零问题。无 ambiguity 需裁决（P8 121/150 note-set、配对选项与图注保留法语 core 层，均为 core 设计且两边一致，已在上核明）。
