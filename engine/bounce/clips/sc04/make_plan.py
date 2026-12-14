import json
# SIDE CHARACTER ep4 (2026-12-14): Soul's glowing footprints lead out of Aurelis to a hidden gold cave. The biggest
# gold pile stands up: a Shadow King wearing the gold as armor ("Soul sealed me... his heirs come to feed me").
# Fire wall + Ren's red light together crack the armor; coins rain down; a stone door with Soul's and Ren's names.
B = []
def b(text, **k): B.append(dict(text=text, **k))
def sh(on=None, size="medium", h="chest", az=0, at=0, **k):
    d = dict(size=size, height=h, az=az, at=at, world_az=True, **k)
    if on is not None: d["on"] = on
    return d
def spot(x, y, size="wide", h="ground", at=0, **k): return dict(on=dict(x=x, y=y), size=size, height=h, at=at, **k)
def prop(name, size, at=0, az=0, h="chest", **k): return dict(on="prop:" + name, size=size, height=h, at=at, az=az, world_az=True, **k)
F = lambda who, face, at=0: dict(who=who, do="face", face=face, at=at)
P = lambda who, pose, at=0, face=None, **k: dict(who=who, do="pose", pose=pose, at=at, **({"face": face} if face else {}), **k)
T = lambda who, to, face, lf=None, at=0, **k: dict(who=who, do="talk", to=to, at=at, face=face, **({"listen_face": lf} if lf else {}), **k)
W = lambda who, to, at=0, **k: dict(who=who, do="walk", to=to, at=at, **k)
SIGN = lambda text, over=None, pos=None, show=0, hide=None, color="#facc15", size=0.9: dict(text=text, show=show, size=size, color=color,
        **({"over": over} if over else {"pos": pos}), **({"hide": hide} if hide else {}))
WINGS = lambda show="w0", **k: {**dict(id="wings", at="ren", trail="ren", style="wings", scale=1.0, show=show, flap=1.1, flap_amp=12, flap_base=26), **k}
AR, GV = "ct_arcane_empty", "ct_goldvault_free"
RED, ORANGE, GOLD = "#ff2a3a", "#ff7a1a", "#ffd23a"
KY, KZ = -22, 2.0
KING = lambda **k: dict({"id": "king", "at": [0, KY, 0], "style": "shadowking", "scale": 2.0, "z": KZ, "hover": 0.25, "flap": 0.6}, **k)
KHEAD = dict(name="khead", pos=[0, KY, 33], size=[10, 8, 10])
KFR = dict(name="kfr", pos=[0, KY, 18], size=[20, 10, 36])
MOUNT = dict(name="mount", pos=[0, -26, 6], size=[30, 20, 12])
DOOR = dict(name="door", pos=[0, -9, 2.8], size=[4.5, 1, 6])

# 0 following Soul's footprints out of the city, into a cave nobody mapped
b("We followed Soul's glowing footprints all night. Out of the city, and down into a cave nobody had ever put on a map.", set=AR, look="ct_dark",
  place={"me": [-2.6, 6, 180], "ren": [2.6, 6.5, 180]}, turkeys=[WINGS(flap=0.8, flap_amp=8)],
  do=[W("me", [-2.6, -4], 0.3), W("ren", [2.8, -3.5], 0.5), F("me", "sus", 0), F("ren", "worried", 0)],
  life=[0, 0], sfx=[["whoosh", 0, 0.4]],
  shots=[spot(0, 0, "wide", "chest", az=0, orbit=20), sh("ren", "close", "chest", 180, "w9", still=True), spot(0, -6, "wide", "ground", at="w14", az=0)])
# 1 the whole cave was gold
b("The whole cave was gold. Mountains of coins, taller than the academy.", set=GV, look="ct_dark",
  place={"me": [-2, 6, 180], "ren": [2, 6.5, 180]}, turkeys=[WINGS(flap=0.8, flap_amp=8)], frames=[MOUNT],
  do=[F("me", "shock", 0), F("ren", "shock", 0), dict(who="me", do="look", nod=-20, at="w5"), dict(who="ren", do="look", nod=-25, at="w6")],
  life=[0, 0], sfx=[["sparkle", 0.2, 0.7]],
  shots=[prop("mount", "wide", 0, az=0, h="chest", orbit=24), sh("me", "close", "chest", 180, "w6")])
# 2 Ren: who leaves this much money in a hole
b("Who leaves this much money in a hole?", set=GV, look="ct_dark", place={"ren": [1.8, 5, 90], "me": [-1.8, 5, -90]},
  turkeys=[WINGS(flap=0.8, flap_amp=8)], do=[T("ren", "me", "shock", "joy")], life=[0, 0],
  shots=[sh("ren", "close", "chest", 130, 0), spot(0, 5, "medium", "chest", at="w5", az=0)])
# 3 the footprints climb the pile and stop; the pile stands up: a Shadow King in gold armor
b("The footprints climbed the biggest pile, and stopped. Then the pile stood up. It wasn't just gold. It was a Shadow King, wearing the gold like armor.",
  set=GV, look="ct_dark", place={"me": [-2, 6, 180], "ren": [2, 6.5, 180]}, frames=[MOUNT, KHEAD, KFR],
  turkeys=[WINGS(flap=1.6, flap_amp=18), KING(show="w8", z_keys=[["w8", -34], ["w12", KZ]])],
  do=[F("me", "sus", 0), F("ren", "sus", 0), F("me", "terror", "w9"), F("ren", "terror", "w9"), P("ren", "hands_on_head", "w10", face="terror"),
      dict(who="me", do="look", nod=-35, at="w12")],
  fx=[dict(kind="aura", at="w8", **{"from": [0, -26]}, z=12, color=GOLD, dur=1.2, size=1.6, sfx="whoosh")],
  life=[0, 0], sfx=[["rise", "w8", 0.9], ["thud", "w12", 1.0]],
  shots=[prop("mount", "medium", 0, az=0, h="chest", still=True), spot(0, 4, "wide", "ground", at="w8", az=0, shake=["w8", "w13"]),
         sh("ren", "close", "chest", 180, "w13"), prop("khead", "medium", "w19", az=0, h="ground", crash=True)])
# 4 the Shadow King speaks
b("Soul sealed me here for a thousand years. Now his heirs come to feed me.", set=GV, look="ct_dark",
  place={"me": [-2, 6, 180], "ren": [2, 6.5, 180]}, frames=[KHEAD, KFR],
  turkeys=[WINGS(flap=1.6, flap_amp=18), KING(pitch_keys=[[0, 0], ["w6", -8], ["w12", 6]])],
  do=[F("me", "terror", 0), F("ren", "terror", 0), dict(who="ren", do="look", nod=-35, at=0.2), F("ren", "teary", "w10")],
  life=[0, 0], sfx=[["thud", 0, 0.6]],
  shots=[prop("khead", "medium", 0, az=0, h="ground", dutch=True), sh("me", "close", "chest", 180, "w5"), sh("ren", "close", "chest", 180, "w8"), prop("khead", "medium", "w11", az=-10, h="ground")])
# 5 Ren's wings shake; heirs? did he mean Ren?
b("Ren's wings started shaking. Heirs? Did he mean Ren?", set=GV, look="ct_dark", place={"me": [-2, 6, 160], "ren": [2, 6.5, 180]},
  turkeys=[WINGS(flap=4.0, flap_amp=10), KING()], frames=[KHEAD],
  do=[F("ren", "teary", 0), P("ren", "hands_on_head", 0.3, face="teary"), F("me", "shock", "w5"), dict(who="me", do="look", nod=0, at="w5")],
  life=[0, 0],
  shots=[sh("ren", "close", "chest", 180, 0, handheld=True), sh("me", "close", "chest", 160, "w5")])
# 6 Ren: I'm not scared of you
b("I'm not scared of you.", set=GV, look="ct_dark", place={"me": [-2, 6, 180], "ren": [2, 6.5, 180]},
  turkeys=[WINGS(flap=3.0, flap_amp=14), KING()], frames=[KHEAD],
  do=[F("ren", "angry", 0), P("ren", "point", 0.2, face="angry"), F("me", "worried", 0)], life=[0, 0],
  shots=[sh("ren", "close", "chest", 180, 0)])
# 7a I stood in front of him; the fist; a wall of fire
b("He was. I could see it. So I stood in front of him. The Shadow King swung his giant fist. I blocked it with a wall of fire.",
  set=GV, look="ct_dark", place={"me": [-2, 6, 180], "ren": [2.4, 6.5, 180]}, frames=[KHEAD, KFR],
  turkeys=[WINGS(flap=3.0, flap_amp=14), KING(pitch_keys=[[0, 0], ["w17", -22], ["w20", 4]])],
  do=[F("me", "sus", 0), W("me", [0.3, 4], "w8"), F("me", "angry", "w12"), P("me", "hold_forward", "w21", face="furious", keep=True), F("ren", "terror", "w14")],
  fx=[dict(kind="aura", at="w21", **{"from": "me"}, color=ORANGE, dur=1.6, size=2.2, sfx="whoosh"),
      dict(kind="fire", at="w22", **{"from": "me"}, to=[0, -6], z_to=8, color=ORANGE, dur=1.4, size=2.0, power=1.6, cast_pose="hold_forward")],
  life=[0, 0], sfx=[["thud", "w17", 1.0], ["whoosh", "w22", 0.8]],
  shots=[sh("me", "close", "chest", 180, 0), spot(0, 5, "medium", "chest", at="w8", az=0), spot(0, 4, "wide", "ground", at="w13", az=0, shake=["w17", "w20"]),
         dict(on="fx:1", size="wide", height="chest", at="w22+0.05", az=20, follow=True, world_az=True)])
# 7b Ren flies up and hits him with red light; together, red and orange
b("Ren flew up and hit him with red light from both hands. Together, again. Red and orange.",
  set=GV, look="ct_dark", place={"me": [0.3, 4, 180], "ren": [2.4, 6.5, 180]}, frames=[KHEAD, KFR],
  turkeys=[WINGS(flap=2.2, flap_amp=22), KING(pitch_keys=[[0, 0], ["w9", 10], ["w15", -6]])],
  do=[P("me", "hold_forward", 0, face="furious", keep=True), dict(who="ren", do="fly", to=[3.5, 1], height=7, at=0.1, until="end", land=False),
      P("ren", "both_arms_up", "w5", face="redeyes", keep=True)],
  fx=[dict(kind="bolt", at="w5", **{"from": "ren"}, to=[0, KY + 3], z_to=24, color=RED, dur=1.6, size=1.0, power=1.6),
      dict(kind="bolt", at="w12", **{"from": "me"}, to=[0, KY + 3], z_to=18, color=ORANGE, dur=1.6, size=1.0, power=1.6),
      dict(kind="aura", at="w12", **{"from": "me"}, color=ORANGE, dur=1.6, size=1.6)],
  life=[0, 0], sfx=[["rise", "w5", 0.8], ["whoosh", "w12", 0.8]],
  shots=[spot(2, 3, "wide", "chest", az=0), dict(on="fx:0", size="wide", height="chest", at="w5+0.05", az=-20, follow=True, world_az=True),
         spot(1, 2, "wide", "ground", at="w12", az=0, orbit=-22)])
# 7c the armor cracks; the Shadow King melts into black smoke
b("The gold armor cracked, and the Shadow King melted into black smoke.",
  set=GV, look="ct_dark", place={"me": [0.3, 4, 180], "ren": [3.5, 3, 180]}, frames=[KHEAD, KFR, MOUNT],
  turkeys=[WINGS(flap=1.6, flap_amp=16), KING(hide="w10", scale_keys=[["w5", 1.0], ["w10", 0.15]], z_keys=[["w5", KZ], ["w10", 10]])],
  do=[P("me", "hold_forward", 0, face="furious", keep=True), F("me", "shock", "w8"), F("ren", "shock", "w8")],
  fx=[dict(kind="aura", at="w2", **{"from": [0, KY]}, z=20, color=GOLD, dur=1.0, size=2.4),
      dict(kind="aura", at="w6", **{"from": [0, KY]}, z=18, color="#1a1020", dur=2.0, size=3.0, sfx="whoosh")],
  life=[0, 0], sfx=[["thud", "w2", 1.0], ["thud", "w6", 1.0]],
  shots=[prop("khead", "medium", 0, az=0, h="ground", shake=[0.1, 0.8]), spot(0, 4, "wide", "ground", at="w5", az=0), sh("me", "close", "chest", 180, "w10")])
# 8 coins rain down; we were rich
b("The coins rained down on us like a storm. Thousands of them. We were rich.", set=GV, look="ct_dusk",
  place={"me": [-2.6, 5, 0], "ren": [2.8, 5.4, 0]}, turkeys=[WINGS(flap=1.0, flap_amp=10)],
  do=[P("me", "both_arms_up", 0.2, face="joy"), P("ren", "both_arms_up", 0.4, face="joy"), dict(who="me", do="jump", at="w11"), dict(who="ren", do="jump", at="w12")],
  fx=[dict(kind="bolt", at=0.1 * i, **{"from": [(-6 + 3 * i) % 9 - 4, -4 + (i % 3)]}, z=22, to=[(-5 + 2 * i) % 7 - 3, 4 + (i % 4)], z_to=0.3,
           color=GOLD, dur=0.9, size=0.5, impact=False) for i in range(6)],
  signs=[SIGN("$$$", over="me", show="w12", color="#4ade80", size=1.0)], life=[0, 0], sfx=[["sparkle", 0, 0.8], ["sparkle", "w6", 0.8]],
  shots=[spot(0, 4, "wide", "chest", az=0, orbit=18), sh("me", "close", "chest", 0, "w6"), sh("ren", "close", "chest", 10, "w11")])
# 9 me: we can buy the whole academy
b("Ren... we can buy the whole academy!", set=GV, look="ct_dusk", place={"me": [-1.8, 5, -90], "ren": [1.8, 5, 90]},
  turkeys=[WINGS(flap=1.0, flap_amp=10)], do=[T("me", "ren", "joy", "happy"), P("me", "both_arms_up", "w3", face="joy")], life=[0, 0],
  shots=[sh("me", "close", "chest", -130, 0), spot(0, 5, "medium", "chest", at="w4", az=0)])
# 10 under the gold: a stone door with two names, Soul and Ren
b("But under the gold, Ren found a stone door. Two names were carved on it, side by side. Soul. And Ren. Why is Ren's name on Soul's door? Comment below.",
  set=GV, look="ct_dark", place={"ren": [4.2, -4, 30], "me": [-4.2, -3.5, -20]}, turkeys=[WINGS(flap=0.8, flap_amp=8)], frames=[DOOR],
  props=[dict(prop="door_leaf", pos=[0, -9, 0], yaw=0)],
  do=[F("ren", "sus", 0), dict(who="ren", do="look", nod=25, at=0.2), F("ren", "shock", "w13"), F("me", "shock", "w15"), F("ren", "teary", "w22")],
  fx=[dict(kind="aura", at="w6", **{"from": [0, -8.6]}, z=2, color="#9ad0ff", dur=1.4, size=1.2)],
  signs=[SIGN("SOUL", pos=[-0.9, -8.6, 3.4], show="w13", color="#9ad0ff", size=0.6), SIGN("REN", pos=[0.9, -8.6, 3.4], show="w15", color="#ff4a5a", size=0.6),
         dict(text="?", pos=[0, -3, 7], show="w24", size=1.3)],
  life=[0, 0], sfx=[["rise", "w13", 0.7], ["thud", "w15", 0.6]],
  shots=[prop("door", "medium", 0, az=0, h="chest"), sh("ren", "close", "chest", 30, "w9"), prop("door", "close", "w13", az=0, h="chest", crash=True),
         sh("ren", "close", "chest", 30, "w21")])

json.dump(dict(cine=True, cast={"me": "criminal", "ren": "milo"}, beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
