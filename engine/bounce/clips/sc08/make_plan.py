import json
# SIDE CHARACTER ep8 (2026-12-16): Jon returns. Every night a gold coin with Jon's name falls on Soul's roof; tonight a
# thousand coins make a road into the clouds. Ren and his father fly Soul up to a cave of gold above the clouds: a golden
# dragon sleeps on a mountain of gold, and next to it stands Jon (black hood, red shoes). The mayor sold him to the dragon;
# a chain keeps him there. The dragon wakes, gold avalanche; the two brothers throw fire together - it melts the MAYOR's
# chain on the dragon. The dragon was chained too: it shakes the gold down onto the whole city, Jon comes home.
# Mystery: Jon's last coin has their mother's face on it.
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
WINGS = lambda **k: {**dict(id="wings", at="ren", trail="ren", style="wings", scale=1.0, flap=1.1, flap_amp=12, flap_base=26), **k}
DWINGS = lambda **k: {**dict(id="dwings", at="dad", trail="dad", style="wings", scale=0.9, flap=0.8, flap_amp=10, flap_base=18), **k}
MC, GV, GVF = "ct_magiccity", "ct_goldvault", "ct_goldvault_free"
RED, ORANGE, GOLD = "#ff2a3a", "#ff7a1a", "#ffd23a"
DY, DZ, DS = -24, 5.0, 1.55
def DRAG(mood="angry", **k):
    d = {"id": "drag_" + mood, "at": [0, DY, 0], "style": "golddragon:" + mood, "scale": DS, "z": DZ, "hover": 0.45,
         "pitch_keys": [[0, 0], [1.5, -6], [3.0, 3], [4.5, -5], [6.0, 2], [8, -4], [10, 2], [12, -3]]}
    d.update(k)
    return d
DHEAD = dict(name="dhead", pos=[0, DY + 1.5, DZ + 13.2], size=[8, 8, 8])
DNECK = dict(name="dneck", pos=[0, DY + 2.5, DZ + 8.5], size=[7, 6, 6])
MOUNT = dict(name="mount", pos=[0, -26, 6], size=[30, 20, 12])
CHAIN = SIGN("MAYOR'S CHAIN", pos=[0, DY + 4.5, DZ + 8.0], color=GOLD, size=1.1)
RAIN = lambda ts, z=40: [dict(kind="bolt", at=t, **{"from": [x, y]}, z=z, to=[x, y], z_to=0.3, color=GOLD, dur=0.9, size=0.7, impact=False) for t, (x, y) in ts]
GV_PL = {"me": [-1.8, 5, -90], "jon": [1.8, 5, 90]}

# 0 hook: every night one coin with Jon's name falls on the roof
b("Every night, one gold coin fell on our roof. With my brother's name on it.", set=MC, look="ct_dark", place={"me": [0, 2, 0]},
  do=[F("me", "sus", 0), dict(who="me", do="hold", item="gold_coin", at="w6"), P("me", "hold_forward", "w7", face="sad", keep=True)],
  fx=RAIN([(0.3, (0, 2.6))], z=30), signs=[SIGN("JON", over="me", show="w11", color=GOLD, size=0.9)], life=[2, 1],
  sfx=[["ding", "w5", 0.6], ["rise", "w11", 0.6]],
  shots=[spot(0, 2, "wide", "high", az=0), sh("me", "close", "chest", 0, "w7"), sh("me", "xclose", "chest", 10, "w11")])
# 1 tonight a thousand coins: a road straight into the clouds
b("Tonight, a thousand coins fell. And they made a road, straight up into the clouds.", set=MC, look="ct_dark",
  place={"me": [-2, 4, 180], "ren": [1.5, 4.5, 180], "dad": [5, 5.5, 180]}, turkeys=[WINGS(), DWINGS()],
  do=[F("me", "shock", 0), F("ren", "shock", 0.3), F("dad", "worried", 0.4), dict(who="me", do="look", nod=-30, at="w9")],
  fx=RAIN([(0.1, (-4, -2)), (0.5, (3, -3)), (1.0, (0, -1))]) +
     [dict(kind="bolt", at="w5", **{"from": [0, -4]}, z=0.5, to=[0, -30], z_to=45, color=GOLD, dur=3.0, size=1.6, impact=False)],
  life=[2, 1], sfx=[["sparkle", 0.2, 0.8], ["whoosh", "w5", 0.8]],
  shots=[spot(0, 0, "wide", "chest", az=0, tilt=-10), sh("me", "close", "chest", 180, "w2"), spot(0, 6, "wide", "ground", at="w9", az=0, tilt=-24)])
# 2 Ren and his father fly him up: a cave of gold taller than a mountain
b("Ren and his father flew me up. Above the clouds was a cave of gold, taller than a mountain.", set=GV, look="ct_dark",
  place={"me": [-3.5, 6, 180], "ren": [0.5, 7, 180], "dad": [5, 7.5, 180]}, turkeys=[WINGS(flap=1.8, flap_amp=18), DWINGS(flap=1.6, flap_amp=18), DRAG("happy", hover=0.25)],
  frames=[MOUNT],
  do=[dict(who="me", do="drop", height=10, at=0.1, face="shock"), dict(who="ren", do="drop", height=12, at=0.2), dict(who="dad", do="drop", height=12, at=0.3),
      F("me", "shock", "w8"), F("ren", "joy", "w10"), dict(who="me", do="look", nod=-25, at="w15")],
  life=[0, 0], sfx=[["whoosh", 0.1, 0.7], ["thud", 0.9, 0.6], ["sparkle", "w8", 0.6]],
  shots=[spot(0, 6, "medium", "chest", az=0), spot(0, -12, "wide", "chest", at="w8", az=0, orbit=24)])
# 3 a dragon sleeping on the gold; next to it a boy in a black hood, red shoes like mine
b("A dragon was sleeping on the gold. And next to it, a boy in a black hood. Red shoes. Just like mine.", set=GV, look="ct_dark",
  place={"me": [-3, 6, 160], "jon": [3, -8, 0]}, turkeys=[DRAG("happy", hover=0.25, z_keys=[[0, DZ - 0.6], [1.2, DZ], [2.4, DZ - 0.6], [3.6, DZ]])],
  frames=[DHEAD, MOUNT],
  do=[F("me", "sus", 0), F("jon", "sad", 0), dict(who="jon", do="look", nod=20, at=0), F("me", "shock", "w11")],
  life=[0, 0], sfx=[["rise", 0.3, 0.5]],
  shots=[prop("mount", "wide", 0, az=0, h="ground", still=True), sh("jon", "medium", "chest", 0, "w8"), sh("jon", "close", "ground", 20, "w17"), sh("me", "close", "chest", 160, "w19")])
# 4 JON: Soul? You came. I've been sending you coins for ten years.
b("Soul? You came. I've been sending you coins for ten years.", set=GV, look="ct_dark", place=GV_PL, turkeys=[DRAG("happy", hover=0.25)],
  do=[T("jon", "me", "teary", "shock"), P("jon", "hold_forward", "w5", face="sad")], life=[0, 0],
  shots=[sh("jon", "close", "chest", 30, 0), sh("me", "close", "chest", -30, "w6")])
# 5 ME: They told me you were gone forever!
b("They told me you were gone forever!", set=GV, look="ct_dark", place=GV_PL, turkeys=[DRAG("happy", hover=0.25)],
  do=[T("me", "jon", "teary", "sad")], life=[0, 0],
  shots=[sh("me", "close", "chest", -30, 0)])
# 6 JON: the mayor sold me to this dragon; this chain won't let me leave
b("The mayor sold me to this dragon. Every coin I find, it keeps. This chain won't let me leave.", set=GV, look="ct_dark", place=GV_PL,
  turkeys=[DRAG("happy", hover=0.25)], frames=[DNECK],
  do=[T("jon", "me", "angry", "worried"), P("jon", "point", "w5", face="angry"), F("me", "angry", "w13")],
  signs=[dict(CHAIN, show="w13")], life=[0, 0], sfx=[["thud", "w13", 0.5]],
  shots=[sh("jon", "close", "chest", 30, 0), sh("me", "close", "chest", -30, "w7"), sh("jon", "medium", "chest", 40, "w10"), prop("dneck", "medium", "w13", az=0, h="chest"), sh("me", "close", "chest", -30, "w16")])
# 7 the dragon wakes; gold pours like an avalanche; everyone runs
b("Then the dragon woke up. Gold poured down like an avalanche.", set=GV, look="ct_dark",
  place={"me": [-3, 4, 0], "jon": [3, 4, 0], "ren": [-6, 7, 20], "dad": [6, 7.5, -20]},
  turkeys=[DRAG("happy", hide="w2"), DRAG("angry", show="w2", pitch_keys=[[0, 0], ["w3", -14], ["w6", 6], ["w9", -10]]),
           WINGS(flap=2.2, flap_amp=22), DWINGS(flap=2.0, flap_amp=22)], frames=[DHEAD],
  do=[F(w, "terror", "w2") for w in ("me", "jon", "ren", "dad")] +
     [dict(who=w, do="run", to=to, at="w5") for w, to in [("me", [-7, 13]), ("jon", [7, 13]), ("ren", [-11, 14]), ("dad", [11, 14])]],
  fx=RAIN([("w5", (-4, 0)), ("w6", (4, -1)), ("w8", (0, 2))]), life=[0, 0], sfx=[["thud", "w2", 0.9], ["thud", "w6", 0.8]],
  shots=[prop("dhead", "medium", 0, az=0, h="chest", crash=True), spot(0, 6, "wide", "chest", at="w5", az=0, handheld=True, shake=["w5", "w9"]), spot(0, 10, "wide", "high", at="w8", az=0)])
# 8 DRAGON: Nobody takes my boy!
b("Nobody takes my boy!", set=GV, look="ct_dark", place={"me": [-3, 6, 160], "jon": [3, 6, -160]},
  turkeys=[DRAG("angry", pitch_keys=[[0, 0], ["w1", -16], ["w3", 8]])], frames=[DHEAD],
  do=[F("me", "terror", 0), F("jon", "terror", 0)], life=[0, 0], sfx=[["thud", 0.1, 1.0]],
  shots=[prop("dhead", "medium", 0, az=0, h="chest", shake=[0.1, 1.2])])
# 9 two brothers, two hands of fire, together
b("Two brothers. Two hands of fire. For the first time, together.", set=GV, look="ct_dark", place={"me": [-2.6, 5, -90], "jon": [2.6, 5, 90]}, turkeys=[DRAG("angry")], frames=[DNECK],
  do=[F("me", "furious", 0), F("jon", "furious", 0.1), dict(who="me", do="look", nod=15, at="w2"), dict(who="jon", do="look", nod=15, at="w2"),
      P("me", "hold_forward", "w6", face="furious", keep=True), P("jon", "hold_forward", "w6", face="furious", keep=True)],
  fx=[dict(kind="fire", at="w6", **{"from": "me"}, to=[0, DY + 2.5], z_to=13, color=ORANGE, dur=1.4, size=1.8, power=1.4, cast_pose="hold_forward"),
      dict(kind="fire", at="w6", **{"from": "jon"}, to=[0, DY + 2.5], z_to=13, color=RED, dur=1.4, size=1.8, power=1.4, cast_pose="hold_forward")],
  life=[0, 0], sfx=[["whoosh", "w6", 0.9]],
  shots=[sh("me", "close", "chest", -30, 0), sh("jon", "close", "chest", 60, "w2"), spot(0, 4, "wide", "chest", at="w6", az=110), prop("dneck", "medium", "w9", az=0, h="chest")])
# 10 the fire hits the chain, not the dragon; the chain melts
b("But the fire didn't hit the dragon. It hit the chain. And the chain melted.", set=GV, look="ct_dark", place=GV_PL, turkeys=[DRAG("angry", pitch_keys=[[0, 0], ["w10", 10], ["w14", -4]])],
  frames=[DNECK],
  signs=[dict(CHAIN, show=0, hide="w13")],
  fx=[dict(kind="aura", at="w8", **{"from": [0, DY + 2.5]}, z=DZ + 8.5, color=ORANGE, dur=1.6, size=2.6, sfx="whoosh"),
      dict(kind="sparkle", at="w13", **{"from": [0, DY + 2.5]}, z=DZ + 8.5, color=GOLD, dur=1.2, size=2.0)],
  do=[F("me", "sus", 0), F("jon", "sus", 0), F("me", "shock", "w13"), F("jon", "joy", "w14")], life=[0, 0], sfx=[["rise", "w8", 0.7], ["sparkle", "w13", 0.8]],
  shots=[prop("dneck", "medium", 0, az=0, h="chest"), sh("me", "close", "chest", -30, "w8"), prop("dneck", "medium", "w12", az=15, h="chest"), sh("jon", "close", "chest", 30, "w14")])
# 11 DRAGON (happy): Free. I was chained too. Take all of it.
b("Free. I was chained too. Take the gold. Take all of it.", set=GV, look="ct_dusk", place=GV_PL, turkeys=[DRAG("happy", hover=0.9)], frames=[DHEAD, MOUNT],
  do=[F("me", "shock", 0), F("jon", "teary", 0), F("me", "joy", "w6"), P("jon", "both_arms_up", "w8", face="joy")],
  life=[0, 0], sfx=[["sparkle", "w5", 0.6]],
  shots=[prop("dhead", "medium", 0, az=0, h="chest"), spot(0, 6, "wide", "chest", at="w5", az=0, orbit=14)])
# 12 the gold rains on the whole city; Jon comes home
b("The dragon shook its wings, and the mountain of gold rained down on the whole city. And Jon came home.", set=MC, look="ct_dusk",
  place={"kai": [-5, 2, 0], "mia": [4, 2, 0], "grandma": [-8, 5, 20], "theo": [8, 5, -20], "ren": [-2, 7, 180], "dad": [-5.5, 8.5, 180],
         "me": [-2.4, 0.5, 20], "jon": [2.4, 0.5, -20]},
  turkeys=[WINGS(), DWINGS()],
  fx=RAIN([(0.2, (-5, 2)), (0.6, (4, 2)), ("w9", (-8, 5)), ("w10", (8, 5)), ("w11", (0, 0))]),
  do=[P("kai", "both_arms_up", "w5", face="joy"), dict(who="mia", do="hold", item="gold_coin", at="w8"), F("mia", "joy", "w8"),
      P("grandma", "both_arms_up", "w10", face="joy"), F("theo", "joy", "w10"), F("ren", "joy", 0), F("dad", "happy", 0),
      P("me", "both_arms_up", "w16", face="joy"), dict(who="jon", do="look", nod=20, at="w16"), F("me", "joy", "w16"), F("jon", "teary", "w16")],
  life=[3, 1], sfx=[["sparkle", 0.2, 0.9], ["ding", "w9", 0.5], ["ding", "w11", 0.5]],
  shots=[spot(0, 0, "wide", "high", az=0), sh("mia", "close", "chest", 0, "w8"), spot(0, 2, "medium", "chest", at="w16", az=0)])
# 13 Jon's last coin: their mother's face. Where is our mom?
b("But in Jon's pocket was one last coin. With our mother's face on it. Where is our mom? Comment below.", set=MC, look="ct_dark",
  place={"me": [-1.6, 2, 90], "jon": [1.6, 2, -90]},
  do=[dict(who="jon", do="hold", item="gold_coin", at="w3"), P("jon", "hold_forward", "w4", face="sad", keep=True), F("me", "sus", 0),
      F("me", "shock", "w10"), F("jon", "teary", "w14"), F("me", "teary", "w16")],
  fx=[dict(kind="aura", at="w10", **{"from": "jon"}, color=GOLD, dur=1.6, size=0.8)],
  signs=[SIGN("MOM", over="jon", show="w10", color=RED, size=1.0)], life=[1, 1], sfx=[["rise", "w10", 0.8]],
  shots=[sh("jon", "close", "chest", -60, 0), sh("jon", "xclose", "chest", -80, "w8", handheld=True), sh("me", "close", "chest", 60, "w14")])

json.dump(dict(cine=True, cast={"me": "criminal", "jon": "criminal", "ren": "milo", "dad": "dad", "kai": "kai", "mia": "mia", "theo": "theo", "grandma": "grandma"},
               beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
