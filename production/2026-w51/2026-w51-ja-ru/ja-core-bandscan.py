import sys, os
sys.path.insert(0, os.path.expanduser("/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-ja-ru"))
from svglib import text_w
# P1 top strip y=92: left, center (975 middle), right (end at RIGHT=1862)
left="VOL.8　第8号"; center="毎週、日本語で　Еженедельно　日本人が読んでいる日本語を読む"; right="2026年12月14日（月）〜12月20日（日）"
lw=text_w(left,"sans",True,23); cw=text_w(center,"sans",False,21); rw=text_w(right,"sans",False,23)
print("left ends",88+lw,"center",975-cw/2,975+cw/2,"right starts",1862-rw)
print("collisions:", "LEFT-CENTER" if 88+lw>=975-cw/2 else "ok", "CENTER-RIGHT" if 975+cw/2>=1862-rw else "ok")
# P6 chart labels (bars start at MX+250 = 338)
for name in ["『VIVANT』","『鬼滅の刃』無限城編"]:
    print("chart label",name,"ink end",88+text_w(name,"serif",False,22),"bar start 338")
