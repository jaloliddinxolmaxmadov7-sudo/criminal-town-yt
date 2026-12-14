import json
# IN THIS TOWN, EVERY BROKEN PROMISE TURNS OFF ONE LIGHT (standalone, realistic city at night)
B = []
def b(text, **k): B.append(dict(text=text, **k))
def sh(on=None, size="medium", h="chest", az=0, at=0, **k):
    d = dict(size=size, height=h, az=az, at=at, world_az=True, **k)
    if on is not None: d["on"] = on
    return d
def spot(x, y, size="wide", h="chest", at=0, **k): return dict(on=dict(x=x, y=y), size=size, height=h, at=at, **k)
F = lambda who, face, at=0: dict(who=who, do="face", face=face, at=at)
P = lambda who, pose, at=0, face=None, **k: dict(who=who, do="pose", pose=pose, at=at, **({"face": face} if face else {}), **k)
T = lambda who, to, face, lf=None, at=0, **k: dict(who=who, do="talk", to=to, at=at, face=face, **({"listen_face": lf} if lf else {}), **k)
MC, DIM, OUT, BR = "ct_magiccity", "ct_magiccity_dim", "ct_magiccity_out", "bedroom"
LAMP = lambda x, y, off_at=None: ([dict(prop="lamp_post", pos=[x, y, 0], **({"hide": off_at} if off_at else {})),
                                   dict(prop="lamp_post_off", pos=[x, y, 0], show=off_at)] if off_at else [dict(prop="lamp_post", pos=[x, y, 0])])
WIN = dict(name="win", pos=[5, -16.9, 9.6], size=[4, 1, 3])

# 0 hook: a handshake breaks, a lamp pops and dies
b("In this town, every broken promise turns off one light in the city.", set=MC, look="ct_dark",
  place={"dad": [-2, 3, -90], "kai": [2, 3, 90]}, props=LAMP(5, 0.5, "w6"),
  do=[T("dad", "kai", "happy", "happy"), dict(who="dad", do="turn", yaw=180, at="w4"), dict(who="dad", do="walk", to=[-8, -1], at="w4+0.2", stop=False),
      F("kai", "angry", "w5"), dict(who="kai", do="look", turn=-40, nod=-25, at="w6")],
  fx=[dict(kind="sparkle", at="w6", **{"from": [5, 2.1]}, z=5.8, color="#fff0c8", dur=0.5, size=0.6)],
  life=[3, 1], sfx=[["tick", "w6", 1.0]], frames=[dict(name="lamp", pos=[5, 1.3, 3], size=[2, 2, 7])],
  shots=[spot(0, 3, "medium", "chest", az=0), dict(on="prop:lamp", size="medium", height="ground", at="w6", az=-20)])
# 1 I break a lot of promises
b("And I break a lot of promises.", set=MC, look="ct_dark", place={"me": [-5, 4, -90]},
  do=[dict(who="me", do="walk", to=[1, 4], at=0), F("me", "smug", 0), P("me", "arms_crossed", "w4", face="smug")], life=[3, 1],
  shots=[sh("me", "medium", "chest", -60, 0, follow=True)])
# 2 promised Mom: homework
b("I promised Mom I'd do my homework.", set=MC, look="ct_dark", place={"mom": [-2, 3, -90], "me": [2, 3, 90]},
  do=[T("mom", "me", "angry", "smug", until="w3"), T("me", "mom", "smug", "worried", at="w4"), dict(who="me", do="nod", at="w5")], life=[2, 1],
  shots=[spot(0, 3, "medium", "chest", az=0), sh("me", "close", "chest", 30, "w4")])
# 3 click, a street lamp died
b("Click. A street lamp died.", set=MC, look="ct_dark", place={"me": [2, 3, 90]}, props=LAMP(5, 0.5, "w0+0.15"),
  do=[F("me", "shock", 0.2), dict(who="me", do="look", turn=-60, nod=-20, at=0.2)],
  fx=[dict(kind="sparkle", at=0.15, **{"from": [5, 2.1]}, z=5.8, color="#fff0c8", dur=0.5, size=0.6)],
  life=[0, 0], sfx=[["tick", 0.15, 1.0]], frames=[dict(name="lamp", pos=[5, 1.3, 3], size=[2, 2, 7])],
  shots=[dict(on="prop:lamp", size="medium", height="ground", at=0, az=-20), sh("me", "close", "chest", 40, "w2")])
# 4 promised the teacher: stop skipping
b("I promised my teacher I'd stop skipping class.", set=MC, look="ct_dark", place={"teacher": [-2, 3, -90], "me": [2, 3, 90]},
  props=LAMP(5, 0.5, "w0") ,
  do=[T("teacher", "me", "angry", "smug", until="w4"), T("me", "teacher", "smug", "angry", at="w5"), dict(who="me", do="nod", at="w6")], life=[2, 0],
  shots=[sh("teacher", "medium", "chest", -40, 0), sh("me", "close", "chest", 40, "w5")])
# 5 click, a whole building went dark
b("Click. A whole building went dark.", set=DIM, look="ct_dark", place={"me": [0, 4, 180]},
  do=[F("me", "shock", 0), dict(who="me", do="look", turn=0, nod=-25, at=0.2)], life=[2, 0], sfx=[["tick", 0.1, 1.0], ["thud", 0.2, 0.5]],
  shots=[spot(0, -6, "wide", "ground", az=0)])
# 6 promised Mia: her birthday. I didn't.
b("I promised my little sister Mia I'd come to her birthday. I didn't.", set=DIM, look="ct_dark", place={"mia": [-1.6, 3, -90], "me": [1.8, 3.2, 90]},
  do=[T("mia", "me", "happy", "smug", until="w9"), dict(who="mia", do="jump", dx=0, dy=0, height=1.5, at="w3"), dict(who="me", do="nod", at="w5"),
      dict(who="me", do="turn", yaw=-90, at="w10"), dict(who="me", do="walk", to=[16, 4], at="w10+0.2", stop=False), F("mia", "sad", "w11")],
  life=[0, 0], shots=[spot(0, 3, "medium", "chest", az=0), sh("mia", "close", "chest", -40, "w10")])
# 7 half the city went black
b("That night, half the city went black.", set=DIM, look="ct_dark", place={}, life=[3, 0], sfx=[["thud", "w3", 0.7]],
  shots=[spot(0, -4, "wide", "high", az=0)])
# 8 people blaming each other
b("People started blaming each other.", set=DIM, look="ct_dark", place={"dad": [-1.8, 3, -90], "kai": [1.8, 3, 90], "rosa": [5, 5, 120]},
  do=[T("dad", "kai", "furious", "angry", until="w2"), T("kai", "dad", "furious", "angry", at="w3"), P("rosa", "point", 0.3, face="angry")], life=[0, 0],
  shots=[spot(0, 3, "medium", "chest", az=0)])
# 9 shops locked their doors
b("Shops locked their doors.", set=DIM, look="ct_dark", place={"lunchlady": [-6, -15.2, 0]},
  do=[F("lunchlady", "worried", 0), dict(who="lunchlady", do="look", turn=-30, at=0.2), P("lunchlady", "hold_forward", "w2", face="terror")], life=[0, 0], sfx=[["thud", "w3", 0.7]],
  shots=[sh("lunchlady", "medium", "chest", 0, 0)])
# 10 cars crashed at dark crossroads
b("Cars crashed at dark crossroads.", set=DIM, look="ct_dark", place={},
  props=[dict(prop="city_car", pos=[-30, -5.5, 0], path=[[0, -30, -5.5, 0], ["w1+0.3", 20, -5.5, 0], ["end", 20.5, -5.5, 8]]),
         dict(prop="city_car", pos=[22, 10, -90], path=[[0, 22, 10, -90], ["w1+0.3", 22, -3.4, -90], ["end", 22.4, -2.8, -110]])],
  fx=[dict(kind="impact", at="w1+0.3", **{"from": [21, -4.5]}, z=1, color="#ffd06a", dur=0.4, size=1.0)],
  life=[0, 0], sfx=[["thud", "w1+0.3", 1.0]],
  shots=[spot(18, -2, "wide", "chest", az=20)])
# 11 nobody knew it was me
b("Nobody knew it was me.", set=DIM, look="ct_dark", place={"me": [0, 4, 0]},
  do=[F("me", "worried", 0), dict(who="me", do="look", turn=-30, at="w2"), dict(who="me", do="look", turn=30, at="w4")], life=[3, 0],
  shots=[sh("me", "close", "chest", 0, 0)])
# 12 one light left: Mia's window
b("Then one night, only one light was left in the whole city. Mia's window.", set=OUT, look="ct_dark", place={},
  life=[0, 0], sfx=[["rise", "w10", 0.5]], frames=[WIN],
  shots=[spot(0, -4, "wide", "high", az=0), dict(on="prop:win", size="medium", height="chest", at="w10", az=0)])
# 13 waiting with a cake and one candle
b("She was waiting for me. With a cake. And one candle.", set=BR, look="hall_night", place={"mia": [7.6, 2.5, 0]},
  props=[dict(prop="cake_one", on="desk", x=10.2, y=1.5)],
  do=[F("mia", "sad", 0), dict(who="mia", do="look", turn=-30, at="w4"), dict(who="mia", do="look", turn=0, at="w7")], life=[0, 0],
  frames=[dict(name="cake", pos=[10.2, 1.5, 3.1], size=[1.6, 1.6, 1.4])],
  shots=[sh("mia", "medium", "chest", 0, 0), dict(on="prop:cake", size="close", height="chest", at="w5", az=-60)])
# 14 one more broken promise = dark forever
b("If I broke one more promise... the whole town would be dark forever.", set=OUT, look="ct_dark", place={"me": [0, 4, 180]},
  do=[F("me", "worried", 0), F("me", "terror", "w6")], life=[0, 0], frames=[WIN],
  shots=[sh("me", "close", "chest", 180, 0), dict(on="prop:win", size="wide", height="ground", at="w6", az=0)])
# 15 so I ran past angry neighbors
b("So I ran. Through the dark streets, past a hundred angry neighbors.", set=OUT, look="ct_dark",
  place={"me": [-26, -6, -90], "dad": [-8, -12.5, 0], "kai": [4, -12.8, 10], "rosa": [12, -12.4, -10], "teacher": [-14, -12.6, 0]},
  do=[F("me", "terror", 0), dict(who="me", do="run", to=[30, -6], at=0, stop=False)]
     + [P(w, "point", 0.4 + 0.3 * i, face="angry") for i, w in enumerate(("teacher", "dad", "kai", "rosa"))],
  life=[4, 2], sfx=[["whoosh", 0, 0.6]],
  shots=[sh("me", "medium", "chest", -70, 0, follow=True), sh("me", "wide", "chest", -50, "w5", follow=True)])
# 16 11:59, burst through the door
b("Eleven fifty nine. I burst through her door.", set=BR, look="hall_night", place={"me": [0, 9, 180], "mia": [8, 1, -90]},
  props=[dict(prop="cake_one", on="desk", x=10.2, y=1.5)], signs=[dict(text="11:59", pos=[0, -9.5, 7.5], size=1.0, color="#ef4444")],
  do=[dict(who="me", do="run", to=[2, 2], at="w3"), F("me", "terror", 0), F("mia", "shock", "w5")], life=[0, 0], sfx=[["thud", "w4", 1.0], ["tick", 0, 0.6]],
  shots=[spot(0, -5, "wide", "chest", az=0), sh("me", "medium", "chest", 160, "w4", follow=True)])
# 17 Mia: you came!
b("You came!", set=BR, look="hall_night", place={"mia": [6, 1.4, 90], "me": [2.6, 1.8, -90]},
  props=[dict(prop="cake_one", on="desk", x=10.2, y=1.5)],
  do=[T("mia", "me", "teary", "worried")], life=[0, 0],
  shots=[sh("mia", "close", "chest", 30, 0), spot(4.3, 1.6, "medium", "chest", at=1.2, az=0)])
# 18 holding the cake, candle almost burned down
b("She was holding the cake with both hands. The candle was almost burned down.", set=BR, look="hall_night", place={"mia": [6, 1.4, 90], "me": [2.6, 1.8, -90]},
  props=[dict(prop="cake_one", pos=[5.2, 1.6, 2.6])],
  do=[P("mia", "hold_forward", 0, face="teary", keep=True), F("me", "sad", 0)], life=[0, 0],
  frames=[dict(name="cake", pos=[5.2, 1.6, 2.6], size=[1.6, 1.6, 1.4])],
  shots=[sh("mia", "medium", "chest", 50, 0), dict(on="prop:cake", size="close", height="chest", at="w8", az=30)])
# 19 the last light flickered
b("Outside, the last light in the city flickered.", set=OUT, look="ct_dark", place={},
  fx=[dict(kind="sparkle", at="w4", **{"from": [5, -16.5]}, z=11, color="#ffd9a0", dur=0.6, size=0.8)], life=[0, 0], sfx=[["tick", "w5", 0.8]], frames=[WIN],
  shots=[dict(on="prop:win", size="medium", height="chest", at=0, az=0)])
# 20 I looked her in the eyes
b("And I looked her in the eyes.", set=BR, look="hall_night", place={"mia": [5.2, 1.4, 90], "me": [2.8, 1.8, -90]},
  props=[dict(prop="cake_one", pos=[4.5, 1.6, 2.6])],
  do=[P("mia", "hold_forward", 0, face="teary", keep=True), F("me", "sad", 0), F("me", "happy", "w4")], life=[0, 0],
  shots=[spot(4.0, 1.6, "medium", "chest", az=0)])
# 21 me: I promised, didn't I?
b("I promised, didn't I?", set=BR, look="hall_night", place={"mia": [5.8, 1.4, 90], "me": [2.4, 1.8, -90]},
  props=[dict(prop="cake_one", pos=[4.5, 1.6, 2.6])],
  do=[T("me", "mia", "happy", "teary"), P("mia", "hold_forward", 0, face="happy", keep=True)], life=[0, 0],
  shots=[spot(4.0, 1.6, "medium", "chest", az=0), sh("mia", "close", "chest", 25, "w2")])
# 22 click: every light comes back on
b("And the moment I said it... click. Every light in the city came back on. Brighter than ever.", set=MC, look="ct_dark",
  place={"dad": [-5, 3, 180], "kai": [4, 3.5, 170], "rosa": [-0.5, 6.8, 180], "teacher": [8, 4, -170]},
  do=[F("dad", "shock", "w6"), F("kai", "shock", "w6"), F("rosa", "happy", "w8"), F("teacher", "happy", "w8"),
      P("dad", "both_arms_up", "w9", face="happy"), P("kai", "both_arms_up", "w10", face="happy"), dict(who="rosa", do="jump", dx=0, dy=0, height=2, at="w11")],
  fx=[dict(kind="sparkle", at="w6", **{"from": [0, -10]}, z=12, color="#ffe6a0", dur=1.0, size=2.0)],
  life=[4, 2], sfx=[["tick", "w6", 1.0], ["sparkle", "w7", 0.8]],
  shots=[spot(0, -6, "wide", "ground", az=0), spot(0, 3.5, "wide", "chest", at="w9", az=0)])
# 23 now I keep every promise
b("Now I keep every promise.", set=BR, look="room", place={"mia": [5.4, 1.4, 70], "me": [1.8, 1.8, -70]},
  props=[dict(prop="cake_one", on="desk", x=10.2, y=1.5)],
  do=[T("me", "mia", "happy", "happy"), dict(who="mia", do="jump", dx=0, dy=0, height=1.5, at="w2")], life=[0, 0],
  shots=[spot(3.5, 1.6, "medium", "chest", az=0)])
# 24 well, almost every one
b("Well... almost every one. What promise did you break today? Comment below.", set=MC, look="ct_dark", place={"me": [0, 4, 0], "mom": [-4, 5, 40]},
  do=[F("me", "smug", 0), P("me", "arms_crossed", "w1", face="smug"), dict(who="me", do="look", turn=25, at="w2"), F("mom", "angry", "w3"), P("mom", "hips", "w3", face="angry")],
  signs=[dict(text="?", pos=[0, 2, 8.5], show="w5", size=1.4)], life=[3, 1],
  shots=[sh("me", "close", "chest", 0, 0), spot(-1.5, 4.5, "medium", "chest", at="w4", az=0)])

json.dump(dict(cast={"me": "criminal", "mia": "mia", "mom": "mom", "dad": "dad", "kai": "kai", "rosa": "rosa", "teacher": "teacher", "lunchlady": "lunchlady"},
               extras=["ben", "lily", "nora", "zoe", "pip", "holly", "ivy", "gary", "dex", "grandma", "jax", "skye", "remy"], beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
