# -*- coding: utf-8 -*-
"""W53 FR core VOL.10 — P8 (battery 42 + writing + all keys from REG).
Translation section: French stems (E) -> French keys (frozen).
PRINT_NOTES: same 121/150 design as W50 (same 150-question structure)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

PRINT_NOTES = [3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 17, 19, 20, 21, 22, 26, 28, 30, 31, 32, 33, 34, 38, 40, 41, 42, 43, 44, 45, 46, 47, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 64, 65, 66, 67, 68, 69, 70, 71, 72, 77, 78, 79, 80, 81, 82, 83, 84, 87, 89, 90, 91, 92, 93, 94, 95, 96, 97, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150]

# ---- D5 fix (W47 fix round): level chips for items that Flow.ex() never
# draws one for — the cloze option lines (Q109-116), the dialogue
# (Q145-149, one shared paragraph, no option lines) and writing (Q150).
# Both helpers DRAW ONLY: they never touch REG, so numbering is unchanged.
def badge_opt(flow, level, n, opts, size=19.5, lh=1.32, gap=2):
    """One cloze option line with its own level chip: chip at the row
    head, the option-line text shifted right by 72px.
    Under the text-export stubs (no _fit/_ph: export48.py) this only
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
    h = len(rows) * 30 + (len(rows) - 1) * 8
    flow._fit(h + gap)
    x0, y0 = flow.x, flow.y
    for ri, row in enumerate(rows):
        x = x0; y = y0 + ri * 38
        for (lv, n), _w in row:
            chip(flow.p, x, y, lv)
            flow.p.text(x + 66, y + 22, f"{n}.", size, "sans", True, OLIVE)
            x += _w + 14
    flow.y = y0 + h + gap
    return flow.y

CURPAGE[0] = 8
p = BSPage4()
p.band(E["band_p8"], "Le Lucerna", E["band_p8_sub"])

bf = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1485, tag="P8-battery")

cloze_defs = [
    ("A2", "jeudi", E["n_cloze1"]),
    ("A2", "Paris", E["n_cloze2"]),
    ("A2", "résultats", E["n_cloze3"]),
    ("A2", "goûté", E["n_cloze4"]),
    ("B1", "propose", E["n_cloze5"]),
    ("B1", "aimé", E["n_cloze6"]),
    ("B1", "se jouent", E["n_cloze7"]),
    ("A2", "écrit", E["n_cloze8"]),
]
cnums = [reg_ex(lv, "完形填空", k, nt) for lv, k, nt in cloze_defs]
bf.head("A　TEXTE À TROUS", 24)
bf.para(f"Léa a dix-sept ans. Le ({cnums[0]})___ 31 décembre, elle se lève tôt : demain, c'est le Jour de l'An, jour férié. Elle va à ({cnums[1]})___ pour le compte à rebours. « Les ({cnums[2]})___ du week-end sportif seront dans ce numéro [TO-FILL 2027-01-03] », dit son professeur. Le soir, Léa raconte : « On a ({cnums[3]})___ la galette, un régal ! » Le cinéma ({cnums[4]})___ quatre films mercredi. Léa a ({cnums[5]})___ les bandes-annonces. Deux matches ({cnums[6]})___ dimanche, et elle ({cnums[7]})___ les horaires dans son cahier.", 20.5)
bf.bridge(E["p8_options"])
for n, (lv, _k, _nt), opts in zip(cnums, cloze_defs, [
    "A. lundi　B. jeudi　C. dimanche",
    "A. Lyon　B. Paris　C. Turin",
    "A. résultats　B. finalistes　C. spectateurs",
    "A. regardé　B. goûté　C. vendu",
    "A. propose　B. proposent　C. se tient",
    "A. aimé　B. aimée　C. aimer",
    "A. se joue　B. se jouent　C. jouer",
    "A. écrit　B. écrivent　C. écris",
]):
    badge_opt(bf, lv, n, opts)

bf.head("B　CHOIX MULTIPLE", 24)
mcq = [
    ("A2", "A", E["n_mcq_b1"], "La Saint-Sylvestre, c'est... A. le 31 au soir　B. un fromage　C. un film"),
    ("A2", "B", E["n_mcq_b2"], "Le Jour de l'An tombe... A. le 31 déc.　B. le 1er janv.　C. le 2 janv."),
    ("B1", "C", E["n_mcq_b3"], "L'Épiphanie, c'est... A. lundi 4　B. samedi 2　C. mercredi 6"),
    ("B2", "B", E["n_mcq_b4"], "Si j'étais libre samedi, j'___ au stade. A. irai　B. irais　C. vais"),
    ("B2", "A", E["n_mcq_b5"], "À mon avis, ce programme ___ très riche. A. semble　B. sembler　C. semblant"),
    ("B1", "B", E["n_mcq_b6"], "Dimanche, deux matches ___ le même jour. A. se joue　B. se jouent　C. jouer"),
    ("A2", "A", E["n_mcq_b7"], "« Avis de tempête », c'est... A. le 30 décembre　B. un match　C. une foire"),
    ("B1", "B", E["n_mcq_b8"], "Les soldes commencent... A. le 1er janv.　B. le 6 janv. à 8 h　C. le 15 janv."),
]
for lv, k, nt, body in mcq:
    bf.ex(lv, "单选", k, nt, body, size=20, gap=4)

bf.head("C　LECTURE　" + E["p8_read"], 24)
bf.para("Vendredi 1er janvier, la famille Martin reste à la maison le matin. Le matin, ils lisent le journal : la Saint-Sylvestre tombe un jeudi, et 46 % des Français envisagent un mois sans alcool. L'après-midi, la boulangerie est fermée ; ils regardent la galette déjà achetée. Le soir, ils préparent le compte à rebours et la couronne en papier. « Compter, partager, regarder ! » dit Monsieur Martin. Dimanche, les enfants regarderont Lens – PSG, à 20 h 45.", 20.5)
read_qs = [
    ("A2", "A", E["n_read1"], "Le matin, la famille lit... A. le journal　B. un roman　C. une bande-annonce"),
    ("A2", "B", E["n_read2"], "L'après-midi, ils regardent... A. un film　B. la galette achetée　C. un match"),
    ("B1", "A", E["n_read3"], "Le soir, la famille prépare... A. le compte à rebours et la couronne　B. les valises　C. un gâteau salé"),
    ("B1", "A", E["n_read4"], "Monsieur Martin dit... A. « Compter, partager, regarder ! »　B. « Dormir ! »　C. « Au stade ! »"),
    ("B2", "A", E["n_read5"], "Dimanche, les enfants... A. regardent le match　B. vont à l'école　C. vont à Turin"),
]
for lv, k, nt, body in read_qs:
    bf.ex(lv, "阅读理解", k, nt, body, size=20, gap=4)

bf.head("D　PHRASES　" + E["p8_sent"], 24)
d_items = [
    ("A2", "L'avenue va ouvrir jeudi.", E["n_d1"],
     "Futur proche : « L'avenue ouvre jeudi. » → ___"),
    ("B2", "Si tu venais samedi, tu verrais le match.", E["n_d2"],
     "Hypothèse : « Si tu (venir) samedi, tu verrais le match. »"),
    ("B1", "Elle a goûté la galette à la maison.", E["n_d3"],
     "Passé composé : « Elle (goûter) la galette à la maison. »"),
    ("B2", "Selon moi, la semaine est bien remplie.", E["n_d4"],
     "Opinion : « ___ moi, la semaine est bien remplie. »"),
    ("B1", "Il est prévu que les soldes commenceront en janvier.", E["n_d5"],
     "Indicatif futur : « Il est prévu que les soldes (commencer) en janvier. » → ___"),
]
for lv, k, nt, body in d_items:
    bf.ex(lv, "完成句子", k, nt, body, size=20, gap=4)

bf.head("E　REFORMULATION", 24)
e_items = [
    ("B2", "Regarder un match, c'est déjà apprendre le français.", E["n_e1"], "Avec « déjà » : on apprend le français en regardant un match."),
    ("A2", "Il court plus vite que son frère.", E["n_e2"], "Avec « plus vite » : son frère court moins vite que lui."),
    ("B1", "Nous suivons les soldes depuis lundi.", E["n_e3"], "Avec « depuis » : on suit les soldes à partir de lundi."),
    ("B1", "Ce soir, nous allons préparer nos affaires.", E["n_e4"], "Au futur proche : ce soir, nous préparons nos affaires."),
    ("B2", "On ne connaît pas encore les résultats.", E["n_e5"], "Avec « encore » : les résultats ne sont pas connus pour l'instant."),
]
for lv, k, nt, body in e_items:
    bf.ex(lv, "翻译", k, nt, body, size=20, gap=4)

bf.head("F　LES MOTS　" + E["p8_words"], 24)
bf.match_set("B1", "词汇配对",
             ["la Saint-Sylvestre", "une galette", "la reprise", "une fève", "les soldes"],
             ["le 31 décembre au soir", "le gâteau des rois",
              "le retour des matches après la pause", "le petit objet caché dans la galette",
              "les prix baissent en magasin"],
             ["a", "b", "c", "d", "e"],
             [E["m_p8a"], E["m_p8b"], E["m_p8c"], E["m_p8d"], E["m_p8e"]],
             instr=E["instr_match"])

dlg_defs = [
    ("A2", "quel jour", E["n_g1"]),
    ("A2", "vendredi 15 janvier", E["n_g2"]),
    ("B1", "une couronne", E["n_g3"]),
    ("A2", "devant la", E["n_g4"]),
    ("A2", "Nouvel An", E["n_g5"]),
]
gnums = [reg_ex(lv, "对话补全", k, nt) for lv, k, nt in dlg_defs]
bf.head("G　DIALOGUE　" + E["p8_dialogue"], 24)
badge_strip(bf, [(lv, n) for n, (lv, _k, _nt) in zip(gnums, dlg_defs)])
bf.para(f"— Tu attends les jeux ? — Oui, Ananta. — Ça sort ({gnums[0]})___ ? — Le ({gnums[1]})___. — Tu as trouvé ({gnums[2]})___ ? — Oui, dans la galette ! — On se retrouve ({gnums[3]})___ télévision ? — Oui. Bon ({gnums[4]})___ ! — Merci !", 20)
bf.end_report()
print("P8 battery flow ends col", bf.ci, "y=", bf.y)

wy = 1500
p.hline(MX, RIGHT, wy - 14, OLIVE, 2)
reg_ex("B1", "写作", E["writing_key"], E["writing_note"])
wx, ww = span_x(0, 2)
chip(p, wx, wy, "B1")
p.text(wx + 72, wy + 26, "H　ÉCRITURE　" + E["p8_writing"], 25, "sans", True, OLIVE)
p.para(wx, wy + 62, "Écrivez un petit texte (80 à 100 mots) : « Mon Nouvel An ». Racontez : un repas, un compte à rebours, ou une résolution. Les meilleurs textes paraîtront dans le VOL.11 (page 7, « Le courrier des lecteurs »).", 21.5, "serif", False, INK, ww, 1.45)
p.para(wx, wy + 190, E["writing_instr"], 20, "sans", False, GREY, ww, 1.4)
mx2, mw2 = span_x(2, 2)
p.rect(mx2, wy, mw2, 288, fill=BOX)
p.text(mx2 + 22, wy + 38, "MODÈLE　" + E["p8_modele"], 23, "sans", True, OLIVE)
p.para(mx2 + 22, wy + 74, "Mon Nouvel An commence le jeudi soir : je mets la table avec ma famille et je prépare les bougies. Cette année, nous mangeons un bon repas, puis nous comptons à rebours devant la télévision. À minuit, nous regardons le feu d'artifice et nous nous souhaitons une bonne année. Le lendemain, vendredi, nous partageons une galette à la frangipane : ma sœur trouve la fève et porte la couronne en papier. Ma résolution : lire en français chaque semaine. C'était un Nouvel An simple, en famille.", 21, "serif", False, INK, mw2 - 44, 1.42)

ky = wy + 312
p.hline(MX, RIGHT, ky - 12, OLIVE, 2)
p.text(MX, ky + 26, E["head_keys"], 26, "sans", True, OLIVE)
kf = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
from itertools import groupby
for pg, grp in groupby(REG, key=lambda e: e["page"]):
    kf.para(E["p8_sep"].format(pg=pg), 17, "sans", True, OLIVE, 1.28, 3)
    parts = []
    for e in grp:
        s = f"{e['n']}. {e['key']}"
        show = (e["n"] in PRINT_NOTES) if PRINT_NOTES else (pg == 8 or len(e["note"]) <= 10 or e["type"] in ("改错", "图表读数"))
        if e["note"] and show:
            s += fmt_note(e["note"])
        parts.append(s)
    kf.para("　".join(parts), 15, "sans", False, INK, 1.3, 7)
kf.end_report()
print("P8 keys flow ends col", kf.ci, "y=", kf.y)
p.foot(8)
p.save(f"{OUT}/p8-exercices.svg")
print("P8 saved, TOTAL exercises:", len(REG))
