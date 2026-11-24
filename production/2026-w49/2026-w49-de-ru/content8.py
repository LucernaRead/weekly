# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()

# ---- D5-de fix (W47 fix round 3): level chips for items that Flow.ex() never
# draws one for — the cloze option lines (Q113-120), the dialogue
# (Q145-149, one shared paragraph, no option lines) and writing (Q150).
# Copied from fr core content8.py D5 helpers, with de's own sizes
# (cloze option lines are 18.5 in de, not 19.5 as in fr).
# Both helpers DRAW ONLY: they never touch REG, so numbering is unchanged.
def badge_opt(flow, level, n, opts, size=18.5, lh=1.32, gap=2):
    """One cloze option line with its own level chip: chip at the row
    head, the option-line text shifted right by 72px.
    Under the text-export stubs (no _fit/_ph: export_text.py) this only
    records the option line, exactly as the old bf.para call did."""
    body = f"{n}. {opts}"
    if not hasattr(flow, "_fit"):
        flow.p.para(flow.x, flow.y + size, body, size, "sans", False, INK, 422.5, lh)
        return flow.y
    w = flow.w - 72
    lines = wrap(body, "sans", False, size, w)
    h = size + len(lines) * size * lh
    flow._fit(h + gap)
    x, y = flow.x, flow.y
    chip(flow.p, x, y, level)
    flow.y = flow.p.para(x + 72, y + size, body, size, "sans", False, INK, w, lh) + gap
    return flow.y

def badge_strip(flow, items, size=19.5, gap=9):
    """Row(s) of level chips, one per (level, n): chip + 'N.' per item,
    packed 3 per row. For items that share one paragraph (dialogue).
    Under the text-export stubs this draws nothing (chips carry no text
    for the export; the numbers already sit in the dialogue paragraph)."""
    if not hasattr(flow, "_fit"):
        return flow.y
    widths = [60 + 6 + text_w(f"{n}.", "sans", True, size) for _lv, n in items]
    rows, cur, curw = [], [], 0.0
    for it, w in zip(items, widths):
        if cur and curw + 14 + w > flow.w:
            rows.append(cur); cur, curw = [], 0.0
        cur.append((it, w)); curw += (14 if cur else 0) + w
    if cur:
        rows.append(cur)
    h = len(rows) * 30 + (len(rows) - 1) * 4
    flow._fit(h + gap)
    x0, y0 = flow.x, flow.y
    for ri, row in enumerate(rows):
        x = x0; y = y0 + ri * 34
        for (lv, n), _w in row:
            chip(flow.p, x, y, lv)
            flow.p.text(x + 66, y + 22, f"{n}.", size, "sans", True, OLIVE)
            x += _w + 14
    flow.y = y0 + h + gap
    return flow.y
p.band("ÜBUNGEN & ANTWORTEN　Упражнения и ответы", "Die Lucerna", "SCHLUSSTEST　Итоговый тест　Alle Antworten unten auf dieser Seite Ответы внизу этой страницы")

bf = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1555, tag="P8-battery")

# ---- A. cloze (register first for marker numbers) ----
cloze_defs = [
    ("A2", "A", "zündet…an (3-е л. ед. ч.)"),
    ("A2", "A", "öffnet (3-е л. ед. ч.)"),
    ("A2", "A", "schneidet (3-е лицо единственного числа)"),
    ("A2", "A", "schreibt (3-е л. ед. ч.)"),
    ("A2", "B", "schaut (3-е л. ед. ч.)"),
    ("A2", "A", "kommt (3-е л. ед. ч.)"),
    ("A2", "A", "trinkt (3-е л. ед. ч.)"),
    ("A2", "B", "denkt … nach (3-е л. ед. ч.)"),
]
cnums = [reg_ex(lv, "текст с пропусками", k, nt) for lv, k, nt in cloze_defs]
bf.head("A　LÜCKENTEXT　Пропуски", 24)
bf.para(f"Lena freut sich auf die Nikolauswoche. Am Sonntag ({cnums[0]})___ sie die zweite Kerze an. Am Dienstag ({cnums[1]})___ sich das erste Türchen. Am Freitag ({cnums[2]})___ sie Zweige für den Barbaratag und ({cnums[3]})___ ihren Wunschzettel. Am Freitagabend ({cnums[4]})___ sie Bayern gegen Paderborn im Fernsehen. Der Nikolaus ({cnums[5]})___ am 6. Dezember. Die Märkte sind am Sonntag geöffnet — Lena ({cnums[6]})___ einen Glühwein und ({cnums[7]})___ über den Haushalt nach. Am Mittwoch kommt voraussichtlich Spotify Wrapped.", 19.5)
bf.bridge("Варианты:")
for n, (lv, _k, _nt), opts in zip(cnums, cloze_defs, [
    "A. zündet … an · B. zünden … an · C. zündete … an",
    "A. öffnet · B. öffnen · C. öffnete",
    "A. schneidet · B. schneiden · C. schnitt",
    "A. schreibt · B. schreiben · C. schrieb",
    "A. sehen · B. schaut · C. sah",
    "A. kommt · B. kommen · C. kam",
    "A. trinkt · B. trinken · C. trank",
    "A. denken · B. denkt · C. dachte",
]):
    badge_opt(bf, lv, n, opts)

# ---- B. general MC ----
bf.head("B　WISSENSFRAGEN　Вопросы", 24)
bf.ex("B1", "выбор ответа", "B", "День Святого Николая: 6 декабря",
      "Der Nikolaustag ist am... A. 1. Dezember · B. 6. Dezember · C. 13. Dezember", size=20.5, gap=3)
bf.ex("A2", "выбор ответа", "B", "второе воскресенье Адвента — 6 декабря",
      "Der zweite Advent ist am... A. 29. November · B. 6. Dezember · C. 1. Dezember", size=20.5, gap=3)
bf.ex("B1", "выбор ответа", "C", "Ханука начинается 4 декабря",
      "Chanukka beginnt am... A. 6. Dezember · B. 12. Dezember · C. 4. Dezember", size=20.5, gap=3)
bf.ex("A2", "выбор ответа", "B", "На венке четыре свечи",
      "Wie viele Kerzen hat ein Adventskranz? A. drei · B. vier · C. 24", size=20.5, gap=3)
bf.ex("B1", "выбор ответа", "A", "Голосование по бюджету 27 ноября",
      "Der Bundestag stimmt über den Haushalt 2027 ab am... A. 27. November · B. 23. November · C. 6. Dezember", size=20.5, gap=3)
bf.ex("A2", "выбор ответа", "B", "Налог на электричество: 2,05 цента",
      "Die Stromsteuer für Haushalte beträgt... A. 0,1 Cent · B. 2,05 Cent · C. 5,4 Cent", size=20.5, gap=3)
bf.ex("B1", "выбор ответа", "B", "Св. Николай: ночь с 5 на 6 декабря",
      "Der Nikolaus kommt... A. am 25. Dezember · B. in der Nacht vom 5. auf den 6. Dezember · C. am 1. Dezember", size=20.5, gap=3)
bf.ex("A2", "выбор ответа", "B", "Wrapped ожидается 2 декабря",
      "Spotify Wrapped kommt voraussichtlich am... A. 1. Dezember · B. 2. Dezember · C. 6. Dezember", size=20.5, gap=3)

# ---- C. reading ----
bf.head("C　LESEVERSTEHEN　Чтение", 24)
bf.para("Familie Berger aus Stuttgart hat eine volle Nikolauswoche. Am Sonntag, dem 6. Dezember, zündet die Familie die zweite Kerze an. Am Dienstag, dem 1. Dezember, öffnet sie das erste Türchen. Am Freitag, dem 4. Dezember, schneidet sie Zweige für den Barbaratag. Am Freitagabend schaut sie Bayern gegen Paderborn im Fernsehen. Am Sonntag, dem 6. Dezember, spielt Schalke gegen Dortmund. Am Mittwoch, dem 2. Dezember, kommt voraussichtlich Spotify Wrapped. „Eine schöne, volle Woche“, sagt Frau Berger.", 19.5)
bf.ex("B1", "выбор ответа", "A", "зажигать вторую свечу в воскресенье",
      "Was zündet die Familie am Sonntag, dem 6. Dezember, an? A. die zweite Kerze · B. den Adventskalender · C. einen Weihnachtsbaum", size=20.5, gap=3)
bf.ex("A2", "выбор ответа", "B", "Первое окошко открывается 1 декабря",
      "Wann öffnet die Familie das erste Türchen? A. am 6. Dezember · B. am 1. Dezember · C. am 4. Dezember", size=20.5, gap=3)
bf.ex("A2", "выбор ответа", "B", "смотреть «Баварию» против «Падерборна» в пятницу вечером",
      "Was schaut die Familie am Freitagabend? A. Schalke gegen Dortmund · B. Bayern gegen Paderborn · C. Frankfurt gegen Dortmund", size=20.5, gap=3)
bf.ex("B1", "выбор ответа", "A", "госпожа Бергер говорит, что это была прекрасная, насыщенная неделя",
      "Was sagt Frau Berger über die Woche? A. „Eine schöne, volle Woche.“ · B. „Eine lange Woche.“ · C. „Eine kalte Woche.“", size=20.5, gap=3)

# ---- D. sentence building ----
bf.head("D　SÄTZE BAUEN　Фразы", 24)
bf.ex("A2", "составление предложений", "Der Nikolaustag ist am 6. Dezember.", "подлежащее-сказуемое",
      "der Nikolaustag / ist / am 6. Dezember → ___", instr="Составьте предложение", size=20.5, gap=3)
bf.ex("A2", "составление предложений", "Wir zünden am Sonntag die zweite Kerze an.", "Отделяемый глагол anzünden",
      "wir / zünden / die zweite Kerze / am Sonntag / an → ___", instr="Составьте предложение", size=20.5, gap=3)
bf.ex("B1", "составление предложений", "Am 1. Dezember öffnet sich das erste Türchen.", "время, глагол на 2-м месте",
      "am 1. Dezember / öffnet sich / das erste Türchen → ___", instr="Составьте предложение", size=20.5, gap=3)
bf.ex("B1", "составление предложений", "Die Familie geht am Sonntag auf den Weihnachtsmarkt.", "порядок S-V-O",
      "die Familie / geht / am Sonntag / auf den Weihnachtsmarkt → ___", instr="Составьте предложение", size=20.5, gap=3)

# ---- E. translation ----
bf.head("E　ÜBERSETZEN　Перевод", 24)
bf.ex("A2", "перевод", "День святого Николая — 6 декабря.", "Nikolaustag = День святого Николая",
      "Der Nikolaustag ist am 6. Dezember. (Переведите на русский)", instr="Переведите на русский", size=20.5, gap=3)
bf.ex("A2", "перевод", "Рождественские рынки повсюду уже открыты.", "überall = везде",
      "Die Märkte sind überall geöffnet. (Переведите на русский)", instr="Переведите на русский", size=20.5, gap=3)
bf.ex("B1", "перевод", "Я зажигаю вторую свечу.", "anzünden = зажигать",
      "Ich zünde die zweite Kerze an. (Переведите на русский)", instr="Переведите на русский", size=20.5, gap=3)
bf.ex("B1", "перевод", "Am 1. Dezember öffne ich das erste Türchen.", "открыть окошко = das Türchen öffnen",
      "1 декабря я открываю первое окошко. (Переведите на немецкий.)", instr="Переведите на немецкий", size=20.5, gap=3)

# ---- F. matching ----
bf.head("F　WÖRTER PAAREN　Пары", 24, gap=5)
bf.match_set("B1", "подбор слов",
             ["der Nikolaus", "das Türchen", "die Chanukkia", "der Barbaratag"],
             ["der Tag am 4. Dezember — man schneidet Zweige",
              "der Geschenkebringer am 6. Dezember",
              "das kleine Fenster im Adventskalender, hinter dem eine Überraschung wartet",
              "der neunarmige Leuchter des Lichterfests Chanukka"],
             ["b", "c", "d", "a"],
             ["Nikolaus=святой Николай b", "Türchen=окошко c", "Chanukkia=ханукия d", "Barbaratag=день святой Варвары a"],
             instr="Подберите слова", gap=0)

# ---- G. dialogue ----
ddefs = [
    ("A2", "A", "öffne (1-е л. ед. ч.)"),
    ("A2", "B", "machst (2-е л. ед. ч.)"),
    ("A2", "A", "warte (1-е лицо единственного числа)"),
    ("B1", "A", "schneide (1-е лицо единственного числа)"),
    ("A2", "A", "gehe (1-е л. ед. ч.)"),
]
dnums = [reg_ex(lv, "дополнение диалога", k, nt) for lv, k, nt in ddefs]
bf.head("G　DIALOG　Диалог", 24, gap=5)
badge_strip(bf, [(lv, n) for n, (lv, _k, _nt) in zip(dnums, ddefs)], gap=3)
bf.para(f"— Hallo, Lena! Zündest du die zweite Kerze an? — Ja, am Sonntag! Am 1. Dezember ({dnums[0]})___ ich das erste Türchen. — Und was ({dnums[1]})___ du am Mittwoch, dem 2. Dezember? — Ich ({dnums[2]})___ auf Spotify Wrapped. — Und am Freitag? — Da ({dnums[3]})___ ich Zweige für den Barbaratag. — Und am Sonntag? — Da ({dnums[4]})___ ich auf den Weihnachtsmarkt und trinke einen Glühwein.", 19.5, gap=3)
bf.bridge("Варианты:", gap=3)
for n, opts in zip(dnums, [
    "A. öffne · B. öffnest · C. öffnen",
    "A. mache · B. machst · C. macht",
    "A. warte · B. wartest · C. wartet",
    "A. schneide · B. schneidest · C. schneidet",
    "A. gehe · B. gehst · C. geht",
]):
    bf.para(f"{n}. {opts}", 18.5, "sans", False, INK, 1.32, 0)
bf.end_report()

# ---- P8 image: football 1905, col 3 below the battery ----
wy = 1650
iy8 = bf.y + 12
ih8 = min(140, (wy - 14) - (iy8 + 72))
print("P8 image height", ih8)
image(p, "fussball1905.jpg", COLX[3], iy8, CW, ih8)
cy8 = caption(p, COLX[3], iy8 + ih8, CW,
              "Fußball 1905: Schweiz gegen Frankreich.",
              "Foto: unbekannter Fotograf, 1905 — public domain")
print("P8 battery ends col3", bf.y, "| image ends", cy8)

# ---- writing strip ----
p.hline(MX, RIGHT, wy - 14, OLIVE, 2)
reg_ex("B1", "письмо", "Свободное задание — следуйте пунктам из рамки письма", "Оценивается по указанным пунктам")
wx, ww = span_x(0, 2)
chip(p, wx, wy, "B1")
p.text(wx + 72, wy + 26, "H　SCHREIBEN　Письмо", 25, "sans", True, OLIVE)
p.para(wx, wy + 62, "Schreiben Sie einen kurzen Text (80 bis 100 Wörter): «Meine Nikolauswoche». Erzählen Sie: Was zünden Sie an? Welche Spiele schauen Sie? Mit wem? Schreiben Sie auch einen Satz über den Haushalt oder die Stromsteuer! Die besten Texte drucken wir in VOL.7 (Seite 7, «Leserbriefe»).", 21.5, "serif", False, INK, ww, 1.45)
p.para(wx, wy + 196, "Напиши 80–100 слов по-немецки: «Моя неделя святого Николая». Расскажи, какие свечи ты зажигаешь, какие матчи смотришь и с кем, — и добавь одно предложение про бюджет или про налог на электроэнергию!", 20, "sans", False, GREY, ww, 1.4)
mx2, mw2 = span_x(2, 2)
p.rect(mx2, wy, mw2, 300, fill=BOX)
p.text(mx2 + 22, wy + 38, "MUSTER　Образец текста (100 слов)", 20, "sans", True, OLIVE)
p.para(mx2 + 22, wy + 74, "In dieser Woche zünde ich die zweite Kerze an. Am Sonntag, dem 6. Dezember, ist Nikolaustag und zweiter Advent. Am Dienstag, dem 1. Dezember, öffne ich das erste Türchen. Am Freitag, dem 4. Dezember, schneide ich Zweige für den Barbaratag. Am Freitagabend spielt Bayern gegen Paderborn. Am Sonntag, dem 6. Dezember, spielt Schalke gegen Dortmund. Am Mittwoch, dem 2. Dezember, kommt voraussichtlich Spotify Wrapped. Am Freitag, dem 27. November, stimmt der Bundestag über den Haushalt ab: 560,92 Milliarden Euro. Die Stromsteuer sinkt 2027 für ein Jahr, das finde ich sehr schade. Am Samstagabend stelle ich meine Stiefel vor die Tür.", 21, "serif", False, INK, mw2 - 44, 1.42)

# ---- keys ----
ky = wy + 320
p.hline(MX, RIGHT, ky - 12, OLIVE, 2)
p.text(MX, ky + 26, "ANTWORTEN　Все ответы с пояснениями (стр. 1–8)", 26, "sans", True, OLIVE)
kf = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
from itertools import groupby
for pg, grp in groupby(REG, key=lambda e: e["page"]):
    kf.para(f"— Страница {pg} —", 16, "sans", True, OLIVE, 1.28, 3)
    parts = []
    for e in grp:
        s = f"{e['n']}. {e['key']}"
        if e["note"]:
            s += f" ({e['note']})"
        parts.append(s)
    kf.para("·".join(parts), 13.25, "sans", False, INK, 1.08, 4)
kf.end_report()
p.foot(8)
p.save(f"{OUT}/p8-uebungen.svg")
print("P8 saved, TOTAL exercises:", len(REG))
