import json
# Standalone sequel "Who Took the Moon?" (2026-12-16), follows 072 The Sun Didn't Rise. The moon doesn't come up; nobody
# can sleep; at the night market someone sells moonlight, $20 a cup. Me and my shadow follow the buyers to a cave full of
# money: a giant slime sits on the biggest pile with the moon glowing in its belly. Fire into its belly, it boils, burps,
# the moon shoots back into the sky; the whole town falls asleep in the street; we give the money back to every buyer.
# Mystery: the next night the stars are gone - who is stealing the sky?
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
MC, NM, GV = "ct_magiccity", "ct_nightmarket", "ct_goldvault"
RED, GOLD, ORANGE, MOON = "#ff3b2f", "#ffcf6a", "#ff7a1a", "#cfe6ff"
SY = -12
def SLIME(mood="angry", **k):
    d = {"id": "slime_" + mood, "at": [0, SY, 0], "style": "bigslime:" + mood, "scale": 3.2, "z": 4.6,
         "scale_keys": [[0, 1.0], [1.2, 1.05], [2.4, 1.0], [3.6, 1.05], [4.8, 1.0], [6.0, 1.05], [7.2, 1.0]]}
    d.update(k)
    return d
SL = dict(name="sl", pos=[0, SY, 5], size=[14, 12, 10])
MOUNT = dict(name="mount", pos=[0, -26, 6], size=[30, 20, 12])
BELLYMOON = dict(prop="moon_orb", name="moon", pos=[0, SY + 3.2, 2.6])
SKYMOON = dict(prop="moon_orb", name="skymoon", pos=[0, -40, 26])
PILES = [dict(prop="gold_pile", pos=[x, y, 0]) for x, y in [(-11, -9), (11, -9), (-14, -3), (14, -4)]]
BAGS = [dict(prop="money_bag", pos=[x, y, 0.75]) for x, y in [(-5, -5), (5.5, -5.5), (-7, -1), (7, -1.5)]]
FOLK = ("kai", "mia", "theo", "grandma", "tess")

# 0 hook: the moon didn't come up, a black hole in the sky
b("The night after the sun came back, the moon didn't come up. Just a black hole in the sky.", set=MC, look="ct_dark",
  place={"kai": [-6, -4, 0], "mia": [6, -4, 0], "theo": [-2, -5, 0], "grandma": [2, -5, 0], "me": [0, 7, 180]},
  do=[dict(who=w, do="run", to=to, at=0) for w, to in [("kai", [-6, 1]), ("mia", [6, 1]), ("theo", [-2, 0.5]), ("grandma", [2, 0.5])]]
     + [dict(who=w, do="look", nod=-35, at="w9") for w in ("kai", "mia", "theo", "grandma", "me")] + [F("me", "sus", "w8"), F("kai", "shock", "w12"), F("mia", "worried", "w12")],
  signs=[SIGN("NO MOON", pos=[0, -30, 22], show="w12", color=MOON, size=1.4)], life=[2, 1], sfx=[["rise", "w12", 0.7]],
  shots=[spot(0, 0, "wide", "chest", az=0), sh("theo", "close", "chest", 0, "w7"), spot(0, 6, "wide", "ground", at="w12", az=0, tilt=-26)])
# 1 nobody could sleep; people walked the streets all night, eyes wide open
b("Without the moon, nobody in town could sleep. People walked the streets all night with their eyes wide open.", set=MC, look="ct_dark",
  place={"kai": [-8, -4, 180], "mia": [5.5, -5, 180], "theo": [-3, -7, 180], "grandma": [1.5, -2, 180], "tess": [9.5, -8, 180]},
  do=[W(w, [x, y + 9], 0.1 + 0.1 * i) for i, (w, x, y) in enumerate([("kai", -8, -4), ("mia", 5.5, -5), ("theo", -3, -7), ("grandma", 1.5, -2), ("tess", 9.5, -8)])]
     + [F(w, "shock", 0) for w in FOLK],
  life=[2, 1], sfx=[["rise", 0.2, 0.4]],
  shots=[spot(0, 2, "wide", "chest", az=0), sh("grandma", "close", "chest", 0, "w8"), sh("kai", "close", "chest", 0, "w15")])
# 2 night market: someone selling moonlight, $20 a cup
b("And at the night market, someone was selling moonlight. Twenty dollars a cup.", set=NM, look="ct_dark",
  place={"seller": [0, -2, 0], "mia": [-1.2, 2.5, 180], "theo": [1.4, 4.5, 180], "kai": [-1.0, 6.5, 180]},
  do=[dict(who="seller", do="hold", item="mug", at=0), P("seller", "hold_forward", 0.2, face="smug", keep=True),
      dict(who="mia", do="hold", item="money_bag", at="w9"), F("mia", "joy", "w8"), F("theo", "shock", "w8"), F("kai", "sus", 0)],
  fx=[dict(kind="aura", at="w7", **{"from": "seller"}, color=MOON, dur=2.0, size=0.8, sfx="sparkle")],
  signs=[SIGN("MOONLIGHT", over="seller", show="w7", color=MOON, size=0.7), SIGN("$20 A CUP", pos=[0, -2, 5.6], show="w9", color="#4ade80", size=0.7)],
  life=[2, 1], sfx=[["ding", "w9", 0.6]],
  shots=[spot(0, 2, "wide", "chest", az=0), sh("seller", "close", "chest", 0, "w6"), sh("mia", "close", "chest", 120, "w10")])
# 3 ME: that light... it's the moon!
b("That light... it's the moon!", set=NM, look="ct_dark", place={"me": [-1.8, 3, -90], "shadow": [1.8, 3, 90]},
  do=[T("me", "shadow", "shock", "sus"), P("me", "point", "w2", face="shock")], life=[3, 1],
  shots=[sh("me", "close", "chest", -30, 0)])
# 4 we followed the line of buyers to a cave full of money up to the roof
b("My shadow and I followed the line of buyers, to a cave behind the market. Full of money, up to the roof.", set=GV, look="ct_dark",
  place={"me": [-2.5, 9, 180], "shadow": [2.5, 9.5, 180]}, props=PILES + BAGS, frames=[MOUNT],
  do=[W("me", [-2.5, 4], 0.1), W("shadow", [2.5, 4.5], 0.2), F("me", "sus", 0), F("me", "shock", "w15"), F("shadow", "shock", "w16"),
      dict(who="me", do="look", nod=-25, at="w18")],
  life=[0, 0], sfx=[["sparkle", "w15", 0.7]],
  shots=[sh("me", "medium", "chest", 180, 0, follow=True), spot(0, -6, "wide", "chest", at="w11", az=0, orbit=22), sh("shadow", "close", "chest", 180, "w18")])
# 5 on the biggest pile sat a giant slime; the moon glowing in its belly
b("And on the biggest pile sat a giant slime. Inside its belly, glowing, was the moon.", set=GV, look="ct_dark",
  place={"me": [-2.5, 4, 180], "shadow": [2.5, 4.5, 180]}, props=PILES + [BELLYMOON], turkeys=[SLIME("sleep", hide="w7"), SLIME("eye", show="w7")], frames=[SL],
  do=[F("me", "sus", 0), F("me", "terror", "w8"), F("shadow", "terror", "w9")],
  fx=[dict(kind="aura", at="w12", **{"from": [0, SY + 3.2]}, z=4.2, color=MOON, dur=2.0, size=2.0, sfx="sparkle")],
  life=[0, 0], sfx=[["thud", "w5", 0.8]],
  shots=[prop("sl", "medium", 0, az=0, h="chest"), sh("me", "close", "chest", 170, "w8"), prop("moon", "medium", "w11", az=0, h="chest")])
# 6 SLIME: every night I squeeze out one more cup
b("Every night I squeeze out one more cup. Soon I'll be the richest thing in the sky.", set=GV, look="ct_dark",
  place={"me": [-2.5, 4, 180], "shadow": [2.5, 4.5, 180]}, props=PILES + [BELLYMOON], turkeys=[SLIME("angry")], frames=[SL],
  do=[F("me", "angry", 0), F("shadow", "angry", 0.2)], life=[0, 0], sfx=[["thud", "w8", 0.5]],
  shots=[prop("sl", "medium", 0, az=0, h="chest"), sh("me", "close", "chest", 170, "w8"), prop("sl", "close", "w12", az=10, h="chest")])
# 7 fire into its belly; the slime boils
b("So I threw fire into its belly. The slime started to boil.", set=GV, look="ct_dark", place={"me": [-2, 4, 180], "shadow": [3, 5, 180]},
  props=PILES + [BELLYMOON], turkeys=[SLIME("angry", scale_keys=[[0, 1.0], ["w7", 1.0], ["w8", 1.12], ["w9", 1.0], ["w10", 1.14], ["w11", 1.02]])], frames=[SL],
  do=[P("me", "hold_forward", 0.1, face="furious", keep=True), F("shadow", "shock", "w8")],
  fx=[dict(kind="fire", at=0.2, **{"from": "me"}, to=[0, SY + 3], z_to=4, color=ORANGE, dur=1.4, size=2.2, power=1.6, cast_pose="hold_forward"),
      dict(kind="aura", at="w7", **{"from": [0, SY]}, z=4.6, color=ORANGE, dur=1.6, size=3.2, sfx="whoosh")],
  life=[0, 0], sfx=[["whoosh", 0.2, 0.9], ["rise", "w8", 0.7]],
  shots=[sh("me", "close", "chest", 170, 0), spot(0, 7, "wide", "high", at="w2", az=0), prop("sl", "medium", "w7", az=0, h="chest", shake=["w8", "w12"])])
# 8 it burped; the moon shot out like a cannonball, straight up into the sky
b("It burped. And the moon shot out of its mouth like a cannonball, straight up into the sky.", set=GV, look="ct_dark",
  place={"me": [-2, 4, 180], "shadow": [3, 5, 180]}, props=PILES + [dict(BELLYMOON, hide="w4")], turkeys=[SLIME("angry")], frames=[SL],
  do=[F("me", "shock", "w1"), F("shadow", "shock", "w1"), dict(who="me", do="look", nod=-40, at="w13"), dict(who="shadow", do="look", nod=-40, at="w13")],
  fx=[dict(kind="aura", at="w1", **{"from": [0, SY]}, z=6, color="#5ef2a0", dur=1.0, size=3.0, sfx="whoosh"),
      dict(kind="bolt", at="w4", **{"from": [0, SY + 3]}, z=3, to=[0, SY + 3], z_to=45, color=MOON, dur=2.0, size=2.4, impact=False)],
  life=[0, 0], sfx=[["thud", "w1", 1.0], ["whoosh", "w4", 1.0]],
  shots=[prop("sl", "medium", 0, az=0, h="chest", shake=[0.1, 0.8]), spot(0, 6, "wide", "chest", at="w4", az=0, tilt=-18), sh("me", "close", "chest", 170, "w13")])
# 9 SLIME: my moon! my money! (it shrinks)
b("My moon! My money!", set=GV, look="ct_dark", place={"me": [-2, 4, 180], "shadow": [3, 5, 180]}, props=PILES,
  turkeys=[SLIME("angry", scale_keys=[[0, 1.0], [0.6, 0.7], [1.2, 0.4], [1.8, 0.2]])], frames=[SL],
  do=[F("me", "smug", 0.4), F("shadow", "joy", 0.6)], life=[0, 0], sfx=[["rise", 0.3, 0.6]],
  shots=[prop("sl", "medium", 0, az=0, h="chest")])
# 10 the moon rolled back into its place; the whole town fell asleep in the street
b("The moon rolled back into its place. And the whole town fell asleep, right in the street.", set=MC, look="ct_mystery",
  place={"kai": [-5, 0, 0], "mia": [-1.5, 1, 0], "theo": [2, 0, 0], "grandma": [5.5, 1.5, 0], "tess": [9, -1, 0]}, props=[SKYMOON],
  do=[dict(who=w, do="look", nod=-30, at=0.2) for w in FOLK] + [F(w, "happy", 0.2) for w in FOLK]
     + [dict(who=w, do="sleep", x=x, y=y, yaw=0, at="w%d" % (11 + i % 3)) for i, (w, x, y) in enumerate([("kai", -5, 0), ("mia", -1.5, 1), ("theo", 2, 0), ("grandma", 5.5, 1.5), ("tess", 9, -1)])],
  fx=[dict(kind="aura", at=0.1, **{"from": [0, -40]}, z=27.6, color=MOON, dur=2.4, size=3.0, sfx="sparkle")],
  life=[0, 0], sfx=[["sparkle", 0.1, 0.8]],
  shots=[prop("skymoon", "wide", 0, az=0, h="chest"), spot(1, 0.5, "wide", "high", at="w9", az=0)])
# 11 we gave the slime's money back to every buyer, $20 at a time
b("We gave the slime's money back to every buyer. Twenty dollars at a time.", set=MC, look="ct_dusk",
  place={"me": [-1.8, 2, -90], "mia": [1.8, 2, 90], "shadow": [-2.5, -5, -90], "theo": [2.5, -5, 90]},
  do=[dict(who="me", do="hold", item="money_bag", at=0), P("me", "hold_forward", "w3", keep=True, face="happy"),
      dict(who="shadow", do="hold", item="money_bag", at=0), P("shadow", "hold_forward", "w5", keep=True, face="happy"),
      F("mia", "joy", "w5"), P("mia", "both_arms_up", "w9", face="joy"), F("theo", "joy", "w9"), dict(who="theo", do="jump", at="w11")],
  signs=[SIGN("$20", over="mia", show="w9", color="#4ade80", size=0.8)], life=[2, 1], sfx=[["ding", "w9", 0.6]],
  shots=[sh("me", "medium", "chest", -30, 0), sh("mia", "close", "chest", 30, "w5"), sh("mia", "medium", "chest", 40, "w10")])
# 12 the next night, the stars were gone. who is stealing the sky?
b("But the next night, the stars were gone. Every single one. Who is stealing the sky? Comment below.", set=MC, look="ct_dark",
  place={"me": [-1.6, 4, 180], "shadow": [1.6, 4.5, 180]}, props=[SKYMOON],
  do=[dict(who="me", do="look", nod=-35, at="w3"), dict(who="shadow", do="look", nod=-35, at="w4"), F("me", "shock", "w6"), F("shadow", "worried", "w7"),
      F("me", "angry", "w12"), dict(who="me", do="look", nod=0, at="w11")],
  signs=[SIGN("NO STARS", pos=[0, -30, 20], show="w6", color=MOON, size=1.3), SIGN("WHO?", pos=[0, -30, 15], show="w12", color="#ffffff", size=1.2)],
  life=[1, 1], sfx=[["rise", "w6", 0.8], ["thud", "w12", 0.6]],
  shots=[sh("me", "close", "chest", 180, 0), spot(0, 6, "wide", "ground", at="w4", az=0, tilt=-24), sh("me", "close", "chest", 180, "w8"), sh("shadow", "close", "chest", 180, "w11"), sh("me", "xclose", "chest", 180, 5.4), spot(0, 4, "wide", "chest", at=6.9, az=0, orbit=10), sh("shadow", "close", "chest", 180, 8.4)])

json.dump(dict(cine=True, cast={"me": "criminal", "shadow": "criminal", "seller": "mayor", "kai": "kai", "mia": "mia", "theo": "theo", "grandma": "grandma", "tess": "tess"},
               beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
