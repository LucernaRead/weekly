# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8　テストと答え =================
CURPAGE[0] = 8
p = BSPage4()
p.band("テストと答え　Teste e respostas", "Lucerna", "第8面　週の大きなテスト + 全ての答え")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　週のクロニクル", 21, OLIVE, 5)
f.ex("B1", "lacunas", "A", "primeiro dia de trabalho: seg., 4 jan.",
     "仕事始めは、1月4日（___）です。(A. 月　B. 火)", size=13.8, gap=0)
f.ex("B1", "lacunas", "B", "primeiro mercado: ter., 5 jan.",
     "東京都の市場の初市は、1月5日（___）です。(A. 月　B. 火)", size=13.8, gap=0)
f.ex("B1", "lacunas", "A", "cerimónia dos bombeiros muitas vezes qua., 6 jan.",
     "消防の出初式は、1月6日（___）が多いです。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "lacunas", "B", "nanakusa na qui., 7 jan.",
     "七草は、1月7日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "lacunas", "A", "sem voleibol na sex., 8 jan.",
     "春高バレーは、1月8日（___）に試合がありません。(A. 金　B. 土)", size=13.8, gap=0)
f.ex("B1", "lacunas", "B", "Yoiebisu no sáb., 9 jan.",
     "宵戎は、1月9日（___）です。(A. 金　B. 土)", size=13.8, gap=0)
f.ex("B1", "lacunas", "A", "Hon’ebisu no dom., 10 jan.",
     "本戎は、1月10日（___）です。(A. 日　B. 月)", size=13.8, gap=0)
f.ex("B1", "lacunas", "B", "Dia da Maioridade: seg., 11 jan.",
     "成人の日は、1月11日（___）です。(A. 日　B. 月)", size=13.8, gap=0)
f.head("B　一般問題", 21, OLIVE, 5)
f.ex("A2", "escolha múltipla", "A", "o trabalho começa a 4 de janeiro",
     "仕事始めはいつですか。 A. 1月4日　B. 1月7日　C. 1月11日", size=13.8, gap=0)
f.ex("B1", "escolha múltipla", "B", "cerimónia Daihakai às 8:40",
     "大発会の式典は何時からですか。 A. 8時　B. 8時40分　C. 9時30分", size=13.8, gap=0)
f.ex("B1", "escolha múltipla", "B", "nanakusa-gayu na manhã de 7 de janeiro",
     "七草がゆはいつ食べますか。 A. 1月5日の夜　B. 1月7日の朝　C. 1月11日の朝", size=13.8, gap=0)
f.ex("A2", "escolha múltipla", "A", "Dia da Maioridade a 11 de janeiro",
     "成人の日はいつですか。 A. 1月11日　B. 1月10日　C. 1月9日", size=13.8, gap=0)
f.ex("B1", "escolha múltipla", "B", "104 equipas de voleibol Spring High",
     "春高バレーは何チームですか。 A. 51チーム　B. 104チーム　C. 48チーム", size=13.8, gap=0)
f.ex("B1", "escolha múltipla", "C", "51 equipas em Hanazono",
     "花園は何チームですか。 A. 104チーム　B. 48チーム　C. 51チーム", size=13.8, gap=0)
f.ex("A2", "escolha múltipla", "A", "Exame Comum a 16–17 de janeiro",
     "共通テストはいつですか。 A. 1月16日と17日　B. 1月10日と11日　C. 1月23日と24日", size=13.8, gap=0)
f.ex("B1", "escolha múltipla", "B", "a idade da maioridade é 18",
     "成年年齢は何歳ですか。 A. 二十歳　B. 18歳　C. 16歳", size=13.8, gap=0)
f.head("C　読んで答えましょう", 21, OLIVE, 5)
f.para("ユウは高校3年生です。月よう日（4日）には、学校で勉強します。木よう日（7日）には、七草がゆを食べます。土よう日（9日）には、春高バレーの準決勝を見ます。日よう日（10日）には、決勝を見ます。", 15, lh=1.3, split=False)
f.ex("A2", "escolha múltipla", "C", "estuda na escola à segunda-feira",
     "月よう日に何をする？ A. 七草がゆを食べる　B. 決勝を見る　C. 学校で勉強する", size=13.8, gap=0)
f.ex("A2", "escolha múltipla", "A", "come nanakusa-gayu à quinta-feira",
     "木よう日に何をする？ A. 七草がゆを食べる　B. 学校で勉強する　C. 決勝を見る", size=13.8, gap=0)
f.ex("A2", "escolha múltipla", "B", "meia-final de voleibol no sábado",
     "土よう日に何をする？ A. 七草がゆを食べる　B. 春高バレーの準決勝を見る　C. 仕事を始める", size=13.8, gap=0)
f.ex("B1", "escolha múltipla", "C", "vê a final no domingo",
     "日よう日に何をする？ A. 学校で勉強する　B. 七草がゆを食べる　C. 決勝を見る", size=13.8, gap=0)
f.head("D　文を作りましょう", 21, OLIVE, 5)
f.ex("A2", "construir frases", "私は月よう日に仕事を始めます。", "sujeito + tempo + objeto + verbo",
     "私は / 月よう日に / 仕事を始めます → ___", instr="Construir frases", size=13.8, gap=0)
f.ex("A2", "construir frases", "成人の日は1月11日です。", "sujeito + tempo",
     "成人の日は / 1月11日です → ___", instr="Construir frases", size=13.8, gap=0)
f.ex("B1", "construir frases", "七草がゆは1月7日の朝に食べます。", "sujeito + tempo + verbo",
     "七草がゆは / 1月7日の朝に / 食べます → ___", instr="Construir frases", size=13.8, gap=0)
f.ex("B1", "construir frases", "はたちは二十歳の読み方です。", "sujeito + predicado",
     "はたちは / 二十歳の読み方です → ___", instr="Construir frases", size=13.8, gap=0)
f.head("E　翻訳しましょう", 21, OLIVE, 5)
f.ex("A2", "tradução", "Segunda-feira, 4 de janeiro, é o primeiro dia de trabalho.", "vê a página 1",
     "1月4日（月よう日）は、仕事始めです。 → ___", instr="Traduzir", size=13.8, gap=0)
f.ex("B1", "tradução", "Come nanakusa-gayu de manhã e deseja um ano saudável.", "vê a página 2",
     "七草がゆを朝に食べて、一年の健康を願います。 → ___", instr="Traduzir", size=13.8, gap=0)
f.ex("B1", "tradução", "O Dia da Maioridade é segunda-feira, 11 de janeiro, feriado.", "vê a página 3",
     "成人の日は、1月11日（月よう日・祝日）です。 → ___", instr="Traduzir", size=13.8, gap=0)
f.ex("B2", "tradução", "Adulto aos dezoito, celebrado aos vinte.", "vê a página 6",
     "十八歳で大人、二十歳で祝う。 → ___", instr="Traduzir", size=13.8, gap=0)
f.head("F　今週のことば", 21, OLIVE, 5)
f.match_set("B2", "emparelhar",
            ["仕事始め", "七草がゆ", "はたち", "成年年齢"],
            ["二十歳の読み方",
             "大人として認められる年齢",
             "新年に初めて仕事をする日",
             "1月7日に食べるおかゆ"],
            ["c", "d", "a", "b"],
            ["仕事始め = primeiro dia de trabalho c", "七草がゆ = papas de 7 de janeiro d", "はたち = como se lê vinte a", "成年年齢 = idade da maioridade b"],
            instr="Liga as palavras")
f.head("G　七草がゆを食べよう", 21, OLIVE, 5)
f.ex("B1", "lacunas", "A", "o convite usa tabe",
     "— 七草がゆを ___ ませんか。(A. 食べ　B. 食べて)", size=13.8, gap=0)
f.ex("B1", "lacunas", "B", "tabemasu leva a raiz tabe",
     "— いいですね。何日に ___ ますか。(A. 食べる　B. 食べ)", size=13.8, gap=0)
f.ex("B1", "lacunas", "B", "o nanakusa-gayu é suave",
     "— 7日の朝です。七草がゆは、とても ___ 。(A. 辛いです　B. やさしいです)", size=13.8, gap=0)
f.ex("B1", "lacunas", "A", "o trabalho começa a 4 de janeiro",
     "— 仕事始めは、1月 ___ 日です。(A. 4　B. 11)", size=13.8, gap=0)
f.ex("B1", "lacunas", "A", "de nada",
     "— ありがとう。(A. どういたしまして　B. さようなら)", size=13.8, gap=0)
f.head("H　書いてみましょう", 21, OLIVE, 5)
MODELO = ("私の今年の漢字は、「始」です。"
          "1月4日（月よう日）は、仕事始めの日でした。"
          "朝、新しい計画をノートに書きました。"
          "7日（木よう日）には、七草がゆを食べました。"
          "週末には、二十歳のつどいの写真を見ました。"
          "漢字一字で、一年を表すのは楽しいです。"
          "今年は、新しいことを始める一年にしたいです。毎週、日本語で日記を書きます。")
NCHARS = len(MODELO.replace(" ", ""))
f.bridge(mark_reader(f"Tarefa de escrita (sem resposta única); texto modelo ({NCHARS} caracteres) abaixo."))
f.ex("B1", "redação", "(tarefa aberta; texto modelo abaixo)", f"texto modelo na secção H ({NCHARS} caracteres)",
     "『私の今年の漢字』について、150〜200字で書いてください。自分の今年の漢字を一字選んで、理由を書いてください。", instr="Redação", size=13.8, gap=0)
f.para("例： " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

ix8 = COLX[3]
image(p, "microphone-blue.jpg", ix8, 710, CW, 290)
caption(p, ix8, 1000, CW,
        "マイク。二十歳のつどいでは、挨拶があります。（3面）",
        "写真：Kelly Sikkema — CC0（Wikimedia Commons）")

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, seg_title("答え　Respostas — agrupadas por página; encontra o teu número"), 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, mark_reader("Uma nota breve em português com cada resposta. ✓ marca a tarefa com texto modelo."), 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2540, tag="P8-keys")
for pg in sorted(by_page):
    af.para(mark_reader(f"— Página {pg} —"), 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "redação":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(seg_key(txt, e_["type"]), 13.3, lh=1.16, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-tesuto.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("by type", dict(Counter(e["type"] for e in REG)))
print("model chars:", NCHARS)
