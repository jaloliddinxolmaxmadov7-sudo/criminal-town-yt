import json
# RIFTWALKER ep9 (2026-12-16): door five drops Aren into a world of living sand that swallows anything standing still,
# so everyone runs forever. A sand golem demands a toll: one year of life or a mountain of gold. Aren stands still on
# purpose; the sand pulls him into a hidden city of gold (every runner's lost treasure). He pays the toll and opens rifts
# for every runner; they finally stop running. Mystery: coin number six with Aren's face (MONEY TOWER ep5 crossover).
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
R = lambda who, to, at=0: dict(who=who, do="run", to=to, at=at)
SIGN = lambda text, over=None, pos=None, show=0, hide=None, color="#facc15", size=0.9: dict(text=text, show=show, size=size, color=color,
        **({"over": over} if over else {"pos": pos}), **({"hide": hide} if hide else {}))
DS, GV = "ct_desert", "ct_goldvault"
GOLD, PURPLE, SAND = "#ffcf6a", "#9a5bff", "#d9b56a"
GY, GS = -12, 1.4
GOLEM = lambda **k: dict({"id": "golem", "at": [0, GY, 0], "style": "sandgolem", "scale": GS, "z": 0.0, "hover": 0.2, "flap": 0.5}, **k)
GFR = dict(name="gfr", pos=[0, GY, 7], size=[12, 8, 14])
MOUNT = dict(name="mount", pos=[0, -26, 6], size=[30, 20, 12])
# runners: start far left/right, run across the frame the whole beat (panic rule: they never stop)
RUNNERS = {"mia": [-14, -2, -90], "jax": [-17, -6, -90], "tess": [-16, 9, -90], "kai": [-19, 12.5, -90], "theo": [-13, 16, -90]}
def RUN_ALL(at=0):
    return [R("mia", [14, -2], at), R("jax", [12, -6], at), R("tess", [16, 9], at), R("kai", [11, 12.5], at), R("theo", [15, 16], at)] + \
           [F(w, "terror", at) for w in RUNNERS]
SWIRL = lambda at, x, y, dur=1.2: dict(kind="sparkle", at=at, **{"from": [x, y]}, z=0.2, color=SAND, dur=dur, size=1.4)

# 0 hook: through door five into a world of sand
b("Aren stepped through the little door with the number five. And fell into a world made of sand.", set=DS, look="ct_dusk",
  place={"aren": [-3, 8, 0]},
  do=[F("aren", "shock", 0), R("aren", [-3, 3], 0), dict(who="aren", do="look", turn=40, at="w12"), F("aren", "sus", "w14")],
  fx=[dict(kind="aura", at=0, **{"from": [-3, 3]}, z=8, color=PURPLE, dur=1.6, size=1.6, sfx="whoosh"), SWIRL("w11", -3, 3)],
  signs=[SIGN("5", pos=[-3, 3, 10], show=0, hide="w9", color=GOLD, size=1.2)], life=[0, 0], sfx=[["rise", 0, 0.7], ["thud", "w11", 0.8]],
  shots=[sh("aren", "medium", "chest", 180, 0, follow=True), spot(-3, 3, "wide", "high", at="w10", az=200), sh("aren", "close", "chest", 200, "w13")])
# 1 the sand was alive, moved like water, swallowed anything that stood still
b("Here, the sand was alive. It moved like water. And it swallowed anything that stood still.", set=DS, look="ct_dusk",
  place={"aren": [-3, 3, 0]}, props=[dict(prop="money_bag", name="bag", pos=[2, 0, 0.75], hide="w12")],
  do=[F("aren", "sus", 0), dict(who="aren", do="look", nod=-25, at="w3"), F("aren", "shock", "w12"), dict(who="aren", do="backwards", dist=1.5, at="w13")],
  fx=[SWIRL("w3", 0, -2), SWIRL("w6", 3, 2), SWIRL("w12", 2, 0, 1.5)], life=[0, 0], sfx=[["whoosh", "w3", 0.5], ["thud", "w12", 0.8]],
  shots=[sh("aren", "close", "chest", 0, 0), spot(1, 0, "medium", "high", at="w4", az=200), spot(2, 0, "medium", "chest", at="w10", az=180)])
# 2 so everyone kept running, forever
b("So everyone in this world kept running. Forever.", set=DS, look="ct_dusk", place=dict({"aren": [-3, 3, 0]}, **RUNNERS),
  do=RUN_ALL(0) + [F("aren", "shock", 0)], life=[0, 0], sfx=[["thud", 0.3, 0.5], ["thud", 1.2, 0.5]],
  shots=[spot(0, 3, "wide", "chest", az=0, orbit=12), sh("mia", "medium", "chest", -90, "w5", follow=True)])
# 3 the ground rose up: a sand golem as tall as a building
b("Then the ground rose up. A golem made of sand, as tall as a building.", set=DS, look="ct_dusk",
  place=dict({"aren": [2, 6, 180]}, **{k: v for k, v in RUNNERS.items() if k in ("mia", "jax")}), frames=[GFR],
  turkeys=[GOLEM(z_keys=[[0, -14], ["w4", 0]], scale_keys=[[0, 0.5], ["w6", 1.0]])],
  do=[R("mia", [14, -2], 0), R("jax", [12, -6], 0), F("aren", "shock", "w3"), F("aren", "terror", "w12"), dict(who="aren", do="backwards", dist=1.5, at="w12")],
  fx=[SWIRL(0.3, 0, GY + 3, 2.0)], life=[0, 0], sfx=[["rise", 0, 1.0], ["thud", "w4", 0.9]],
  shots=[prop("gfr", "wide", 0, az=0, h="ground", shake=[0.2, 1.8]), sh("aren", "close", "chest", 120, "w8"), prop("gfr", "medium", "w11", az=0, h="ground", crash=True)])
# 4 GOLEM: stop running, little walker, pay the toll
b("Stop running, little walker. Pay the toll.", set=DS, look="ct_dusk", place={"aren": [2, 6, 180]}, frames=[GFR],
  turkeys=[GOLEM(pitch_keys=[[0, 0], ["w2", -10], ["w5", 5]])], do=[F("aren", "terror", 0), F("aren", "sus", "w5")],
  signs=[SIGN("TOLL", pos=[0, GY + 3, 16], show="w5", color=GOLD, size=1.0)], life=[0, 0], sfx=[["thud", "w5", 0.7]],
  shots=[prop("gfr", "medium", 0, az=0, h="chest"), sh("aren", "close", "chest", 120, "w4")])
# 5 AREN: what toll?
b("What toll?", set=DS, look="ct_dusk", place={"aren": [2, 6, 180]}, turkeys=[GOLEM()],
  do=[F("aren", "angry", 0), P("aren", "shrug", 0.1, face="angry")], life=[0, 0],
  shots=[sh("aren", "close", "chest", 120, 0)])
# 6 GOLEM: one year of your life, or a mountain of gold
b("One year of your life. Or a mountain of gold.", set=DS, look="ct_dusk", place={"aren": [2, 6, 180]}, frames=[GFR],
  turkeys=[GOLEM(pitch_keys=[[0, 0], ["w1", 12], ["w6", -8]])], do=[F("aren", "worried", 0), F("aren", "shock", "w7")],
  signs=[SIGN("1 YEAR", pos=[-4, GY + 3, 14], show="w1", color="#9ad8ff", size=0.8), SIGN("$$$", pos=[4, GY + 3, 14], show="w7", color="#4ade80", size=0.9)],
  life=[0, 0], sfx=[["ding", "w1", 0.5], ["ding", "w7", 0.5]],
  shots=[prop("gfr", "medium", 0, az=-10, h="chest"), sh("aren", "close", "chest", 120, "w6")])
# 7 Aren had no gold and had lost too many years
b("Aren had no gold. And he had already lost too many years.", set=DS, look="ct_dusk", place={"aren": [2, 6, 180]}, turkeys=[GOLEM()],
  do=[F("aren", "sad", 0), P("aren", "hold_forward", "w1", face="sad"), F("aren", "teary", "w6")],
  fx=[dict(kind="aura", at="w6", **{"from": "aren"}, color="#9ad8ff", dur=1.0, size=0.6)], life=[0, 0],
  shots=[sh("aren", "close", "chest", 120, 0), sh("aren", "close", "chest", 230, "w6")])
# 8 he did what nobody dared: he stood still
b("So he did the one thing nobody in this world dared to do. He stood still.", set=DS, look="ct_dusk",
  place=dict({"aren": [2, 6, 180]}, **RUNNERS), turkeys=[GOLEM()],
  do=RUN_ALL(0) + [F("aren", "angry", 0), P("aren", "arms_crossed", "w11", face="angry", keep=True), F("mia", "shock", "w12")],
  fx=[SWIRL("w12", 2, 6, 1.6)], life=[0, 0], sfx=[["thud", "w12", 0.8]],
  shots=[spot(0, 4, "wide", "chest", az=0), sh("aren", "close", "chest", 120, "w8"), spot(2, 6, "medium", "high", at="w12", az=180)])
# 9 the sand pulled him down: a hidden city of gold, a hundred years of lost treasure
b("The sand pulled him down. And under the desert was a hidden city of gold. Every runner's lost treasure, piled up for a hundred years.",
  set=GV, look="ct_dark", place={"aren": [0, 9, 180]}, frames=[MOUNT],
  props=[dict(prop="money_bag", pos=[x, y, 0.75]) for x, y in [(-5, -4), (4, -5), (-8, 0), (7, 1), (-3, -8)]] + [dict(prop="gold_pile", pos=[x, y, 0]) for x, y in [(-11, -9), (11, -10)]],
  do=[F("aren", "shock", 0.4), W("aren", [0, 5], "w5"), F("aren", "joy", "w12")],
  fx=[SWIRL(0, 0, 9, 1.4)], life=[0, 0], sfx=[["whoosh", 0, 0.7], ["rise", "w5", 0.8], ["sparkle", "w12", 0.7]],
  shots=[sh("aren", "medium", "chest", 180, 0), spot(0, 2, "wide", "high", at="w5", az=0, orbit=16), prop("mount", "medium", "w14", az=0, h="chest"), sh("aren", "close", "chest", 180, "w19")])
# 10 he paid the toll in one minute, then opened a rift for every runner
b("Aren paid the golem's toll in one minute. Then he opened a rift for every runner in the desert.", set=DS, look="ct_dusk",
  place=dict({"aren": [2, 6, 180]}, **RUNNERS), frames=[GFR], turkeys=[GOLEM(pitch_keys=[[0, 0], ["w4", 10], ["w7", 0]])],
  props=[dict(prop="gold_pile", name="toll", pos=[5, GY + 4, 0], show=0.3)],
  do=RUN_ALL(0) + [P("aren", "hold_forward", "w8", face="furious", keep=True)],
  fx=[dict(kind="aura", at="w8", **{"from": "aren"}, color=PURPLE, dur=1.6, size=1.2, sfx="whoosh")]
     + [dict(kind="aura", at=t, **{"from": [x, y]}, z=0.3, color=PURPLE, dur=1.6, size=1.4) for t, x, y in [("w12", -6, -2), ("w13", 6, 6), ("w14", -4, 12)]],
  signs=[SIGN("PAID", pos=[0, GY + 3, 15], show="w4", color="#4ade80", size=1.0)], life=[0, 0], sfx=[["ding", "w4", 0.7], ["rise", "w8", 0.9]],
  shots=[prop("gfr", "medium", 0, az=0, h="chest"), sh("aren", "medium", "chest", 160, "w8", fx=True), spot(0, 4, "wide", "high", at="w12", az=0)])
# 11 for the first time in a hundred years, they stopped running
b("For the first time in a hundred years, they stopped running.", set=DS, look="ct_dusk",
  place={"aren": [2, 6, 180], "mia": [-6, -1, 30], "jax": [5, -2, -30], "tess": [-7, 7, 60], "kai": [6, 8, -60], "theo": [1, 10, 180]},
  do=[P("mia", "both_arms_up", 0.2, face="joy"), P("jax", "both_arms_up", 0.4, face="joy"), P("tess", "hands_on_face", 0.3, face="teary"),
      P("kai", "both_arms_up", 0.5, face="joy"), F("theo", "joy", 0.3), F("aren", "joy", "w5")],
  life=[0, 0], sfx=[["sparkle", 0.2, 0.7], ["ding", "w8", 0.5]],
  shots=[spot(0, 3, "wide", "chest", az=0, orbit=14), sh("tess", "close", "chest", 60, "w5"), sh("aren", "close", "chest", 180, "w8")])
# 12 a coin, number six, with Aren's own face
b("But in the gold, Aren found a coin. Number six. With his own face on it.", set=GV, look="ct_dark", place={"aren": [0, 5, 180]}, frames=[MOUNT],
  do=[F("aren", "sus", 0), dict(who="aren", do="hold", item="gold_coin", at="w5"), P("aren", "hold_forward", "w6", face="shock"), F("aren", "terror", "w12")],
  signs=[SIGN("6", pos=[0, 3.5, 4.2], show="w8", color=GOLD, size=0.9), SIGN("AREN", pos=[0, 3.5, 5.4], show="w12", color=RED if False else "#ff3b2f", size=0.6)],
  life=[0, 0], sfx=[["ding", "w8", 0.6], ["thud", "w12", 0.8]],
  shots=[sh("aren", "medium", "chest", 180, 0), sh("aren", "close", "chest", 170, "w6"), sh("aren", "xclose", "chest", 180, "w12")])
# 13 mystery: who makes coins with Aren's face?
b("Who is making coins with Aren's face? Comment below.", set=GV, look="ct_dark", place={"aren": [0, 5, 180]}, frames=[MOUNT],
  do=[dict(who="aren", do="hold", item="gold_coin", at=0), F("aren", "angry", 0), dict(who="aren", do="look", turn=30, at="w4"), F("aren", "sus", "w7")],
  fx=[dict(kind="aura", at="w5", **{"from": "aren"}, color=PURPLE, dur=1.2, size=1.0)],
  signs=[SIGN("WHO?", pos=[0, -20, 10], show="w3", color="#ffffff", size=1.2)], life=[0, 0], sfx=[["rise", "w3", 0.8]],
  shots=[sh("aren", "close", "chest", 180, 0), prop("mount", "medium", 1.4, az=0, h="chest"), sh("aren", "medium", "chest", 160, 2.8), sh("aren", "close", "chest", 190, 4.2)])

json.dump(dict(cine=True, cast={"aren": "criminal", "mia": "mia", "jax": "jax", "tess": "tess", "kai": "kai", "theo": "theo"}, beats=B),
          open("plan.json", "w"), indent=1)
print(len(B), "beats")
