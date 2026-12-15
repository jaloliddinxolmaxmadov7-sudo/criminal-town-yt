import json
# RIFTWALKER ep8 (2026-12-15), crossover with THE MONEY TOWER: the red-crown letter burns and pulls Aren onto the roof
# of the Money Tower (a giant clock face, piles of gold). Imps steal the prize money bag by bag up into a crack in the
# sky. Skye (Money Tower) recognises the riftwalker. Purple rift magic from his palm opens a rift under the imps; they
# fall into the Hourglass Market where Mira waits with a broom. Mystery: door "5" opens in the clock - "Two heroes.
# Good. Now my tower is complete."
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
TT, HM = "ct_towertop", "ct_hourglass"
GOLD, PURPLE, RED = "#ffcf6a", "#9a5bff", "#ff3b2f"
IMP = lambda id, x, y, walk=None, yaw=0, **k: dict(id=id, at=[x, y, yaw], style="imp", scale=1.0, **({"walk": walk} if walk else {}), **k)
GOLDS = [dict(prop="gold_pile", pos=[x, y, 0]) for x, y in [(-8, -6), (7, -7), (-4, -9), (9, -2)]] + \
        [dict(prop="gold_coin", pos=[x, y, 0.1]) for x, y in [(-6, -3), (5, -4), (2, -8), (-10, -2), (11, -5), (-2, -6), (0, -10), (8, 1)]]
CRACK = lambda at=0, dur=6.0: dict(kind="aura", at=at, **{"from": [0, -6]}, z=24, color=PURPLE, dur=dur, size=2.6)
CLOCK = dict(name="clock", pos=[0, -14.5, 14], size=[18, 2, 18])
DOOR5 = dict(name="door5", pos=[0, -13.8, 9.5], size=[8, 1, 8])
IMPS = lambda hide=None: [IMP("i1", -7, -5, walk=[[0, -5, -6]], yaw=90, carry="money_bag", **({"hide": hide} if hide else {})),
                          IMP("i2", 6, -6, walk=[[0.3, 3, -7]], yaw=-90, carry="money_bag", **({"hide": hide} if hide else {})),
                          IMP("i3", -2, -8, walk=[[0.6, 0, -9]], yaw=0, carry="money_bag", **({"hide": hide} if hide else {})),
                          IMP("i4", 9, -3, walk=[[0.9, 7, -4]], yaw=-90, carry="money_bag", **({"hide": hide} if hide else {}))]

# 0 hook: the red-crown letter burns and pulls Aren into a new rift
b("The letter with the red crown started to burn in Aren's hand. And it pulled him into a brand new rift.", set=HM, look="ct_dark",
  place={"aren": [0, -2, 0]},
  do=[dict(who="aren", do="run", to=[0, 2], at=0), dict(who="aren", do="hold", item="ticket", at=0), F("aren", "shock", 0.3), F("aren", "terror", "w12"),
      dict(who="aren", do="fall", at="w16")],
  fx=[dict(kind="aura", at=0.1, **{"from": "aren"}, color=RED, dur=1.4, size=0.8, sfx="whoosh"),
      dict(kind="aura", at="w12", **{"from": [0, 2]}, z=3, color=PURPLE, dur=2.0, size=2.4, sfx="whoosh")],
  signs=[SIGN("RED CROWN", over="aren", show=0.2, hide="w10", color=RED, size=0.6)], life=[0, 0], sfx=[["rise", "w12", 0.8]],
  shots=[sh("aren", "medium", "chest", 0, 0, follow=True), sh("aren", "close", "chest", 0, "w5", handheld=True), spot(0, 1, "wide", "chest", at="w12", az=0, shake=["w12", "w16"])])
# 1 a rooftop high above a city of money: the top of the Money Tower
b("He landed on a rooftop, high above a city of money. The very top of the Money Tower.", set=TT, look="ct_dark", place={"aren": [0, 4, 0]},
  props=GOLDS, frames=[CLOCK],
  do=[dict(who="aren", do="fall", at=0), F("aren", "dizzy", 0.6), F("aren", "shock", "w7"), dict(who="aren", do="turn", yaw=180, at="w9")],
  fx=[dict(kind="aura", at=0, **{"from": [0, 4]}, z=3, color=PURPLE, dur=1.0, size=2.0)],
  signs=[SIGN("MONEY TOWER", pos=[0, -13.5, 25], show="w11", color="#ffd257", size=1.2)], life=[0, 0], sfx=[["thud", 0.2, 0.8]],
  shots=[spot(0, 3, "medium", "chest", az=0, shake=[0, 0.6]), spot(0, 0, "wide", "high", at="w5", az=0, tilt=-10), prop("clock", "wide", "w11", az=0, h="chest")])
# 2 piles of gold; imps stealing it bag after bag into a crack in the sky
b("The roof was covered in gold. Piles of coins. And little imps were stealing it. Bag after bag, carrying it up into a crack in the sky.",
  set=TT, look="ct_dark", place={"aren": [0, 4, 180]}, props=GOLDS, turkeys=IMPS(),
  do=[F("aren", "shock", 0), F("aren", "angry", "w12")],
  fx=[CRACK("w14", 4.0)] + [dict(kind="bolt", at=t, **{"from": [x, y]}, z=1, to=[0, -6], z_to=24, color=GOLD, dur=1.2, size=0.5, impact=False)
      for t, x, y in [("w15", -5, -6), ("w17", 3, -7), ("w19", 0, -9), ("w21", 7, -4)]],
  life=[0, 0], sfx=[["rise", "w14", 0.8], ["whoosh", "w15", 0.5], ["whoosh", "w19", 0.5]],
  shots=[spot(0, -5, "wide", "chest", az=0), sh("aren", "close", "chest", 180, "w8"), spot(0, -4, "wide", "high", at="w14", az=0, tilt=12), sh("aren", "close", "chest", 180, "w19")])
# 3 Skye: hey, you're the riftwalker
b("Hey! You! You're the riftwalker, right?", set=TT, look="ct_dark", place={"skye": [7, 3, -90], "aren": [-1.5, 4.5, 180]}, props=GOLDS, turkeys=IMPS(),
  do=[dict(who="skye", do="run", to=[3.2, 3.5], at=0), T("skye", "aren", "joy", "shock", at=0.8), P("skye", "point", "w4", face="joy")], life=[0, 0],
  shots=[spot(3, 3.5, "medium", "chest", az=0), sh("skye", "close", "chest", 30, "w4")])
# 4 it was Skye from the Money Tower
b("It was Skye. From the Money Tower. She had climbed all the way up to the roof.", set=TT, look="ct_dark",
  place={"skye": [1.8, 3, 90], "aren": [-1.8, 3, -90]}, props=GOLDS, turkeys=IMPS(),
  do=[F("skye", "smug", 0), P("skye", "hips", "w2", face="smug"), F("aren", "shock", 0), F("aren", "happy", "w8")],
  signs=[SIGN("SKYE", over="skye", show=0.1, hide="w3", color="#ffd257", size=0.7)], life=[0, 0],
  shots=[sh("skye", "close", "chest", 30, 0), spot(0, 3, "medium", "chest", at="w4", az=0)])
# 5 Skye: imps steal the prize money; the crack only closes for someone like you
b("Those imps steal the tower's prize money. Every single night. And the crack only closes for someone like you.", set=TT, look="ct_dark",
  place={"skye": [1.8, 3, 90], "aren": [-1.8, 3, -90]}, props=GOLDS, turkeys=IMPS(),
  do=[T("skye", "aren", "worried", "sus"), P("skye", "point", "w8", face="angry")], fx=[CRACK("w8", 3.0)], life=[0, 0],
  shots=[sh("skye", "close", "chest", 30, 0), spot(0, -4, "wide", "high", at="w8", az=0, tilt=12), sh("aren", "close", "chest", -30, "w14")])
# 6 Aren: then let's close it
b("Then let's close it.", set=TT, look="ct_dark", place={"skye": [1.8, 3, 90], "aren": [-1.8, 3, -90]}, props=GOLDS, turkeys=IMPS(),
  do=[T("aren", "skye", "smug", "joy"), dict(who="aren", do="nod", at="w2")], life=[0, 0],
  shots=[sh("aren", "close", "chest", -30, 0)])
# 7 purple rift light from his palm; a rift under the imps' feet
b("Aren raised his hand. Purple rift light poured out of his palm. And he opened a rift of his own, right under the imps' feet.", set=TT, look="ct_dark",
  place={"aren": [0, 4, 180], "skye": [3.5, 5, 160]}, props=GOLDS, turkeys=IMPS(),
  do=[P("aren", "hold_forward", "w2", face="furious", keep=True), F("skye", "shock", "w6")],
  fx=[dict(kind="aura", at="w2", **{"from": "aren"}, color=PURPLE, dur=2.0, size=1.2, sfx="whoosh"),
      dict(kind="bolt", at="w6", **{"from": "aren"}, to=[0, -6], z_to=0.5, color=PURPLE, dur=0.8, size=0.9),
      dict(kind="aura", at="w14", **{"from": [0, -6]}, z=0.3, color=PURPLE, dur=3.0, size=2.0)],
  life=[0, 0], sfx=[["rise", "w2", 0.9], ["thud", "w14", 0.9]],
  shots=[sh("aren", "close", "chest", 180, 0), sh("aren", "medium", "chest", 120, "w5", fx=True), spot(0, -5, "wide", "high", at="w14", az=0)])
# 8a one by one they fell through
b("One by one, they fell through.", set=TT, look="ct_dark", place={"aren": [0, 4, 180], "skye": [3.5, 5, 160]}, props=GOLDS,
  turkeys=[IMP("i1", -5, -6, yaw=90, z_keys=[[0, 0], [0.4, -8]], hide=0.5), IMP("i2", 3, -7, yaw=-90, z_keys=[[0.4, 0], [0.8, -8]], hide=0.9),
           IMP("i3", 0, -9, z_keys=[[0.8, 0], [1.2, -8]], hide=1.3), IMP("i4", 7, -4, yaw=-90, z_keys=[[1.2, 0], [1.6, -8]], hide=1.7)],
  fx=[dict(kind="aura", at=0, **{"from": [0, -6]}, z=0.3, color=PURPLE, dur=2.0, size=2.0)], do=[F("aren", "grin", 0), F("skye", "joy", "w3")],
  life=[0, 0], sfx=[["boing", 0.2, 0.5], ["boing", 0.6, 0.5], ["boing", 1.0, 0.5], ["boing", 1.4, 0.5]],
  shots=[spot(0, -5, "wide", "high", az=0)])
# 8b straight into the Hourglass Market, where Mira waited with a broom
b("Straight into the Hourglass Market, where Mira was waiting with a broom.", set=HM, look="ct_mystery", place={"mira": [0, 2, 0]},
  turkeys=[IMP("j1", -3, 0, yaw=0, z_keys=[[0, 14], [0.4, 0]]), IMP("j2", 3, -1, yaw=0, z_keys=[[0.3, 14], [0.7, 0]]),
           IMP("j3", -1, -3, yaw=0, z_keys=[[0.6, 14], [1.0, 0]]), IMP("j4", 2, -4, yaw=0, z_keys=[[0.9, 14], [1.3, 0]])],
  do=[F("mira", "angry", 0), P("mira", "carry", 0.2, face="angry"), dict(who="mira", do="hold", item="spoon", at=0.2), P("mira", "point", "w6", face="smug")],
  life=[0, 0], sfx=[["thud", 0.4, 0.6], ["thud", 0.7, 0.6], ["thud", 1.0, 0.6], ["thud", 1.3, 0.6]],
  shots=[spot(0, 0, "wide", "chest", az=0), sh("mira", "close", "chest", 0, "w6")])
# 9 the gold stayed; Skye laughed so hard she fell back into the coins
b("The gold stayed. Skye laughed so hard she fell back into the coins.", set=TT, look="ct_dusk", place={"aren": [-1.5, 2, 30], "skye": [3, 0, -30]}, props=GOLDS,
  do=[F("aren", "joy", 0), F("skye", "joy", 0), dict(who="skye", do="fall_back", at="w6"), F("skye", "joy", "w7")],
  fx=[dict(kind="sparkle", at="w7", **{"from": "skye"}, color=GOLD, dur=1.2, size=1.4)], life=[0, 0], sfx=[["sparkle", 0.2, 0.6], ["thud", "w7", 0.5]],
  shots=[spot(0, -6, "wide", "chest", az=0), sh("skye", "medium", "chest", -30, "w5"), sh("aren", "close", "chest", 30, "w9")])
# 10 Skye: the tower owes you ten thousand dollars
b("The tower owes you! Ten thousand dollars!", set=TT, look="ct_dusk", place={"aren": [-1.8, 2, -90], "skye": [1.8, 2, 90]}, props=GOLDS,
  do=[T("skye", "aren", "joy", "happy"), P("skye", "both_arms_up", "w3", face="joy")],
  signs=[SIGN("$10,000", pos=[0, 2, 8.6], show="w4", color="#4ade80", size=1.0)], life=[0, 0], sfx=[["ding", "w4", 0.7]],
  shots=[sh("skye", "close", "chest", 30, 0), spot(0, 2, "medium", "chest", at="w4", az=0)])
# 11 Aren wasn't listening: a small door with a 5 opened in the clock
b("But Aren wasn't listening. On the giant clock behind them, a small door had opened. With the number five on it.", set=TT, look="ct_dark",
  place={"aren": [-1, 2, 180], "skye": [2, 2.5, 180]}, props=GOLDS, frames=[CLOCK, DOOR5],
  do=[F("aren", "sus", 0), F("aren", "shock", "w11"), F("skye", "worried", "w12")],
  fx=[dict(kind="aura", at="w10", **{"from": [0, -13.8]}, z=8.5, color=RED, dur=2.0, size=1.6)],
  signs=[SIGN("5", pos=[0, -13.5, 11.2], show="w16", color=RED, size=1.6)], life=[0, 0], sfx=[["thud", "w10", 0.7], ["rise", "w16", 0.6]],
  shots=[sh("aren", "close", "chest", 180, 0), prop("clock", "wide", "w8", az=0, h="chest"), prop("door5", "medium", "w14", az=0, h="chest")])
# 12 a voice: two heroes, now my tower is complete
b("And a voice inside said: Two heroes. Good. Now my tower is complete. Who owns the Money Tower? Comment below.", set=TT, look="ct_dark",
  place={"aren": [-1, 2, 180], "skye": [2, 2.5, 180]}, props=GOLDS, frames=[DOOR5, CLOCK],
  do=[F("aren", "terror", "w4"), F("skye", "terror", "w5"), F("aren", "angry", "w12")],
  fx=[dict(kind="aura", at="w4", **{"from": [0, -13.8]}, z=8.5, color=RED, dur=3.0, size=2.0)],
  signs=[SIGN("TWO HEROES", pos=[0, -13.5, 13], show="w4", hide="w9", color=RED, size=0.8), SIGN("COMPLETE", pos=[0, -13.5, 13], show="w10", color=RED, size=0.8)],
  life=[0, 0], sfx=[["rise", "w4", 0.8], ["thud", "w10", 0.7]],
  shots=[prop("door5", "medium", 0, az=0, h="chest"), sh("aren", "close", "chest", 180, "w6"), sh("skye", "close", "chest", 180, "w9"), prop("clock", "wide", "w12", az=0, h="chest", orbit=12)])

json.dump(dict(cine=True, cast={"aren": "criminal", "skye": "skye", "mira": "ivy"}, beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
