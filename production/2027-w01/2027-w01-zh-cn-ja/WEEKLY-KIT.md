# Lucerna 简体中文周报 VOL.11 — WEEKLY-KIT（2027-w01-zh-cn-ja）

刊期：2027-01-04（周一）–2027-01-10（周日）。目标语：简体中文；
读者母语：日语（讲解层全日语原生撰写，词条带日语释义）。
状态：builder 构建 + 自校 round1 完成，待独立校对；未 insert、未 commit、
未 push。未自认证 FINAL。

## Core sync

- 核心：production/2027-w01/core-zh-cn（讲解层英文），FINAL text SHA
  9a90fed8c0285543a4fbc6f9de5bda3ba1739bad9e2662af1bb752fffd509fcc
  （49,534 B）；print 27bd7c64…（879,701 B）；web 0f2c9aa2…
  （717,357 B）；ABSTRACT 56b3993b…（398 B）。
- 核心层逐字不动（freeze diff 移除 CJK 字符总数 0）；只译讲解层：
  小字译注、词表、题干说明、答案简析、图注家具、页眉页脚、刊别徽章。
  报头可见配对徽章：简体中文正文　日本語解説　簡体字中国語の本文、
  日本語の注釈。注前缀「注釈｜」，页脚「简体中文正文　日本語解説」，
  页码「第{n}ページ／全8ページ」。
- TO-FILL 7 项/8 处原样保留（TO-FILL-1×2、2–7 各×1，带到期日），
  无答案依赖之，未编数。
- 翻译经 scratch map.json（352 条、449 处替换，两阶段先核次数后写）
  + 计数断言的定点修正（P8 漏译注 1、P1 gloss 缩短、P8 D 标题缩短、
  P6 框题缩短、交界 8 处）。assets 与核心逐字节相同（diff -rq 干净）。

## Fonts（双 CJK 分层，Method C）

svglib.py = W53 zh-cn-ja 双面版（与现核心 svglib 差异纯为双面补丁 +
_D5_READER="cjk"，D1/D2 尾空格修复在内）：核心简体中文走 SC 面
（TTC 索引 2），日语讲解走 JP 面（TTC 索引 0），in-band layer markers
（LAYER_READER/LAYER_CORE）选面；假名恒 JP，汉字仅读者层 JP，
中文引词 marker 包裹走 SC。pdffonts print/web：Noto Serif/Sans CJK
SC + JP 两面（无 TC/KR）+ Newsreader + UnifrakturMaguntia，
emb/sub/uni 全 yes。

## Build 复现命令

```
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-zh-cn-ja
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py --textmd
# 渲染须持 render 锁 + 内存门（available ≥500MB），中间件放 scratch：
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw.pdf> <print-jpeg.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-jpeg.pdf> Lucerna-VOL11-zh-cn-ja.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw.pdf> <web-jpeg.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <web-jpeg.pdf> Lucerna-VOL11-zh-cn-ja-web.pdf
```

渲染锁记录：/home/hatch/workspace/weekly-git/tools/render.lock.d 原子
mkdir claim，owner.txt 写名字+pid+UTC，只删自己建的锁。首渲 claim
2026-12-28T21:11:48Z（available 1367MB，前台 20 秒轮询 5 次），
修正后重渲 claim 21:27:00Z（available 1423MB），均全程持锁、
完后只释放自有锁。中间件在 scratch-fanout-zh-cn-ja。

## Measurements（2026-12-28 实测）

- run.py：TOTAL 150（A2 59 / B1 65 / B2 26；P1 10 / P2–P6 各 18 /
  P7 12 / P8 38），零 FLOW OVERFLOW / HEAD TOO WIDE。
- freeze.py baseline：核心 8/8 SVG 复现一致，核心完整性复核通过。
  freeze.py diff --strict-cjk rc=1 裁定：新增 CJK 4,310 字 = 日语讲解
  层；移除 CJK 字符总数 0（核心中文无一字丢失，removed 串为家具与
  重排碎片）。JP 面普查：731 节点 / 4,287 字 / 236 个唯一汉字，
  全为日语字形（単・実・対・帰・広・戦・応・発・読・課・貨・買・
  開・間等），简体独有字形 0。
- p8.py compare：core 150 / edition 150，CLEAN，missing=[]，
  keydiff=[]。
- occlusion_audit.py（阳性对照 selftest 通过）：0 flags。
  boxtitle_check.py：65 titles、744 body lines，0 DEFECT / 0 OBSERVE /
  0 marginal（首跑 P6 框题 +21.8px 已缩短重渲）。spill_sweep.py：
  39 boxes，0 SPILL（175 OBSERVE 为邻框文本）。
  pdf_edge_scan.py：8 页 0 TOUCH / 0 NEAR。style_check.py rc=0，
  badges 135 无 mismatch，P8 最小字号 9.98pt（≥9.75pt 下限）。
- CJK↔拉丁/数字交界扫描：假名交界最紧 −2.3px（墨盒口径，含
  レベルA2 类）；已修金句页码空格、「一文」、byline レベル A2；
  P6「割合はLucerna」墨迹间隙实测 6px 无重叠。8 卡逐版目检：
  无溢出/重叠/豆腐块，徽章配对可见，图注与图相符。
- print PDF 1,124,070 B；web PDF 961,749 B（双 CJK 面，家族典型，
  W53 同版 1,166,142 / 1,003,800 B）。pdfinfo 两版均 8 页
  1462.5×2025pt。pdftotext print = web 逐字节一致，各 53,048 B。
  渲染差（pdftoppm 72dpi 逐页平均绝对差/255）：8 页均值 0.000405
  （≤0.0005）；P1 0.001609（大图降尺寸，核心同值）。
- P8 答案末行真实 baseline 1892.8pt，页脚线 1947.0pt，未侵入页脚带。
- 日期星期 date -d（Asia/Shanghai）复核：1月4日周一、5日周二、
  7日周四、8日周五、9日周六、10日周日、15日周五、20日周三、
  2月6日周六，与版面一致。
- 四 SHA（sha256sum 实测）：
  - text 2027-w01-zh-cn-ja.text.md：3242bde54d3bef4382a5a05cbfc06bc779c4bafac712cd9613590b45dbaebe09（54,358 B）
  - print Lucerna-VOL11-zh-cn-ja.pdf：0d89e78b7d1dedb7a9b993efe0e3f6a53549df13a83bf937d2f0bc637add13a2（1,124,070 B）
  - web Lucerna-VOL11-zh-cn-ja-web.pdf：d78713cf828732440db786c54c0f759771662f0bb2064de0faf869e9b6a870a8（961,749 B）
  - ABSTRACT.txt：558277f68c89868337065ece703ef86b351b205842a34f28825cd00dfc31716f（684 B，日语单行，无 ASCII 双引号，含「今週の話題を素材にした150問の練習」）

## Proofread record

builder 自校 round1 见 proofread-round1.md（含 5 类自校修复）。
未自认证 FINAL，待独立校对。

## 红线合规

核心层逐字不动；讲解层全日语；简繁独立（未参考繁體版）；TO-FILL
原样保留；版面无内部结构标签（VOL/版号/补填框照核心惯例）；
英文残留仅专名（Lucerna/CBA/12306/图片署名）。
