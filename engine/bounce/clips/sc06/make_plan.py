import json
# SIDE CHARACTER ep6 (2026-12-15): the letter's map points up into the clouds; Ren flies us to a palace of clouds and
# gold where coins rain from the sky; in front of the throne, Ren's father in chains of coins (paid to stay away),
# grey broken wings; a golden dragon guard demands a million coins; my fire melts the chains into a river of gold,
# Ren's red light drives the dragon off; father and son hug. Mystery: the gold river flows to someone with an empty bag.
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
DWINGS = lambda **k: {**dict(id="dwings", at="dad", trail="dad", style="wings", scale=0.9, flap=0.3, flap_amp=4, flap_base=8), **k}
TOMB, PAL, MC = "ct_soultomb", "ct_cloudpalace", "ct_magiccity"
RED, ORANGE, GOLD, GREY = "#ff2a3a", "#ff7a1a", "#ffd23a", "#9aa0aa"
DY, DZ, DS = -44, 6.0, 1.4


def DRAG(mood="angry", **k):
    d = {"id": "drag_" + mood, "at": [0, DY, 0], "style": "golddragon:" + mood, "scale": DS, "z": DZ, "hover": 0.6,
         "pitch_keys": [[0, 0], [1.5, -6], [3.0, 3], [4.5, -5], [6.0, 2], [8, -4], [10, 2], [12, -3]]}
    d.update(k)
    return d


THRONE = dict(name="throne", pos=[0, -24, 6], size=[14, 8, 12])
DHEAD = dict(name="dhead", pos=[0, DY + 2, DZ + 9.5], size=[10, 9, 10])
DAD = [0, -16.5]
RAIN = lambda ts: [dict(kind="bolt", at=t, **{"from": [x, y]}, z=28, to=[x, y], z_to=0.3, color=GOLD, dur=0.9, size=0.5, impact=False)
                   for t, (x, y) in ts]
PILES = [dict(prop="gold_coin", pos=[x, y, 0.1]) for x, y in [(-9, -10), (-8, -11), (-10, -12), (9, -9), (10, -10), (8, -11), (-6, -3), (7, -2), (-12, -5), (12, -6)]]
CHAINS = [dict(kind="bolt", at=0, **{"from": "dad"}, to=[x, -24], z_to=7, color=GOLD, dur=5.5, size=0.25, aim=False, pose=False, impact=False) for x in (-5, 5)]

# 0 the letter; the map points into the clouds
b("The letter said: your father is still alive. And on the back was a map. It pointed up. Into the clouds.",
  set=TOMB, look="ct_dark", place={"ren": [0.4, 4, 180], "me": [-3.5, 3, 160]}, turkeys=[WINGS(flap=0.8, flap_amp=8)],
  do=[dict(who="ren", do="hold", item="map_paper", at=0), W("ren", [0.4, 1.5], 0), F("ren", "teary", 0), dict(who="ren", do="turn", yaw=0, at="w9"), F("ren", "shock", "w11"),
      dict(who="ren", do="look", nod=35, at="w16"), F("me", "shock", "w17")],
  fx=[dict(kind="aura", at=0, **{"from": "ren"}, color=GOLD, dur=1.2, size=1.0, sfx="sparkle"),
      dict(kind="bolt", at="w16", **{"from": "ren"}, to=[0, 2], z_to=40, color=GOLD, dur=1.2, size=0.6, aim=False, pose=False, impact=False)],
  signs=[SIGN("YOUR FATHER IS STILL ALIVE", over="ren", show=0, hide="w8", color=GOLD, size=0.55), SIGN("MAP", over="ren", show="w10", hide="w16", color=GOLD, size=0.7)],
  life=[0, 0], sfx=[["sparkle", 0, 0.6], ["rise", "w16", 0.8]],
  shots=[sh("ren", "close", "chest", 180, 0), sh("ren", "medium", "chest", 20, "w9"), sh("ren", "close", "chest", 0, "w13"), spot(0, 3, "wide", "high", at="w16", az=0, tilt=12)])
# 1 Ren flies us up through the storm to the cloud palace
b("Ren opened his wings and grabbed my hand. We flew up through the storm, to a palace made of clouds and gold.",
  set=PAL, look="ct_mystery", place={"ren": [2, 8, 180], "me": [-2.5, 8, 180]}, turkeys=[WINGS(flap=2.4, flap_amp=24)],
  do=[F("ren", "redeyes", 0), F("me", "shock", 0), dict(who="ren", do="fly", to=[2, -4], height=9, at=0.1, until="w14", land=True),
      dict(who="me", do="fly", to=[-2.5, -4], height=8, at=0.2, until="w14", land=True), F("me", "joy", "w15")],
  fx=[dict(kind="sparkle", at="w6", **{"from": [0, 0]}, z=12, color="#ffffff", dur=0.4, size=2.0, sfx="whoosh")],
  life=[0, 0], sfx=[["thud", "w6", 0.6], ["rise", "w13", 0.6]],
  shots=[sh("ren", "wide", "chest", 180, 0, follow=True), sh("me", "close", "chest", 170, "w6", follow=True, shake=["w6", "w8"]), spot(0, -14, "wide", "chest", at="w13", az=0, tilt=-8)])
# 2 coins fall like rain, piling into golden mountains
b("Coins were falling from the sky like rain. Piling into golden mountains on the floor.", set=PAL, look="ct_mystery",
  place={"ren": [2, -4, 180], "me": [-2.5, -4, 180]}, turkeys=[WINGS(flap=0.8, flap_amp=8)], props=PILES,
  do=[F("me", "shock", 0), dict(who="me", do="look", nod=35, at=0.2), P("me", "hold_forward", "w4", face="joy"), F("ren", "sus", "w4")],
  fx=RAIN([(0.1, (-9, -10)), (0.4, (9, -9)), (0.7, (-6, -3)), (1.0, (7, -2)), (1.3, (-12, -5)), (1.6, (12, -6)), (1.9, (-8, -11)), (2.2, (10, -10)), (2.5, (-1, -7))]),
  life=[0, 0], sfx=[["sparkle", 0.1, 0.7], ["ding", 0.4, 0.4], ["ding", 1.0, 0.4], ["ding", 1.6, 0.4]],
  shots=[spot(0, -6, "wide", "high", az=0), sh("me", "close", "chest", 180, "w4"), sh("ren", "close", "chest", 180, "w10"), spot(0, -8, "wide", "chest", at="w7", az=0, orbit=12)])
# 3 a man in golden chains, grey broken wings
b("And in front of the throne stood a man in golden chains. He had wings, just like Ren. But grey. And broken.", set=PAL, look="ct_dark",
  place={"dad": DAD + [0], "ren": [2, -6, 180], "me": [-1.5, -5, 180]}, turkeys=[DWINGS(), WINGS(flap=0.8, flap_amp=8)], frames=[THRONE], props=PILES,
  do=[F("dad", "sad", 0), P("dad", "rest", 0.3, face="sad"), F("ren", "shock", "w11"), F("me", "worried", "w16")], fx=CHAINS,
  life=[0, 0], sfx=[["thud", "w6", 0.5], ["rise", "w11", 0.6]],
  shots=[prop("throne", "wide", 0, az=0, h="chest"), sh("dad", "medium", "chest", 0, "w5"), sh("dad", "close", "chest", 20, "w11"), sh("ren", "close", "chest", 180, "w16")])
# 4 Dad: Ren? is that really you?
b("Ren? Is that really you?", set=PAL, look="ct_dark", place={"dad": [1.8, -13, 90], "ren": [-1.8, -13, -90], "me": [-6, -9, 150]},
  turkeys=[DWINGS(), WINGS(flap=0.8, flap_amp=8)], fx=CHAINS,
  do=[T("dad", "ren", "teary", "shock"), dict(who="dad", do="look", nod=-10, at="w2")], life=[0, 0],
  shots=[sh("dad", "close", "chest", 30, 0)])
# 5 Ren: Dad?
b("Dad?", set=PAL, look="ct_dark", place={"dad": [1.8, -13, 90], "ren": [-1.8, -13, -90], "me": [-6, -9, 150]},
  turkeys=[DWINGS(), WINGS(flap=0.8, flap_amp=8)], fx=CHAINS, do=[T("ren", "dad", "teary", "teary")], life=[0, 0],
  shots=[sh("ren", "close", "chest", -30, 0)])
# 6 the chains were coins paid to keep him away
b("The chains weren't gold. They were coins. Every coin someone had paid him to stay away from his son.", set=PAL, look="ct_dark",
  place={"dad": [1.8, -13, 90], "ren": [-1.8, -13, -90], "me": [-6, -9, 150]}, turkeys=[DWINGS(), WINGS(flap=0.8, flap_amp=8)], fx=CHAINS,
  do=[F("me", "sus", 0), F("me", "angry", "w12"), F("dad", "sad", 0), F("ren", "teary", "w12")],
  signs=[SIGN("$$$", pos=[-3, -20, 7], show="w5", color=GOLD, size=0.8), SIGN("$$$", pos=[3, -20, 7], show="w6", color=GOLD, size=0.8),
         SIGN("STAY AWAY", pos=[0, -16.5, 8.2], show="w12", color=RED, size=0.6)],
  life=[0, 0], sfx=[["ding", "w5", 0.5], ["ding", "w6", 0.5], ["thud", "w12", 0.6]],
  shots=[sh("dad", "medium", "chest", 30, 0, orbit=10), sh("me", "close", "chest", 150, "w9"), sh("ren", "close", "chest", -30, "w15")])
# 7 the clouds roared; a golden dragon, the palace guard
b("Then the clouds roared. A golden dragon. The palace guard.", set=PAL, look="ct_dark",
  place={"dad": DAD + [0], "ren": [0.5, -12.5, 180], "me": [-3.5, -10, 160]},
  turkeys=[DWINGS(), WINGS(flap=1.6, flap_amp=16), DRAG(z_keys=[[0, -20], ["w4", DZ]])], frames=[DHEAD], fx=CHAINS,
  do=[F("me", "terror", 0.3), F("ren", "terror", 0.4), F("dad", "terror", 0.5), dict(who="me", do="backwards", dist=2, at="w2")],
  life=[0, 0], sfx=[["rise", 0, 1.0], ["thud", "w4", 0.9]],
  shots=[spot(0, -14, "wide", "chest", az=0, tilt=-14, shake=[0, 1.2]), prop("dhead", "medium", "w5", az=0, h="ground", crash=True)])
# 8 pay a million coins or he stays forever
b("Pay one million coins, it roared, or he stays here forever.", set=PAL, look="ct_dark",
  place={"dad": DAD + [0], "ren": [0.5, -12.5, 180], "me": [-3.5, -10, 160]},
  turkeys=[DWINGS(), WINGS(flap=1.2, flap_amp=12), DRAG(pitch_keys=[[0, 0], ["w1", -12], ["w5", 4], ["w8", -10]])], frames=[DHEAD], fx=CHAINS,
  do=[F("me", "shock", 0), F("ren", "terror", 0)],
  signs=[SIGN("1,000,000", pos=[0, DY + 1, DZ + 18], show="w1", color=GOLD, size=1.4)], life=[0, 0], sfx=[["thud", 0, 0.7], ["ding", "w1", 0.6]],
  shots=[prop("dhead", "medium", 0, az=0, h="ground"), sh("me", "close", "chest", 160, "w6")])
# 9 me: no million coins, but fire
b("I don't have a million coins. But I have fire.", set=PAL, look="ct_dark", place={"dad": DAD + [0], "ren": [0.5, -12.5, 180], "me": [-3.5, -10, 160]},
  turkeys=[DWINGS(), WINGS(flap=1.2, flap_amp=12), DRAG()], fx=CHAINS + [dict(kind="aura", at="w6", **{"from": "me"}, color=ORANGE, dur=1.4, size=1.0, sfx="whoosh")],
  do=[T("me", None, "smug"), P("me", "hold_forward", "w6", face="furious", keep=True)], life=[0, 0],
  shots=[sh("me", "close", "chest", 160, 0), sh("me", "medium", "chest", 130, "w6")])
# 10a I melted the chains into a river of gold
b("I lit my hands and melted the chains into a river of gold.", set=PAL, look="ct_dark",
  place={"dad": DAD + [0], "ren": [0.5, -12.5, 180], "me": [-3.5, -10, 160]}, turkeys=[DWINGS(), WINGS(flap=1.2, flap_amp=12), DRAG()],
  do=[P("me", "hold_forward", 0, face="furious", keep=True), F("dad", "shock", "w6"), P("dad", "both_arms_up", "w9", face="joy")],
  fx=[dict(kind="bolt", at=0, **{"from": "dad"}, to=[x, -24], z_to=7, color=GOLD, dur=1.8, size=0.25, aim=False, pose=False, impact=False) for x in (-5, 5)]
     + [dict(kind="fire", at=0.2, **{"from": "me"}, to=list(DAD), z_to=3, color=ORANGE, dur=1.4, size=1.6, power=1.4, cast_pose="hold_forward"),
        dict(kind="bolt", at="w8", **{"from": list(DAD)}, z=0.5, to=[6, 10], z_to=0.2, color=GOLD, dur=1.6, size=1.2, impact=False)],
  life=[0, 0], sfx=[["rise", 0.2, 0.9], ["sparkle", "w8", 0.8]],
  shots=[sh("me", "medium", "chest", 160, 0, fx=True), spot(0, -16.5, "medium", "chest", at="w5", az=0), spot(2, -12, "wide", "chest", at="w8", az=0)])
# 10b the dragon dived; Ren flew at it with red light from both hands
b("The dragon dived at us. And Ren flew straight at it, with red light from both hands.", set=PAL, look="ct_dark",
  place={"dad": DAD + [0], "ren": [0.5, -12.5, 180], "me": [-3.5, -10, 160]},
  turkeys=[DWINGS(flap=0.6, flap_amp=8), WINGS(flap=2.4, flap_amp=24), DRAG(pitch_keys=[[0, 0], [0.5, 14], ["w5", 6], ["w10", -10]], z_keys=[[0, DZ], ["w4", DZ - 2]])],
  frames=[DHEAD],
  do=[F("me", "terror", 0), dict(who="ren", do="fly", to=[0.5, -20], height=12, at="w5", until="end", land=False), P("ren", "both_arms_up", "w9", face="redeyes", keep=True)],
  fx=[dict(kind="bolt", at="w11", **{"from": "ren"}, to=[0, DY + 1], z_to=DZ + 12, color=RED, dur=1.4, size=2.2)],
  life=[0, 0], sfx=[["rise", 0, 0.9], ["whoosh", "w5", 0.8], ["thud", "w12", 1.0]],
  shots=[prop("dhead", "medium", 0, az=0, h="ground", crash=True), spot(0, -8, "wide", "chest", at="w5", az=0, tilt=-10), sh("ren", "medium", "chest", 160, "w10", fx=True)])
# 11 the dragon fell back into the clouds
b("The dragon fell back into the clouds. And it didn't come back.", set=PAL, look="ct_mystery",
  place={"dad": DAD + [0], "me": [-3.5, -10, 160]}, turkeys=[DWINGS(), DRAG(z_keys=[[0, DZ], ["w5", -30]], pitch_keys=[[0, 0], ["w5", 25]])],
  do=[F("me", "shock", 0), F("me", "joy", "w8"), F("dad", "shock", 0)],
  fx=[dict(kind="aura", at=0.2, **{"from": [0, DY]}, z=DZ + 10, color=RED, dur=1.4, size=3.0, sfx="whoosh")],
  life=[0, 0], sfx=[["thud", "w5", 0.9]],
  shots=[spot(0, -14, "wide", "chest", az=0, tilt=-12), sh("me", "close", "chest", 160, "w8")])
# 12 Dad: I'm sorry, son, they paid me to forget you
b("I'm sorry, son. They paid me to forget you.", set=PAL, look="ct_dusk", place={"dad": [1.8, -12, 90], "ren": [-1.8, -12, -90]},
  turkeys=[DWINGS(), WINGS(flap=0.8, flap_amp=8)],
  do=[T("dad", "ren", "teary", "teary"), dict(who="dad", do="look", nod=-20, at="w3")], life=[0, 0],
  shots=[sh("dad", "close", "chest", 30, 0), sh("ren", "close", "chest", -30, "w4")])
# 13 Ren: I never forgot you
b("I never forgot you.", set=PAL, look="ct_dusk", place={"dad": [1.8, -12, 90], "ren": [-1.8, -12, -90]}, turkeys=[DWINGS(), WINGS(flap=0.8, flap_amp=8)],
  do=[T("ren", "dad", "teary", "teary")], life=[0, 0],
  shots=[sh("ren", "close", "chest", -30, 0)])
# 14 Ren hugs his father; I look away
b("Ren hugged his father for the first time in his life. And I looked away. That's what side characters do.", set=PAL, look="ct_dusk",
  place={"dad": [1.1, -12, 90], "ren": [-1.1, -12, -90], "me": [-6, -7, 120]}, turkeys=[DWINGS(), WINGS(flap=0.6, flap_amp=6)],
  do=[dict(who="ren", do="hug", to="dad", at=0.2, until="end"), F("ren", "teary", 0), F("dad", "teary", 0), F("me", "happy", "w8"),
      dict(who="me", do="turn", yaw=-30, at="w11"), F("me", "smug", "w14")],
  fx=[dict(kind="aura", at="w2", **{"from": "ren"}, color=GOLD, dur=2.0, size=1.2, sfx="sparkle")],
  life=[0, 0],
  shots=[spot(0, -12, "medium", "chest", az=0, orbit=12), sh("me", "close", "chest", 120, "w9"), sh("me", "close", "chest", -30, "w14")])
# 15 the river of gold flows down into the city; someone waits with an empty bag
b("But the river of gold kept flowing. Down from the clouds, straight into the city. And at the bottom, someone was waiting with an empty bag. Who is collecting the gold? Comment below.",
  set=MC, look="ct_dark", place={"col": [0, -4, 0], "me": [5, 6, 200]},
  do=[dict(who="col", do="hold", item="money_bag", at=0), F("col", "smug", 0), P("col", "hold_forward", "w14", face="smug", keep=True), F("me", "shock", "w18")],
  fx=[dict(kind="bolt", at=0.2, **{"from": [0, -10]}, z=40, to=[0, -4], z_to=2, color=GOLD, dur=2.4, size=1.2, impact=False),
      dict(kind="bolt", at="w8", **{"from": [0, -10]}, z=40, to=[0, -4], z_to=2, color=GOLD, dur=2.4, size=1.2, impact=False),
      dict(kind="aura", at="w14", **{"from": "col"}, color=RED, dur=1.4, size=1.0)],
  signs=[SIGN("?", over="col", show="w18", color=RED, size=1.2)],
  life=[0, 0], sfx=[["rise", 0.2, 0.8], ["thud", "w14", 0.6]],
  shots=[spot(0, -4, "wide", "chest", az=0, tilt=-14), spot(0, -4, "wide", "high", at="w5", az=0), sh("col", "medium", "chest", 0, "w12"), sh("col", "close", "chest", 0, "w15"), sh("me", "close", "chest", 200, "w20"), sh("col", "close", "chest", 0, "w26")])

json.dump(dict(cine=True, cast={"me": "criminal", "ren": "milo", "dad": "dad", "col": "mayor"}, beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
