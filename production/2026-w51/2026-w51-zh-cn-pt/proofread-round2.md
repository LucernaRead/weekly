# Proofread — round 2 (independent) — 2026-w51-zh-cn-pt

独立校对员 round-2，2026-12-08。SOP §8 全量一轮，从头重做；不信 builder 自校与 FIX2-LOG 结论，逐项独立复核。只报告，不修版。

## 核对的 SHA（4/4 相符，核对后才开工）

| 文件 | 字节 | SHA-256 | 核对 |
|---|---|---|---|
| `2026-w51-zh-cn-pt.text.md` | 48,147 | `b1d4ae4783441b0329a1d03a25aa7cadf0ae1d96ba784a4c7d741de17b74b8a8` | ✓ |
| `Lucerna-VOL8.pdf`（print） | 21,621,048 | `d8ec3de1995d9390a7b8fe792cf2f832b6ca7e9eeac9ef365ca20561a14a84c3` | ✓ |
| `Lucerna-VOL8.web.pdf`（web） | 2,709,231 | `d113985cf5b83f5d0ddfb1890c8f246a416601b16d7134957782307ea720ab03` | ✓ |
| `ABSTRACT.txt` | 366 | `a6a03c39e3c652d408df6504544dadba90480208cc63c30a8cb6ec433bd801e7` | ✓ |

## 全量精读

读了 web PDF 全部可见文本（`pdftotext -layout`，887 行，8 版逐字）+ text.md；题号 1–150 连续无缺重（text.md 独立行 + P8 答案区双重核对）；P1 目录页码与实际版面一致；P7 金句 8 条全部出自本期自己的文章（p.1/2/3/4/5/6/6/7）；下期预告（VOL.9：冬至、跨年夜《沙丘3》、来信、第 8 版最佳作文）与 P7 读者园地注（来信顺延至 VOL.9）一致。

### 事实与日期（`date -d` + 新查来源）

- 星期全部正确：12月14日星期一、16日星期三、18日星期五、19日星期六、20日星期日、12月1日星期二、12月31日星期四（`TZ=Asia/Shanghai date -d` 逐个核验）。
- 考研数列全部正确：2023 年 474 万、2024 年 438 万、2025 年 388 万、2026 年 343 万、2027 年 347 万；三年连降合计 131 万；回升 4 万，增幅 1.2%（4/343）；测算区间 315–335 万，实际高出上限约 12 万；比峰值少 127 万。来源新查：教育部 11 月 13 日公布 347 万、考试 12 月 19–20 日、19 日上午思想政治理论/管理类综合能力——与报纸逐字相符。
- 中餐申遗全部正确：12 月 1 日星期二，福建厦门，第 21 届常会，列入代表作名录；中国共 46 个项目、总数世界第一；申报涵盖 82 个子项；“报的不是一道菜，是一整套知识和实践”。来源新查：新华社厦门 12 月 1 日电——与报纸逐字相符，Q39 key 21 有据。
- 哈尔滨冰雪大世界全部正确：第 28 届，125 万平方米，标准票 328 元，12 月 4 日公布，12 月 6 日 9:00 预售，只卖 12 月 24 日以后入园的票，预计 12 月中旬开园，用冰用雪 40 万立方米，冰雪建筑超 1000 座，冰滑道约 100 条，西区新增 400 米冰滑梯，首次冰雪迪士尼专区，1 月 5 日是第 43 届冰雪节开幕式（不是开园日），12 月 7 日第 7 届采冰节。来源新查：官方公告转载——与报纸逐字相符。
- 复联 5 / 贺岁档全部正确：12 月 16 日星期三内地首映，比北美早两天；12 月 4 日开预售，截至 12 月 5 日 21:06 预售破 1 亿元；《复联 4》内地 44.06 亿元；贺岁档 11 月 27 日–12 月 31 日，近 70 部影片，总票房超 3 亿元；《沙丘 3》12 月 31 日跨年夜。来源新查：灯塔专业版数据转载——与报纸逐字相符（含 21:06 精确时间点）。
- CBA 赛程全部正确：12 月 14 日 6 场比赛（广州–北控、吉林–广厦、广东–四川、北京–福建、辽宁–天津、江苏–浙江稠州）；北京队本周 4 场（14/16/18/20 日）；16 日辽宁–北京、18 日江苏–辽宁、19 日广东–北控、20 日北京–辽宁、WCBA 北京首钢女篮 20 日主场对浙江——与 Q52–Q60 的 key 逐项相符。
- 模型作文 132 字（实数），在 120–180 字要求内，与 P8 标注“132 caracteres”一致。

### 答案逐题复核

- P8 答案 1–149 逐个在 print PDF P8 文本中直接查到（脚本直查，非三方工具的 vacuous 解析）；Q150 开放题 pattern（"150." + "Tarefa aberta"）在位。
- 全部 150 题的 key 与题面/原文/图表再验算无误（抽查要点：Q58=6 场、Q59=4 场、Q91=131、Q92=127、Q95=335、Q96=12、Q109=C 五个、Q110=快照、Q138=词元、Q139=82、Q140=12）。

## 必查项 1 — F1 修复复核（通过）

- text.md："十个词，一张快照" 1×、"头条" 1×、"Dez palavras" 0×；P7 SVG："十个词，一张快照" 1×、"Dez palavras" 0；全版 SVG："Nível A2→B1/B1/B2" 0、"Filmes de Ano Novo" 0。
- P7 B2 头 "十个词，一张快照" 与 core-zh-cn 逐字一致；Q110 key 快照可直接从该头推出（"十个词就是2026年中国社会的一张___"），且 B2 正文 "As dez expressões de 2026 são um retrato do ano" 亦印证。F1 已修好。
- "Level" 按 8 个已定稿 sibling 的做法保留原文（P2/P3 band "Level A2→B1"，2 处，core-identical），不是残留缺陷。
- 读者园地注（content7.py:91 `lcn`）与 core 逐字一致，中文注在位、只译了末尾 "Nota da redação" 句。

## 必查项 2 — 两处缩短的头（通过）

用本版自己的 `svglib.text_w`（sans bold，422.5px 栏宽）实测 + P7 卡目检：

- "A2　流行语里的新词　Neologismos" = 400.1px ≤ 422.5，无溢出；"Neologismos"（新词/新造词）准确无歧义，与内容相符。
- "B2　十个词，一张快照　Imagem" = 367.4px ≤ 422.5，无溢出；"Imagem" 承 nl "Een beeld" / de "Ein Bild" 的一词 gloss 做法，与头本身（中文已完整）不冲突。
- 对照：未缩短的原 gloss "Palavras novas" 424.6px、"Uma imagem" 426.3px 确实超宽，缩短有必要；B1 头 "Padrões" 318.9px 正常。

## 必查项 3 — map.json 同步事故（通过，无残留）

- `scratch-fanout-zh-cn-pt-dec08/map.json`：含 "答案见第8版" 的 4 个条目（/map/23/0、/map/23/1、/map/25/0、/map/25/1）每条恰含 1 次，无 quintuple、无重复。
- 成品核对：edition SVG 拼接文本中 "答案见第8版" 共 6 处（P1 闪电问答 + P2–P6 练习栏），与 core 完全一致（core 亦为 6 处，P7 两边都没有）；每处均为单值 "Respostas na página 8　答案见第8版"。

## 必查项 4 — D2（通过，测量伪报）

- 重新跑 `gap_measure.py`：564 个 spaced junction，3 处低于 4px，与 fix agent 完全相同：P8 band-sub "+" 处 2 个新增 0px（y=168.0），另 1 处 p8 y=600.3（core-identical 旧 artifact）。
- 裁图目检（`qc-p8-bandsub-r2.png`，本轮 scratch 内）："第8版　本周大测验 + 全部答案　O grande teste da semana + todas as respostas"——"+" 两侧空格清晰可见，葡文 gloss 的 "+" 同样有空格。0px 是测量伪报，不是吃空格。不是缺陷。

## 必查项 5 — 已裁决的非阻塞观察（不重新判）

- Q39（key 21，第 21 届常会）、Q111（"画地为牢"落选）、Q112（第十个流行语"中式DNA觉醒"）：key 不在正文 prose 里，但三题答案都在 P8 注释里；Q39 的 21 另有新华社来源佐证。本轮按 brief 不重新判为缺陷。
- key-in-article 独立重跑（three-way (c)）：68/69，唯一缺失 Q112——与 FIX2-LOG 一致。
- 本版目录内无 `coordinator-adjudication-round2.md`（local record 缺失），裁决以本 brief + FIX2-LOG 为准，不影响结论。

## 各门重跑（全部自己跑，不信 builder 日志）

| 门 | 工具 | 结果 |
|---|---|---|
| freeze baseline（core 自复现） | `tools/freeze.py baseline` | rc=0，8/8 SVG byte-identical；core 未动 |
| freeze diff `--strict-cjk` | `tools/freeze.py diff` | rc=1（预期）：新增 CJK 94 字，逐条核对——每页页脚家具 "简体中文正文　葡萄牙语讲解"（p1 只 +3 字葡/萄/牙，p2–p8 各 +13 字）+ P4/P7/P8 的重切分（同字不同切），无新增目标语内容；与 build 3 同一已裁决模式 |
| freeze diff（full） | `tools/freeze.py diff` | rc=0 |
| P8 印刷注释集合 | `tools/p8.py compare` | **CLEAN**，150/150，missing=[] extra=0 keydiff=[] |
| 几何遮挡审计 | `tools/occlusion_audit.py`（先过阳性对照） | 自检 OK（6 类全触发，干净对照静默）；**0 flags** |
| 框题检查 | `tools/boxtitle_check.py` | 56 titles，574 body lines，**0 DEFECT，0 OBSERVE，0 marginal** |
| 溢出扫描 | `tools/spill_sweep.py` | 36 boxes，98 candidates，**0 SPILL**，98 OBSERVE |
| 文字层 | `pdftotext` print vs web | **逐字节一致**，45,988 B |
| P8 真末行 baseline | PDF span origins / SVG 文本节点最大 y | 2537.12px（PDF 1902.84pt），页脚 2624.0px，空余明确；SVG 与 PDF 交叉一致 |
| 全文档最小字号 | PDF spans | 9.98pt（≥ 9.75pt 底线） |
| 注册表 vs core | three-way (a) | 150/150 keys 一致，diff=[] |
| 印刷 key 直查 | P8 PDF 文本脚本直查 | keys 1–149 全部在位；Q150 pattern 在位（注：三方工具 (b) 的 0/150 解析是其 split 逻辑的 vacuous 结果，已用直查替代） |

## 8 卡目检（逐版看图）

P1–P8 全部看过：无溢出、无重叠、无压页脚；图片与出处齐全；P7 三栏归属清晰（易错诊所/本周句式/读者园地/金句/下期预告均在栏内、紧贴引文）。

- P4 雪橇照片右缘裁切横幅文字（"var…"）：与 core 卡同一区域逐像素哈希一致（`4fe8af9d9bfdb893`），是 core 自身的图片框，非 fan-out 缺陷（已裁决观察，同 FIX2-LOG）。
- P1 "贺岁档片单　Em breve"：core gloss 是 "Coming soon"，译成 "Em breve" 忠实，无问题。
- 泄漏扫描：SVG + text.md + ABSTRACT.txt 中 TODO / FIXME / 2026-w50 / 2026-w49 / "Dez palavras" / "Filmes de Ano Novo" / "Answers on page 8" / "Read page" / "Quick quiz" / "Exercises" 全部 0；VOL.6 / VOL.7 只在 core-identical 的 P7 读者园地注里。

## ABSTRACT

单行，366 B，无 ASCII 双引号，葡萄牙语；含 Lucerna + chinês + A2–B2 + 150 exercícios + 真实主题（Avengers 预售、考研初试、哈尔滨冰雪大世界、中餐申遗、星光大赏）。

## 备注（非缺陷）

- WEEKLY-KIT.md 仍是修前旧测量值（print/web PDF 大小与 SHA 为 build 4 的值），按派单以 SHAs + FIX2-LOG 表格为准，不当缺陷。
- Q39 / Q111 / Q112 为已裁决的非阻塞观察（见必查项 5）；P4 照片裁切为 core-identical 观察。以上均不计入问题数。

**Verdict: FINAL — 0 issues.**
