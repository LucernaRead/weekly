FINAL — 2027-w01-zh-tw-it 独立校对 round 3（核心句同步后全轮重校），整轮零问题。

范围：SOP+校对口径全文；FIX-LOG/SYNC-LOG/KIT/round1-2 已读但不作证据；
print 全文逐版精读（繁体核心+意大利语讲解层）、150 题答案逐题对题面/
正文/图表复核、8 张 cards 逐版目检、机械门自跑。未改文件（本报告除外），
未发布、未 git、未参 zh-cn。

同步句：P6「比連假前多兩天、後多一天，共多三天」逐字在位（源 content56.py
与印刷版一致，印刷跨行断于「後/多一天」为排版折行）；算术自洽：连假
2/4-10 七天，高铁疏运 2/2-11 十天，前多 2 天（2/2、2/3）、后多 1 天
（2/11），共多 3 天，与长条图 7/10/11/21 及题 84/85/93-96 答案一致。

文本与答案：
- 意大利语讲解层全读者语：栏目/框题/图注/In italiano 框/你呢/金句译文/
  易错诊所/答案简析 1-150/页脚/ABSTRACT 逐项读毕，拼写、重音、性数、
  变位、标点无误；英文残留扫查 the/and/Page 0（Quiz/Culture/Sport 亦
  意大利语用词，专名/拼音/CC0 出处除外）。注释词均真实见于正文。
- 配对徽章可见：P1「繁體中文正文 / Testi in cinese tradizionale,
  spiegazioni in italiano」，每版页脚 Spiegazioni in italiano。
- 编号 1-150 连续无缺重，级别徽章/版序/跨版引用（第2/3-5/6版、金句
  p.1-6）与正文一致；配对题 25-28/43-46/61-64/79-82 逐项对。
- 算术复核：10-7=3、21-11=10、2/1-11=11 天、1/23-2/4=13 天、
  18-23 时=5 小时、15-18 时=3 小时、小寒到大寒 15 天、1/4-1/10 间隔
  6 天、1/4-1/22=18 天、寒假 1/21-2/10=21 天，均对；范文实测 126 字。
- 日期星期 date -d Asia/Taipei 复核：1/4 周一、1/5 周二、1/9 周六、
  1/10 周日、1/20 周三、1/21 周四、1/22 周五、1/23 周六、1/31 周日、
  2/4 周四、2/10 周三，与正文全符。
- TO-FILL 印刷 31 处，设计内不阻塞，无答案依赖之（已裁决）。

版面与图：8 版目检无溢出/重叠/压页脚；7 图与图注相符（资料照片均注明
非实拍）、出处 CC0/公版逐图在位；P4 时间轴、P6 长条图比例与数字相符；
pdftotext 个别字（高/夜）提取为替换符，卡片目检字形正常，属提取伪影。

机械门（自跑）：occlusion_audit 0 flags（selftest fired，NEW vs core 0）；
boxtitle_check 46 titles/577 lines 0 DEFECT/0 OBSERVE/0 marginal；
p8 compare CLEAN 150/150 missing=[] extra=0 keydiff=[]；
freeze diff --strict-cjk 新增 CJK 0（每版 -4 家具字，P1 -9）；
pdftotext -layout print=web 逐字节相同（106,843 B），8 页；
pdffonts print/web 仅 Noto Serif/Sans CJK TC 面 + Newsreader，无 SC/JP/KR 面。

四 SHA 自算复核（与派单全符）：
- text 54713e520b9933933c9dc5be30184aaa8e30f1da0eecc3564781bd1e6155e757 / 49,858B
- print 68c5f41cc156d7abbe186573f9413fb685b1c26a8eb6877bb71affb335bae524 / 1,093,899B
- web 576d91145c98a30839e3bdb6e69c0623597baff2179eae622ffa9e80b26c8c64 / 896,548B
- ABSTRACT d3ede53494a3ede7efbbdd895f5d19094e2160a72b02e6ef71e5d6782a8528b5 / 557B
