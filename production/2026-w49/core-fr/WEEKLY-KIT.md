# WEEKLY-KIT — Le Lucerna · 法语周报 VOL.6 · 核心版（简体中文讲解）

- 目标语：法语（fr）；读者母语：简体中文（zh-cn）；期号 VOL.6，总第 6 期。
- 刊期：2026 年 11 月 30 日（周一）至 12 月 6 日（周日）；slug 周 `2026-w49`；frontmatter 周 `2026-W49`；weekStart `2026-11-30`，weekEnd `2026-12-06`。截稿：2026 年 11 月 23 日（周一）。期号取自台账 `production/volumes.json`（`"2026-W49": 6`，已定）。
- 刊名：`Le Lucerna`。版式：8 版，1950×2700，4 栏，页脚配对标识每版可见，P1 配对徽章可见。
- 练习：150 道（P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42），分级 A2 53 · B1 75 · B2 22。P8 答案全部由登记表生成；印出注记 121/150（`tools/p8.py extract` 实测，见 §7）。
- 词汇表：见 `expl.py` 各 `mots_*` / `g*` 词表。范文《Mon samedi 5 décembre》95 词（空白切分，脚本实测），在 80–100 词要求内。
- 金句 8 句，全部逐字出自本期 P1–P6 正文（脚本校验 8/8，见 §7；法语标点归一化后比对）。
- P1 主头条：显示标题 `Le Téléthon fête ses 40 ans : toute la France donne`（41 非空白字符），≤ `tools/cover.mjs` LIMITS.headline（other 类 56）。

## 一、头版与各版内容

- P1 头版：主标题《Le Téléthon fête ses 40 ans : toute la France donne》；导语五段（Téléthon 40 周年 12 月 4 日开幕、都灵决赛阿尔卡拉斯夺冠、法西欧国联四分之一决赛抽签、法甲第 11 轮马赛 2-3 负勒芒、参议院社保预算 201–124 通过、12 月 5 日里昂灯光节开幕）+ 议程表（11 月 30 日–12 月 6 日）+ 目录 + “本周三件大事” + “本周关键词（la solidarité）” + 参议院三句话 + 快讯 + 闪电问答 4 题；米勒《拾穗者》图。
- P2 生活《Lundi 30 novembre : le Cyber Monday, l'hiver, la neige》：网购星期一（30 日，黑五周最后一日、划线价 30 日内最低价规则、14 天退货、2 年质保）+ 气象冬季 12 月 1 日（Météo-France 偏暖 vs 其他模型偏冷，写为预报分歧、不写死冷空气）+ 滑雪场开张（Val Thorens/Tignes 11 月 21 日已开、Val d'Isère/Les 2 Alpes 28 日、Courchevel 12 月 4 日、Alpe d'Huez/Méribel/Serre Chevalier 12 月 5 日，均为暂定）+ 圣尼古拉节（12 月 5–6 日，南锡、蒂永维尔、阿姆内维尔、吕内维尔）+ 斯特拉斯堡圣诞市场（11 月 27 日–12 月 24 日，每日 11 h 30–21 h）+ 世界艾滋病日（12 月 1 日，PrEP 注射剂已在法国上市并报销）+ 日期说法（11 月 30 日–12 月 6 日）+ 练习 15 题；莫奈《喜鹊》图。
- P3 文化《Lyon s'illumine : la Fête des Lumières》：灯光节（12 月 5 日 19 时开幕、27 件作品、免费、2025 年逾 200 万游客；5 日 19–23 时、6 日 18–22 时、7–8 日 19–23 时；8 日烛光上山 montée aux flambeaux；部分作品延至 2027 年 1 月 3 日；17 世纪瘟疫许愿起源、每 8 日窗前点烛）+ 圣尼古拉节（12 月 6 日）+ 周三电影（12 月 2 日：《阿斯泰利克斯：努比亚王国》1 小时 26 分、《Violent Night 2》、《Behemoth!》）+ 练习 18 题；里昂富维耶山 1932 年明信片图。
- P4 体育《Alcaraz roi de Turin, la Ligue 1 enchaîne》：都灵年终总决赛（决赛 11 月 22 日周日，阿尔卡拉斯 6-2、7-6 胜兹维列夫，抢七 3-6 落后反超 9-7，2 小时 1 分；都灵 5 战全胜、首夺都灵冠军、2026 年第 6 冠、生涯第 30 冠；半决赛 21 日胜谢尔顿 3-6、6-3、7-6，兹维列夫胜梅德韦杰夫 7-6、6-4；双打法国组合 Arribage/Olivetti 首秀夺冠 3-6、7-6、10-6 胜 Arévalo/Pavic）+ 欧国联抽签（11 月 20 日尼翁，法国对西班牙，首回合西班牙、次回合法国，2027 年 3 月 25–30 日；胜者对荷兰–葡萄牙胜者；另两组挪威–英格兰、比利时–德国）+ 法甲第 11 轮（9 场 26 球：马赛 2-3 勒芒，Vercruysse 90+5；尼斯 2-3 巴黎圣日耳曼、里尔 0-1 里昂、巴黎 FC 4-0 昂热；积分榜 PSG 26、Paris FC 23、Lille 21、Lyon 20、Marseille 18 第五）+ 第 12 轮（11 月 27–29 日）与第 13 轮（12 月 4–6 日）赛程预告 + 女手欧锦赛（12 月 3 日开幕，法国队 12 月 5 日 18 时卡托维兹对波兰；目标直通 2028 洛杉矶奥运；2024 欧锦赛第四、2025 世锦赛第三）+ 练习 18 题。
- P5 青年《Samedi 5 décembre : Star Academy, Astérix, et le Cyber Monday》：星学院第 14 季（TF1，10 月 10 日起，17 名学员 18–26 岁，Vianney 任教父、Mosimann 任总监、Nikos Aliagas 主持，主题曲 Céline Dion《Dans un autre monde》；周六 21 h 10 直播；决赛日期 TF1 未公布——上季 17 场直播 2025 年 10 月 18 日–2026 年 2 月 7 日，本季预计 2027 年 1 月底–2 月初但未官方确认，文中不写死；11 月 23 日 Leeloo 唱跳榜登顶）+ 网购星期一（30 日，黄金法则：先比价再买）+ 周三电影（12 月 2 日：《阿斯泰利克斯》Heboyan 1 小时 26 分、《Violent Night 2》Wirkola、《Behemoth!》Gilroy/Pedro Pascal、《Claude》Michel、《Un peu avant minuit》Pariser）+ 练习 17 题；德加《舞蹈课》图。
- P6 时事《Après le vote du Sénat : la commission mixte paritaire》：参议院社保预算（11 月 18 日周三一读通过 201–124，15 弃权；9–17 日辩论、1200+ 修正案；赤字目标 14 亿欧元 vs 政府 12.7 亿、2026 年预计 21.8 亿；取消养老金部分脱钩（一致通过）、恢复 2023 年退休改革（64 岁 / 172 个季度）；12–13 日夜取消 11 亿欧元互助税；5 欧元“兔子税”（爽约门诊）；雇主减负推迟至 2027 年 4 月 1 日；自主权 +4 亿欧元至 448 亿欧元）+ 截稿声明（付印时后续尚未发生：混合委员会 11 月 26 日周四，7 名国民议会议员 + 7 名参议员；同日午夜 50 天期限到期；结果见 VOL.7；若失败国民议会重审并有最终决定权）+ 民调（Ifop 11 月 18 日 / Elabe 11 月 14 日：勒庞首轮 31–36% 领先、梅朗雄 17–19.5% 第二；总统首轮 2027 年 4 月 18 日；误差 1.5–3.1 个百分点；民调只是快照）+ 日程图（10 月 23 日 / 11 月 4 日 / 11 月 12–13 日 / 11 月 13 日 / 11 月 18 日 / 11 月 20 日 / 11 月 26 日（混合委员会，预定）/ 12 月 9 日 / 2027 年 4 月 18 日）+ 练习 18 题。
- P7 精讲：A2 未来最近时/复合过去时、B1 复合过去时/比较级、B2 `il est prévu que + 虚拟式`/`si + 条件式`；本周金句 8 句各配语法点与跟练；易错诊所 4 句；读者园地（编辑部示例《Mon samedi 5 décembre》+ 双语说明：截至付印未收到投稿，VOL.7 将点评真实投稿）；VOL.7 预告（混合委员会、法甲第 12 轮、灯光节、读者来信；Téléthon 总额与法甲第 13 轮赛果见 VOL.8）；多雷《拉封丹寓言》插图。
- P8 综合评估：完形 8 + 单选 8 + 阅读 5 + 完成句子与转换 5 + 翻译 5 + 词汇配对 5 + 对话补全 5 + 写作 1（含范文），答案区按版分组；广重红枫图。

## 二、兑现 W48 承诺（KIT 为准）

1. **都灵年终总决赛结果**：已兑现。决赛 11 月 22 日周日：阿尔卡拉斯 6-2、7-6 胜兹维列夫（抢七 3-6 落后反超 9-7），都灵 5 战全胜、首夺都灵冠军、2026 年第 6 冠、生涯第 30 冠；半决赛 21 日：阿尔卡拉斯胜谢尔顿 3-6、6-3、7-6，兹维列夫胜梅德韦杰夫 7-6、6-4；双打法国组合 Arribage/Olivetti 首秀夺冠 3-6、7-6、10-6。P1 导语第 2 段、P4 全文、P7 金句（“Mené 3-6…”）与 P8 完形/单选均已按结果写。趋势池原文“6 分中的 5 分”与官方抢七 9-7 冲突，文中只写官方比分 9-7，不写自造分差。
2. **法甲第 11 轮赛果**：已兑现。9 场 26 球全部核实：马赛 2-3 勒芒（Vercruysse 90+5）、尼斯 2-3 巴黎圣日耳曼、里尔 0-1 里昂、巴黎 FC 4-0 昂热；积分榜 PSG 26、Paris FC 23、Lille 21、Lyon 20、Marseille 18 第五。P1 导语第 3 段、P4 全文、P1 快讯均已按结果写。
3. **参议院社保预算一读投票结果**：已兑现。11 月 18 日周三一读通过 201–124，15 弃权；赤字目标 14 亿欧元（政府 12.7 亿）；取消养老金部分脱钩、恢复 2023 年退休改革（64 岁 / 172 个季度）；取消 11 亿欧元互助税；5 欧元“兔子税”；雇主减负推迟至 2027 年 4 月 1 日。P1 导语第 4 段、P1 参议院三句话、P6 全文均已按结果写。
4. **真实来信**：未收到，沿用 W47/W48 做法。截至 11 月 23 日付印，编辑部未收到 VOL.6 投稿（见 P7 法语说明 + 简体中文说明，标注明确的编辑部示例）。**F-MAIL 规则**：投稿只认用户直接发来的；用户未直接发来投稿即无来信，**不查邮箱、不核实邮箱状态**。承诺顺延至 VOL.7。

## 三、事实来源（2026 年 11 月 23 日检索，截稿时状态；趋势池 `hidden_files/w49/trend-fr.md` 全文为准）

- 都灵 Nitto ATP 年终总决赛（ATP 官网 + nittoatpfinals.com + ski-nordique.net）：决赛 11 月 22 日周日，阿尔卡拉斯 6-2、7-6 胜兹维列夫（抢七 9-7，3-6 落后反超），2 小时 1 分；都灵 5 战全胜；2026 年第 6 冠、生涯第 30 冠；半决赛 21 日：阿尔卡拉斯 3-6、6-3、7-6 胜谢尔顿，兹维列夫 7-6、6-4 胜梅德韦杰夫；双打 Arribage/Olivetti 3-6、7-6、10-6 胜 Arévalo/Pavic，首秀夺冠。
- 欧国联抽签（UEFA 官网 + Boursorama）：11 月 20 日周五尼翁，法国对西班牙（首回合西班牙、次回合法国，2027 年 3 月 25–30 日）；胜者对荷兰–葡萄牙胜者；另两组挪威–英格兰、比利时–德国。
- 法甲第 11 轮（psg.fr + jour2foot + eurofootnews + lepetitlillois）：9 场 26 球；马赛 2-3 勒芒（Vercruysse 90+5）；尼斯 2-3 巴黎圣日耳曼；里尔 0-1 里昂；巴黎 FC 4-0 昂热；积分榜 PSG 26、Paris FC 23、Lille 21、Lyon 20、Marseille 18 第五。法甲第 12 轮赛程（matchendirect.fr）：11 月 27 日 Brest–Paris FC；28 日 Angers–Lens、Le Havre–Strasbourg、Le Mans–Lille、Nice–Troyes、PSG–Lorient；29 日 Auxerre–Marseille、Toulouse–Rennes、Lyon–Monaco。法甲第 13 轮赛程：12 月 4 日 20 h 45 Toulouse–PSG；5 日 Lille–Auxerre、Lens–Le Havre、Monaco–Angers、Paris FC–Le Mans、Strasbourg–Lorient；6 日 Troyes–Lyon、Rennes–Brest、Marseille–Nice 20 h 45。
- 参议院 PLFSS 2027（nosparlementaires.fr + Banque des Territoires + Cadremploi + actualitefrance.com）：一读 11 月 18 日通过 201–124，15 弃权；9–17 日辩论、1200+ 修正案；赤字目标 14 亿欧元（政府 12.7 亿；2026 年预计 21.8 亿）；取消养老金部分脱钩（一致通过）；恢复 2023 年退休改革（64 岁 / 172 个季度）；12–13 日夜取消 11 亿欧元互助税；5 欧元“兔子税”；雇主减负推迟至 2027 年 4 月 1 日；自主权 +4 亿欧元至 448 亿欧元。国民议会 10 月 23 日社保收入 115–1 否决、11 月 4 日国家预算收入 458–0 否决；50 天期限至 11 月 26 日；国家预算 11 月 20 日起审议、正式投票 12 月 9 日（周三）；CMP（7 名国民议会议员 + 7 名参议员）。
- 2027 总统大选民调（Boursorama + Ipsos + lejdf.fr）：Ifop 11 月 18 日 / Elabe 11 月 14 日，勒庞首轮 31–36% 领先、梅朗雄 17–19.5% 第二；总统首轮 2027 年 4 月 18 日；误差 1.5–3.1 个百分点。
- Téléthon（AFM-Téléthon LinkedIn + presseagence.fr + macon.fr）：第 40 届，12 月 4–5 日；教父 Patrick Fiori、大使 Gabin；捐款电话 36 37；口号 « Depuis 40 ans, nous renversons la maladie. »；首届 1987 年；筹款总额周末结束时公布。
- 里昂灯光节（fetedeslumieres.lyon.fr + france.fr + allovoyages.fr + jds.fr）：12 月 5–8 日，27 件作品，免费；5 日 19–23 时、6 日 18–22 时、7–8 日 19–23 时；2025 年逾 200 万游客；8 日烛光上山（圣让大教堂至富维耶圣母院）；部分作品延至 2027 年 1 月 3 日；17 世纪瘟疫许愿起源。
- 世界艾滋病日（aides.org + aixenprovence.fr + ess-et-societe.net）：12 月 1 日；PrEP 注射剂（长效）已在法国上市并报销；三联疗法 30 年。
- 网购星期一 / 黑色星期五（Anker FR + Honor + informatique-mania）：网购星期一 11 月 30 日周一，黑五周最后一日；划线价须为前 30 日最低价（《消费法典》L112-1-1 条，2022 年 5 月 28 日起施行）；网购 14 天退货、2 年质保；黑五非法定假日、非法定打折季。
- 气象冬季与滑雪场（meteocity + meteo-paris + meteoconsult + stephanelarue.com + ecoledeski.fr）：气象冬季 12 月 1 日；预报分歧——Météo-France 偏暖 vs 其他模型偏冷，文中写为分歧、不写死冷空气；滑雪场：Val Thorens/Tignes 11 月 21 日已开、Val d'Isère/Les 2 Alpes 11 月 28 日、Courchevel 12 月 4 日、Alpe d'Huez/Méribel/Serre Chevalier 12 月 5 日（均为暂定，看雪）。
- 斯特拉斯堡圣诞市场与圣尼古拉（allovoyages.fr + sunlocation.com + jds.fr + regardsprotestants.com）：市场 11 月 27 日–12 月 24 日，每日 11 h 30–21 h；圣尼古拉 12 月 6 日，南锡、蒂永维尔、阿姆内维尔、吕内维尔巡游；南锡周末 5–6 日整周末。
- 电影 12 月 2 日周三（tadose.com + sortiraparis.com + cinenode）：《阿斯泰利克斯：努比亚王国》（Heboyan，动画，1 小时 26 分）、《Violent Night 2》（Wirkola，David Harbour）、《Behemoth!》（Gilroy，Pedro Pascal）、《Claude》（Michel，Dussollier/Donzelli）、《Un peu avant minuit》（Pariser）。
- 女手欧锦赛（ffhandball.fr）：12 月 3 日开幕（波兰、罗马尼亚、捷克、斯洛伐克、土耳其）；法国队 12 月 5 日 18 时卡托维兹对波兰；目标直通 2028 洛杉矶奥运；2024 欧锦赛第四、2025 世锦赛第三。
- 星学院第 14 季（fr.wikipedia.org + tvenligne.fr + Google Trends 法国）：TF1，10 月 10 日起；17 名学员 18–26 岁；Vianney 任教父、Mosimann 任总监、Nikos Aliagas 主持；主题曲 Céline Dion《Dans un autre monde》；周六 21 h 10 直播；决赛日期 TF1 未公布（上季 17 场直播 2025 年 10 月 18 日–2026 年 2 月 7 日；本季预计 2027 年 1 月底–2 月初，未官方确认）；11 月 23 日 Leeloo 唱跳榜登顶。
- 趋势热度（2026 年 11 月 23 日）：法国搜索前列几乎全是足球（whatsthepulse.com/trending/fr）；「pluie verglaçante」进前十；Star Academy 持续在趋势中（trends.cyberkendra.com/google-trends/france）；「règle d'or budgétaire」约 2 万次搜索（whatsthepulse.com/thisweek/country/france）。11 月 23 日热搜榜首「rouen」关联鲁昂–卡昂线 TER 脱轨司法事件，已剔除，不入池。
- 星期核对（`date`）：11 月 30 日周一、12 月 1 日周二、2 日周三、3 日周四、4 日周五、5 日周六、6 日周日；11 月 22 日周日（都灵决赛）、18 日周三（参议院投票）、20 日周五（尼翁抽签）、26 日周四（混合委员会）、27 日周五（法甲第 12 轮开球）。

## 四、图片（6 图排入版面，全部公共领域；新增 4 图 2026 年 11 月 23 日核实 + 沿用 2 图）

- P1 `millet-glaneuses.jpg`（新增）：Jean-François Millet (1814–1875)《拾穗者》Les Glaneuses（1857），Google Art Project，1280×958，339 KB，公共领域。
- P2 `monet-pie.jpg`（新增）：Claude Monet (1840–1926)《喜鹊》La Pie（1868–69），Google Art Project，1280×868，358 KB，公共领域。
- P3 `lyon-fourviere-1932.jpg`（新增）：里昂富维耶山明信片（1932，作者不详），972×1485，340 KB，P3 按 300×468 放置（与原图同比例，无裁切），公共领域。
- P5 `degas-danse.jpg`（新增）：Edgar Degas (1834–1917)《舞蹈课》La Classe de danse（1874），1280×1456，804 KB，P5 按 422×270 横向切片（竖图裁横片，目视核对见 §八第 2 轮），公共领域。
- P7 `dore-hare-frogs.jpg`：Gustave Doré (1832–1883) 拉封丹寓言插图，W48 复用图，公共领域。
- P8 `hiroshige-maple.jpg`：歌川广重 (1797–1858)，红枫版画，W48 复用图，公共领域，LACMA。
- 规则：实际排入版面的 6 图为 P1/P2/P3/P5/P7/P8 各一图，P4/P6 无图；assets 目录里其余 6 张 W48 旧图（atget、bruegel、chatillon、vendanges、melies、strasbourg-munster）本期未用；6 图 credits 详见 `assets/CREDITS.md`（含作者、来源、验证日期 2026-11-23）。

## 五、构建与复现

构建目录：`production/2026-w49/core-fr/`（`bslib4.py`、`svglib.py` 自 W48 核心只读复制，已含 D5 补丁 `_D5_READER = "cjk"` 与 `xml:space="preserve"` 修复（svglib.py:303）；`run.py`、`render.py` 自 W48 核心复制，仅改 BASE 路径与 PDF 名 `La-Lucerna-VOL6.pdf`；W48 文件未动）。

复现（顺序不可变，登记表按导入顺序累积；必须用 `tools/venv/bin/python`，永不去 /tmp）：

```bash
cd ~/workspace/weekly-git/production/2026-w49/core-fr
~/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/*.svg
~/workspace/weekly-git/tools/venv/bin/python render.py      # -> cards/*.png + La-Lucerna-VOL6.pdf
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL6-web.pdf
W49_BUILD_DIR=<core-fr> W49_OUT_MD=<core-fr>/2026-w49-fr-zh-cn.text.md \
  ~/workspace/weekly-git/tools/venv/bin/python \
  ~/workspace/goals/lucernaread-social-media-operations/hidden_files/w49/scratch-fr/export49.py
```

门禁（同上 venv）：`tools/p8.py extract --p8 svg/p8-exercices.svg --total 150`、`tools/p8.py compare --core-p8 svg/p8-exercices.svg --edition-p8 svg/p8-exercices.svg --total 150`、`tools/occlusion_audit.py svg/`（先自检）、`tools/boxtitle_check.py .`、MCQ 完整性检查 `hidden_files/w49/scratch-fr/check_mcq.py .`、`tools/freeze.py baseline --build . --core-svg svg`（从核心目录运行，见 W48 KIT §九.2 的 OUT 路径 artifact）。

本地改动（相对 W48 复制的构建代码，仅本核心内）：
- `svglib.py`：与 W48 字节相同（含 `xml:space="preserve"` 修复与 `wrap()` MCQ 选项整组合并）。
- `content*.py` / `expl.py`：本期全部新写内容（仅法语正文 + 简体中文讲解层）；`expl.py` 集中全部非正文字符串（沿用 W46 集中式讲解层，见 §六）。
- `hidden_files/w49/scratch-fr/stub_bslib.py`（导出器桩，非生产代码）：补 `Flow.ci = 0` 一行——W48 保留的桩缺此属性，`content8.py:178/211` 的 `bf.ci`/`kf.ci` 调试打印会使导出器报 `AttributeError`；只改 scratch 桩副本，不动生产代码。

## 六、设计说明：集中式讲解层（与 W46 模式的偏离）

沿用 W46：所有非正文（读者语言）字符串集中于各版唯一的 `expl.py`（`E["key"]`），正文文件 `content*.py` 只含法语 + `E[...]` 查找。目的与 W46 KIT §六相同：`freeze.py diff` 只显示讲解层差异，避免逐版字符串替换风险。`svglib.py` 各版字节相同（本核心与 W48 相同）。登记表类型名沿用中文（内部元数据，不印刷）。翻译题方向统一为“读者语言题干 → 法语键”。

## 七、门禁输出（实测）

### §1.1 视觉规范逐项核对（SOP §1.1，2026-11-06 版）

| # | 项目 | 结论 |
|---|---|---|
| 1 | 纸色 #fbfaf6 | 通过。`svglib.py` `PAPER = "#fbfaf6"`；8 个 SVG 均无 #f7f1e2。 |
| 2 | 禁用金色 | 通过。无 GOLD/BRICK/DARK 常量；SVG 无 #b49a4a；鹅黄 #f6e08e 为规范允许色（书衣绿上副标题）。 |
| 3 | 去掉双线外框 | 通过。`BSPage4` 只加纸色矩形，`save()` 不加外框；卡面目视已确认（待第 2 轮）。 |
| 4 | 不用近黑底 | 通过。无 DARK 常量、无 #2a2419；栏目条用书衣绿 #37402f。 |
| 5 | 拉丁正文 Newsreader（非 NotoSerifCJK） | 通过（沿用 W48 D5 后的 `svglib.py`，`_D5_READER = "cjk"`；逐字符选字体：拉丁 → Newsreader，CJK → Noto Serif CJK SC / Noto Sans CJK SC）。 |
| 6 | 刊头/页脚/分隔用全角空格（非「·」） | 通过。8 个 SVG、`2026-w49-fr-zh-cn.text.md`、`ABSTRACT.txt` 中「·」出现次数均为 0；「　」出现次数（SVG 源码统计）：P1 29、P2 35、P3 17、P4 24、P5 18、P6 26、P7 15、P8 188、`.text.md` 378。 |
| 7 | 版心上 54pt 左右 66pt 下 48pt | 通过（沿用 W48 引擎：MX=88px=66pt；`band()` y=72px=54pt；CONTENT_BOTTOM=2560）。 |
| 8 | 等级徽章 A2 #5c6e30 / B1 #46581f / B2 #37402f | 通过。`LV_COLOR` 与规范逐字相同；`chip()` rx=2.7，白字。 |

### 其余门禁（实测）

- 渲染：零 `FLOW OVERFLOW` / `TOO WIDE` / `NOSPACE`；终值（2026-11-23，第二輪獨立校對後修復 build）：P1 头条 1802（底线 1812）、P1 预算 2274（2300）、P1 闪电问答 2527（2560）、P2 特写 1203（1540）、P2 练习 2368（2560）、P3 主流 797（2560）、P4 主流 1231（2560）、P4 微练 2188（2560）、P5 主流 896（2560）、P6 深读 1262（1300）、P6 练习 2555（2560）、P6 观点 1188（1300）、P6 微练 2532（2560）、P7 A2 916（1150）、P7 B1 821（1150）、P7 B2 1083（1150）、P7 工具箱 1017（1150）、P7 金句 1601（1830）、P7 诊所 2140（2268）、P8 综合练习 1281（1485）、P8 答案流 2086（2560）。登记表仍 150 题（A2 53 / B1 75 / B2 22；分版 10/15/18/18/17/18/12/42）。
- `tools/occlusion_audit.py`：**0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默；2026-11-23 第二輪獨立校對後修復重跑）。
- `tools/p8.py extract --total 150`：印出注记集 **121/150**（parse: joined）；`content8.py` 沿用 W48 的显式 `PRINT_NOTES` 列表。`p8.py compare`：**CLEAN**（121/121，missing=[] extra_count=0 keydiff=[]；core 与 core 自比，fan-out 版待协调员另行比对）。
- `tools/boxtitle_check.py .`：**0 DEFECT**（40 titles, 380 body lines, 0 OBSERVE, 0 marginal；2026-11-23 修复后重跑——修前 1 DEFECT：P1 日程行 “Cyber Monday : les promos en ligne” 右溢出 +25.5px，见 §八第 1 轮；本轮 F-S1/F-S3 修复后重跑为 380 body lines，见 §八第 6 轮）。
- 金句逐字校验（`scratch-fr/verify49.py`，以 `content7.py` 的 8 条金句原文对 P1–P6 SVG 文本，法语标点归一化）：**8/8**；范文词数 95（80–100 内）；P8 键 1–150 齐全；日期/星期核对 10/10；头条 41 字符；SVG 无「·」/「桥接」；TO-FILL 披露句齐全。**ALL CHECKS PASSED**（2026-11-23 第二輪獨立校對後修復重跑，`scratch-fr-fix-r2/verify49-fix-r2.py`；注：原脚本第 3 条 TO-FILL 标记是修复前的 À SUIVRE 旧句，本轮已改写，故该条报 NOT FOUND，属预期内——非失败）。
- MCQ 完整性检查（`hidden_files/w49/scratch-fr/check_mcq.py .`，44 个 MCQ 题体逐项核对）：**0 缺陷、0 未定位**（渲染行 1515；2026-11-23 修复后重跑）。
- `.text.md`：`2026-w49-fr-zh-cn.text.md`（49,422 字节，SHA-256 `8b9b4c71f124f8a25025717cd4dbb20396fe8f709eb4a5846c3f51fd5a62e6cb`），由源稿导出器（`hidden_files/w49/scratch-fr-fix/export_fr.py`，stub 布局模块记录调用顺序，复用 W48 stub + `Flow.ci` 补丁，见 §五）从 `content*.py` 源稿导出，非 PDF 反抽；41,907 字符，553 条目，150 题齐全，Page 1–8 标题齐全，6 图注齐全（与实际排入版面的 6 图一致），「·」0 个、「　」378 个。`ABSTRACT.txt`：265 字节，一行简体中文，无 ASCII 双引号，SHA-256 `a6c9e7478863d99f4a6324d7abf19bb566a72742893530f31910e05324426078`。
- 大报版 PDF：`La-Lucerna-VOL6.pdf`，**22,469,823 字节，8 页**（1462.5×2025pt），SHA-256 `ad970767d40c1276ef2ef5c3a282b5bde6330740c121306b837b030db0d40bde`；`render.py` 2026-11-24 01:26 UTC 出 8 张 PNG（`cards/`，1950×2700）+ 本 PDF，rc=0。
- 网页版 PDF（`tools/webpdf.py`）：`La-Lucerna-VOL6-web.pdf`，**2,021,138 字节，8 页**（< 7 MB），SHA-256 `d44906177412fb2a859773490ac48cf08c4d811519b5685c689d76e01b045513`；pdftotext 与印刷版逐字节一致（默认模式各 49,644 字节，`-layout` 模式亦一致，文字层完整）；`webpdf.py` 2026-11-24 01:27 UTC，rc=0。
- P8 答案实测字号：**11.625pt**（2026-11-23 渲染后 PyMuPDF 重测：印刷版与网页版 P8 各 844 个 span，最小 11.625pt；下限 9.75pt，合规；与 W48 的 11.62pt 同级）。
- `tools/freeze.py baseline`（2026-11-24，本轮修复后重跑，从核心目录运行 `--build . --core-svg svg`，`--json` 输出 `hidden_files/w49/scratch-fr-fix/freeze-zh-cn.json`）：**`ok: 8`**，8 页 SHA-256 前 12 位：p1 `4b9b21c8f832`、p2 `7ce3027b11e2`、p3 `53772eef0b5f`、p4 `e5ec80aacade`、p5 `522dd349516a`、p6 `a94cadf276274`、p7 `68326f7a682b`、p8 `7f59d62cf42d`。8/8 byte-identical，核心 SVG 未被运行改动。
- 渲染说明：锁 `hidden_files/w49/render.lock.d` 自 12:02 UTC 起连续被他线持有（zh-cn → zh-tw → en → ja → pt → en），12:34:07 UTC 空出、12:34:13 UTC 抢到（`agent=core-fr-w49 pid=17229`）；`render.py` 起前可用内存 1428MB、`webpdf.py` 起前 1772MB，均 ≥1.2GB；锁于 webpdf 完成后 12:39 UTC 立即释放（只删自己建的锁）。**锁协议异常（须协调员知悉）**：释放时读锁内 owner.txt 已是 `core-zh-tw-w49 pid=17649 2026-11-23T12:37:03Z`——另一线在我渲染中途改写了 owner.txt（我的抢锁 shell pid 退出即死，疑似触发其 stale-steal 判定）；12:38–12:40 另有 core-it、core-zh-cn 两线 render.py 在无锁目录状态下并行渲染。本期成品经核验未受影响（freeze 8/8 byte-identical、印/网文字层逐字节一致、8 版卡面目视零问题），但锁的互斥作用本轮已失效，请协调员复核锁协议（owner pid 应为长寿进程，而非一次性 exec shell）。修复轮（2026-11-23 13:20–13:23 UTC，三轮重建）：`render.lock.d` 不存在、检查时无他线 `render.py` 在跑，直接渲染；freeze 8/8、印/网文字层逐字节一致，成品未受影响。

## 八、校对记录

- 第 1 轮（文字通读 `.text.md` 全文 + 机械门禁，2026-11-23，build 终版前）：发现 5 处缺陷，全部已修并重跑重验。(a) **P4 译注用词错**：`expl.py g4` “un doublé 双打组合”——`doublé` 指双冠/梅开二度，双打应为 `un double`；修复：改为 “un double 双打”，与 P4 配对题 49–52 的 `un double` 一致。(b) **P6 民调句缺主语**：原句 “Deux instituts disent la même chose pour 2027” 未点明是总统大选民调；修复：改为 “pour la présidentielle de 2027”，P6 深读流终值仍 1262/1300，未溢出。(c) **P8 Q115 键注主语错**：注记 “les Bleus 复数 → jouent”——题干主语是女手 “Les Bleues”，非男足 “les Bleus”；修复：改为 “les Bleues 复数 → jouent”。(d) **P8 Q116 键注主语错**：注记 “il écrit 他写”——题干主语是 Léa（elle）；修复：改为 “elle écrit 她写”。(e) **P1 日程行右溢出**：`boxtitle_check.py` 报 1 DEFECT——P1 “CETTE SEMAINE” 框内 “Cyber Monday : les promos en ligne” 右溢出 +25.5px；修复：标签缩为 “Cyber Monday : promos en ligne”，重跑后 boxtitle 0 DEFECT、occlusion 0 flags。另：导出器桩补 `Flow.ci`（见 §五）后导出成功。结论：文字层零问题；卡面目视见第 2 轮。
- 第 3 轮（独立校对，2026-11-23，报告 `hidden_files/w49/proof-fr.md`）：结论**有问题待修复，不能定稿**——5 项硬缺陷 F1–F5 + 中度连续性问题 C1（已由协调员裁定：Téléthon 总额与法甲第 13 轮改指 VOL.8，CMP 与第 12 轮保持 VOL.7）+ 4 项轻微问题 M1–M4，全部按报告修复并整期重渲染（本轮修复，见下）：(F1) P3 日历框 `sam. 3 jan.` → `dim. 3 jan.`（`date` 核验 2027-01-03 为周日）；(F2) P4 积分榜 `Paris-SG 26, Lille 21, Paris FC 20, Marseille 18` → `Paris-SG 26, Paris FC 23, Lille 21, Lyon 20, Marseille 18`，KIT §一/§二/§三同步改；(F3) P6 日程图 `8 déc. Vote solennel : le budget de l'État` → `9 déc.`，`APRÈS LE VOTE` 框 `autour du 8 décembre` → `autour du 9 décembre`（`date` 核验 2026-12-09 为周三），KIT §一/§三同步改；(F4) P5 Q64 选项 B `un film pour adultes` → `un film pour les adultes`（与正文一致，答案 B 不变）；(F5) P5 `ACHETER MALIN` 框第二行错键复用 `debat5_note`，新增 `expl.py acheter_note`「网购先比价：划线价须是 30 天最低价。」（初稿「……30 天内最低价。」在框内折成两行、句号独占一行，改为 18 字版后单行），`LE DÉBAT` 栏原句保留；(C1) Téléthon 总额与法甲第 13 轮赛果改指 VOL.8：P4 正文、P4 `À SUIVRE` 框、P6 日程图脚注（`chart_note`）、P7 法文预告、P7 中文预告（`teaser_note`，删「第 13 轮」并改指 VOL.8）共 5 处，KIT §一/§九.3/§九.4 同步改；CMP（11 月 26 日）与第 12 轮（11 月 27–29 日）承诺 VOL.7 不变；(M1) P2 `date_6`「法甲收官」→「法甲第 13 轮收官」；(M2) P5 删「, comme un samedi」；(M3) P8 完形末句 `elle l'(116)__ dans son cahier` → `elle (116)__ le résultat dans son cahier`（空仍在动词 écrit 上，选项与答案 116. écrit 不变）；(M4) P3 `À Nancy, le week-end est entier` → `À Nancy, c'est tout le week-end`。未动项：P6 Q83 干扰项 C `8 déc.`（问的是混合委员会日期，答案 B 26 nov.，仍为有效干扰项）；P1「Le total, dimanche soir.」未指明期号，无矛盾。修复后整期重渲染三轮（第三轮仅 P5 一字之差），门禁见 §七（freeze 8/8、occlusion 0、p8 CLEAN、boxtitle 0 DEFECT、印/网文字层逐字节一致、P8 最小字号 11.625pt）。
- 第 4 轮（修复后自校，2026-11-23）：新 `.text.md` 全文精读 + 全部答案逐题核对（Q64、Q116 重点复核）+ 8 张卡面逐版目视，**零新问题**。VOL.7 出现 13 处逐一核对均为 CMP/第 12 轮/读者来信/栏目标题；`8 déc.` 出现 12 处逐一核对均为灯光节相关或 Q83/Q124 干扰项；`9 déc.` 仅 2 处（日程图行 + `APRÈS LE VOTE` 框）；VOL.8 共 5 处（P4 正文、P4 `À SUIVRE`、P6 脚注、P7 法文、P7 中文）。结论：**修复完成，待独立校对员第二轮复核；本 KIT 不宣布定稿**。
- 第 5 轮（第二輪獨立校對後修復，2026-11-23，報告 `hidden_files/w49/proof-fr-r2.md`）：首輪 10 項逐項複核全部已修乾淨；本輪新發現 1 硬缺陷 + 2 輕微，全部按報告 §三修復並整期重渲染：(F6) P4 `content34.py:154`「deux soirs, deux finales」→「deux soirs, deux rendez-vous」（11 月 20 日尼翁是抽籤不是決賽；全文 grep「deux finales」0 處）；(M5) P8 範文「Dimanche, je suis retourné à l'école」→「Lundi, je suis retourné à l'école」（`date` 核驗 2026-12-07 為周一；範文重驗 95 詞，80–100 內）；(M6，補句方案、不移題) P2 日期表 12 月 5 日行 `expl.py date_5` 補「至 8 日結束」（Q20 答案 C 不變）、P5「LE CINÉMA DU MERCREDI」框補「Pedro Pascal en violoncelliste」（Q65 答案 B 不變）。題幹、答案、答案鍵一律未動。修復後重渲染 + 重跑全部機械門禁（見 §七）：freeze 8/8、occlusion 0 flags（先過陽性對照）、p8 CLEAN（121/121）、boxtitle 0 DEFECT、check_mcq 0 缺陷、印/網文字層逐字節一致（各 49,599 字節）、P8 最小字號 11.625pt；改動的 P2/P4/P5/P8 四版渲染圖逐版目視無溢出、重疊、壓頁腳。結論：**修復完成，待獨立校對員第三輪全量復核；本 KIT 不宣布定稿**。
- 第 6 轮（独立校对，2026-11-24，报告 `hidden_files/w49/scratch-fr-proof/REPORT.md`）：结论 **FAIL，11 版全 fail**——共享缺陷 3 项 + fr-en 2 项：(F-S1) P5 LE DÉBAT 读者语行与法文 débat 不对题（印的是灯光节/TV vs 现场，法文 débat 实际是 cinema vs 在家 + 是否向 Téléthon 捐款）；修复：core + 10 版 `debat5_note` 全部重写为真实 débat，11 版重渲。(F-S3) P4 "LE FOOT, MODE D'EMPLOI" 框在 core/ja/ko/zh-tw 跨 col2→col3 断裂（标题 + 1–2 行孤悬 col2 底，其余无标题续于 col3 顶）；修复：`content34.py` 在 `f.head(E["head_foot"], 25)` 前加列推进（`f.ci < 2` 时移至 col3 顶，`f.y = 200`——用字面量，因文本导出器桩 Flow 无 `.top` 属性），整框与另 7 版一致立于 col3 顶（标题 x=989, y=225）。(F-S2) P1 `agenda_note` 6 版（de/es/it/pt/nl/ru）丢 matchday "12"——本核心版不受影响（核心保留 "法甲第 12 轮"）。fr-en 另修 2 项：(F-en-2) P8 Q135 注 "(finale = to watch)" → "(regarder une finale = to watch a final)"；(F-en-3) P1 strapline "READ WHAT FRENCH READ" → "READ WHAT THE FRENCH READ"。未动项（校对员明确不 fail）：Q113 宽松 gloss、Q87 空 gloss、P7 Miss France 预告、P1 标题 39.75pt。修复后整期重渲染 + 全部机械门禁重跑（见 §七）：freeze 8/8、occlusion 0 flags、p8 CLEAN（注记 121/150，self-compare keydiff=[]）、boxtitle 0 DEFECT（40 titles, 380 body lines）、check_mcq 0 缺陷、印/网文字层逐字节一致（各 49,644 字节）、P8 最小字号 11.625pt、P6 图头 ≤700.3px（限 1351.5px）；P5 débat 框与 P4 LE FOOT 框（col3 顶整框 + col2 底无孤行）渲染图目视确认。新 print SHA-256 `ad970767…`（22,469,823 字节）、web `d4490617…`（2,021,138 字节）、text.md `8b9b4c71…`（49,422 字节）。结论：**修复完成，待独立校对员复核；本 KIT 不宣布定稿**。

## 九、待填清单（TO-FILL，建版时尚不存在，绝不编造）

1. **混合委员会（CMP）结果**：11 月 26 日周四。P1 导语、P1 参议院三句话、P6 正文、日程图 26 日行、P6 Q94、P7 预告均写作日程/前瞻 + “Le résultat sera dans le VOL.7.”；VOL.7（W50）填数。
2. **法甲第 12 轮赛果**：11 月 27–29 日（Brest–Paris FC；Angers–Lens、Le Havre–Strasbourg、Le Mans–Lille、Nice–Troyes、PSG–Lorient；Auxerre–Marseille、Toulouse–Rennes、Lyon–Monaco）。P4 正文、P4 “À SUIVRE”、P7 预告、P8 Q111 均写作赛程 + “Les résultats de la 12e journée seront dans le VOL.7”；VOL.7 填数。注意：12 月初踢的是第 13 轮，不是第 12 轮。
3. **法甲第 13 轮赛果**：12 月 4–6 日（Toulouse–PSG；Lille–Auxerre、Lens–Le Havre、Monaco–Angers、Paris FC–Le Mans、Strasbourg–Lorient；Troyes–Lyon、Rennes–Brest、Marseille–Nice 20 h 45）。P4 正文写作赛程预告；VOL.8 填数（VOL.7 约 11 月 30 日冻稿，赶不上 12 月 4–6 日的第 13 轮）。
4. **Téléthon 筹款总额**：12 月 4–5 日募捐，周末结束时（周日晚上）公布总额。P1 导语写 “Le total, dimanche soir.”，P4 正文、“À SUIVRE”框、P6 日程图脚注与 P7 预告（法文 + 中文）均已改指 VOL.8；VOL.8 填数。
5. **读者来信（F-MAIL 规则）**：投稿只认用户直接发来的；用户未直接发来投稿即无来信，**不查邮箱、不核实邮箱状态**。本期 P7 读者园地为标注明确的编辑部示例（见 §二.4）；入仓前不核查邮箱。
6. **VOL.7 预告素材（不在本刊期）**：法国小姐 2027 选举，12 月 12 日周六、Futuroscope（Poitiers），31 名候选人——不在本刊期（11 月 30 日–12 月 6 日）内，不得作 W49 选题；P7 预告已提及。

## 十、待协调员确认

1. **`tools/freeze.py` 的 OUT 路径 artifact**（W48 KIT §九.2 遗留，未修）：复本写 `<out>/build-copy/svg/`，比对却查空的 `<out>/svg/`；本次从核心目录运行（`--build .`）比对正确，待工具负责人修复。
2. **`svglib.py` `wrap()` 选项合并是否上收**（W48 KIT §九.3 遗留）：改动在 W47 核心的 `svglib.py` 副本（W49 原样沿用）；如认定为通用缺陷类修复，请决定是否合入仓内 `tools/` 或各核心模板。
3. **字号阶梯与中文数字空格两项观察**（沿用 W48 KIT §七写法）：P1 显示标题 53px=39.75pt（规范头条 40–45pt，下限差 0.25pt），P2–P6 文章标题实测 32px=24pt（规范次级标题 22.5–24pt，恰为上限，合规）；讲解层中文数字带空格（`11 月 18 日星期三` 等），§1.1“中文里的数字不加空格”按本项目既有解释适用于页脚/页码行等家具（`第1版／共8版`已合规），W48 同样 shipped，留待协调员裁定是否全刊统一。
4. **本期自查结论**：构建者自查两轮零问题（第 1 轮 5 处缺陷已修并重验；第 2 轮渲染 + 8 版卡面目视零问题，freeze ok: 8，印/网文字层逐字节一致）；独立校对第 1 轮发现 F1–F5、C1、M1–M4 共 10 项，已全部修复并重渲染、重跑全部门禁、再做一轮全量自校零新问题（见 §八第 3、4 轮）；独立校对第 2 轮复核首輪 10 項全部已修乾淨，新發現 F6 + M5 + M6 共 3 項，亦已全部修復並重渲染、重跑全部門禁（見 §八第 5 輪）；**最终定稿由独立校对员第三轮复核，本 KIT 不宣布定稿**。
