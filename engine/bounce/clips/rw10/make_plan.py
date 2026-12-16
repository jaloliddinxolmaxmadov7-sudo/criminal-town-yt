import json
# RIFTWALKER ep10 (2026-12-16): door 7. Aren presses the coin with number seven; it opens like a tiny door and he falls
# into a forest where money grows on trees. Nobody picks it: "The Queen counts every single coin." A giant bug queen with a
# crown of coins: whoever steals one coin works for her for a hundred years; her workers are kids carrying her gold.
# "Then I'll steal all of it." Aren opens a rift in the sky; every coin rains into the workers' hands; without her gold the
# Queen shrinks to the size of a ladybug. Mia: "You're the Riftwalker!" Mystery: a black, ticking coin - door number eight.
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
GV, GR = "ct_goldvault", "ct_grove"
GOLD, PURPLE, BLACK = "#ffd23a", "#9a5bff", "#22202a"
QX, QY, QZ, QS = 0, -6, 12.0, 3.2
QUEEN = lambda **k: dict({"id": "queen", "at": [QX, QY, 0], "style": "queen", "scale": QS, "z": QZ, "hover": 0.6, "flap": 2.0}, **k)
QFR = dict(name="qfr", pos=[QX, QY, QZ + 4], size=[12, 6, 10])
TREECOINS = [dict(prop="gold_coin", pos=[x, y, z]) for x, y, z in [(-7, -6, 4.2), (-6, -5, 5.0), (-8, -4, 3.6), (7, -6, 4.4), (6.2, -4.6, 3.8), (8, -5, 5.1),
                                                                    (-4, -9, 4.8), (4, -9, 4.6), (-2, -10, 5.4), (2.5, -10.5, 3.9)]]
COINFR = dict(name="coinfr", pos=[-7, -5, 4.3], size=[4, 3, 3])
WORKERS = {"mia": [-6, 3, 90], "jax": [-3, 5.5, 90], "tess": [1, 3.5, 90], "kai": [4.5, 6, 90], "theo": [8, 4, 90]}
BAGS = lambda at=0: [dict(who=w, do="hold", item="money_bag", at=at) for w in WORKERS]
RAIN = lambda ts: [dict(kind="bolt", at=t, **{"from": [x, y]}, z=30, to=[x, y], z_to=1.8, color=GOLD, dur=0.9, size=0.7, impact=False) for t, (x, y) in ts]

# 0 the coin with number seven opens like a tiny door; he falls through
b("Aren pressed the coin with the number seven. It opened like a tiny door. And he fell right through it.", set=GV, look="ct_dark",
  place={"aren": [0, 3, 180]},
  do=[dict(who="aren", do="hold", item="gold_coin", at=0), P("aren", "hold_forward", 0, face="sus", keep=True), dict(who="aren", do="fall_back", at=0), dict(who="aren", do="get_up", at="w3"),
      F("aren", "shock", "w9"), dict(who="aren", do="vanish", at="w16")],
  fx=[dict(kind="aura", at=0, **{"from": "aren"}, color=PURPLE, dur=1.4, size=1.0, sfx="whoosh"),
      dict(kind="aura", at="w9", **{"from": [0, 2]}, z=2.5, color=PURPLE, dur=2.4, size=2.2)],
  signs=[SIGN("7", over="aren", show="w6", hide="w15", color=GOLD, size=1.0)], life=[0, 0], sfx=[["ding", "w6", 0.6], ["whoosh", "w16", 1.0]],
  shots=[sh("aren", "close", "chest", 180, 0), sh("aren", "xclose", "chest", 170, "w8", handheld=True), spot(0, 3, "medium", "chest", at="w14", az=180, shake=["w16", "w19"])])
# 1 a forest where money grew on trees; gold coins hang like apples
b("He landed in a forest where money grew on trees. Gold coins hung from every branch, like apples.", set=GR, look="ct_weird",
  place={"aren": [0, 4, 180]}, props=TREECOINS, frames=[COINFR],
  do=[dict(who="aren", do="drop", height=12, at=0, face="dizzy"), dict(who="aren", do="get_up", at="w4"), F("aren", "shock", "w9"), dict(who="aren", do="look", nod=-20, at="w11"),
      P("aren", "point", "w14", face="joy")],
  fx=[dict(kind="aura", at=0, **{"from": [0, 4]}, z=12, color=PURPLE, dur=0.8, size=1.0)],
  life=[0, 0], sfx=[["thud", 0.8, 0.7], ["sparkle", "w10", 0.7]],
  shots=[spot(0, 4, "medium", "chest", az=180), spot(0, 1, "wide", "chest", at="w9", az=180), prop("coinfr", "medium", "w14", az=150, h="chest")])
# 2 nobody picked them; everyone walked past, eyes on the ground
b("But nobody picked them. Everyone walked past with their eyes on the ground.", set=GR, look="ct_weird",
  place={"aren": [-1, 6, 120], "mia": [-8, 2, -90], "jax": [8, -2, 90], "tess": [-9, -6, -90]}, props=TREECOINS,
  do=[W("mia", [6, 2], 0.1), W("jax", [-6, -2], 0.2), W("tess", [5, -6], 0.3)] + [dict(who=w, do="look", nod=30, at=0.2) for w in ("mia", "jax", "tess")]
     + [F(w, "sad", 0) for w in ("mia", "jax", "tess")] + [F("aren", "sus", "w4")],
  life=[0, 0], sfx=[["rise", 0.2, 0.4]],
  shots=[spot(0, 0, "wide", "chest", az=180), sh("mia", "close", "chest", -90, "w5", follow=True), sh("aren", "close", "chest", 120, "w10")])
# 3 MIA: don't touch the gold! the Queen counts every single coin
b("Don't touch the gold! The Queen counts every single coin.", set=GR, look="ct_weird", place={"mia": [1.8, 3, 90], "aren": [-1.8, 3, -90]}, props=TREECOINS,
  do=[T("mia", "aren", "terror", "sus"), P("mia", "hands_on_head", "w5", face="terror")], life=[0, 0],
  shots=[sh("mia", "close", "chest", 30, 0), sh("aren", "close", "chest", -30, "w6")])
# 4 the trees shook; a giant bug queen flew down with a crown of coins
b("Then the trees shook. A giant bug queen flew down, wearing a crown made of coins.", set=GR, look="ct_dark",
  place={"aren": [-2, 4, 180], "mia": [2, 4.5, 180]}, props=TREECOINS,
  turkeys=[QUEEN(show="w4", z_keys=[["w4", 20], ["w9", QZ]])], frames=[QFR],
  do=[F("aren", "shock", "w3"), F("mia", "terror", "w3"), dict(who="mia", do="backwards", dist=1.5, at="w9"), F("aren", "terror", "w10")],
  signs=[SIGN("$ CROWN $", pos=[QX, QY + 1, QZ + 9.5], show="w12", color=GOLD, size=0.8)],
  life=[0, 0], sfx=[["thud", 0.2, 0.7], ["whoosh", "w5", 0.9], ["thud", "w9", 0.9]],
  shots=[spot(0, 2, "wide", "chest", az=180, shake=[0.2, 1.0]), spot(0, 9, "wide", "ground", at="w5", az=0, tilt=-25), sh("aren", "close", "chest", 170, "w10"), prop("qfr", "wide", "w13", az=0, h="ground", tilt=-12)])
# 5 QUEEN: whoever steals one coin works for me for a hundred years
b("Who picked my fruit? Whoever steals one coin works for me for a hundred years.", set=GR, look="ct_dark",
  place={"aren": [-2, 4, 180], "mia": [2, 4.5, 180]}, props=TREECOINS, turkeys=[QUEEN(pitch_keys=[[0, 0], ["w4", -10], ["w8", 4], ["w12", -8]])], frames=[QFR],
  do=[F("aren", "angry", 0), F("mia", "terror", 0)], signs=[SIGN("100 YEARS", pos=[QX, QY + 1, QZ + 9.5], show="w13", color="#ff3b2f", size=0.9)],
  life=[0, 0], sfx=[["thud", "w13", 0.6]],
  shots=[prop("qfr", "wide", 0, az=0, h="ground", tilt=-12), sh("aren", "close", "chest", 170, "w6"), prop("qfr", "wide", "w11", az=20, h="ground", tilt=-12)])
# 6 behind her came her workers: kids carrying her gold, never allowed to rest
b("Behind her came her workers. Hundreds of kids, carrying her gold, never allowed to rest.", set=GR, look="ct_dark", place=dict(WORKERS), props=TREECOINS,
  turkeys=[QUEEN()],
  do=BAGS(0) + [W(w, [x + 9, y], 0.1) for w, (x, y, r) in WORKERS.items()] + [F(w, "sad", 0) for w in WORKERS],
  life=[0, 0], sfx=[["thud", 0.3, 0.3]],
  shots=[spot(2, 4.5, "wide", "chest", az=180), spot(9, 4.5, "medium", "chest", at="w7", az=180), sh("kai", "medium", "chest", -90, "w11", follow=True)])
# 7 AREN: then I'll steal all of it
b("Then I'll steal all of it.", set=GR, look="ct_dark", place={"aren": [-1.8, 3, -90], "mia": [1.8, 3, 90]}, props=TREECOINS, turkeys=[QUEEN()],
  do=[T("aren", "mia", "smug", "shock")], life=[0, 0],
  shots=[sh("aren", "close", "chest", -30, 0)])
# 8 a rift in the sky; every coin falls through like golden rain into the workers' hands
b("Aren opened a rift in the sky. And every coin in the forest fell through it, like golden rain, into the workers' hands.", set=GR, look="ct_dark",
  place={"aren": [0, -1.5, 180], **{w: [x, y - 2, 180] for w, (x, y, r) in WORKERS.items()}}, props=[dict(p, hide="w9") for p in TREECOINS], turkeys=[QUEEN()],
  do=[P("aren", "both_arms_up", 0.1, face="redeyes", keep=True)] + [P(w, "hold_forward", "w19", face="joy") for w in WORKERS],
  fx=[dict(kind="aura", at="w2", **{"from": [0, -4]}, z=22, color=PURPLE, dur=2.0, size=2.0, sfx="whoosh"),
      dict(kind="bolt", at=0.3, **{"from": "aren"}, z=3, to=[0, -4], z_to=22, color=PURPLE, dur=1.4, size=1.2, impact=False)]
     + RAIN([("w12", (-6, 1)), ("w13", (-3, 3.5)), ("w15", (1, 1.5)), ("w17", (4.5, 4)), ("w18", (8, 2))]),
  life=[0, 0], sfx=[["rise", 0.2, 0.8], ["sparkle", "w12", 0.9]],
  shots=[sh("aren", "medium", "chest", 180, 0, fx=True), spot(0, -2, "wide", "ground", at="w5", az=180, tilt=-24), spot(1, 4, "wide", "high", at="w15", az=180)])
# 9 without her gold her crown was just a hat; the Queen shrank to the size of a ladybug
b("Without her gold, her crown was just a hat. And the Queen shrank to the size of a ladybug.", set=GR, look="ct_dusk",
  place={"aren": [0, 4, 180], "mia": [4.6, 4.5, 180]}, turkeys=[QUEEN(scale_keys=[[0, QS], ["w11", QS], ["w14", 1.5], ["w18", 0.3]],
                                                                     z_keys=[[0, QZ], ["w11", QZ], ["w18", 1.0]])], frames=[QFR],
  do=[F("aren", "smug", "w8"), F("mia", "joy", "w14"), dict(who="mia", do="jump", at="w16")],
  life=[0, 0], sfx=[["rise", "w11", 0.7], ["ding", "w18", 0.6]],
  shots=[prop("qfr", "wide", 0, az=0, h="ground", tilt=-12), spot(0, -6, "medium", "chest", at="w11", az=180), sh("aren", "close", "chest", 170, "w18")])
# 10 the workers dropped their bags and picked the fruit for themselves
b("The workers dropped their heavy bags. And for the first time, they picked the fruit for themselves.", set=GR, look="ct_dusk",
  place={w: [x, y - 2, 180] for w, (x, y, r) in WORKERS.items()}, props=[dict(prop="gold_coin", pos=[x, y - 1.2, 4.2]) for w, (x, y, r) in WORKERS.items()],
  do=[dict(who=w, do="look", nod=-30, at="w7") for w in WORKERS] + [P(w, "both_arms_up", "w12", face="joy") for w in WORKERS] + [dict(who="theo", do="jump", at="w15")],
  life=[0, 0], sfx=[["thud", "w3", 0.5], ["sparkle", "w12", 0.8]],
  shots=[spot(1, 1.5, "wide", "chest", az=180), sh("tess", "close", "chest", 180, "w8"), sh("jax", "close", "chest", 180, "w13")])
# 11 MIA: you're the Riftwalker!
b("You're the Riftwalker! Everybody talks about you!", set=GR, look="ct_dusk", place={"mia": [1.8, 3, 90], "aren": [-1.8, 3, -90], "jax": [5, 6, 150], "tess": [-5, 6, -150]},
  do=[T("mia", "aren", "joy", "smug"), P("mia", "both_arms_up", "w3", face="joy"), F("jax", "joy", 0), F("tess", "joy", 0)], life=[0, 0],
  shots=[sh("mia", "close", "chest", 30, 0), sh("aren", "close", "chest", -30, "w4")])
# 12 a black, ticking coin on the last tree: door number eight
b("But on the last tree hung a coin that wasn't gold. It was black. Door number eight. And it was ticking. What's behind door eight? Comment below.",
  set=GR, look="ct_dark", place={"aren": [0, 3, 180]}, props=[dict(prop="gold_coin", name="blackcoin", pos=[0, 0.8, 3.4])],
  do=[F("aren", "sus", 0), W("aren", [0, 2], 0.2), F("aren", "shock", "w13"), dict(who="aren", do="hold", item="gold_coin", at="w14"), P("aren", "hold_forward", "w15", face="shock", keep=True)],
  fx=[dict(kind="aura", at="w11", **{"from": [0, 0.8]}, z=3.6, color=BLACK, dur=2.0, size=0.9)],
  signs=[SIGN("8", over="aren", show="w16", color="#ff3b2f", size=1.1), SIGN("TICK TOCK", pos=[0, 0.6, 5.0], show="w19", color="#ffffff", size=0.6)],
  life=[0, 0], sfx=[["rise", "w11", 0.7], ["ding", "w19", 0.6], ["ding", "w20", 0.6]],
  shots=[sh("aren", "medium", "chest", 140, 0), prop("blackcoin", "close", "w8", az=180, h="chest"), sh("aren", "close", "chest", 140, "w15"), sh("aren", "xclose", "chest", 150, 5.6, handheld=True),
         spot(0, 1, "wide", "chest", at=7.0, az=180, orbit=10)])

json.dump(dict(cine=True, cast={"aren": "criminal", "mia": "mia", "jax": "jax", "tess": "tess", "kai": "kai", "theo": "theo"}, beats=B),
          open("plan.json", "w"), indent=1)
print(len(B), "beats")
