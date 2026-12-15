import json
# SIDE CHARACTER ep7 (2026-12-15): the gold river lands in one empty bag - the mayor of Aurelis, the man who paid Ren's
# father to stay away. The coins crawl up his arms; he becomes a golden giant taller than the houses. Fire and red
# light bounce off. Ren's father's grey wings burn red for the first time in twenty years; father and son fly through
# the giant's chest; the gold rains back on every robbed family. Mystery: the bag has "JON" sewn inside (Soul's brother).
B = []
def b(text, **k): B.append(dict(text=text, **k))
def sh(on=None, size="medium", h="chest", az=0, at=0, **k):
    d = dict(size=size, height=h, az=az, at=at, world_az=True, **k)
    if on is not None: d["on"] = on
    return d
def spot(x, y, size="wide", h="ground", at=0, **k): return dict(on=dict(x=x, y=y), size=size, height=h, at=at, world_az=True, **k)
def prop(name, size, at=0, az=0, h="chest", **k): return dict(on="prop:" + name, size=size, height=h, at=at, az=az, world_az=True, **k)
F = lambda who, face, at=0: dict(who=who, do="face", face=face, at=at)
P = lambda who, pose, at=0, face=None, **k: dict(who=who, do="pose", pose=pose, at=at, **({"face": face} if face else {}), **k)
T = lambda who, to, face, lf=None, at=0, **k: dict(who=who, do="talk", to=to, at=at, face=face, **({"listen_face": lf} if lf else {}), **k)
W = lambda who, to, at=0, **k: dict(who=who, do="walk", to=to, at=at, **k)
SIGN = lambda text, over=None, pos=None, show=0, hide=None, color="#facc15", size=0.9: dict(text=text, show=show, size=size, color=color,
        **({"over": over} if over else {"pos": pos}), **({"hide": hide} if hide else {}))
WINGS = lambda show="w0", **k: {**dict(id="wings", at="ren", trail="ren", style="wings", scale=1.0, show=show, flap=1.1, flap_amp=12, flap_base=26), **k}
DWINGS = lambda **k: {**dict(id="dwings", at="dad", trail="dad", style="wings", scale=0.9, flap=0.6, flap_amp=8, flap_base=14), **k}
MC = "ct_magiccity"
RED, ORANGE, GOLD = "#ff2a3a", "#ff7a1a", "#ffd23a"
GY, GS = -12, 1.4
GIANT = lambda **k: dict({"id": "giant", "at": [0, GY, 0], "style": "sandgolem", "scale": GS, "z": 0.0, "hover": 0.2, "flap": 0.5}, **k)
GFR = dict(name="gfr", pos=[0, GY, 13], size=[14, 8, 26])
GHEAD = dict(name="ghead", pos=[0, GY, 22], size=[8, 7, 8])
PL = {"me": [-2.5, 6, 180], "ren": [1.5, 6.5, 180], "dad": [6, 7.5, 180]}
RAIN = lambda ts: [dict(kind="bolt", at=t, **{"from": [x, y]}, z=40, to=[x, y], z_to=0.3, color=GOLD, dur=1.0, size=0.6, impact=False) for t, (x, y) in ts]

# 0 hook: the gold river falls into one empty bag
b("The river of gold fell out of the sky and landed in the middle of the city. Right into one empty bag.", set=MC, look="ct_dark",
  place={"mayor": [-3.5, -3, 0], "kai": [-6, 3, 30], "mia": [6, 4, -30]},
  do=[dict(who="mayor", do="hold", item="money_bag", at=0), P("mayor", "hold_forward", 0.1, face="smug", keep=True), F("kai", "shock", 0.3), F("mia", "shock", 0.4)],
  fx=[dict(kind="bolt", at=0, **{"from": [0, -10]}, z=45, to=[-3.5, -3], z_to=2, color=GOLD, dur=3.0, size=1.4, impact=False),
      dict(kind="bolt", at="w10", **{"from": [2, -10]}, z=45, to=[-3.5, -3], z_to=2, color=GOLD, dur=2.0, size=1.0, impact=False)],
  life=[2, 1], sfx=[["rise", 0, 0.9], ["thud", "w14", 0.6]],
  shots=[spot(-3.5, -3, "wide", "chest", az=0, tilt=-16), spot(-3.5, -3, "wide", "high", at="w8", az=0), sh("mayor", "medium", "chest", 0, "w15")])
# 1 the mayor of Aurelis, smiling
b("The man holding the bag was the mayor of Aurelis. And he was smiling.", set=MC, look="ct_dark", place={"mayor": [-3.5, -3, 0], **PL},
  turkeys=[WINGS(flap=0.8, flap_amp=8), DWINGS()],
  do=[dict(who="mayor", do="hold", item="money_bag", at=0), F("mayor", "smug", "w10"), F("me", "sus", 0), F("ren", "angry", "w9"), F("dad", "worried", "w9")],
  signs=[SIGN("MAYOR", over="mayor", show="w7", hide="w10", color=GOLD, size=0.7)], life=[2, 1],
  shots=[sh("mayor", "close", "chest", 0, 0), sh("me", "close", "chest", 180, "w6"), sh("mayor", "xclose", "chest", 10, "w10")])
# 2 mayor: you just paid for my new body
b("Thank you, children. You just paid for my new body.", set=MC, look="ct_dark", place={"mayor": [-3.5, -3, 0], **PL}, turkeys=[WINGS(flap=0.8, flap_amp=8), DWINGS()],
  do=[T("mayor", None, "smug"), dict(who="mayor", do="hold", item="money_bag", at=0), P("mayor", "both_arms_up", "w6", face="smug")],
  fx=[dict(kind="aura", at="w6", **{"from": "mayor"}, color=GOLD, dur=1.6, size=1.2, sfx="whoosh")], life=[2, 1],
  shots=[sh("mayor", "close", "chest", 0, 0), sh("mayor", "medium", "chest", 20, "w6")])
# 3 coins crawl up his arms; skin to gold; he grows taller than the houses
b("Every coin crawled up his arms. His skin turned to gold. And he grew. Taller than the houses.", set=MC, look="ct_dark",
  place={"mayor": [-3.5, -3, 0], **PL}, turkeys=[WINGS(flap=1.6, flap_amp=16), DWINGS(), GIANT(show="w10", scale_keys=[["w10", 0.45], ["w13", 0.75], ["w16", 1.0]])],
  frames=[GFR],
  do=[dict(who="mayor", do="hold", item="money_bag", at=0), P("mayor", "both_arms_up", 0, face="smug", keep=True), dict(who="mayor", do="hide", at="w10"),
      F("me", "shock", "w4"), F("ren", "terror", "w11"), F("dad", "terror", "w12"), dict(who="me", do="backwards", dist=2, at="w13")],
  fx=[dict(kind="aura", at=0.2, **{"from": "mayor"}, color=GOLD, dur=2.4, size=1.0), dict(kind="aura", at="w9", **{"from": [-3.5, -3]}, z=3, color=GOLD, dur=2.0, size=3.0, sfx="whoosh")],
  life=[2, 1], sfx=[["rise", 0.2, 0.8], ["thud", "w13", 0.9], ["thud", "w16", 1.0]],
  shots=[sh("mayor", "close", "chest", 0, 0), sh("me", "close", "chest", 180, "w4"), prop("gfr", "medium", "w10", az=0, h="ground", tilt=-12, shake=["w13", "w17"]), sh("me", "close", "chest", 150, "w14")])
# 4 Ren: he's the one who paid my dad to stay away
b("He's the one who paid my dad to stay away!", set=MC, look="ct_dark", place={"ren": [-1.8, 6, -90], "dad": [1.8, 6, 90]}, turkeys=[WINGS(flap=1.6, flap_amp=16), DWINGS(), GIANT()],
  do=[T("ren", "dad", "furious", "sad"), P("ren", "point", "w4", face="furious")], life=[2, 1],
  shots=[sh("ren", "close", "chest", -30, 0), sh("dad", "close", "chest", 30, "w5")])
# 5 the giant stepped on the market; people ran screaming
b("The golden giant stepped on the market. People ran screaming.", set=MC, look="ct_dark",
  place={"kai": [-4, 0, 0], "mia": [3, -1, 0], "theo": [-8, -2, 0], "grandma": [7, 1, 0], "tess": [1.5, 4, 0]}, turkeys=[GIANT(y_keys=[[0, GY], ["w3", GY + 3]])],
  frames=[GFR],
  do=[dict(who=w, do="run", to=to, at=t) for w, to, t in [("kai", [-6, 12], 0.2), ("mia", [5, 12], 0.4), ("theo", [-12, 10], 0.3), ("grandma", [10, 11], 0.5), ("tess", [1.5, 15], 0.6)]]
     + [F(w, "terror", 0.2) for w in ("kai", "mia", "theo", "grandma", "tess")],
  life=[3, 1], sfx=[["thud", 0.2, 1.0], ["thud", "w3", 1.0]],
  shots=[prop("gfr", "medium", 0, az=0, h="ground", tilt=-10, shake=[0.2, 0.8]), spot(0, 6, "wide", "chest", at="w5", az=0, handheld=True)])
# 6 fire bounced off; red light: nothing
b("I threw fire. It bounced off. Ren hit him with red light. Nothing.", set=MC, look="ct_dark", place=dict(PL), turkeys=[WINGS(flap=2.2, flap_amp=22), DWINGS(), GIANT(y=GY + 3)],
  frames=[GHEAD],
  do=[P("me", "hold_forward", 0, face="furious", keep=True), F("me", "shock", "w4"), P("ren", "both_arms_up", "w6", face="redeyes", keep=True), F("ren", "shock", "w10")],
  fx=[dict(kind="fire", at=0.1, **{"from": "me"}, to=[0, GY + 3], z_to=12, color=ORANGE, dur=1.0, size=1.6, power=1.4, cast_pose="hold_forward"),
      dict(kind="bolt", at="w6", **{"from": "ren"}, to=[0, GY + 3], z_to=16, color=RED, dur=1.0, size=1.6)],
  life=[0, 0], sfx=[["thud", "w3", 0.6], ["thud", "w9", 0.6]],
  shots=[sh("me", "medium", "chest", 160, 0, fx=True), sh("ren", "medium", "chest", 190, "w6", fx=True), prop("ghead", "medium", "w10", az=0, h="chest")])
# 7 Ren's father: grey wings open, burn red for the first time in twenty years
b("Then Ren's father stepped forward. His grey wings opened. And for the first time in twenty years, they burned red.", set=MC, look="ct_dark",
  place={"dad": [2, 5, 180], "ren": [-3, 6.5, 180], "me": [-6, 6, 180]}, turkeys=[WINGS(flap=1.2, flap_amp=12), DWINGS(flap=2.0, flap_amp=26, flap_base=30), GIANT(y=GY + 3)],
  do=[W("dad", [3, 2], 0.1), F("dad", "angry", 0.1), P("dad", "both_arms_up", "w7", face="redeyes", keep=True), F("ren", "shock", "w9")],
  fx=[dict(kind="aura", at="w7", **{"from": "dad"}, color=RED, dur=2.4, size=1.8, sfx="whoosh")],
  life=[0, 0], sfx=[["rise", "w7", 0.9]],
  shots=[sh("dad", "medium", "chest", 180, 0), sh("dad", "close", "chest", 160, "w7"), sh("ren", "close", "chest", 190, "w15")])
# 8 dad: not my son, not my city
b("Not my son. Not my city.", set=MC, look="ct_dark", place={"dad": [1, 2, 180], "ren": [-1.5, 6.5, 180]}, turkeys=[WINGS(flap=1.2, flap_amp=12), DWINGS(flap=2.0, flap_amp=26, flap_base=30), GIANT(y=GY + 3)],
  do=[T("dad", None, "redeyes"), dict(who="dad", do="look", nod=25, at=0.1)], life=[0, 0],
  shots=[sh("dad", "close", "chest", 180, 0)])
# 9 father and son fly through the giant's chest
b("Father and son flew together. Two red lights, straight through the giant's chest.", set=MC, look="ct_dark",
  place={"dad": [2.5, 2, 180], "ren": [-2.5, 3, 180]}, turkeys=[WINGS(flap=2.4, flap_amp=24), DWINGS(flap=2.4, flap_amp=26, flap_base=30), GIANT(y=GY + 3)], frames=[GFR],
  do=[dict(who="dad", do="fly", to=[3.5, -6], height=10, at=0.1, until="end", land=False), dict(who="ren", do="fly", to=[-3.5, -6], height=10, at=0.2, until="end", land=False),
      F("dad", "redeyes", 0), F("ren", "redeyes", 0)],
  fx=[dict(kind="bolt", at="w6", **{"from": "dad"}, to=[0, GY + 3], z_to=11, color=RED, dur=1.2, size=2.2),
      dict(kind="bolt", at="w6", **{"from": "ren"}, to=[0, GY + 3], z_to=11, color=RED, dur=1.2, size=2.2),
      dict(kind="aura", at="w9", **{"from": [0, GY + 3]}, z=11, color=RED, dur=1.2, size=3.0, sfx="whoosh")],
  life=[0, 0], sfx=[["whoosh", 0.1, 0.8], ["thud", "w9", 1.0]],
  shots=[spot(0, 0, "wide", "chest", az=0, tilt=-14), prop("gfr", "medium", "w6", az=0, h="ground", shake=["w9", "w12"])])
# 10 the gold explodes into coins, raining on every robbed family
b("The gold exploded into coins. And rained down on every family the mayor had ever robbed.", set=MC, look="ct_dusk",
  place={"kai": [-4, 3, 0], "mia": [3, 3, 0], "grandma": [-8, 5, 20], "theo": [8, 5, -20], "me": [0, 7, 180]},
  turkeys=[GIANT(y=GY + 3, scale_keys=[[0, 1.0], [0.5, 0.05]], hide=0.6)],
  fx=[dict(kind="aura", at=0.1, **{"from": [0, GY + 3]}, z=10, color=GOLD, dur=1.2, size=4.0, sfx="whoosh")] + RAIN([("w4", (-4, 3)), ("w5", (3, 3)), ("w6", (-8, 5)), ("w7", (8, 5)), ("w8", (0, 1))]),
  do=[P("kai", "both_arms_up", "w5", face="joy"), dict(who="mia", do="hold", item="gold_coin", at="w6"), F("mia", "joy", "w6"), P("grandma", "both_arms_up", "w8", face="joy"),
      F("theo", "joy", "w8"), F("me", "joy", "w9")],
  life=[3, 1], sfx=[["sparkle", 0.2, 0.9], ["ding", "w5", 0.5], ["ding", "w7", 0.5]],
  shots=[spot(0, 0, "wide", "high", az=0), sh("mia", "close", "chest", 0, "w6"), spot(0, 3, "wide", "chest", at="w9", az=0, orbit=12)])
# 11 the mayor, small again, sitting in the street with an empty bag
b("The mayor was small again. Sitting in the street. Holding an empty bag.", set=MC, look="ct_dusk", place={"mayor": [-3.5, -1, 0], "me": [1.5, 3, 140], "ren": [4.5, 3.5, -170]},
  turkeys=[WINGS(flap=0.8, flap_amp=8)],
  do=[dict(who="mayor", do="fall_back", at=0.1), F("mayor", "teary", 0.4), dict(who="mayor", do="hold", item="money_bag", at="w8"), F("me", "smug", 0), F("ren", "angry", 0)],
  life=[2, 1], sfx=[["thud", 0.3, 0.6]],
  shots=[sh("mayor", "medium", "chest", 0, 0), sh("mayor", "close", "chest", 0, "w8")])
# 12 inside the bag: JON, Soul's brother
b("But inside the bag, a name was sewn in gold. Not his. Jon. Soul's brother. The one who was supposed to be gone forever. Is Jon coming back? Comment below.",
  set=MC, look="ct_dark", place={"me": [0, 2, 180], "ren": [4, 4, -150]}, turkeys=[WINGS(flap=0.8, flap_amp=8)],
  do=[dict(who="me", do="hold", item="money_bag", at=0), P("me", "hold_forward", 0.2, face="sus", keep=True), F("me", "shock", "w9"), F("ren", "terror", "w11"), F("me", "angry", "w21")],
  fx=[dict(kind="aura", at="w9", **{"from": "me"}, color=RED, dur=2.0, size=0.9)],
  signs=[SIGN("JON", over="me", show="w9", color=RED, size=1.0)], life=[1, 1], sfx=[["rise", "w9", 0.9], ["thud", "w11", 0.7]],
  shots=[sh("me", "close", "chest", 180, 0), sh("me", "xclose", "chest", 180, "w9", handheld=True), sh("ren", "close", "chest", -150, "w11"), sh("me", "close", "chest", 180, "w18"), sh("ren", "close", "chest", -150, "w23")])

json.dump(dict(cine=True, cast={"me": "criminal", "ren": "milo", "dad": "dad", "mayor": "mayor", "kai": "kai", "mia": "mia", "theo": "theo", "grandma": "grandma", "tess": "tess"},
               beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
