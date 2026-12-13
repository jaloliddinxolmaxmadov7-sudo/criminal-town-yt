import json
B = []
def b(text, **k): B.append(dict(text=text, **k))
def sh(on=None, size="medium", h="chest", az=0, at=0, **k):
    d = dict(size=size, height=h, az=az, at=at, world_az=True, **k)
    if on is not None: d["on"] = on
    return d
def spot(x, y, size="wide", h="ground", at=0, **k): return dict(on=dict(x=x, y=y), size=size, height=h, at=at, **k)
def prop(name, size, at=0, az=0, h="chest", **k): return dict(on="prop:" + name, size=size, height=h, at=at, az=az, world_az=True, **k)
F = lambda who, face, at=0: dict(who=who, do="face", face=face, at=at)
P = lambda who, pose, at=0, face=None, **k: dict(who=who, do="pose", pose=pose, at=at, **({"face": face} if face else {}), **k)
T = lambda who, to, face, lf=None, at=0, **k: dict(who=who, do="talk", to=to, at=at, face=face, **({"listen_face": lf} if lf else {}), **k)
HG = lambda who, at=0, **k: dict(who=who, do="hold", item="hourglass", at=at, **k)
SIGN = lambda text, over=None, pos=None, show=0, hide=None, color="#facc15", size=0.9: dict(text=text, show=show, size=size, color=color,
        **({"over": over} if over else {"pos": pos}), **({"hide": hide} if hide else {}))
HM = "ct_hourglass"
LK = "ct_mystery"
GOLD, PURPLE = "#ffcf6a", "#9a5bff"
KING = lambda **k: dict({"id": "king", "at": [0, -29.6, 0], "style": "warden", "scale": 1.15, "z": 10.6, "hover": 0.15}, **k)
THRONE = dict(name="throne", pos=[0, -30, 0], size=[14, 8, 20])
KHEAD = dict(name="khead", pos=[0, -29.4, 14], size=[4, 3, 4])
KEYHOLE = dict(name="keyhole", pos=[0, -28.8, 4.5], size=[3, 2, 3])

# 0 hook: buying bread with minutes - sand flows from a buyer's hourglass to the baker
b("In this world, time is money. Literally. People pay for bread with minutes of their life.", set=HM, look=LK,
  place={"kai": [-4, -6.5, 180], "tess": [-4, -9.6, 0], "theo": [6, 2, -60], "grandma": [10, 5, -90]},
  do=[HG("kai", 0), HG("theo", 0), HG("grandma", 0), P("tess", "hold_forward", "w9", face="smug"), F("kai", "worried", "w10")],
  fx=[dict(kind="bolt", at="w10", **{"from": [-4, -6.2]}, z=3.4, to=[-4, -9], z_to=3.4, color=GOLD, dur=1.2, size=0.5, impact=False)],
  signs=[SIGN("-5 MIN", over="kai", show="w12", color="#ef4444")], life=[3, 1], sfx=[["sparkle", "w10", 0.6]],
  shots=[spot(0, 0, "wide", "chest", az=0), sh("theo", "medium", "chest", -60, "w4"), spot(-4, -8, "medium", "chest", at="w8", az=90)])
# 1 Aren falls through the rift
b("Aren fell through the rift, right into the Hourglass Market.", set=HM, look=LK, place={"aren": [0, 3, 0]},
  do=[dict(who="aren", do="drop", height=12, at="w2", face="dizzy"), dict(who="aren", do="get_up", at="w5"), F("aren", "shock", "w7")],
  fx=[dict(kind="aura", at=0, **{"from": [0, 3]}, z=14, color=PURPLE, dur=1.4, size=2.2, sfx="whoosh")], life=[4, 2],
  shots=[spot(0, 3, "wide", "chest", az=0), sh("aren", "medium", "chest", 0, "w6")])
# 2 Aren: everyone's wearing hourglasses
b("Whoa! Everyone's wearing hourglasses!", set=HM, look=LK, place={"aren": [-2.2, 3, 30], "kai": [2.6, 3, -30]},
  do=[T("aren", "kai", "joy", "sus"), HG("kai", 0)], life=[2, 1],
  shots=[spot(0.2, 3, "medium", "chest", az=0), sh("aren", "close", "chest", -25, "w2")])
# 3 your life in a glass; when it runs out, dust
b("Every person carries their life in a little glass. When the sand runs out... they turn to dust.", set=HM, look=LK,
  place={"theo": [0, 3, 0], "aren": [4, 5, -60]},
  do=[HG("theo", 0), F("theo", "worried", "w7"), F("theo", "terror", "w12"), dict(who="theo", do="vanish", at="w16"), F("aren", "shock", "w16")],
  fx=[dict(kind="aura", at="w16", **{"from": "theo"}, color="#d8c8a0", dur=0.8, size=0.9, sfx="whoosh")], life=[2, 1],
  shots=[sh("theo", "medium", "chest", 0, 0), sh("theo", "close", "chest", 10, "w8"), spot(0, 3, "medium", "chest", at="w15", az=0)])
# 4 rich people, huge hourglasses; poor kids, tiny ones
b("Rich people carry huge hourglasses. Poor kids carry tiny ones.", set=HM, look=LK,
  place={"mayor": [-3.5, 2, 20], "pip": [3.5, 3, -20]},
  do=[HG("mayor", 0), P("mayor", "hips", 0.2, face="smug"), HG("pip", "w5"), F("pip", "sad", "w5")],
  signs=[SIGN("10 YEARS", over="mayor", show="w2", color="#4ade80"), SIGN("2 DAYS", over="pip", show="w7", color="#ef4444")], life=[2, 1],
  shots=[sh("mayor", "medium", "chest", 20, 0), sh("pip", "medium", "chest", -20, "w5")])
# 5 Mira sells flowers; a few grains left
b("A little girl named Mira was selling flowers. Her glass had only a few grains left.", set=HM, look=LK,
  place={"mira": [12, -7, 0]}, do=[HG("mira", 0), F("mira", "sad", 0), F("mira", "worried", "w10")],
  signs=[SIGN("3 MIN", over="mira", show="w10", color="#ef4444")], life=[2, 0],
  shots=[spot(12, -8, "medium", "chest", az=0), sh("mira", "close", "chest", 0, "w10")])
# 6 Mira's line
b("One flower... for one minute? Please?", set=HM, look=LK, place={"mira": [10.2, -6, 30], "aren": [14.2, -4, -60]},
  do=[T("mira", "aren", "teary", "worried"), HG("mira", 0), P("mira", "hold_forward", "w3", face="teary")], life=[0, 0],
  shots=[sh("mira", "medium", "chest", -20, 0), sh("aren", "close", "chest", 60, "w3")])
# 7 the Ticking King on the gear throne, collecting everyone's time
b("Above the market, on a throne of gears, sat the Ticking King. He collected everyone's time.", set=HM, look="ct_dark",
  place={"aren": [3, 4, 180]}, turkeys=[KING()], frames=[THRONE],
  fx=[dict(kind="bolt", at="w11", **{"from": [-14, -8]}, z=3, to=[0, -29], z_to=12, color=GOLD, dur=1.6, size=0.5, impact=False),
      dict(kind="bolt", at="w12", **{"from": [14, -8]}, z=3, to=[0, -29], z_to=12, color=GOLD, dur=1.6, size=0.5, impact=False),
      dict(kind="bolt", at="w13", **{"from": [0, -2]}, z=3, to=[0, -29], z_to=12, color=GOLD, dur=1.4, size=0.5, impact=False)],
  life=[3, 1], sfx=[["rise", "w6", 0.8]],
  shots=[prop("throne", "wide", 0, az=0, h="ground"), sh("aren", "medium", "chest", 180, "w6"), dict(on="fx:2", size="wide", height="chest", at="w13", az=-20, follow=True, world_az=True)])
# 8 including the day Aren lost
b("Including the whole day Aren had lost in the desert.", set=HM, look="ct_dark", place={"aren": [0, -14, 180]}, turkeys=[KING()],
  do=[F("aren", "sus", 0), dict(who="aren", do="look", nod=-20, at=0.4), F("aren", "angry", "w8")],
  signs=[SIGN("1 DAY", pos=[0, -28, 18], show="w4", color="#facc15", size=1.2)], life=[0, 0],
  shots=[sh("aren", "close", "chest", 180, 0)])
# 9 the King speaks
b("Ah. The boy who steals from my clocks.", set=HM, look="ct_dark", place={"aren": [0, -16, 180]}, turkeys=[KING()], frames=[KHEAD],
  do=[F("aren", "shock", 0.5)], life=[0, 0], sfx=[["thud", 0, 0.5]],
  shots=[prop("khead", "medium", 0, az=0, h="ground"), sh("aren", "close", "chest", 180, "w5")])
# 10 Mira's sand flows up toward the throne
b("The King raised his hand, and Mira's sand began to flow up... toward his throne.", set=HM, look="ct_dark",
  place={"mira": [-4, -14, 180], "aren": [3, -15, 180]}, turkeys=[KING()], frames=[KHEAD],
  do=[HG("mira", 0), F("mira", "terror", "w6"), P("mira", "hands_on_head", "w9", face="terror"), F("aren", "angry", "w10")],
  fx=[dict(kind="aura", at="w2", **{"from": [0, -29]}, z=11, color=GOLD, dur=1.0, size=1.2),
      dict(kind="bolt", at="w6", **{"from": "mira"}, to=[0, -29], z_to=12, color=GOLD, dur=2.4, size=0.6, aim=False, pose=False, impact=False)],
  life=[0, 0], sfx=[["rise", "w6", 0.8]],
  shots=[prop("khead", "medium", 0, az=0, h="ground"), dict(on="fx:1", size="wide", height="chest", at="w7", az=150, follow=True, world_az=True)])
# 11 Aren: pick on someone your own size
b("Hey! Pick on someone your own size!", set=HM, look="ct_dark", place={"aren": [1, -16, 180], "mira": [-3, -15, 150]}, turkeys=[KING()],
  do=[T("aren", None, "furious"), dict(who="aren", do="look", nod=-18, at=0.1), P("aren", "point", "w3", face="furious"), F("mira", "worried", 0)], life=[0, 0],
  shots=[sh("aren", "medium", "chest", 180, 0)])
# 12 Aren runs up; the King grabs his hourglass; his sand drains too
b("Aren ran up the stairs. The King grabbed his hourglass, and Aren's sand started draining too.", set=HM, look="ct_dark",
  place={"aren": [1, -16, 180]}, turkeys=[KING()],
  do=[dict(who="aren", do="run", to=[5, -26.5], at=0), dict(who="aren", do="turn", yaw=90, at="w7"), HG("aren", "w5"), F("aren", "pain", "w12")],
  fx=[dict(kind="bolt", at="w11", **{"from": "aren"}, to=[0, -29], z_to=12, color=GOLD, dur=2.0, size=0.5, aim=False, pose=False, impact=False)],
  life=[0, 0],
  shots=[sh("aren", "wide", "chest", 200, 0, follow=True), sh("aren", "medium", "chest", 90, "w10")])
# 13 five, four, three
b("Five seconds. Four. Three.", set=HM, look="ct_dark", place={"aren": [5, -26.5, 90]}, turkeys=[KING()],
  do=[HG("aren", 0), F("aren", "pain", 0), dict(who="aren", do="flicker", at="w2", until="end")],
  signs=[SIGN("5", pos=[4, -24, 7], show=0, hide="w2", color="#ef4444", size=1.6), SIGN("4", pos=[4, -24, 7], show="w2", hide="w3", color="#ef4444", size=1.6),
         SIGN("3", pos=[4, -24, 7], show="w3", color="#ef4444", size=1.6)], life=[0, 0],
  sfx=[["ding", 0, 0.6], ["ding", "w2", 0.6], ["ding", "w3", 0.6]],
  shots=[sh("aren", "close", "chest", 90, 0)])
# 14 the clock key in his pocket
b("Then Aren remembered the clock key from the desert. Still in his pocket.", set=HM, look="ct_dark", place={"aren": [5, -26.5, 90]}, turkeys=[KING()],
  do=[F("aren", "sus", 0), dict(who="aren", do="hold", item="clock_key", at="w8"), F("aren", "grin", "w9")],
  fx=[dict(kind="aura", at="w8", **{"from": "aren"}, color=GOLD, dur=1.0, size=0.6, sfx="sparkle")], life=[0, 0],
  shots=[sh("aren", "close", "chest", 90, 0), sh("aren", "medium", "chest", 60, "w8")])
# 15 jams it into the throne and turns it backwards
b("He jammed it into the throne and turned it backwards.", set=HM, look="ct_dark", place={"aren": [2.4, -27.4, 70]}, turkeys=[KING()], frames=[KEYHOLE],
  do=[dict(who="aren", do="hold", item="clock_key", at=0), P("aren", "hold_forward", "w2", face="furious", keep=True)],
  fx=[dict(kind="aura", at="w4", **{"from": [0, -28.5]}, z=4.5, color=GOLD, dur=1.6, size=1.4)], life=[0, 0], sfx=[["thud", "w2", 0.9], ["rise", "w5", 0.8]],
  shots=[prop("keyhole", "medium", 0, az=0), spot(0, -24, "wide", "chest", at="w5", az=0)])
# 16 every stolen grain flies home
b("Every gear screamed. Every stolen grain flew back home. To every chest. To every child.", set=HM, look=LK,
  place={"aren": [3, -26, 90], "pip": [-6, -2, 0], "mira": [6, -2, 0], "kai": [12, 2, -30]}, turkeys=[KING()], frames=[THRONE],
  do=[HG("pip", 0), HG("mira", 0), HG("kai", 0), F("pip", "joy", "w12"), F("mira", "joy", "w14"), F("kai", "joy", "w10")],
  fx=[dict(kind="bolt", at="w5", **{"from": [0, -29]}, z=12, to=[-6, -2], z_to=3, color=GOLD, dur=1.2, size=0.6),
      dict(kind="bolt", at="w6", **{"from": [0, -29]}, z=12, to=[6, -2], z_to=3, color=GOLD, dur=1.2, size=0.6),
      dict(kind="bolt", at="w7", **{"from": [0, -29]}, z=12, to=[12, 2], z_to=3, color=GOLD, dur=1.2, size=0.6),
      dict(kind="bolt", at="w8", **{"from": [0, -29]}, z=12, to=[-14, -8], z_to=3, color=GOLD, dur=1.2, size=0.6)],
  life=[3, 1], sfx=[["thud", 0, 0.8], ["sparkle", "w6", 0.8]],
  shots=[prop("throne", "wide", 0, az=0, h="ground"), dict(on="fx:0", size="wide", height="chest", at="w5", az=-20, follow=True, world_az=True), spot(0, -1, "wide", "chest", at="w12", az=0)])
# 17 Mira's glass is full
b("Mira's hourglass filled to the top.", set=HM, look="ct_dusk", place={"mira": [0, 2, 0]},
  do=[HG("mira", 0), F("mira", "shock", 0), F("mira", "joy", "w3")],
  fx=[dict(kind="aura", at=0.2, **{"from": "mira"}, color=GOLD, dur=1.5, size=0.8, sfx="sparkle")],
  signs=[SIGN("FULL", over="mira", show="w3", color="#4ade80")], life=[1, 0],
  shots=[sh("mira", "close", "chest", 0, 0)])
# 18 Mira's line
b("I have... a whole life?", set=HM, look="ct_dusk", place={"mira": [-1.8, 2, 30], "aren": [2.4, 3, -40]},
  do=[T("mira", "aren", "joy", "happy"), HG("mira", 0)], life=[1, 0],
  shots=[spot(0.3, 2.5, "medium", "chest", az=0), sh("mira", "close", "chest", -20, "w2")])
# 19 the King crumbles into a tiny clock
b("The Ticking King crumbled into a tiny old clock. Just ticking. Quietly.", set=HM, look="ct_dusk", place={"aren": [3, -24, 160]},
  turkeys=[KING(scale_keys=[[0, 1.0], ["w5", 0.12]], z_keys=[[0, 10.6], ["w5", 10.6]], hide="w6")], frames=[THRONE],
  props=[dict(prop="tiny_clock", pos=[0, -29.6, 10.6], show="w6")],
  fx=[dict(kind="aura", at="w2", **{"from": [0, -29.6]}, z=11, color="#d8c8a0", dur=1.4, size=1.6, sfx="whoosh")], life=[0, 0],
  sfx=[["ding", "w8", 0.4], ["ding", "w9", 0.4], ["ding", "w10", 0.4]],
  shots=[prop("throne", "wide", 0, az=0), dict(on="prop:tiny_clock", size="medium", height="chest", at="w7", az=0)])
# 20 Aren's name on the back
b("But on the back of the clock, someone had carved a name. Aren's name.", set=HM, look="ct_dark", place={"aren": [4, -25.5, 120]},
  props=[dict(prop="tiny_clock", pos=[0, -29.6, 10.6])],
  do=[F("aren", "sus", 0), F("aren", "shock", "w11")],
  signs=[SIGN("AREN", pos=[0, -28.6, 12.6], show="w10", color="#facc15", size=0.7)], life=[0, 0], sfx=[["rise", "w10", 0.7]],
  shots=[dict(on="prop:tiny_clock", size="medium", height="chest", at=0, az=0), sh("aren", "close", "chest", 120, "w11")])
# 21 question
b("Who made the Ticking King? Comment below.", set=HM, look="ct_dark", place={"aren": [0, 3, 0]},
  do=[F("aren", "sus", 0), dict(who="aren", do="hold", item="clock_key", at=0)],
  signs=[dict(text="?", pos=[0, 3, 7], show="w3", size=1.3)], life=[2, 0],
  shots=[sh("aren", "medium", "chest", 0, 0)])

json.dump(dict(cast={"aren": "criminal", "mira": "ivy", "kai": "kai", "tess": "tess", "theo": "theo", "grandma": "grandma",
                     "mayor": "mayor", "pip": "pip"}, beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
