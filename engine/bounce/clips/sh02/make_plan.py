import json
# Standalone sequel "The Sun Didn't Rise" (2026-12-16), follows 071 Shadow Does Your Job. The sun doesn't rise; shops sell
# sunlight at $10 a minute. The shadow points to a ladder of clouds; a palace above the sky: the sun locked in a gold cage,
# guarded by the golden dragon (sold to whoever pays most; the Shadow Banker paid everything). The criminal and his shadow
# throw their whole mountain of paychecks at its feet; the dragon opens the cage, the sun returns. Mystery: the moon is missing.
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
MC, PAL = "ct_magiccity", "ct_cloudpalace"
RED, GOLD, SUN, PURPLE = "#ff3b2f", "#ffd23a", "#ffb02e", "#9a5bff"
DX, DY, DZ, DS = 4, -40, 6.0, 1.4
def DRAG(mood="angry", **k):
    d = {"id": "drag_" + mood, "at": [DX, DY, 0], "style": "golddragon:" + mood, "scale": DS, "z": DZ, "hover": 0.6,
         "pitch_keys": [[0, 0], [1.5, -6], [3.0, 3], [4.5, -5], [6.0, 2], [8, -4], [10, 2], [12, -3]]}
    d.update(k)
    return d
DHEAD = dict(name="dhead", pos=[DX, DY + 2, DZ + 9.5], size=[10, 9, 10])
# the caged sun: a glowing orb (one aura) inside gold bars (plain boxes, cheap to render)
SX, SY, SZ = -5, -24, 5.5
CAGE = dict(name="cage", pos=[SX, SY, 5.0], size=[5, 5, 7])
import math
BARS = [dict(pos=[SX + 2.2 * math.cos(i * math.pi / 4), SY + 2.2 * math.sin(i * math.pi / 4), 1.5], size=[0.25, 0.25, 7.5], color="#e0a419")
        for i in range(8)] + [dict(pos=[SX, SY, 9.0], size=[5, 5, 0.3], color="#e0a419"), dict(prop="sun_orb", name="sun", pos=[SX, SY, 4.6])]
def SUNORB(dur, at=0, size=1.4): return dict(kind="sparkle", at=at, **{"from": [SX, SY]}, z=SZ, color=SUN, dur=0.8, size=size)
SHOPSIGN = SIGN("SUNLIGHT $10/MIN", pos=[-6, -16.4, 9.5], color=SUN, size=0.8)
MONEY = [dict(prop="money_bag", pos=[x, y, 0.75]) for x, y in [(-1, -15), (0.5, -15.5), (2, -15), (-0.2, -16.5), (1.4, -16.8)]]
PILE = dict(prop="gold_pile", pos=[0.5, -17, 0])

# 0 hook: the sun didn't rise
b("The next morning, the sun didn't rise. The whole town stood in the street, waiting in the dark.", set=MC, look="ct_dark",
  place={"me": [-2.5, 6, 180], "shadow": [2.5, 6, 180], "kai": [-7, 3, 160], "mia": [7, 3, -160], "theo": [-4, 10, 180], "grandma": [5, 10, 180]},
  do=[F("shadow", "redeyes", 0), dict(who="me", do="look", nod=30, at=0.3), F("me", "worried", "w5"), dict(who="kai", do="look", nod=30, at=0.5),
      dict(who="mia", do="look", nod=30, at=0.7), F("mia", "worried", "w8"), P("theo", "hands_on_head", "w10", face="shock"), F("grandma", "sad", "w14")],
  signs=[SIGN("12:00 PM", pos=[0, -16.4, 10], color="#ffffff", size=0.9)], life=[2, 1], sfx=[["rise", 0, 0.6], ["thud", "w5", 0.5]],
  shots=[spot(0, 4, "wide", "ground", az=180, tilt=14), sh("me", "close", "chest", 180, "w5"), spot(0, 2, "wide", "chest", at="w10", az=180, orbit=10)])
# 1 clocks said noon, sky said midnight; shops sell sunlight $10 a minute
b("The clocks said noon. The sky said midnight. And the shops started selling sunlight. Ten dollars a minute.", set=MC, look="ct_dark",
  place={"me": [-2.5, 6, 180], "banker": [-6, -12, 0], "kai": [-1, -5, 180], "mia": [-8, -5, 160]},
  do=[F("me", "sus", 0), F("banker", "smug", 0), P("banker", "hips", "w8", face="joy"), W("kai", [-2, -11], "w8"), W("mia", [-10, -11], "w9"),
      dict(who="kai", do="hold", item="money_bag", at="w8"), F("me", "angry", "w14")],
  fx=[dict(kind="aura", at="w8", **{"from": [-6, -12]}, z=3, color=SUN, dur=2.5, size=0.9)],
  signs=[SIGN("12:00 PM", pos=[0, -16.4, 10], hide="w4", color="#ffffff", size=0.9), SHOPSIGN | {"show": "w8"},
         SIGN("$10", pos=[-6, -12, 7.5], show="w15", color="#4ade80", size=0.8)],
  life=[2, 1], sfx=[["ding", "w8", 0.6], ["ding", "w15", 0.7]],
  shots=[sh("me", "close", "chest", 180, 0), spot(-6, -9, "medium", "chest", at="w7", az=0), sh("banker", "close", "chest", 0, "w14")])
# 2 my shadow pointed up at a ladder of clouds
b("Then my shadow pointed up. Way up. At a ladder of clouds nobody had ever seen before.", set=MC, look="ct_dark",
  place={"me": [-2.5, 6, 180], "shadow": [2.5, 6, 180]},
  do=[F("shadow", "redeyes", 0), P("shadow", "point", 0.3, face="redeyes", keep=True), dict(who="shadow", do="look", nod=35, at=0.3), dict(who="me", do="look", nod=35, at="w4"), F("me", "shock", "w9")],
  fx=[dict(kind="bolt", at="w5", **{"from": [2.5, 3]}, z=1, to=[3, -6], z_to=40, color="#dfe9ff", dur=2.5, size=1.2, aim=False, pose=False, impact=False),
      dict(kind="sparkle", at="w9", **{"from": [3, -4]}, z=14, color="#ffffff", dur=1.5, size=2.0)],
  life=[0, 0], sfx=[["whoosh", "w5", 0.6], ["sparkle", "w9", 0.6]],
  shots=[sh("shadow", "close", "chest", 180, 0), spot(1, 4, "wide", "ground", at="w4", az=180, tilt=20), sh("me", "close", "chest", 180, "w12")])
# 3 we climbed all night to a palace above the sky
b("We climbed all night, to a palace above the sky.", set=PAL, look="ct_mystery",
  place={"me": [-1.8, 10, 180], "shadow": [1.8, 10, 180]},
  do=[F("shadow", "redeyes", 0), W("me", [-1.8, 4], 0.1), W("shadow", [1.8, 4], 0.2), F("me", "shock", "w7")],
  life=[0, 0], sfx=[["rise", "w6", 0.7]],
  shots=[sh("me", "medium", "chest", 160, 0, follow=True), spot(0, 6, "wide", "chest", at="w6", az=180, tilt=10)])
# 4 the sun locked in a cage of gold, guarded by a dragon
b("And there it was. The sun. Locked in a cage of gold, and guarded by a dragon.", set=PAL, look="ct_mystery",
  place={"me": [-1.8, 4, 180], "shadow": [1.8, 4, 180]}, props=BARS, frames=[CAGE, DHEAD],
  turkeys=[DRAG(z_keys=[[0, -20], ["w13", -20], ["w15", DZ]])],
  do=[F("shadow", "redeyes", 0), F("me", "shock", "w3"), F("me", "terror", "w15"), F("shadow", "terror", "w15")],
  fx=[SUNORB(6.0)], life=[0, 0], sfx=[["sparkle", "w4", 0.7], ["rise", "w13", 0.9], ["thud", "w15", 0.8]],
  shots=[sh("me", "close", "chest", 180, 0), prop("cage", "medium", "w4", az=0, h="chest", orbit=12), prop("dhead", "medium", "w14", az=0, h="chest", crash=True)])
# 5 DRAGON: whoever pays the most owns the sun; the Shadow Banker paid everything
b("Whoever pays the most owns the sun. Today, the Shadow Banker paid everything he had.", set=PAL, look="ct_dark",
  place={"me": [-2.5, 2, 180], "shadow": [2.5, 2, 180]}, props=BARS, frames=[CAGE, DHEAD],
  turkeys=[DRAG(pitch_keys=[[0, 0], ["w2", -10], ["w6", 4], ["w10", -8]])],
  do=[F("shadow", "redeyes", 0), F("me", "worried", 0), F("me", "angry", "w12")],
  fx=[SUNORB(6.0)], signs=[SIGN("SOLD", pos=[SX, SY, 10.5], show="w9", color=RED, size=0.9)], life=[0, 0], sfx=[["thud", "w9", 0.6]],
  shots=[prop("dhead", "close", 0, az=0, h="chest"), prop("dhead", "medium", "w5", az=15, h="chest"), prop("cage", "medium", "w8", az=10, h="chest"), sh("me", "close", "chest", 180, "w12")])
# 6 ME: then I'll pay more
b("Then I'll pay more.", set=PAL, look="ct_dark", place={"me": [-2.5, 2, 180], "shadow": [2.5, 2, 180]}, props=BARS, turkeys=[DRAG()],
  do=[F("shadow", "redeyes", 0), F("me", "angry", 0), P("me", "flex_r", 0.2, face="angry")], fx=[SUNORB(2.0)], life=[0, 0],
  shots=[sh("me", "close", "chest", 180, 0, handheld=True)])
# 7 DRAGON: with what? you have nothing
b("With what? You have nothing.", set=PAL, look="ct_dark", place={"me": [-2.5, 2, 180], "shadow": [2.5, 2, 180]}, props=BARS, frames=[DHEAD],
  turkeys=[DRAG(pitch_keys=[[0, 0], ["w1", 12], ["w4", -6]])], do=[F("shadow", "redeyes", 0), F("me", "worried", "w3")],
  fx=[SUNORB(3.0)], life=[0, 0], sfx=[["boing", "w4", 0.4]],
  shots=[prop("dhead", "close", 0, az=-10, h="chest"), sh("me", "close", "chest", 180, "w3")])
# 8 but my shadow had something: every paycheck we split
b("But my shadow had something. Every paycheck we split last night.", set=PAL, look="ct_dark",
  place={"me": [-2.5, 2, 180], "shadow": [2.5, 2, 180]}, props=BARS, turkeys=[DRAG()],
  do=[F("shadow", "redeyes", 0), dict(who="shadow", do="hold", item="money_bag", at="w2"), P("shadow", "hold_forward", "w3", face="redeyes", keep=True),
      F("me", "shock", "w3"), F("me", "joy", "w8")],
  fx=[SUNORB(4.0)], signs=[SIGN("$$$", over="shadow", show="w5", color="#4ade80", size=0.8)], life=[0, 0], sfx=[["ding", "w5", 0.6]],
  shots=[sh("shadow", "close", "chest", 180, 0), sh("me", "close", "chest", 180, "w8")])
# 9 we threw the whole mountain of money at its feet
b("We threw the whole mountain of money at its feet.", set=PAL, look="ct_dark",
  place={"me": [-2.5, 2, 180], "shadow": [2.5, 2, 180]}, props=BARS + [d | {"show": "w2"} for d in MONEY] + [PILE | {"show": "w5"}], turkeys=[DRAG()],
  do=[F("shadow", "redeyes", 0), P("me", "hold_forward", 0.1, face="angry"), P("shadow", "hold_forward", 0.2, face="redeyes")],
  fx=[dict(kind="bolt", at=t, **{"from": [x, 2]}, z=2, to=[0.5, -16], z_to=1, color=GOLD, dur=0.6, size=0.7, aim=False, pose=False, impact=False)
      for t, x in [(0.2, -2.5), (0.5, 2.5), (0.9, -2.5), (1.3, 2.5)]] + [SUNORB(3.5)],
  life=[0, 0], sfx=[["thud", 0.4, 0.6], ["thud", 0.9, 0.6], ["thud", "w5", 0.9]],
  shots=[spot(0, 0, "medium", "chest", az=180, tilt=6), spot(0.5, -16, "medium", "high", at="w5", az=0)])
# 10 the dragon counted every coin, then opened the cage
b("The dragon counted every single coin. Then it opened the cage.", set=PAL, look="ct_dark",
  place={"me": [-2.5, 2, 180], "shadow": [2.5, 2, 180]}, props=BARS[:8] + [BARS[8] | {"hide": "w8"}, BARS[9]] + MONEY + [PILE], frames=[CAGE, DHEAD],
  turkeys=[DRAG(pitch_keys=[[0, 0], [0.4, 14], [1.2, 18], [2.0, 12], ["w8", -8]])],
  do=[F("shadow", "redeyes", 0), F("me", "worried", 0), F("me", "joy", "w9")],
  fx=[SUNORB(4.0), dict(kind="sparkle", at="w8", **{"from": [SX, SY]}, z=9, color=GOLD, dur=1.0, size=1.6)],
  signs=[SIGN("1, 2, 3...", pos=[0.5, -17, 6], show=0.5, hide="w6", color=GOLD, size=0.7)], life=[0, 0], sfx=[["ding", 0.5, 0.4], ["ding", 1.2, 0.4], ["thud", "w8", 0.8]],
  shots=[prop("dhead", "close", 0, az=0, h="chest"), prop("cage", "medium", "w7", az=0, h="chest", crash=True)])
# 11 the sun rolled out and fell back into the sky: morning
b("The sun rolled out of the palace, and fell back into the sky. Morning, finally.", set=MC, look="ct_weird",
  place={"me": [-2.5, 6, 180], "shadow": [2.5, 6, 180], "kai": [-7, 3, 160], "mia": [7, 3, -160]},
  do=[F("shadow", "redeyes", 0), dict(who="me", do="look", nod=30, at=0.2), F("me", "joy", "w10"), P("me", "both_arms_up", "w11", face="joy"),
      P("kai", "both_arms_up", "w11", face="joy"), P("mia", "both_arms_up", "w12", face="joy")],
  fx=[dict(kind="bolt", at=0.2, **{"from": [0, -20]}, z=40, to=[0, -26], z_to=24, color=SUN, dur=1.6, size=2.0, aim=False, pose=False, impact=False),
      dict(kind="aura", at="w10", **{"from": [0, -26]}, z=24, color=SUN, dur=2.0, size=2.0, sfx="whoosh")],
  life=[2, 1], sfx=[["rise", 0.2, 0.8], ["sparkle", "w10", 0.8]],
  shots=[spot(-1.5, 9, "wide", "ground", az=180, tilt=16), sh("me", "close", "chest", 180, "w10")])
# 12 the town cheered; every sunlight shop went broke
b("The whole town cheered. And every sunlight shop went broke in one minute.", set=MC, look="ct_weird",
  place={"me": [-2.5, 6, 180], "shadow": [2.5, 6, 180], "kai": [-4, -6, 180], "mia": [-11, -2, 160], "banker": [-6, -12, 0], "theo": [4, 9, 180]},
  do=[F("shadow", "redeyes", 0), P("kai", "both_arms_up", 0, face="joy"), P("mia", "both_arms_up", 0.2, face="joy"), P("theo", "both_arms_up", 0.3, face="joy"),
      F("banker", "shock", "w6"), P("banker", "hands_on_head", "w10", face="teary"), F("me", "smug", "w10")],
  signs=[SHOPSIGN, SIGN("CLOSED", pos=[-6, -16.4, 8], show="w11", color=RED, size=0.9)], life=[3, 1], sfx=[["ding", 0.2, 0.6], ["thud", "w11", 0.7]],
  shots=[spot(-1.5, 9, "wide", "chest", az=180, orbit=10), sh("banker", "close", "chest", 0, "w8"), sh("me", "close", "chest", 180, "w12")])
# 13 mystery: that night the moon was missing too
b("But that night, the moon was missing too. Who took the moon? Comment below.", set=MC, look="ct_dark",
  place={"me": [-2.5, 6, 180], "shadow": [2.5, 6, 180]},
  do=[F("shadow", "redeyes", 0), dict(who="me", do="look", nod=30, at=0.3), F("me", "shock", "w7"), F("shadow", "terror", "w7"), F("me", "angry", "w11")],
  signs=[SIGN("NO MOON?", pos=[0, -20, 16], show="w5", color=PURPLE, size=1.0)], life=[0, 0], sfx=[["rise", "w5", 0.8], ["thud", "w11", 0.6]],
  shots=[sh("me", "close", "chest", 180, 0), spot(0, 4, "wide", "ground", at="w5", az=180, tilt=14), sh("me", "close", "chest", 180, "w11"),
         sh("shadow", "medium", "chest", 180, 4.4), sh("me", "medium", "chest", 160, 5.4)])

json.dump(dict(cine=True, cast={"me": "criminal", "shadow": "criminal", "banker": "mayor", "kai": "kai", "mia": "mia", "theo": "theo", "grandma": "grandma"},
               beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
