import json
# THE MONEY TOWER ep5 (2026-12-16): floor five = the owner's office made of gold, money up to the ceiling, one man counting.
# "Every floor you beat paid me. The tower feeds on winners." He wants the red crown (one coin each in return). The crown is
# warm: whoever wears it, the tower obeys. I put it on: "Tower. Let everyone go." Every floor opens, every prisoner walks out
# with their prize; the owner shrinks into one gold coin. Mystery (RIFTWALKER callback): the coin has my face on it.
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
TS, GV, MT = "ct_towerstairs", "ct_goldvault", "ct_moneytower"
RED, GOLD = "#ff2236", "#ffcf6a"
FLOOR5 = SIGN("FLOOR 5", pos=[0, -4, 9], color="#ffd257", size=1.1)
MOUNT = dict(name="mount", pos=[0, -26, 6], size=[30, 20, 12])
DESK = [dict(prop="gold_pile", pos=[x, y, 0]) for x, y in [(-11, -16), (11, -16), (-13, -21), (13, -20)]]
BAGS = [dict(prop="money_bag", pos=[x, y, 0.75]) for x, y in [(-4, -7), (4.5, -7.5), (-6.5, -4), (6.5, -4.5)]]
OFFICE = DESK + BAGS
PL = {"me": [-2.5, 2, 180], "skye": [2.5, 2, 180], "owner": [0, -7.8, 0]}
CROWN = lambda at=0: dict(who="me", do="hold", item="red_crown", at=at)
TOWER = dict(name="tower", pos=[0, -26, 40], size=[18, 18, 80])
TOWERSIGN = SIGN("MONEY TOWER", pos=[0, -16.6, 10.5], color="#ffd257", size=1.2)

# 0 floor five, the last door
b("Floor five. The top of the Money Tower. Skye and I opened the very last door.", set=TS, look="ct_dark",
  place={"me": [7, 4, -60], "skye": [11, 6, -60]},
  do=[CROWN(0), W("me", [1.5, 0], 0.1), W("skye", [4.5, 2.5], 0.4), F("me", "sus", "w4"), F("skye", "worried", "w8"), F("me", "shock", "w14")],
  signs=[FLOOR5], life=[0, 0], sfx=[["rise", 0, 0.5], ["thud", "w13", 0.7]],
  shots=[spot(2, 1, "wide", "high", az=30), sh("me", "close", "chest", 120, "w6"), spot(2.5, 1, "medium", "chest", at="w11", az=30)])
# 1 an office made of gold, money to the ceiling, one man counting it
b("Inside was an office made of gold. Money up to the ceiling. And one man, counting it.", set=GV, look="ct_dark",
  place={"me": [-2.5, 6, 180], "skye": [2.5, 6, 180], "owner": [0, -11, 0]}, props=OFFICE, frames=[MOUNT],
  do=[CROWN(0), W("me", [-2.5, 2], 0.1), W("skye", [2.5, 2], 0.2), F("me", "shock", "w5"), F("owner", "smug", 0),
      dict(who="owner", do="hold", item="money_bag", at=0), W("owner", [0, -7.8], "w12")],
  signs=[SIGN("$$$", pos=[0, -20, 9], show="w6", color="#4ade80", size=1.2)], life=[0, 0], sfx=[["rise", "w5", 0.6], ["ding", "w13", 0.5]],
  shots=[spot(0, 4, "wide", "high", az=0, tilt=-8), prop("mount", "medium", "w5", az=0, h="chest", orbit=10), sh("owner", "medium", "chest", 0, "w12")])
# 2 OWNER: welcome winners, every floor you beat paid me
b("Welcome, winners. Every floor you beat... paid me.", set=GV, look="ct_dark", place=dict(PL), props=OFFICE,
  do=[CROWN(0), T("owner", "me", "smug", "sus"), P("owner", "hips", "w4", face="joy"), F("skye", "worried", 0)],
  life=[0, 0], sfx=[["boing", "w6", 0.4]],
  shots=[sh("owner", "close", "chest", 0, 0), sh("me", "close", "chest", 180, "w4")])
# 3 OWNER: your crystals, your courage, even the crown; the tower feeds on winners
b("Your crystals. Your courage. Even that little crown. The tower feeds on winners.", set=GV, look="ct_dark", place=dict(PL), props=OFFICE,
  do=[CROWN(0), T("owner", "me", "smug", "worried"), P("owner", "point", "w6", face="smug"), F("skye", "shock", "w3"), F("me", "angry", "w11")],
  signs=[SIGN("CROWN", over="me", show="w6", hide="w9", color=RED, size=0.6)],
  fx=[dict(kind="aura", at="w6", **{"from": "me"}, color=RED, dur=1.0, size=0.6, sfx="sparkle")], life=[0, 0],
  shots=[sh("owner", "close", "chest", 0, 0), sh("me", "medium", "chest", 180, "w6"), sh("owner", "xclose", "chest", 10, "w9")])
# 4 SKYE: so the prize money was never ours?
b("So the prize money was never ours?", set=GV, look="ct_dark", place=dict(PL), props=OFFICE,
  do=[CROWN(0), T("skye", "owner", "teary", "smug"), F("me", "angry", 0)], life=[0, 0],
  shots=[sh("skye", "close", "chest", 180, 0)])
# 5 OWNER: give me the crown and you can each keep one coin
b("Give me the crown, and you can each keep one coin.", set=GV, look="ct_dark", place=dict(PL), props=OFFICE + [dict(prop="gold_coin", pos=[0, -6.5, 1.7], show="w8")],
  do=[CROWN(0), T("owner", "me", "smug", "sus"), P("owner", "hold_forward", "w2", face="smug"), F("skye", "worried", 0)],
  signs=[SIGN("1 COIN", pos=[0, -6.5, 4], show="w8", color=GOLD, size=0.6)], life=[0, 0], sfx=[["ding", "w8", 0.6]],
  shots=[sh("owner", "close", "chest", 0, 0), spot(0, -6.5, "medium", "chest", at="w7", az=0)])
# 6 the crown was warm; whoever wears it, the tower obeys
b("But the crown in my hand was warm. And I finally understood. Whoever wears it... the tower obeys.", set=GV, look="ct_dark", place=dict(PL), props=OFFICE,
  do=[CROWN(0), F("me", "sus", 0), P("me", "hold_forward", "w3", face="shock", keep=True), F("me", "smug", "w14"), F("owner", "shock", "w14")],
  fx=[dict(kind="aura", at="w4", **{"from": "me"}, color=RED, dur=1.4, size=0.8, sfx="sparkle"), dict(kind="aura", at="w14", **{"from": "me"}, color=RED, dur=1.4, size=1.2)],
  life=[0, 0], sfx=[["rise", "w10", 0.6]],
  shots=[sh("me", "close", "chest", 180, 0), sh("me", "medium", "chest", 160, "w7", fx=True), sh("owner", "close", "chest", 0, "w14")])
# 7 so I put it on
b("So I put it on.", set=GV, look="ct_dark", place=dict(PL), props=OFFICE,
  do=[CROWN(0), P("me", "both_arms_up", 0.1, face="angry", keep=True), F("owner", "terror", 0.4), F("skye", "shock", 0.3)],
  fx=[dict(kind="aura", at=0.4, **{"from": "me"}, color=RED, dur=1.2, size=1.4, sfx="whoosh")], life=[0, 0], sfx=[["thud", 0.5, 0.8]],
  shots=[sh("me", "close", "chest", 180, 0, shake=[0.4, 1.0])])
# 8 ME: tower, let everyone go
b("Tower. Let everyone go.", set=GV, look="ct_dark", place=dict(PL), props=OFFICE,
  do=[CROWN(0), F("me", "furious", 0), P("me", "point", 0.2, face="furious"), F("owner", "terror", 0), dict(who="owner", do="backwards", dist=1.5, at=0.3)],
  fx=[dict(kind="aura", at=0.2, **{"from": "me"}, color=RED, dur=1.5, size=1.6)],
  life=[0, 0], sfx=[["rise", 0.2, 0.9]],
  shots=[sh("me", "close", "chest", 180, 0, handheld=True), spot(0, -2, "wide", "high", at=1.0, az=0, shake=[1.0, 2.0])])
# 9 the tower shook, every floor opened, every prisoner walked out with their prize
b("The whole tower shook. Every floor opened. And every prisoner walked out, carrying their prize.", set=MT, look="ct_dusk",
  place={"boy": [-6, -12, 0], "mia": [-2, -13, 0], "jax": [2, -12.5, 0], "tess": [6, -13, 0], "kai": [-9, 6, 170]},
  do=[W("boy", [-7, 2], "w5"), W("mia", [-2.5, 3], "w5"), W("jax", [2.5, 2.5], "w6"), W("tess", [7, 2], "w6"),
      dict(who="boy", do="hold", item="money_bag", at="w5"), dict(who="mia", do="hold", item="money_bag", at="w5"),
      dict(who="jax", do="hold", item="money_bag", at="w6"), dict(who="tess", do="hold", item="money_bag", at="w6"),
      F("boy", "joy", "w8"), F("mia", "joy", "w8"), F("jax", "joy", "w9"), F("tess", "joy", "w9"), P("kai", "both_arms_up", "w10", face="joy")],
  frames=[TOWER], signs=[TOWERSIGN, SIGN("OPEN", pos=[0, -16.6, 8.5], show="w5", color="#4ade80", size=1.0)], life=[3, 1],
  sfx=[["thud", 0, 1.0], ["thud", "w3", 0.8], ["ding", "w5", 0.7], ["sparkle", "w10", 0.6]],
  shots=[prop("tower", "wide", 0, az=0, h="ground", tilt=-10, shake=[0.0, 1.6]), spot(0, -6, "wide", "chest", at="w5", az=0), sh("mia", "close", "chest", 0, "w11")])
# 10 the owner shrank into one gold coin
b("And the owner shrank, smaller and smaller, until he was just one gold coin on the floor.", set=GV, look="ct_dark", place=dict(PL),
  props=OFFICE + [dict(prop="gold_coin", name="coin", pos=[0, -6.5, 0.1], show="w13")],
  do=[CROWN(0), F("owner", "terror", 0), P("owner", "hands_on_head", 0.3, face="terror"), dict(who="owner", do="hide", at="w13"), F("me", "shock", "w13"), F("skye", "shock", "w13")],
  fx=[dict(kind="sparkle", at="w3", **{"from": "owner"}, color=GOLD, dur=1.0, size=1.2), dict(kind="sparkle", at="w13", **{"from": [0, -7.5]}, z=0.6, color=GOLD, dur=1.2, size=1.6)],
  life=[0, 0], sfx=[["rise", "w3", 0.8], ["ding", "w13", 0.9]],
  shots=[sh("owner", "close", "chest", 0, 0, shake=[0.2, 1.0]), sh("owner", "medium", "chest", 10, "w5"), spot(0, -6.5, "medium", "high", at="w12", az=0)])
# 11 Skye picked it up and went pale
b("Skye picked it up. Then she went pale.", set=GV, look="ct_dark", place={"me": [-2.5, 2, 180], "skye": [2.5, 2, 180]}, props=OFFICE,
  do=[CROWN(0), W("skye", [0.8, -5.5], 0.1), dict(who="skye", do="hold", item="gold_coin", at="w3"), F("skye", "sus", "w3"), F("skye", "shock", "w6"), F("me", "worried", "w6")],
  life=[0, 0], sfx=[["thud", "w6", 0.6]],
  shots=[sh("skye", "medium", "chest", 180, 0, follow=True), sh("skye", "close", "chest", 150, "w5")])
# 12 SKYE: this coin has your face on it
b("This coin... has your face on it.", set=GV, look="ct_dark", place={"skye": [2.2, -4, 90], "me": [-2.2, -4, -90]}, props=OFFICE,
  do=[CROWN(0), dict(who="skye", do="hold", item="gold_coin", at=0), T("skye", "me", "shock", "shock"), P("skye", "hold_forward", "w2", face="shock")],
  signs=[SIGN("YOUR FACE", pos=[1.8, -4, 4.6], show="w4", color=GOLD, size=0.6)], life=[0, 0], sfx=[["ding", "w4", 0.6]],
  shots=[sh("skye", "close", "chest", 30, 0), sh("me", "close", "chest", -30, "w4")])
# 13 mystery: who put me on the coin?
b("Who put me on the coin? Comment below.", set=GV, look="ct_dark", place={"skye": [2.2, -4, 90], "me": [-2.2, -4, -90]}, props=OFFICE,
  do=[CROWN(0), F("me", "shock", 0), F("me", "angry", "w4"), F("skye", "worried", 0)],
  fx=[dict(kind="aura", at="w4", **{"from": "me"}, color=RED, dur=1.2, size=1.0)],
  signs=[SIGN("WHO?", pos=[0, -20, 10], show="w5", color="#ffffff", size=1.2)], life=[0, 0], sfx=[["rise", "w4", 0.8], ["thud", "w6", 0.6]],
  shots=[sh("me", "close", "chest", -30, 0), sh("skye", "close", "chest", 30, 1.6), spot(0, 2, "wide", "chest", at=2.8, az=180, orbit=12),
         sh("me", "medium", "chest", -40, 4.2), sh("me", "close", "chest", -25, 5.4)])

json.dump(dict(cine=True, cast={"me": "criminal", "skye": "skye", "owner": "mayor", "boy": "theo", "mia": "mia", "jax": "jax", "tess": "tess", "kai": "kai"},
               beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
