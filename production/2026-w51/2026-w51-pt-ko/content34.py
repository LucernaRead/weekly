# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA", "A Lucerna", "A2 → B1 · Sandy & Junior voltam")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW)], 200, 1560, tag="P3-main")
f.title("Sandy & Junior voltam — e o Natal acende", 32)
f.byline("Da redação da Lucerna　Nível de leitura: A2 → B1")
f.para("Vinte anos depois do fim da dupla, Sandy & Junior voltam aos palcos: a residência «Nada É Por Acaso» tem seis noites no Nubank Parque, em São Paulo — 1º, 3, 9, 11, 23 e 25 de julho de 2027. Os ingressos esgotaram tão rápido que a dupla ganhou mais seis datas: 29 e 31 de julho no Nubank Parque e 24, 26 e 30 de setembro e 2 de outubro no MorumBIS. Na venda geral, 363 mil pessoas ficaram na fila virtual ao mesmo tempo; a pré-venda esgotou em menos de duas horas. É o reencontro oito anos depois da turnê «Nossa História», de 2019.")
f.para("E a música brasileira teve a sua noite: na quarta, 9, o Prêmio Multishow 2026 ocupou a Farmasi Arena, no Rio de Janeiro, com Tadeu Schmidt e Kenya Sade na apresentação. Anitta, que liderava com 10 indicações, venceu cinco prêmios — Artista do Ano, Álbum do Ano por «Equilibrivm I e II», Show do Ano, Clipe TVZ do Ano com «Desgraça» e Brega/Arrocha do Ano com «Só Pra Tu». O Hit do Ano foi «Peão Todo Tatuado», de Jeninho e Mariana Fagundes, e a Revelação do Ano, NandaTsunami. Alceu Valença recebeu o Troféu Especial do Ano, pelos 80 anos. Pela primeira vez, o público votou em todas as 19 categorias.")
f.para("E a semana é de shows em São Paulo: na quinta, 17, o Slayer volta ao Brasil no Nubank Parque, celebrando os 40 anos de «Reign in Blood». Na sexta, 18, Roberto Carlos faz o seu tradicional show de fim de ano, no Ginásio do Corinthians. No sábado, 19, Lionel Richie toca no Nubank Parque; no domingo, 20, na Sala São Paulo. E em Salvador, o «Natal das Estrelas», no Teatro Castro Alves, reúne Ivete Sangalo e Zeca Baleiro num concerto beneficente.")
f.para("E o Advento continua: no domingo, 20, acende-se a quarta vela da coroa do Advento, a roxa — a rosa acendeu no domingo, 13. O verão começa na segunda, 21, às 17h50, e o Natal é na sexta, 25 de dezembro. E o cinema brasileiro também é festa: na sexta, 4, estreou no Globoplay «Sócrates Brasileiro», a série documental de Walter Salles em cinco episódios sobre o Doutor. A estreia marca os 15 anos da morte do jogador. E o Encontro de Natal do Rio já tem data: sábado, 26, no Palco Rio, em Copacabana, com Zeca Pagodinho, Alcione e Jorge Aragão.")
f.gloss("dupla — 함께 노래하는 두 가수 · fila virtual — 표를 사기 위해 인터넷에서 기다리기 · esgotar — 표를 모두 팔다 · vela — 대림절의 촛불 · estreia — 영화의 첫 상영.")
f.end_report()

# col 2: concert photo (landscape -> 260x392 slice)
zx = COLX[2]
image(p, "show.jpg", zx + 81, 200, 260, 392)
caption(p, zx, 200 + 392, CW,
        "2021년 부다페스트 공연: 무대 조명과 선글라스를 낀 가수 — 이번 주 상파울루에서는 슬레이어, 호베르투 카를루스, 라이오넬 리치가 공연합니다.",
        "Foto: Ruda Jesień / Wikimedia Commons — CC0")

# col 3: calendar box + e você + words box (sequential)
ix = COLX[3]
semana = ["Dom 29 — o 1º domingo do Advento.",
          "Dom 6 — o 2º domingo do Advento.",
          "Dom 13 — o 3º domingo: a vela rosa.",
          "Dom 20 — o 4º domingo do Advento."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in semana) + 58
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "OS DOMINGOS DO ADVENTO", 24, "sans", True, OLIVE)
yy3 += 52
for t in semana:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "여러분은요? 여러분의 12월 공연은 무엇인가요 — 샌지 & 주니오르, 호베르투 카를루스, 아니면 슬레이어? 포르투갈어로 두 문장을 써서 편집부로 보내 주세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
ky3 = ey3 + eh + 26
kb = "o show · o ingresso · a fila · o palco — quatro palavras para dezembro."
kh = 62 + len(wrap(kb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(ix, ky3, CW, kh, fill=BOX)
yy3 = ky3 + 16
p.text(ix + 22, yy3 + 26, "PALAVRAS DA MÚSICA", 22, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, kb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P3 col3 ends", ky3 + kh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면에 있습니다", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("3면의 글을 읽고 정답을 고르세요.")
e.ex("A2", "객관식", "A", "샌지 & 주니오르: 듀오 해체 20년 만에 돌아오다.",
     "Sandy & Junior voltam aos palcos... A. 20 anos depois do fim da dupla · B. 2 anos depois · C. 50 anos depois", size=20, gap=8)
e.ex("A2", "객관식", "A", "아니타가 10개 부문 후보로 멀티쇼를 이끕니다.",
     "Quem lidera as indicações do Prêmio Multishow 2026? A. Anitta, com 10 · B. João Gomes, com 6 · C. Jão, com 5", size=20, gap=8)
e.ex("A2", "객관식", "A", "슬레이어: 목요일 17일, 누방크 파르키에서 공연.",
     "O Slayer toca em São Paulo... A. na quinta, 17 · B. na sexta, 18 · C. no domingo, 20", size=20, gap=8)
e.ex("A2", "객관식", "B", "20일의 네 번째 촛불은 보라색, 분홍색은 13일에 켜졌습니다.",
     "A quarta vela do Advento é... A. rosa · B. roxa · C. branca", size=20, gap=8)
e.ex("B1", "객관식", "B", "크리스마스: 금요일, 12월 25일.",
     "O Natal é... A. no domingo, 20 · B. na sexta, 25 de dezembro · C. na segunda, 21", size=20, gap=8)
e.head("B　AS PALAVRAS DO TEXTO", 25)
e.bridge("표의 단어를 사용하세요.")
e.para("dupla · fila · esgotar · vela · estreia · palco", 17, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "문장 완성", "dupla", "dupla = 함께 노래하는 두 가수",
     "Sandy & Junior são uma ___ famosa.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장 완성", "fila", "fila virtual = 표를 사기 위해 인터넷에서 기다리기",
     "363 mil pessoas ficaram na ___ virtual.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장 완성", "esgotar", "esgotar = 표를 모두 팔다",
     "Os ingressos vão ___ em poucas horas.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장 완성", "vela", "vela = 대림절의 촛불",
     "No domingo, 20, acende-se a quarta ___.", instr="빈칸 채우기", size=20, gap=8)
e.ex("A2", "문장 완성", "estreia", "estreia = 영화의 첫 상영",
     "A ___ de «Sócrates Brasileiro» foi na sexta, 4.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "palco", "palco = 가수가 노래하는 무대",
     "Sandy & Junior voltam ao ___ em julho de 2027.", instr="빈칸 채우기", size=20, gap=8)
e.head("C　O PRETÉRITO PERFEITO", 25)
e.bridge("과거형(pretérito perfeito) 동사로 빈칸을 채우세요.")
e.ex("B1", "문장 완성", "anunciaram", "anunciar, 과거형(그들): anunciaram",
     "Sandy & Junior ___ (anunciar) a volta aos palcos.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "esgotou", "esgotar, 과거형(그녀): esgotou",
     "A pré-venda ___ (esgotar) em menos de duas horas.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "estreou", "estrear, 과거형(그): estreou",
     "«Sócrates Brasileiro» ___ (estrear) na sexta, 4.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "acendeu", "acender, 과거형(그녀): acendeu",
     "A terceira vela ___ (acender) no domingo, 13.", instr="빈칸 채우기", size=20, gap=8)
e.head("D　CONSTRUA AS FRASES", 25)
e.bridge("단어를 올바른 순서로 배열하세요.")
e.ex("B1", "문장 만들기", "Sandy & Junior voltam em julho.", "주어 + 동사 + 시간",
     "sandy & junior / voltam / em julho → ___", instr="문장 만들기", size=20, gap=8)
e.ex("A2", "문장 만들기", "A quarta vela é roxa.", "주어 + 동사 + 형용사",
     "a quarta vela / é / roxa → ___", instr="문장 만들기", size=20, gap=8)
e.ex("B1", "문장 만들기", "O Natal é na sexta, 25 de dezembro.", "주어 + 동사 + 시간",
     "o natal / é / na sexta, 25 de dezembro → ___", instr="문장 만들기", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · ESPORTE (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("ESPORTE", "A Lucerna", "NÍVEL B1 · O fim da temporada")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("O Palmeiras é penta — e a temporada acabou", 32)
f.byline("Da redação da Lucerna　Nível de leitura: B1")
f.para("No domingo, 6, o Palmeiras venceu o Grêmio por 2 a 1, no Mané Garrincha, em Brasília, e é o pentacampeão da Copa do Brasil. Flaco López e Jhon Arias marcaram no primeiro tempo; Wallace descontou no segundo. Foi a primeira final em jogo único em 38 edições da Copa — e o Palmeiras segurou o resultado mesmo com um jogador a menos no fim, diante de mais de 67 mil torcedores. É o quinto título do Palmeiras na Copa — depois de 1998, 2012, 2015 e 2020. O Verdão agora tem cinco taças, como Grêmio e Flamengo; só o Cruzeiro tem mais, com seis.")
f.para("E o Brasileirão também já tem dono: o Flamengo é o campeão, com 82 pontos — o título foi decidido em 21 de novembro, no empate por 1 a 1 com o Palmeiras, e a taça foi erguida no Maracanã depois do 0 a 0 com a Chapecoense, na rodada 38. Na conta do clube, é o décimo título brasileiro — a conta inclui a Copa União de 1987; no registro oficial, são nove, porque o Supremo reconhece o Sport como o único campeão de 1987. O Palmeiras ficou em segundo, com 75 pontos. Botafogo e Internacional caíram para a Série B; o Grêmio se salvou ao vencer o Mirassol por 1 a 0. E Pedro, do Flamengo, foi o artilheiro, com 21 gols — empatado com Viveros, do Athletico-PR.")
f.para("E a Supercopa já tem data: no domingo, 24 de janeiro de 2027, Flamengo e Palmeiras decidem o primeiro título do ano — o campeão brasileiro contra o campeão da Copa. É o tira-teima entre os dois clubes: já se enfrentaram duas vezes na Supercopa, com uma vitória para cada lado.")
f.para("E em Portugal o futebol continua: o campeonato está no meio, e o Brasil já está de férias. Na jornada do fim de semana de 5 e 6 de dezembro, o Braga venceu pela margem mínima, o Porto empatou por 2 a 2 com o Santa Clara e o Benfica goleou o Nacional por 4 a 0. E a seleção feminina de Portugal não se classificou para a Copa do Mundo de 2027, depois de perder para a Islândia. Dois países, uma língua — e duas temporadas em tempos diferentes.")
f.gloss("penta — 다섯 번 우승한 팀 · artilheiro — 가장 많은 골을 넣은 선수 · cair — 세리이 B로 강등되다 · rodada — 챔피언십 한 주의 경기들 · goleou — 큰 점수 차로 이기다.")
f.end_report()

# col 3: data box + e você (sequential)
bx = COLX[3]
p.rect(bx, 200, CW, 376, fill=BOX)
p.text(bx + 22, 240, "OS NÚMEROS", 23, "sans", True, OLIVE)
p.para(bx + 22, 282, "Flamengo, 82 pontos — o campeão brasileiro. Palmeiras, 75 pontos — o segundo. Palmeiras 2 × 1 Grêmio — o penta da Copa. Pedro, 21 gols — o artilheiro. Benfica 4 × 0 Nacional — a goleada em Portugal.", 21.5, "serif", False, INK, CW - 44, 1.42)
ey3 = 602
etvous = "여러분은요? 이번 시즌 최고의 선수는 누구였나요 — 플라멩구의 페드루, 아니면 파우메이라스의 플라코 로페스? 포르투갈어로 두 문장을 써서 편집부로 보내 주세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "E VOCÊ?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- fixture table (full width) ----
ty = 1120
p.text(MX, ty, "O FIM DA TEMPORADA, DIA A DIA", 26, "sans", True, OLIVE)
rows = [
    ("Sáb 21.11", "Brasileirão", "Palmeiras 1 × 1 Flamengo — o título é decidido"),
    ("Qua 02.12", "Brasileirão", "Flamengo 0 × 0 Chapecoense — a festa da taça no Maracanã"),
    ("Qua 02.12", "Brasileirão", "Grêmio 1 × 0 Mirassol — o Grêmio se salva; Botafogo e Inter caem"),
    ("Sáb 05.12", "Portugal", "Braga vence; Porto 2 × 2 Santa Clara"),
    ("Sáb 05.12", "Portugal", "Benfica 4 × 0 Nacional"),
    ("Dom 06.12", "Copa do Brasil", "Palmeiras 2 × 1 Grêmio — o penta, no Mané Garrincha"),
    ("Dom 24.01", "Supercopa 2027", "Flamengo × Palmeiras — o primeiro título do ano (prévia)"),
]
yy = ty + 16
for i, (d, t, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 185, yy + 29, t, 20, "sans", False, GREY)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Nota: esta edição fechou em 7 de dezembro. A final da Copa foi no dia 6 de dezembro, e os jogos de novembro e de 2 de dezembro já tinham acontecido — os resultados acima são os oficiais."
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1640
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면에 있습니다", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("4면의 글을 읽고 정답을 고르세요.")
e.ex("B1", "객관식", "A", "결승전: 파우메이라스 2 × 1 그레미우, 마네 가린샤에서.",
     "A final da Copa do Brasil foi... A. Palmeiras 2 × 1 Grêmio · B. Grêmio 2 × 1 Palmeiras · C. 0 a 0", size=20, gap=8)
e.ex("B1", "객관식", "A", "파우메이라스: 코파 우승 5회. 크루제이루만 6회로 더 많습니다.",
     "O Palmeiras é pentacampeão da Copa: tem... A. 5 títulos · B. 6 títulos · C. 4 títulos", size=20, gap=8)
e.ex("B1", "객관식", "A", "플라멩구가 승점 82점으로 브라질 챔피언입니다.",
     "O Flamengo é o campeão brasileiro com... A. 82 pontos · B. 75 pontos · C. 21 pontos", size=20, gap=8)
e.ex("B1", "객관식", "A", "보타포구와 인테르나시오나우가 강등되고, 그레미우는 살아남았습니다.",
     "Quem caiu para a Série B? A. Botafogo e Internacional · B. Grêmio e Mirassol · C. Flamengo e Palmeiras", size=20, gap=8)
e.ex("B1", "객관식", "A", "포르투갈에서는 벤피카가 나시오나우를 4 대 0으로 크게 이겼습니다.",
     "Em Portugal, o Benfica... A. goleou o Nacional por 4 a 0 · B. empatou por 2 a 2 · C. perdeu para o Porto", size=20, gap=8)
e.head("B　AS PALAVRAS", 25)
e.match_set("B1", "단어 연결하기",
            ["o penta", "o artilheiro", "cair", "a goleada"],
            ["cinco vezes campeão",
             "quem faz mais gols",
             "descer para a Série B",
             "vencer por muitos gols"],
            ["a", "b", "c", "d"],
            ["penta = 다섯 번 우승한 팀 (a)", "artilheiro = 가장 많은 골을 넣은 선수 (b)", "cair = 세리이 B로 강등되다 (c)", "goleada = 큰 점수 차로 이기다 (d)"],
            instr="단어와 뜻 연결하기")
e.head("C　COMPARATIVOS", 25)
e.bridge("비교급의 올바른 형태로 빈칸을 채우세요.")
e.ex("B1", "문장 완성", "mais", "82는 75보다 많습니다: mais",
     "82 pontos são ___ do que 75 pontos. (mais / menos)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "menos", "5는 6보다 적습니다: menos",
     "5 títulos são ___ do que 6 títulos. (mais / menos)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "mais", "4는 2보다 많습니다: mais",
     "4 gols são ___ do que 2 gols. (mais / menos)", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "menos", "21은 82보다 적습니다: menos",
     "21 gols são ___ do que 82 pontos. (mais / menos)", instr="빈칸 채우기", size=20, gap=8)
e.head("D　O PRETÉRITO PERFEITO", 25)
e.bridge("과거형(pretérito perfeito) 동사로 빈칸을 채우세요.")
e.ex("B1", "문장 완성", "venceu", "vencer, 과거형(그): venceu",
     "O Palmeiras ___ (vencer) o Grêmio por 2 a 1.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "marcaram", "marcar, 과거형(그들): marcaram",
     "Flaco López e Jhon Arias ___ (marcar) no primeiro tempo.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "descontou", "descontar, 과거형(그): descontou",
     "Wallace ___ (descontar) no segundo tempo.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "caíram", "cair, 과거형(그들): caíram",
     "Botafogo e Internacional ___ (cair) para a Série B.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장 완성", "goleou", "golear, 과거형(그): goleou",
     "O Benfica ___ (golear) o Nacional por 4 a 0.", instr="빈칸 채우기", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-esporte.svg")
print("P4 saved, exercises so far:", len(REG))
