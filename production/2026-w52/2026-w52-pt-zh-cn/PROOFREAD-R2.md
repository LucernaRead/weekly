# PROOFREAD-R2 — 2026-w52-pt-zh-cn（独立校对，怀疑视角）

FINAL

完整一轮零问题。

## 范围与方法
- 先读 /home/hatch/workspace/weekly-direct/SOP.md、/home/hatch/workspace/weekly-git/AGENTS.md、通用 brief /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/brief-proofreader.md、本版 WEEKLY-KIT.md / SYNC-LOG.md / proofread-round1.md。
- 8 张 cards 逐张目检（p1-capa 至 p8-avaliacao）：无溢出、重叠、压页脚、豆腐块；栏头与核心一致（VIDA/CULTURA/ESPORTE/JOVENS/APROFUNDAMENTO/LÍNGUA/AVALIAÇÃO E RESPOSTAS）；徽章配对可见（P1 家具 + 每页页脚「正文葡萄牙语 讲解简体中文」）；盒标题/栏头右缘无贴边溢出；图片与图注相符、出处在位。
- 简体讲解层逐句对葡语核心：以 content12/34/56/7/8.py 与 core-pt 同名文件 diff 全量核对全部变更串（家具、译注、图注、E VOCÊ?、bridge、题型/指令标签、150 条答案 note），葡语正文/题干/key 冻结未动。shorten 删限定 sweep 通过：范围/分母/情态/总数/期限锚点均保留（预计奖金超过、约占、许多州、只在12月工作的临时工、400多项、占销量的44,6%、到2月为止、转会窗口到3月2日截止等期限含当日语义无误）；feriado prolongado=与周末连在一起的长周末、ano letivo=学校的学年度（P2+P5）、gratuito=免费入场（译注+Q31/Q37）、aposta simples=单注（最小注）R$ 6,00（Q5/Q148）均正确；时态标签（现在时/过去时/近将来时/将来虚拟式）与题干一致；读者层日期已转中文格式、葡语数字格式（44,6%、R$ 6,00、50.063.860分之1）与题干一致保留。
- 无 zh-cn 核心事实串版：哈尔滨/冰雪在正文源/text/ABSTRACT 中 grep 0（仅 proofread-round1.md 的自查说明提及）；无繁体残留（繁体候选字扫查仅命中简繁同形字）。
- 题量实测：content 源 ex/match_set 计数 150 题（A2 48 / B1 71 / B2 31），与 KIT 一致；编号连续，答案逐题对题干/key 复核无误。
- TO-FILL 2 原样保留（P4 洲际杯决赛结果、Liga 21/22/27 日结果）：text.md 2 处、pdftotext print 2 处，与核心一致，无题依赖之。
- ABSTRACT 单行简体、无 ASCII 双引号，含 VOL.9/150题/A2–B2 与本期真实主题，限定词（预计超过）保留。
- KIT 本版自有、计数实测一致（150 题分布、added CJK 2,717 与 freeze diff 复跑一致）。

## 机械门（自己复跑）
- occlusion_audit（/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/occlusion_audit.py /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-pt-zh-cn，不带 --selftest；工具内含阳性对照 selftest OK）：0 flags，RC=0。
- p8.py compare（core vs edition P8，--total 150）：CLEAN，noted 150/150 both，missing=[] extra=0 uncertain=[] keydiff=[]（note-set 相等）。
- freeze.py diff core→edition：RC=0，TOTAL added CJK 2,717（简体讲解层），与 KIT 一致。
- pdftotext print vs web：各 51,489 B，逐字节相同；web PDF 文字层在位。两 PDF 均 8 页。
- pdffonts：web/print 均为 Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC 子集，无 TC/JP/KR 面，SC 分层无错面；cards 目检 CJK↔Latin 交界无墨迹重叠/吃字。
- 日期 date -d（America/Sao_Paulo）核验：2026-12-21 周一、24 周四、25 周五、26 周六、27 周日、31 周四、2027-01-01 周五、01-04 周一、12-18 周五、12-16 周三、12-17 周四，与讲解层星期标注一致。

## 四 SHA 复核（自己复算，与派单/KIT 一致）
- text 2026-w52-pt-zh-cn.text.md — 51,378 B — 71cecb705e4f118345d7cf1f6b3c1cc45623103ab7b2f8a1b0863d9b48c0eaa0
- print A-Lucerna-VOL9.pdf — 1,183,858 B — 1b99a49651fff5a932da65e0c1220cb4bc22bbcdbcfb8c87ae1ff8ff8461107c（超 1MB 为 SC 字体子集，KIT 已记，不作缺陷）
- web 2026-w52-pt-zh-cn.web.pdf — 760,346 B — b72583c964d6f0058000dff712e4feb5ea05371454f2dbd1b1cf4a5bddc3224c
- ABSTRACT ABSTRACT.txt — 427 B — 43cf72f75cce9a932213a265ff71097b32c3daa9b2a0296bd325434dfa013e1a

## 结论
零问题。FINAL。未 insert/commit/push，未碰 weekly-direct；除本报告外未改任何文件。
