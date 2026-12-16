# Proofread round 2 (independent) — W52 zh-tw-it, VOL.9

NOT FINAL — 18 defect groups below. One full independent round was
completed; it was not zero-problem, so this edition is not FINAL.

Scope: SOP (weekly-direct/SOP.md), generic proofreader brief, edition
KIT/SYNC-LOG/proofread-round1 (treated as untrusted and re-verified),
core-zh-tw FINAL round 4, W51 zh-tw-it KIT as convention reference.
Traditional Chinese text checked verbatim against the core; every
Italian explanation string (notes, heads, word lists, chart gloss,
golden phrases, clinic, ABSTRACT, all 150 answer notes) checked
against the core English and the Chinese stem/article. No source
file was modified; no insert/commit/push.

## SHA re-verification (all match dispatch)

Edition: text d62a556fc807b499db480acaff2fc9cf58314fd3aec96a39bf9ae6c8b3c215e5
51,970 B; print 4bb335f7ae351bdfc39a69f110c4d83b4d49f7b8521b8ef8f1187f64c3732d0a
1,135,152 B; web 4e96857bb638cb2f0b9e61c10b4c35670996f8493963cb451d2cac860b5570a1
903,283 B; ABSTRACT 4fffb97c557dcec55556ff627f2ebcc4bf4b33f5a5a1299d7d954596b94ab674
615 B.
Core: text be28c8dc4596a3412e03df35425f41dc463ae6da2ed066b642bb7ad84aa04bfd
49,446 B; print 392ed9bb524eb504343fc4d2444dde40cdd8f16d8b808803e1b5ac85123a972e
1,137,577 B; web cbd344583b63339ca6161135b6f9509e621d974ad22d7da819d8043da1959114
905,689 B; ABSTRACT b866c129fa7e759ab4df7d6e1f92310315d0a19b48df18d5ce6d3960632f9c04
465 B.

## Mechanical gates (self-run, measured)

- occlusion_audit.py svg: 0 flags (positive control fired, rc=0).
- boxtitle_check.py: 46 titles, 609 body lines, 0 DEFECT / 0 OBSERVE
  / 0 marginal.
- freeze.py diff --strict-cjk: rc=1 adjudicated pass — added CJK
  36 multiset = 義大利語 furniture only (masthead + 8 footers);
  edition CJK charset − core = {義}, core − edition = {英};
  added Latin strings 453 = Italian layer. CJK sequence diff of
  text.md: only 英文講解 -> 義大利語講解 x9; all other Chinese
  (articles, stems, options, keys, numbers, dates) verbatim.
- p8.py compare --total 150: CLEAN, missing=[], extra_count=0,
  uncertain=[], keydiff=[]; 150/150 noted both sides.
- Scratch rebuild (own scratch, sources copied out, run.py not run
  in the edition dir): TOTAL 150 (A2 44 / B1 74 / B2 32; by page
  10/18/18/18/18/18/12/38; 單選 67 / 完成句子 54 / 配對 16 /
  完形單選 12 / 寫作 1), zero FLOW OVERFLOW / HEAD TOO WIDE;
  checks.py PASS; rebuilt 8 SVGs byte-identical to edition svg/.
- TO-FILL: 19 in SVG and text.md, same dates in same order as core
  (2026-12-21 x2, 2026-12-27 P3, P4 2026-12-20 x8 + 2026-12-27 x5,
  P5 2026-12-26 x3); none filled.
- PDFs: 8 pages each, 1462.5 x 2025 pts; pdftotext -layout print
  == web byte-identical, 110,253 B each; pdffonts CJK faces TC
  only (Noto Serif/Sans CJK TC, no SC/JP) in both.
- CJK<->Latin junction scan (PDF ink bboxes, own script): print
  and web each 1,144 junctions, min gap 0.30 pt, negative 0.
- Per-page minimum font pt: P1 12.0, P2-P5/P7 11.62, P6 12.75,
  P8 9.75 — matches KIT. Model text 132 chars.
- 8 cards visually inspected page by page: no overflow, overlap,
  footer collision or broken Italian wrap; captions match images
  (harbour c.1920 public-domain photo captioned as such).
- Weekdays verified with date -d (Asia/Taipei): 2026-12-20 Sun,
  21 Mon, 22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun,
  28 Mon, 31 Thu; 2027-01-01 Fri, 01-03 Sun. All match text.
- ABSTRACT: Italian, one line, no ASCII double quote (615 B).
  Content defect in it: item 1 below.
- No `con dei/degli/delle` partitive misuse and no unfused
  di/a/da/in/su + article found in text.md, sources or SVG.
  Deadline `entro` is inclusive where used (entro il 4 dicembre,
  entro il 24 dicembre, entro le 17:00) — but see item 3.
- Answer arithmetic rechecked (500+500, 10-3, 1.280-180,
  13 Nov-27 Dec = 45 days, 111-82, 82+74, 111+139, 1.800x2,
  21-24 Dec = 4 days, 22-25 Dec = 3 days): all correct.
- Photo credits and text.md page headings remain English, as in
  W51 zh-tw-it convention; not counted as defects.

## Defects (location / current / should be / basis)

1. ABSTRACT.txt — "a Hong Kong (Natale e giorno dopo Natale)".
   Should be: Natale e la prima domenica dopo Natale (27 dicembre).
   Basis: Chinese P1: 香港是聖誕節和聖誕節後第一個周日兩個公眾假期
   (25 and 27 Dec; 26 Dec is the Saturday of the 連假, not the
   second Hong Kong public holiday named in the text). The
   abstract follows the core English "Boxing Day" against the
   Chinese article.

2. P1 note "poi tre giorni di festa da venerdì 25 dicembre";
   P7 A2 head "Parole di festa" and "Quattro parole di festa".
   Should be: tre giorni di riposo consecutivi; Parole dei giorni
   liberi (or equivalent). Basis: 連假 = consecutive days off;
   26-27 Dec 2026 are Saturday/Sunday, not festival days. Same
   string 連假 is elsewhere giorni liberi / vacanza.

3. P2 gift note — "spedisci entro le 17:00 del 23 dicembre con
   T-Cat, o del 22 dicembre con 7-ELEVEN".
   Should be: o entro le 17:00 del 22 dicembre con 7-ELEVEN.
   Basis: Chinese gives the 17:00 deadline for both carriers
   (最晚12月23日下午5點前 / 最晚12月22日下午5點前); the elliptical
   "o del 22 dicembre" is ungrammatical and drops the deadline.

4. Bare "dollari" for Taiwan dollars: P2 "due regali da 500
   dollari", P5 "due biglietti da 1.800 dollari", answer 25
   "200-1.000 dollari" (answer 15 gives no currency at all).
   Should be: dollari taiwanesi throughout. Basis: core NT$500 /
   NT$1,800 / NT$200-1,000; the P2 note itself correctly says
   dollari taiwanesi, answer 40 dollari di Hong Kong.

5. P3 notes (x2) — "le mostre del Palazzo chiudono il 27
   dicembre". Should be: le mostre del Museo del Palazzo
   (Nazionale) chiudono... Basis: 故宮多檔展覽 = National Palace
   Museum exhibitions; answer 34 and the KIT itself say Museo
   del Palazzo. "Del Palazzo" alone loses the museum proper name.

6. P3 Santa note — "aperto fino all'1:30 la vigilia".
   Should be: aperto fino all'1:30 della notte di Natale (del
   25 dicembre). Basis: 平安夜延長到凌晨1點半 = the night of
   24-25 Dec; "l'1:30 la vigilia" reads as 1:30 on Christmas Eve
   itself.

7. P4 HBL note — "Ultime otto squadre maschili: [TO-FILL
   2026-12-20]". Should be: Le otto squadre maschili qualificate
   (ai quarti): ... Basis: 男子組八強名單 = the eight teams that
   advance; "ultime otto" means the last/bottom eight.

8. P4 timeline head — "dalla maratona alla finale HBL".
   Should be: dalla maratona alla chiusura dell'HBL (all'ultimo
   giorno dell'HBL). Basis: 12/27 HBL女收官, girls' preliminary
   second stage 19-27 Dec; Italian "finale" is a final match,
   which the text does not state.

9. P5 exam note — "Gli esami finali riempiono il 21-25 dicembre
   alla NTU e il 21-24 dicembre alla NTHU e alla NSYSU. Gli
   studenti ripassano tra solstizio e vigilia di Natale".
   Should be: Gli esami finali vanno dal 21 al 25 dicembre alla
   NTU e dal 21 al 24 dicembre alla NTHU e alla NSYSU; si studia
   anche il giorno del solstizio e la vigilia di Natale.
   Basis: 冬至吃湯圓那天要考試，平安夜還在考試 — exams fall ON
   the solstice day and Christmas Eve, not merely between them;
   "riempiono il 21-25 dicembre" is also ungrammatical.

10. Answer 66 — "Yonezu: primo solista giapponese al Dome".
    Should be: primo cantante solista giapponese a tenere un
    concerto da solista al Taipei Dome. Basis: 第一位在大巨蛋開
    個人演唱會的日本個人歌手; current wording drops cantante,
    Taipei and the solo-concert scope of the record.

11. P6 note — "Chi allunga il ponte combatte in due ondate di
    prenotazione". Should be: Chi allunga il ponte affronta due
    ondate di prenotazione. Basis: 訂票戰要打兩波; "combatte in
    due ondate" is not Italian for fighting two booking waves.

12. 加開/加班車/疏運 rendered with extra/feste: P6 chart head
    "Treni extra delle feste", answers 97/135 "Il trasporto
    delle feste è shuyun" / "Trasporto delle feste: shuyun",
    answer 105 "Treni extra: shuyun", answer 99 "28 treni
    notturni dopo Capodanno".
    Should be: Treni aggiuntivi dei giorni di riposo consecutivi;
    Il trasporto dei giorni di riposo è shuyun; Treni aggiuntivi:
    shuyun; 28 treni aggiuntivi per il rientro di Capodanno.
    Basis: 連假加開班次 / 跨年散場加班車28列次; extra is a calque,
    feste mislabels the 連假 (see item 2), and "notturni" drops
    both aggiuntivi and 散場.

13. 台鐵 rendered bare "ferrovie" against "alta velocità": P6
    chart gloss "ferrovie +111 / +139", Tre domande "Alta
    velocità o ferrovie?", answers 83/94/96/128/138 "le ferrovie
    aggiungono...". Should be: ferrovie convenzionali (di
    Taiwan) consistently, as the P6 note's first mention
    "le ferrovie taiwanesi". Basis: 高鐵 vs 台鐵 are two distinct
    operators; high-speed rail is also ferrovie, so the bare
    word blurs the chart's contrast. (高鐵 itself is correctly
    generic alta velocità, no brand.)

14. P7 B1 head — "Viaggi, esami" for 訂票考試的話.
    Should be a head covering booking + exams, e.g. "Biglietti,
    esami" (fit to be re-measured) or "Prenotazioni, esami".
    Basis: the column teaches 疏運/拼假/交換禮物/期末考 and closes
    訂票要趁早; Viaggi covers travel in general, not 訂票, and
    neither word covers 交換禮物. KIT records the head was
    shortened only for width (Viaggi ed esami 424.3 > 422.5).

15. P7 B2 word list and answer 109 — "giorno festivo pubblico"
    / "Hong Kong dice giorno festivo pubblico".
    Should be: giorno festivo ufficiale. Basis: 公眾假期 as the
    Hong Kong term for 國定假日 (Q109 香港怎麼說國定假日） is an
    official public holiday; pubblico is a word-for-word calque.

16. Answer 111 — "I posti liberi non hanno posto assegnato".
    Should be: I posti senza posto assegnato non sono numerati
    (non richiedono la prenotazione del posto). Basis: Q111
    高鐵自由座是什麼意思， correct B 不用對號入座， distractor A
    免費座位； "posti liberi" means free/available seats and
    echoes the wrong option, contradicting the P7 list's own
    "posto senza prenotazione" and the KIT's "posti senza posto
    assegnato".

17. Answer-note weakening/ambiguity group:
    - 88 "Prenotazioni aperte il 26 novembre a mezzanotte" ->
      alle 00:00 del 26 novembre. Basis: 11月26日凌晨0時；
      "a mezzanotte" on the 26th is ambiguous with the night of
      26-27 Nov.
    - 91 "potrebbero avvicinarsi a 14 gradi" -> potrebbero
      scendere fino a 14 gradi. Basis: 北部低溫可能下探14度
      (may drop to 14); avvicinarsi only approaches 14. The P2
      note correctly has "far scendere... vicino a 14 gradi".
    - 90 "Prospettive invernali: media più calda" -> media da
      normale a più calda. Basis: 平均氣溫正常到偏暖 (normal to
      warmer); current wording drops the normal end of the range.
    - 87 "Alta velocità a Natale: 907 treni in tutto" -> Alta
      velocità nel periodo di Natale: 907 treni in cinque giorni.
      Basis: 五天一共907班次 (24-28 Dec), not Christmas Day alone.

18. Smaller mistranslations against the Chinese (core English
    shares some, Chinese is the authority):
    - P7 golden phrase "Prima prenota i biglietti, poi organizza
      la vacanza" (cf. answers 92/149 "Prima prenota, poi
      organizza") -> poi organizza il programma dei giorni
      liberi. Basis: 先訂票，再排連假的行程 — what is planned is
      the itinerary, not the holiday itself.
    - P2 "poi il pranzo delle feste" -> poi il grande pasto di
      Natale. Basis: 週五到週日連假再吃聖誕大餐； pranzo adds a
      lunch the text does not specify.
    - P5 "I titoli dei film cambiano per città: Dune - Parte tre
      è Shaqiu a Taiwan" -> I titoli cambiano tra Taiwan e Hong
      Kong: Dune - Parte tre è Shaqiu: Parte tre a Taiwan...
      Basis: 台灣叫《沙丘：第三部》，香港叫《沙丘瀚戰：第三章》;
      Taiwan is not a città and Shaqiu alone is not the full
      Taiwan title.
    - P5 gift note "le carte regalo sono la scelta sicura" ->
      carte regalo e bustine fortunate sono la scelta sicura.
      Basis: 商品卡和福袋成了安全牌； 福袋 dropped.
    - P4 marathon note "9.000 corridori per la maratona e 19.000
      per la mezza" and answers 48/54 "La maratona parte alle
      6:30" / "Posti maratona: 9.000" -> 9.000 posti per la
      maratona intera...; La maratona intera parte alle 6:30;
      Posti maratona intera: 9.000. Basis: 全馬名額9,000人 (cap,
      not starters), 全馬6點30分 vs 半馬7點.

## Verdict

NOT FINAL. Fix items 1-18 in the build sources, re-render, and
re-run a full independent round; mechanical gates above must stay
green and the four SHA will change.
