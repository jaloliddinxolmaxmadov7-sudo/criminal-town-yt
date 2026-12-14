import json
# THE MONEY TOWER ep2 (2026-12-14): floor 2 = hall of mirrors + a mountain of crystals. Quest: "take one crystal,
# but first beat yourself". The criminal's reflection steps out (red eyes) and copies every move; he wins by saying
# the one thing it can't copy ("I'm scared"). $500. Then every crystal shows Skye, crying, trapped on floor 3.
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
F2, F2O = "ct_tower_f2", "ct_tower_f2_open"
RED, PURPLE, ICE = "#ff3b2f", "#9a5bff", "#9ad8ff"
PILE = dict(name="pile", pos=[0, -12, 4], size=[16, 14, 8])
QSIGN = dict(name="qsign", pos=[0, -28.6, 17], size=[10, 1, 5])
DOOR3 = dict(name="door3", pos=[0, -28.5, 6], size=[9, 2, 12])
FLOOR2 = SIGN("FLOOR 2", pos=[0, -28.6, 15], color="#ffd257", size=1.1)

# 0 floor two: mirrors everywhere, a crystal mountain
b("Floor two. The voice upstairs was still calling my name. But floor two was full of mirrors. And in the middle stood a pile of crystals, glowing like a million phones.",
  set=F2, look="ct_dark", place={"me": [0, 12, 180]}, frames=[PILE],
  do=[W("me", [0, 6], 0.2), F("me", "sus", 0), dict(who="me", do="look", nod=-20, at="w6"), F("me", "worried", "w8"), F("me", "shock", "w20")],
  signs=[FLOOR2, SIGN("...!", pos=[0, -30, 18], show="w5", hide="w11", color="#ffffff", size=0.8)], life=[0, 0], sfx=[["rise", "w5", 0.5], ["sparkle", "w20", 0.7]],
  shots=[spot(0, -2, "wide", "chest", az=0, orbit=20), sh("me", "close", "chest", 180, "w5"), sh("me", "medium", "chest", 160, "w12"), prop("pile", "medium", "w19", az=0, h="chest", orbit=-16), sh("me", "close", "chest", 180, "w25")])
# 1 the tower's voice: take one crystal, but first beat yourself
b("Floor two. Take one crystal. But first... beat yourself.", set=F2, look="ct_dark", place={"me": [0, 6, 180]}, frames=[QSIGN],
  do=[F("me", "sus", 0), dict(who="me", do="look", nod=-20, at=0.2), F("me", "shock", "w7")],
  signs=[FLOOR2, SIGN("TAKE 1 CRYSTAL", pos=[0, -28.6, 18.6], show=0, color="#9ad8ff", size=0.9), SIGN("BEAT YOURSELF", pos=[0, -28.6, 16.6], show="w6", color="#ef4444", size=0.9)],
  life=[0, 0], sfx=[["thud", 0, 0.5], ["thud", "w6", 0.6]],
  shots=[prop("qsign", "medium", 0, az=0, h="chest"), sh("me", "close", "chest", 180, "w3"), prop("qsign", "medium", "w6", az=0, h="chest")])
# 2 my reflection steps out of the mirror: same hoodie, same red shoes, same fire
b("My reflection stepped out of the mirror. Same hoodie. Same red shoes. Same fire.", set=F2, look="ct_dark",
  place={"me": [4, 6, 90], "me2": [-26, 6, -90]},
  do=[F("me2", "redeyes", 0), W("me2", [-4, 6], 0.3), F("me", "shock", "w2"), P("me2", "hold_forward", "w11", face="redeyes", keep=True)],
  fx=[dict(kind="aura", at=0, **{"from": "me2"}, color=PURPLE, dur=1.2, size=1.6, sfx="whoosh"),
      dict(kind="aura", at="w11", **{"from": "me2"}, color=RED, dur=1.4, size=1.3)],
  life=[0, 0], sfx=[["rise", 0, 0.6], ["whoosh", "w11", 0.6]],
  shots=[sh("me2", "medium", "chest", -90, 0, follow=True), spot(-12, 6, "medium", "chest", at="w6", az=0), sh("me", "close", "chest", 90, "w9"), sh("me2", "close", "chest", -90, "w11")])
# 3 the reflection: I'm you, but I never stop, and I never lose
b("I'm you. But I never stop. And I never lose.", set=F2, look="ct_dark", place={"me": [3, 6, 90], "me2": [-3, 6, -90]},
  do=[T("me2", "me", "redeyes", "terror"), P("me2", "hold_forward", 0, face="redeyes", keep=True)],
  fx=[dict(kind="aura", at=0, **{"from": "me2"}, color=RED, dur=2.4, size=1.0)], life=[0, 0],
  shots=[spot(0, 6, "medium", "chest", az=0), sh("me2", "close", "chest", -90, "w4"), spot(0, 6, "medium", "chest", at="w8", az=0, orbit=15)])
# 4 fire for fire, punch for punch, perfectly even; I stopped, lowered my hands
b("Every time I threw fire, it threw fire back. Every punch, the same punch. We were perfectly even. So I stopped. I lowered my hands. And I said the one thing it would never say.",
  set=F2, look="ct_dark", place={"me": [3, 6, 90], "me2": [-3, 6, -90]},
  do=[P("me", "hold_forward", 0.2, face="furious", keep=True), P("me2", "hold_forward", 0.2, face="redeyes", keep=True),
      P("me", "point", "w9", face="angry"), P("me2", "point", "w9", face="redeyes"), F("me", "sus", "w15"),
      P("me", "rest", "w21", face="sad"), F("me2", "redeyes", "w21")],
  fx=[dict(kind="fire", at="w3", **{"from": "me"}, to="me2", color=RED, dur=0.9, size=1.4, power=1.4, cast_pose="hold_forward"),
      dict(kind="fire", at="w6", **{"from": "me2"}, to="me", color=RED, dur=0.9, size=1.4, power=1.4, cast_pose="hold_forward"),
      dict(kind="aura", at="w9", **{"from": [0, 6]}, z=2.5, color="#ffffff", dur=0.5, size=1.0),
      dict(kind="aura", at="w11", **{"from": [0, 6]}, z=2.5, color="#ffffff", dur=0.5, size=1.0)],
  life=[0, 0], sfx=[["whoosh", "w3", 0.8], ["whoosh", "w6", 0.8], ["thud", "w9", 0.8], ["thud", "w11", 0.8]],
  shots=[sh("me", "close", "chest", 90, 0), dict(on="fx:0", size="wide", height="chest", at="w3+0.05", az=20, follow=True, world_az=True),
         dict(on="fx:1", size="wide", height="chest", at="w6+0.05", az=-20, follow=True, world_az=True), spot(0, 6, "medium", "chest", at="w9", az=0, shake=["w9", "w12"]),
         sh("me2", "close", "chest", -90, "w14"), sh("me", "close", "chest", 90, "w18"), sh("me2", "close", "chest", -90, "w23"), sh("me", "xclose", "chest", 90, "w27")])
# 5 me: I'm scared
b("I'm scared.", set=F2, look="ct_dark", place={"me": [3, 6, 90], "me2": [-3, 6, -90]},
  do=[F("me", "sad", 0), P("me", "rest", 0, face="sad"), F("me2", "redeyes", 0)], life=[0, 0],
  shots=[sh("me", "xclose", "chest", 90, 0)])
# 6 the reflection froze, cracked like glass; I took one crystal; floor two complete, $500
b("The reflection froze. It couldn't copy that. It cracked into a thousand pieces, like glass. I picked one crystal from the pile. The wall printed a paper. Floor two complete. Five hundred dollars.",
  set=F2, look="ct_dark", place={"me": [3, 6, 90], "me2": [-3, 6, -90]}, frames=[PILE, QSIGN],
  do=[F("me2", "shock", 0), P("me2", "hands_on_head", "w4", face="terror"), dict(who="me2", do="vanish", at="w11"), F("me", "shock", "w11"),
      W("me", [1.5, -1.5], "w15"), P("me", "hold_forward", "w19", face="joy"), F("me", "joy", "w27")],
  fx=[dict(kind="aura", at="w9", **{"from": "me2"}, color=ICE, dur=1.4, size=2.0, sfx="whoosh"),
      dict(kind="aura", at="w19", **{"from": "me"}, color=ICE, dur=1.0, size=0.8)],
  signs=[FLOOR2, SIGN("FLOOR 2 COMPLETE", pos=[0, -28.6, 18], show="w24", color="#4ade80", size=1.0), SIGN("+$500", over="me", show="w29", color="#facc15", size=1.0)],
  life=[0, 0], sfx=[["thud", 0, 0.5], ["rise", "w9", 0.8], ["sparkle", "w11", 0.9], ["ding", "w19", 0.6], ["sparkle", "w29", 0.7]],
  shots=[sh("me2", "close", "chest", -90, 0, handheld=True), sh("me2", "medium", "chest", -90, "w8"), sh("me", "close", "chest", 90, "w12"),
         spot(2, 1, "medium", "chest", at="w16", az=0), prop("qsign", "medium", "w23", az=0, h="chest"), sh("me", "close", "chest", 180, "w28")])
# 7 me: five hundred, best job ever
b("Five hundred! This tower is the best job ever!", set=F2, look="ct_dusk", place={"me": [1.5, -1.5, 0]},
  do=[F("me", "joy", 0), P("me", "both_arms_up", 0.2, face="joy"), dict(who="me", do="jump", at="w2"), dict(who="me", do="jump", at="w6")],
  signs=[SIGN("$500", over="me", show=0, color="#4ade80", size=1.1)], life=[0, 0], sfx=[["sparkle", 0.2, 0.6]],
  shots=[sh("me", "close", "chest", 0, 0), sh("me", "medium", "ground", 20, "w4")])
# 8 every crystal shows Skye's face, crying, on floor three
b("Then every crystal on the pile turned, and showed the same face. Not mine. Skye's. She was crying. On floor three. Why is Skye trapped on floor three? Comment below.",
  set=F2O, look="ct_dark", place={"me": [-3, 4, 160], "skye": [3, -1, 0]}, frames=[PILE, DOOR3],
  do=[dict(who="skye", do="hide", at=0), F("me", "sus", 0), dict(who="skye", do="flicker", at="w11", until="end", end="show"),
      F("skye", "teary", "w11"), P("skye", "hands_on_head", "w13", face="teary"), F("me", "shock", "w11"), F("me", "worried", "w17")],
  fx=[dict(kind="aura", at="w2", **{"from": [0, -12]}, z=6, color=ICE, dur=1.4, size=2.4, sfx="whoosh"),
      dict(kind="aura", at="w11", **{"from": "skye"}, color=ICE, dur=3.0, size=1.0)],
  signs=[SIGN("FLOOR 3", pos=[0, -28.6, 15], show="w15", color="#ffd257", size=1.1), dict(text="?", pos=[-3, 4, 7], show="w20", size=1.3)],
  life=[0, 0], sfx=[["rise", "w2", 0.7], ["rise", "w11", 0.6]],
  shots=[prop("pile", "medium", 0, az=0, h="chest"), sh("skye", "close", "chest", 0, "w10"), prop("door3", "medium", "w15", az=0, h="chest", crash=True),
         sh("me", "close", "chest", 160, "w19"), sh("skye", "close", "chest", 0, "w23")])

json.dump(dict(cine=True, cast={"me": "criminal", "me2": "criminal", "skye": "skye"}, beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
