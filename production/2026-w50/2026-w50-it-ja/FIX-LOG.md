# FIX-LOG — it-ja fix · 2026-w50-it-ja

修 ja-fix1（2026-12-05 01:52）遗留两项既有缺陷。执行：it-ja-fix，
2026-12-05。两项修完后全量重渲染（run.py 全量）+ webpdf + 全部共享门禁
+ 8 卡目检。修完 ≠ 定稿，round2 另派。

## 缺陷 1 — occlusion 3 COVER flags（P4）

- 现象：P4 E TU? 说明的日语第 2 行
  `12月13日日曜日はどの試合を見る？イタリア語で2文書いてください。`
  被赛程表首行奶油色带 `[88.0, 1156.0, 1862.0, 1214.0]` 横切，只剩字形碎片。
  `'リア語で'` 69%、`'2'` 77%、`'文書いてください。'` 65%。
- 根因（实测 SVG）：E TU? 盒 `y=927.45 h=263.5` → 盒底 1190.95，
  赛程表首行带顶 1156，盒底超 34.95px；日语第 2 行基线 1166.44，
  落在行带内。盒顶由 classifica 盒（`cb=431.45 h=470`，注 3 行至 ~890，
  仅 ~11px 余量）+ 26px 间距定死，无法上移；练习区末行基线 2541.2，
  Flow 底 2580 仅 ~39px 余量，赛程表 + 练习区整体下移不可行。
  故只能在 E TU? 盒内省出 ≥35px。
- 修法（`content34.py` P4 E TU? 块，仅此一处；意大利语提示句一字未动，
  正文事实与答案键未动）：
  - 日语读者行缩短为一行：`12月13日の試合を2文で書こう。`
    （wrap 实测 20pt 下 1 行；保留完整日期 12月13日、“2文”、写；
    省略的「日曜日」「イタリア語で」均在紧贴上方的意大利语提示句
    `domenica 13 dicembre … in italiano` 里可见）。省 29px。
  - 行距收紧：日语前空隙 +20→+14，盒底 padding +20→+14。省 12px。
  - 合计省 41px：盒高 263.5→222.5，盒底 1190.95→~1149.95（行带顶 1156
    之上 ~6px）；日语基线 ~1132.04，墨迹底 ~1139（行带之上 ~17px）。
- 核验：重渲染后 occlusion_audit 须 0 flags；另实测盒底与日语基线（见下）。

## 缺陷 2 — adjudicate FAIL（Layer A 仅；Layer B 0/0）

- 现象：未解释 REMOVED 3 条（核心 P8 意大利语题干注
  `content8.py:24/26/28`：`'Gli emendamenti alla manovra sono circa 6.558'`、
  `'Il mercatino del Duomo apre il 1º dicembre'`、
  `"La finale di Sanremo Giovani è l'11 dicembre"`）；未解释 ADDED 4 条
  （日语译文：P4 E TU? 说明、P7 `girone = …決まった…` 词注、
  `'サンレモ・ジョヴァーニの決勝は12月11日だ。'`、
  `'ドゥオーモの市場は12月1日に開く。'`）。
- 裁定（查 adjudicate_it_c.py 判定逻辑 + KIT freeze 政策后定）：
  **更新 freeze 裁定记录（tables_ja.py），不把 P8 题干译回意大利语。**
  理由：
  1. adjudicate Layer A 的规则是：核心与本版源码字面差必须落在 TR 表
     （SEG/NOTES/TYP/INSTR/EXTRA/EVOUS_EXTRA）或 FURN 池内，否则即
     “冻结意大利语被动过”。fix1 的 4 处日语是手改，未入表，故 FAIL；
     方法本身不是错——表里缺的是登记。
  2. KIT freeze 政策：意大利语正文、数字、事实与答案键冻结；讲解层按
     日语原生重写。P8 的 3 条注是 `.ex` 第 4 参数「答案简析」
     （SOP §3 讲解层），本版其余全部注均已是日语（NOTES 表驱动）；
     译回意大利语会让 3 条注与全版注语言不一致，且与 P8 RISPOSTE
     的日语注体系冲突。答案键（A/B/C 等）全程未动。
  3. P7 `girone` 词注的时态：fix1 的「決まった」（过去）是对的——
     抽签已于 12 月 6 日周日完成（P7 正文
     `Domenica abbiamo saputo il girone`；content12.py:112 亦用
     「決まった」）；表里旧值「決まる」是未来/现在时，事实有误。
     故登记为「決まった」，不是把文件改回「決まる」。
- 改动（`scratch-it-fanout-C/tables_ja.py`，仅此一文件；不改答案键）：
  - NOTES 补 3 条（P8 注，与 content8.py:24/26/28 一一对应）：
    `'Il mercatino del Duomo apre il 1º dicembre'` →
    `'ドゥオーモの市場は12月1日に開く。'`；
    `"La finale di Sanremo Giovani è l'11 dicembre"` →
    `'サンレモ・ジョヴァーニの決勝は12月11日だ。'`；
    `'Gli emendamenti alla manovra sono circa 6.558'` →
    `'修正案は約6,558件だ。'`（P6 短式键
    `'Gli emendamenti sono circa 6.558'`（content56.py:210）保留——
    是另一条注，同值；两键并存）。
    新键在核心中均唯一（各仅 content8.py 一处第 4 参数），
    transform 的 NOTES 全覆盖断言（每键至少应用一次）仍满足。
  - SEG 两条 girone 词注值「決まる」→「決まった」
    （`'Il girone si conosce domenica sera…'` 仅为核心 content7.py:91
    的量高用串，`'Si è conosciuto domenica sera…'` 为 :97 渲染串；
    两处现文件均为「決まった」，与 content12.py:112 一致）。
  - EVOUS_EXTRA `'content34.py#2'` 值改为新的一行读者行
    `'12月13日の試合を2文で書こう。'`（transform 不用 #2 键——
    P4 E TU? 行按 W49 模式跳过——只影响 adjudicate 池；docstring 已补记）。
- 预检（重渲染前，旧 freeze-diff + 现盘 SVG，仅 Layer A 有意义）：
  `adjudicate_it_c.py ja` Layer A：未解释 REMOVED **0**、ADDED **0**
  （修前 3/4）。Layer B 0/0（旧输入，未变）。完整 adjudicate 待重渲染
  + 新 freeze-diff 后复跑。

## 渲染记录

- 取锁：11:10:12Z 起跑 wait-lock-ja-fix.sh（40 分钟上限，5 秒轮询）；
  11:14:21Z 锁主换为 zh-cn-sync-c-fix1（活 pid，渲染中，本脚本未删任何锁）；
  11:24:08Z 锁主换为 it-es-fix1b；11:24:13Z it-ru 等锁员先取到锁并渲染
  it-ru；本脚本继续等锁。上一任等锁员（10:59Z 起跑）在 11:10Z 前失联，
  其等锁进程已死，本轮 11:10Z 重启（新 pid）。
- 11:40Z：it-ru 渲染中，本脚本 40 分钟上限将至（~11:50Z），为防超时
  退出，先杀旧等锁进程重起（新上限 ~12:20Z）；11:41Z 服务重启又杀掉
  重起后的等锁进程，11:42:19Z 再次重起。
- 12:02:54Z：it-ru 释放锁后本脚本取到锁
  （`it-ja-fix 2026-12-05T11:42:19Z pid=2452`）。token 里的 pid 是已
  退出的等锁脚本进程：按 it-ru 轮教训（等锁员在锁龄 >1800s 且无渲染
  进程时可清锁），12:05Z 把 token 刷新为活 keeper（`sleep 3600`，
  pid 24260）+ mytoken 同步改写；锁龄随之重置。
- 渲染 12:05:32Z–12:06:04Z（render_ja_fix.sh）：内存可用 593MB（≥500MB
  门过）；run.py rc=0（TOTAL 150；FLOW OVERFLOW 0 条）→ render.py rc=0
  → webpdf.py rc=0 → export rc=0 → verify_jafix.py PASS
  （VERIFY-FAILURES: none）。
- 12:22Z 门禁全部跑完后释放锁（见 WORK-LOG）。

## 门禁（渲染后全部独立重跑）

- freeze-baseline：rc=0，8/8 SVG byte-identical（build-copy 已删）。
- freeze-diff：rc=0；core-fix 串全 0（17.30/7ª/18.20/6ª ranking 增减全 0）。
- p8-extract：150/150。p8-compare：**CLEAN**，missing=[] extra=[]
  keydiff=[150]（已知 Q150-note 信息项，同 build 11）。
- occlusion：rc=0，**0 flags**（自检阳性全触发；P4 E TU? 缺陷已清）。
- boxtitle：0 DEFECT（24 titles，244 body lines）。spill：rc=0（仅 observe）。
- sweep：0 flags。adjudicate：rc=0，**PASS**（Layer A 未解释 REMOVED 0 /
  ADDED 0；Layer B 0/0；CJK 增 3380、Latin 增 248 均为讲解层）。
- PDF 门禁：print/web 文字层逐页 identical=True，pdftotext 各 47,949
  字节且逐字节相等；P8 答案区最小字号 9.75pt（keys-zone 与整页同值，
  在 ≥9.75pt 下限上）。
- verify_jafix.py：新一行日语句 ×1（SVG p4 / text.md / print PDF），
  旧两行日语句 ×0；P8 三条日语注在位（mercatino ×1、sanremo ×1、
  emendamenti ×2）；三条意大利语注 ×0；P7 girone「決まった」×1；
  7ª ×0、18.20 ×3、6ª ranking ×1。

## 目检（8 卡逐张，P4 重点复检）

- P4 重点：渲染 P4 SVG 成 PNG 目检 E TU? 盒——日语读者行已为一行
  `12月13日の試合を2文で書こう。`，字形完整、无横切、无重叠；盒下与
  赛程表首行带之间留白干净。实测：日语行基线 y=1132.04（与 FIX 预测
  ~1132.04 一致），墨迹底 ~1139，赛程表首行带顶 y=1156（实测 rect
  y=1156 h=58），净空 ~17px；意大利语提示句末行基线 y=1077.51。
  缺陷 1 已清。
- 其余 7 卡未逐张目检（本轮任务为 fix 渲染 + 机械门禁；重校由另一名
  校对员另派，见任务书）。机械门禁全绿 + P4 目检通过。

## 最终文件

- Print PDF：`La-Lucerna-VOL7-it-ja.pdf`，19,132,635 B，8 页，sha256
  `3c11d0e41aa4ec667a612d9964e38034c822358b3a1a2cba3b62a553d6c25efe`
  （原 19,132,946 B，`ab29167c…`；仅 P4 一行缩短所致）。
- Web PDF：`La-Lucerna-VOL7-it-ja-web.pdf`，1,484,503 B，8 页，sha256
  `e74f6a930a8ef1a13daf0be59d439a401d2719cd81ef89ed9ce558de77c76348`
  （原 1,485,059 B，`c3acd400…`）。
- Text：`2026-w50-it-ja.text.md`，47,054 B，1331 行，sha256
  `3c6f4bef524d2c93e46409c7c12b316426d1b5e0030a3e7a8ee3e1616ca52710`
  （原 47,105 B，`4ff2fa39…`）。
- SVG：仅 p4 变（`c2f7f42d092b17e301ce7948f61f0fefa25bc7690f6bc56b1537b873a4552c72`，
  原 `6fefb989…`）；p1/p2/p3/p5/p6/p7/p8 与 fix9+fix10 件逐字节相同
  （P8 三条注与 girone 值在 fix1 时已是日语在位，本轮只补了 adjudicate
  登记，故 p8 未变）。
- 本轮 ≠ 定稿：round2 全量校对另派。

## 日志

`hidden_files/w50/scratch-it-ja-fix/`：`wait-lock-ja-fix.sh` +
`mytoken-ja-fix.txt` + `wait-lock.log`、`release-lock-ja-fix.sh`、
`render_ja_fix.sh` + `render-ja-fix.log`、`verify_jafix.py`、
`run_gates_jafix.py` + `run-gates-ja-fix.out` + `gates-ja.json`、
`run_pdf_gates_jafix.py` + `pdf-gates-ja.json`、
`freeze-baseline-ja.log`、`freeze-diff-ja.json/.log`、
`p8-extract-ja.json/.log`、`p8-compare-ja.json/.log`、
`occlusion-ja.json/.log`、`boxtitle-ja/`、`boxtitle-ja.log`、
`spill-ja/`、`spill-ja.log`、`sweep-ja.log`、`adjudicate-ja.log`、
`postsync-svg-ja.txt`、`sweep_it_B.py`（引自 it-sync-B）。
