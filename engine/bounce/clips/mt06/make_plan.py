import json
# THE MONEY TOWER ep6 (2026-12-16): "Who put me on the coin?" The coin with my face burns in Skye's hand and pulls us down
# under the tower: a giant mint, rivers of gold, coins falling like rain. Every coin has a face - people from our town.
# On the biggest pile sits the Coin Maker (a safe as big as a house, teeth of coins): "One face is missing. Yours."
# A storm of gold pulls me in; Skye grabs my hand: "Use the crown!" Red fire bigger than the machine; it cracks open and a
# thousand coins turn back into people, pockets full of the stolen money. Mystery: one warm coin with a door - door seven
# (RIFTWALKER crossover).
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
GV = "ct_goldvault"
RED, GOLD, ORANGE = "#ff2236", "#ffcf6a", "#ff7a1a"
MOUNT = dict(name="mount", pos=[0, -26, 6], size=[30, 20, 12])
SY, SS, SZ = -17, 3.4, 3.8
SAFE = lambda mood="angry", **k: dict({"id": "safe_" + mood, "at": [0, SY, 0], "style": "safemonster:" + mood, "scale": SS, "z": SZ, "hover": 0.25,
                                     "pitch_keys": [[0, 0], [1.5, -4], [3.0, 3], [4.5, -3], [6.0, 2]]}, **k)
SAFEF = dict(name="safef", pos=[0, SY + 3, 8.5], size=[16, 6, 18])
PILES = [dict(prop="gold_pile", pos=[x, y, 0]) for x, y in [(-11, -10), (11, -10), (-14, -4), (14, -5)]]
BAGS = [dict(prop="money_bag", pos=[x, y, 0.75]) for x, y in [(-6, -6), (6.5, -6.5)]]
COINS = [dict(prop="gold_coin", pos=[x, 1.0, 1.1]) for x in (-1.2, 0, 1.2)]
RAIN = lambda ts, z=30: [dict(kind="bolt", at=t, **{"from": [x, y]}, z=z, to=[x, y], z_to=0.3, color=GOLD, dur=0.9, size=0.7, impact=False) for t, (x, y) in ts]
PL = {"me": [-2.5, 4, 180], "skye": [2.5, 4, 180]}
CROWN = lambda at=0: dict(who="me", do="hold", item="red_crown", at=at)
FOLK = {"kai": [-6, -6, 0], "mia": [-2.5, -8, 0], "tess": [2.5, -8, 0], "theo": [6, -6, 0], "grandma": [-9, -3, 20], "jax": [9, -3, -20]}

# 0 the coin with my face burns, pulls us down under the tower
b("The coin with my face started to burn in Skye's hand. Then it pulled us down, under the Money Tower.", set=GV, look="ct_dark",
  place={"skye": [3.0, 2, 90], "me": [-3.0, 2, -90]}, props=PILES,
  do=[CROWN(0), dict(who="me", do="run", to=[-6, 4.5], at=0), dict(who="skye", do="jump", at=0.1), dict(who="skye", do="hold", item="gold_coin", at=0), P("skye", "hold_forward", 0.1, face="shock", keep=True), F("me", "shock", "w6"),
      dict(who="skye", do="jump", at="w13"), dict(who="me", do="jump", at="w14"), F("skye", "terror", "w13"), F("me", "terror", "w13")],
  fx=[dict(kind="aura", at=0, **{"from": "skye"}, color=ORANGE, dur=4.0, size=1.1, sfx="whoosh"),
      dict(kind="aura", at="w13", **{"from": [0, 2]}, z=0.5, color=GOLD, dur=1.4, size=2.6)],
  life=[0, 0], sfx=[["rise", "w5", 0.7], ["whoosh", "w13", 0.9]],
  shots=[spot(0, 2, "wide", "chest", az=0), sh("skye", "xclose", "chest", 60, "w5", handheld=True), spot(0, 2, "medium", "high", at="w12", az=0, shake=["w13", "w17"])])
# 1 a giant mint under the city: rivers of gold, coins falling like rain
b("Under the city was a giant mint. Rivers of gold, and coins falling like rain, day and night.", set=GV, look="ct_dark",
  place={"me": [-2.5, 6, 180], "skye": [2.5, 6, 180]}, props=PILES + BAGS, frames=[MOUNT],
  do=[CROWN(0), dict(who="me", do="drop", height=10, at=0, face="shock"), dict(who="skye", do="drop", height=10, at=0.1, face="shock"),
      dict(who="me", do="look", nod=-25, at="w8"), F("skye", "shock", "w11")],
  fx=RAIN([("w9", (-6, -4)), ("w11", (5, -5)), ("w12", (-2, -8)), ("w14", (8, -2)), ("w15", (-9, -6))]),
  life=[0, 0], sfx=[["thud", 0.8, 0.6], ["sparkle", "w11", 0.8]],
  shots=[spot(0, 6, "medium", "chest", az=0), spot(0, -6, "wide", "chest", at="w7", az=0, orbit=22), spot(0, 0, "wide", "high", at="w13", az=0)])
# 2 every coin had a face: people from our town
b("Every coin had a face on it. The faces of people from our town.", set=GV, look="ct_dark", place={"me": [-1.5, 3, 180], "skye": [2.5, 3.5, 180]},
  props=PILES + COINS,
  do=[CROWN(0), F("me", "sus", 0), dict(who="me", do="look", nod=30, at=0.2), F("me", "shock", "w8"), F("skye", "terror", "w10")],
  signs=[SIGN("KAI", pos=[-1.2, 1.0, 2.0], show="w8", color=GOLD, size=0.4), SIGN("MIA", pos=[0, 1.0, 2.0], show="w9", color=GOLD, size=0.4),
         SIGN("TESS", pos=[1.2, 1.0, 2.0], show="w10", color=GOLD, size=0.4)],
  life=[0, 0], sfx=[["ding", "w4", 0.5], ["thud", "w8", 0.5]],
  shots=[sh("me", "close", "chest", 180, 0), spot(0, 1, "medium", "chest", at="w6", az=180), sh("skye", "close", "chest", 180, "w11")])
# 3 SKYE: these coins are people!
b("These coins are people! It turns people into money!", set=GV, look="ct_dark", place={"skye": [1.8, 3, 90], "me": [-1.8, 3, -90]}, props=PILES,
  do=[CROWN(0), T("skye", "me", "terror", "shock"), P("skye", "hands_on_head", "w4", face="terror")], life=[0, 0],
  shots=[sh("skye", "close", "chest", 30, 0), sh("me", "close", "chest", -30, "w6")])
# 4 on the biggest pile sat the Coin Maker: a safe as big as a house with teeth of coins
b("On the biggest pile sat the Coin Maker. A safe as big as a house, with teeth made of coins.", set=GV, look="ct_dark", place=dict(PL),
  props=PILES, turkeys=[SAFE(hide="w15"), SAFE("open", show="w15")], frames=[SAFEF, MOUNT],
  do=[CROWN(0), F("me", "sus", 0), F("skye", "worried", 0), F("me", "terror", "w15"), dict(who="skye", do="backwards", dist=1.5, at="w15")],
  signs=[SIGN("COIN MAKER", pos=[0, SY + 4, 17.5], show="w6", color=GOLD, size=1.2)], life=[0, 0], sfx=[["thud", "w6", 0.8], ["thud", "w15", 0.9]],
  shots=[prop("mount", "wide", 0, az=0, h="ground", still=True), prop("safef", "wide", "w6", az=0, h="chest"), sh("me", "close", "chest", 170, "w16")])
# 5 COIN MAKER: one face is missing. Yours.
b("One face is missing. Yours, little thief. You will be my most valuable coin.", set=GV, look="ct_dark", place=dict(PL), props=PILES,
  turkeys=[SAFE("open", pitch_keys=[[0, 0], ["w4", -12], ["w8", 4], ["w12", -10]])], frames=[SAFEF],
  do=[CROWN(0), F("me", "terror", 0), F("skye", "terror", 0)],
  life=[0, 0], sfx=[["thud", "w4", 0.6]],
  shots=[prop("safef", "medium", 0, az=0, h="chest"), sh("me", "close", "chest", 170, "w4"), prop("safef", "close", "w8", az=10, h="chest")])
# 6 its mouth opened, a storm of gold pulled me in; Skye grabbed my hand
b("Its mouth opened, and a storm of gold pulled me in. Skye grabbed my hand.", set=GV, look="ct_dark", place={"me": [-1.2, 3, 180], "skye": [2.2, 4.5, 180]},
  props=PILES, turkeys=[SAFE("open", pitch_keys=[[0, 0], [0.5, -16]])], frames=[SAFEF],
  do=[CROWN(0), dict(who="me", do="struggle_up", at=0.3), F("me", "terror", 0.3), dict(who="me", do="backwards", dist=-2.5, at="w4"),
      W("skye", [2.6, 3.6], "w10"), P("skye", "hold_forward", "w11", keep=True), F("skye", "furious", "w11")],
  fx=[dict(kind="bolt", at="w4", **{"from": [-1.2, 1]}, z=1.5, to=[0, SY + 2], z_to=7, color=GOLD, dur=1.6, size=1.4, impact=False)],
  life=[0, 0], sfx=[["whoosh", "w4", 1.0]],
  shots=[sh("me", "medium", "chest", 160, 0, handheld=True, shake=["w4", "w10"]), sh("skye", "medium", "chest", 210, "w10")])
# 7 SKYE: use the crown!
b("Use the crown!", set=GV, look="ct_dark", place={"skye": [2.0, 2, 90], "me": [-2.0, 2, -90]}, props=PILES, turkeys=[SAFE("open")],
  do=[CROWN(0), T("skye", "me", "furious", "terror")], life=[0, 0],
  shots=[sh("skye", "close", "chest", 30, 0)])
# 8 I put on the red crown; red fire from my hand, bigger than the machine
b("I put on the red crown. And red fire came out of my hand, bigger than the machine.", set=GV, look="ct_dark", place={"me": [-1.5, 4, 180], "skye": [3, 5, 180]},
  props=PILES, turkeys=[SAFE("open")], frames=[SAFEF],
  do=[CROWN(0), P("me", "both_arms_up", 0.2, face="furious"), F("me", "redeyes", "w5"), P("me", "hold_forward", "w7", face="redeyes", keep=True), F("skye", "shock", "w9")],
  fx=[dict(kind="aura", at="w4", **{"from": "me"}, color=RED, dur=1.4, size=1.4, sfx="whoosh"),
      dict(kind="fire", at="w8", **{"from": "me"}, to=[0, SY + 2], z_to=8, color=RED, dur=1.6, size=3.0, power=1.8, cast_pose="hold_forward")],
  life=[0, 0], sfx=[["rise", "w4", 0.8], ["whoosh", "w8", 1.0]],
  shots=[sh("me", "close", "chest", 170, 0), spot(0, 7, "wide", "high", at="w7", az=0), prop("safef", "medium", "w14", az=0, h="chest", shake=["w14", "w17"])])
# 9 the Coin Maker cracks open; a thousand coins turn back into people
b("The Coin Maker cracked open. A thousand coins jumped out, and turned back into people.", set=GV, look="ct_dusk", place={**PL, **FOLK}, props=PILES,
  turkeys=[SAFE("open", hide="w3", scale_keys=[[0, SS], ["w3", 0.1]])], frames=[SAFEF],
  do=[CROWN(0)] + [dict(who=w, do="hide", at=0) for w in FOLK] + [dict(who=w, do="show", at="w%d" % (10 + i % 4)) for i, w in enumerate(FOLK)]
     + [F(w, "shock", "w11") for w in FOLK] + [F("me", "shock", "w4"), F("skye", "joy", "w14")],
  fx=[dict(kind="aura", at="w3", **{"from": [0, SY]}, z=6, color=GOLD, dur=1.4, size=4.0, sfx="whoosh"),
      dict(kind="sparkle", at="w10", **{"from": [0, -6]}, z=1.0, color=GOLD, dur=1.6, size=3.0)],
  life=[0, 0], sfx=[["thud", "w3", 1.0], ["sparkle", "w10", 0.9]],
  shots=[prop("safef", "medium", 0, az=0, h="chest", shake=[0.2, 1.0]), spot(0, -6, "wide", "chest", at="w8", az=0), sh("skye", "close", "chest", 170, "w13")])
# 10 families ran to each other; every pocket full of the stolen money
b("Families ran to each other. And every pocket was full of the money the machine had stolen.", set=GV, look="ct_dusk",
  place={"kai": [-5.5, -3, 90], "mia": [-3.2, -3, -90], "tess": [3.2, -4, 90], "theo": [5.5, -4, -90], "grandma": [-11, 4, 30], "jax": [11, 4, -30]},
  props=PILES + BAGS,
  do=[dict(who="grandma", do="run", to=[-9, 1.5], at=0.1), dict(who="jax", do="run", to=[9, 1.5], at=0.1),dict(who="kai", do="hug", to="mia", at=0.2, until="w5"), dict(who="tess", do="hug", to="theo", at=0.3, until="w5"), F("kai", "teary", 0), F("tess", "teary", 0),
      F("mia", "joy", 0), F("theo", "joy", 0),
      dict(who="grandma", do="hold", item="money_bag", at="w7"), P("grandma", "both_arms_up", "w8", face="joy"),
      dict(who="jax", do="hold", item="money_bag", at="w8"), F("jax", "joy", "w8"), P("kai", "both_arms_up", "w10", face="joy"), dict(who="theo", do="jump", at="w12")],
  life=[0, 0], sfx=[["sparkle", 0.2, 0.6], ["ding", "w7", 0.5]],
  shots=[spot(0, -3.5, "medium", "chest", az=0, orbit=10), sh("grandma", "close", "chest", 220, "w7"), spot(0, -2, "wide", "chest", at="w12", az=0)])
# 11 SKYE: nobody in this town is money anymore!
b("Nobody in this town is money anymore!", set=GV, look="ct_dusk", place={"skye": [2.2, 3, 90], "me": [-2.2, 3, -90], "kai": [-6, -2, 20], "mia": [6, -2, -20]},
  props=PILES,
  do=[CROWN(0), T("skye", "me", "joy", "happy"), P("skye", "both_arms_up", "w4", face="joy"), F("kai", "joy", 0), F("mia", "joy", 0)], life=[0, 0],
  shots=[sh("skye", "close", "chest", 30, 0)])
# 12 one warm coin: no face, a door. Door number seven.
b("But inside the broken machine, one coin was still warm. It didn't have a face. It had a door. Door number seven. Where does it go? Comment below.",
  set=GV, look="ct_dark", place={"me": [-1.8, 2, -90], "skye": [1.8, 2.5, 90]}, props=PILES,
  do=[CROWN(0), dict(who="me", do="hold", item="gold_coin", at="w5"), P("me", "hold_forward", "w6", face="sus", keep=True), F("me", "shock", "w16"),
      F("skye", "shock", "w19"), F("me", "angry", "w24"), F("skye", "worried", "w24")],
  fx=[dict(kind="aura", at="w9", **{"from": "me"}, color=ORANGE, dur=1.4, size=0.8)],
  signs=[SIGN("DOOR 7", over="me", show="w19", color=GOLD, size=1.0)], life=[0, 0], sfx=[["rise", "w9", 0.6], ["thud", "w19", 0.8]],
  shots=[sh("me", "close", "chest", -30, 0), sh("me", "xclose", "chest", -40, "w9", handheld=True), sh("skye", "close", "chest", 30, "w14"),
         sh("me", "close", "chest", -30, "w19"), sh("skye", "close", "chest", 30, "w24"), sh("me", "close", "chest", -25, "w26")])

json.dump(dict(cine=True, cast={"me": "criminal", "skye": "skye", "kai": "kai", "mia": "mia", "tess": "tess", "theo": "theo", "grandma": "grandma", "jax": "jax"},
               beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
