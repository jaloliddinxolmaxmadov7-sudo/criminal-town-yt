import json
# RIFTWALKER ep5 "The Gold Dragon's Riddle" (2026-12-14): treasure cave, dragon on a mountain of gold,
# a riddle that pays, golden statues of people who answered wrong, Pip half turned to gold, Aren chooses Pip over
# the gold, rift magic from his hand frees everyone; mystery: the coin has old Aren's face on it.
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
SIGN = lambda text, over=None, pos=None, show=0, hide=None, color="#facc15", size=0.9: dict(text=text, show=show, size=size, color=color,
        **({"over": over} if over else {"pos": pos}), **({"hide": hide} if hide else {}))
GV, GVF, HM = "ct_goldvault", "ct_goldvault_free", "ct_hourglass"
LK = "ct_dark"
GOLD, PURPLE = "#ffcf6a", "#9a5bff"
DY, DZ, DS = -24, 5.0, 1.55


def DRAG(mood="angry", **k):
    d = {"id": "drag_" + mood, "at": [0, DY, 0], "style": "golddragon:" + mood, "scale": DS, "z": DZ, "hover": 0.45,
         "pitch_keys": [[0, 0], [1.5, -6], [3.0, 3], [4.5, -5], [6.0, 2], [8, -4], [10, 2], [12, -3]]}
    d.update(k)
    return d


DHEAD = dict(name="dhead", pos=[0, DY + 1.2, DZ + 11.0], size=[6, 6, 6])
MOUNT = dict(name="mount", pos=[0, -26, 6], size=[30, 20, 12])
PIPAT = [6.5, 3.5]
PIPGOLD = lambda at=0, dur=6.0: dict(kind="aura", at=at, **{"from": "pip"}, color="#f2b632", dur=dur, size=1.0)

# 0 the clock ticks louder, cracks open, a rift swallows Aren
b("The clock with Aren's name started ticking louder. Then it cracked open, and a new rift swallowed him whole.", set=HM, look=LK,
  place={"aren": [0, 3, 0]}, props=[dict(prop="tiny_clock", pos=[1.8, 4.0, 3.0], hide="w10")],
  do=[F("aren", "sus", 0), P("aren", "hold_forward", 0.2, face="sus", keep=True), F("aren", "shock", "w9"), P("aren", "hands_on_head", "w12", face="terror"),
      dict(who="aren", do="vanish", at="w17")],
  signs=[SIGN("TICK", pos=[2.6, 4.0, 4.6], show="w4", hide="w6", size=0.6), SIGN("TICK", pos=[1.0, 4.0, 4.9], show="w6", hide="w9", size=0.8)],
  fx=[dict(kind="aura", at="w10", **{"from": [1.8, 4.0]}, z=3, color=PURPLE, dur=1.2, size=1.2, sfx="whoosh"),
      dict(kind="aura", at="w14", **{"from": "aren"}, color=PURPLE, dur=2.0, size=2.6, sfx="whoosh")],
  life=[3, 1], sfx=[["ding", "w4", 0.4], ["ding", "w6", 0.5], ["thud", "w10", 0.6]],
  shots=[sh("aren", "close", "chest", -25, 0, still=True), dict(on="prop:tiny_clock", size="close", height="chest", at="w4", az=0, crash=True),
         sh("aren", "wide", "chest", 0, "w13", shake=["w14", "w18"], dutch=True)])
# 1 he lands in the gold cave; the mountain of treasure
b("He landed in a cave made of gold. Coins, crowns, chests. A mountain of treasure, taller than a house.", set=GV, look=LK,
  place={"aren": [0, 6, 180]}, turkeys=[DRAG("happy", hover=0.25)], frames=[MOUNT],
  do=[dict(who="aren", do="drop", height=12, at=0.2, face="dizzy"), dict(who="aren", do="get_up", at="w5"), F("aren", "shock", "w8"),
      dict(who="aren", do="look", nod=-25, at="w13")],
  fx=[dict(kind="aura", at=0, **{"from": [0, 6]}, z=13, color=PURPLE, dur=0.8, size=0.9, sfx="whoosh")], life=[0, 0],
  sfx=[["thud", 0.9, 0.7], ["sparkle", "w8", 0.6]],
  shots=[spot(0, 6, "medium", "chest", az=0), spot(0, -14, "wide", "chest", at="w8", az=0, orbit=26), sh("aren", "medium", "chest", 180, "w15")])
# 2 Aren: I'm rich
b("Okay. I'm rich. I am officially rich!", set=GV, look=LK, place={"aren": [0, 5, 0]}, turkeys=[DRAG("happy", hover=0.25)],
  do=[F("aren", "joy", 0), P("aren", "both_arms_up", "w2", face="joy"), dict(who="aren", do="jump", at="w4"), dict(who="aren", do="jump", at="w6")],
  signs=[SIGN("$$$", over="aren", show="w3", color="#4ade80", size=1.0)], life=[0, 0], sfx=[["sparkle", "w2", 0.6]],
  shots=[sh("aren", "close", "chest", 0, 0), sh("aren", "medium", "ground", 10, "w4")])
# 3 the mountain breathes, eyes open: a dragon
b("Then the mountain breathed. Two golden eyes opened. A dragon was sleeping on the gold.", set=GV, look=LK, place={"aren": [-4, 5, 160]},
  turkeys=[DRAG("happy", hide="w5", z_keys=[[0, DZ - 0.6], [1.0, DZ], [2.0, DZ - 0.6]]), DRAG("angry", show="w5")], frames=[DHEAD, MOUNT],
  do=[F("aren", "sus", 0), F("aren", "shock", "w5"), P("aren", "hands_on_head", "w10", face="terror")],
  life=[0, 0], sfx=[["rise", 0.3, 0.6], ["thud", "w5", 0.8]],
  shots=[prop("mount", "wide", 0, az=0, h="ground", still=True), prop("dhead", "medium", "w4", az=0, h="ground", crash=True),
         sh("aren", "close", "chest", 160, "w10")])
# 4 the dragon's offer
b("Every coin here pays for one right answer. Answer my riddle, little thief, and take what you can carry.", set=GV, look=LK,
  place={"aren": [0, 4, 180]}, turkeys=[DRAG("angry", pitch_keys=[[0, 0], ["w4", -10], ["w10", 4], ["w15", -12]])], frames=[DHEAD],
  do=[F("aren", "shock", 0), dict(who="aren", do="look", nod=-30, at=0.2), F("aren", "sus", "w9"), F("aren", "smug", "w16")],
  signs=[SIGN("1 ANSWER = 1 COIN", pos=[0, -14, 16], show="w2", color="#facc15", size=0.9)], life=[0, 0], sfx=[["thud", 0, 0.5]],
  shots=[prop("dhead", "medium", 0, az=0, h="ground"), sh("aren", "close", "chest", 180, "w6"), prop("dhead", "close", "w10", az=10, h="ground"), spot(0, -6, "wide", "chest", at="w15", az=0, orbit=-20)])
# 5 golden statues of people who answered wrong
b("All around the cave stood golden statues. People who had answered wrong.", set=GV, look=LK, place={"aren": [0, 6, 160]},
  turkeys=[DRAG("angry")], do=[F("aren", "worried", 0), dict(who="aren", do="walk", to=[-3, 2], at=0.3), F("aren", "terror", "w9")],
  life=[0, 0], sfx=[["rise", "w6", 0.6]],
  shots=[spot(-11, -4, "medium", "chest", az=20, orbit=24), spot(11, -5, "medium", "chest", at="w6", az=-20, orbit=-20), sh("aren", "close", "chest", 160, "w10")])
# 6 one is still moving: Pip, turning to gold
b("And one of them was still moving. A boy named Pip, turning to gold up to his chest.", set=GV, look=LK,
  place={"aren": [1.5, 4.5, -90], "pip": PIPAT + [90]}, turkeys=[DRAG("angry")],
  do=[P("pip", "hands_on_head", 0, face="terror", keep=True), dict(who="pip", do="look", nod=12, at="w4"), F("aren", "shock", "w4")],
  fx=[PIPGOLD(0, 7.0)], signs=[SIGN("GOLD", over="pip", show="w13", color="#facc15", size=0.7)], life=[0, 0], sfx=[["sparkle", "w5", 0.5]],
  shots=[spot(6.5, 3.5, "medium", "chest", az=90), sh("pip", "close", "chest", 140, "w8"), sh("pip", "xclose", "chest", 130, "w13")])
# 7 Pip: don't guess
b("Please. Don't guess. It's a trick.", set=GV, look=LK, place={"aren": [2.3, 4.5, -90], "pip": PIPAT + [90]}, turkeys=[DRAG("angry")],
  do=[T("pip", "aren", "teary", "worried"), P("pip", "hands_on_head", 0, face="teary", keep=True)], fx=[PIPGOLD(0, 4.0)], life=[0, 0],
  shots=[sh("pip", "close", "chest", 110, 0), sh("aren", "close", "chest", -110, "w3")])
# 8 the riddle
b("What gets bigger, the more you take away from it?", set=GV, look=LK, place={"aren": [0, 4, 180], "pip": PIPAT + [-130]},
  turkeys=[DRAG("angry", pitch_keys=[[0, 0], ["w3", -12], ["w8", 3]])], frames=[DHEAD],
  do=[F("aren", "sus", 0), dict(who="aren", do="look", nod=-30, at=0.2), F("pip", "terror", 0)], fx=[PIPGOLD(0, 4.0)],
  signs=[SIGN("?", pos=[0, -16, 18], show="w4", size=1.6)], life=[0, 0], sfx=[["rise", "w3", 0.6]],
  shots=[prop("dhead", "close", 0, az=0, h="ground", dutch=True), sh("aren", "close", "chest", 180, "w5")])
# 9 Aren looks at the gold, at Pip, at his empty pocket
b("Aren looked at the gold. Then at Pip. Then at his own empty pocket.", set=GV, look=LK, place={"aren": [2, 4.5, 180], "pip": PIPAT + [-120]},
  turkeys=[DRAG("angry")], frames=[MOUNT],
  do=[F("aren", "sus", 0), F("aren", "sad", "w6"), dict(who="aren", do="look", nod=30, at="w10"),
      F("aren", "worried", "w10"), F("aren", "smug", "w13")],
  fx=[PIPGOLD(0, 6.0)], life=[0, 0],
  shots=[prop("mount", "wide", 0, az=0, h="chest"), sh("pip", "close", "chest", -120, "w4"), sh("aren", "close", "chest", 180, "w9")])
# 10 Aren answers
b("A hole. The more you take, the bigger it gets.", set=GV, look=LK, place={"aren": [0, 4, 180], "pip": PIPAT + [-130]}, turkeys=[DRAG("angry")],
  do=[F("aren", "smug", 0), P("aren", "point", "w1", face="smug"), F("pip", "shock", "w3")], fx=[PIPGOLD(0, 4.0)], life=[0, 0],
  shots=[sh("aren", "close", "chest", 180, 0), sh("aren", "medium", "ground", 170, "w4")])
# 11 the dragon roars, the mountain shakes; then laughs
b("The dragon roared so hard the whole mountain shook. Then it laughed.", set=GV, look=LK, place={"aren": [-1, 4, 180], "pip": PIPAT + [-130]},
  turkeys=[DRAG("angry", hide="w9", pitch_keys=[[0, 0], ["w2", -18], ["w6", 6], ["w8", -14]]), DRAG("happy", show="w9", hover=0.9)],
  frames=[DHEAD, MOUNT],
  do=[P("aren", "hands_on_head", "w2", face="terror"), dict(who="aren", do="walk", to=[-3, 7], at="w3", gait="run"),
      F("pip", "terror", "w2"), F("aren", "shock", "w9"), F("pip", "joy", "w10")],
  fx=[PIPGOLD(0, 5.0), dict(kind="aura", at="w2", **{"from": [0, DY + 3]}, z=DZ + 13, color="#ff9a3a", dur=1.6, size=3.0)],
  life=[0, 0], sfx=[["thud", "w2", 1.0], ["rise", "w3", 0.8], ["boing", "w10", 0.5]],
  shots=[prop("dhead", "close", 0, az=0, h="ground", crash=True, shake=["w2", "w8"]), prop("mount", "wide", "w5", az=0, h="ground", shake=["w5", "w8"]),
         prop("dhead", "medium", "w9", az=10, h="ground")])
# 12 choose: the gold or the boy
b("Correct. Now choose. Take all the gold you can carry, or save the boy.", set=GV, look=LK, place={"aren": [0, 4, 180], "pip": PIPAT + [-130]},
  turkeys=[DRAG("angry", pitch_keys=[[0, 0], ["w3", -10]])], frames=[DHEAD, MOUNT],
  do=[F("aren", "shock", 0), dict(who="aren", do="look", nod=-25, at=0.2), F("aren", "worried", "w8"), F("pip", "teary", "w12")],
  fx=[PIPGOLD(0, 5.0)], signs=[SIGN("GOLD", pos=[-6, -18, 14], show="w6", color="#facc15", size=1.1), SIGN("PIP", over="pip", show="w11", color="#7ad0ff", size=0.8)],
  life=[0, 0], sfx=[["ding", "w6", 0.4]],
  shots=[prop("dhead", "medium", 0, az=0, h="ground"), prop("mount", "wide", "w4", az=0, h="chest", orbit=18), sh("pip", "close", "chest", -130, "w11")])
# 13 Aren chooses Pip: rift magic from his hand, the gold cracks off
b("Aren didn't even look at the gold. He raised his hand, and purple rift magic exploded over Pip. The gold cracked like an eggshell and fell away.",
  set=GV, look=LK, place={"aren": [1.5, 5, -90], "pip": PIPAT + [90]}, turkeys=[DRAG("angry")],
  do=[F("aren", "angry", 0), P("aren", "hold_forward", "w7", face="furious", keep=True), F("pip", "shock", "w12"), F("pip", "joy", "w21")],
  fx=[PIPGOLD(0, 4.5), dict(kind="bolt", at="w8", **{"from": "aren"}, to="pip", color=PURPLE, dur=1.6, size=1.0, power=1.5, cast_pose="hold_forward"),
      dict(kind="aura", at="w12", **{"from": "pip"}, color=PURPLE, dur=2.0, size=2.2, sfx="whoosh"),
      dict(kind="aura", at="w19", **{"from": "pip"}, color="#f2b632", dur=1.0, size=1.8)],
  life=[0, 0], sfx=[["rise", "w7", 0.8], ["thud", "w12", 0.8], ["sparkle", "w19", 0.8]],
  shots=[sh("aren", "close", "chest", -140, 0), dict(on="fx:1", size="wide", height="chest", at="w8+0.05", az=20, follow=True, world_az=True),
         sh("pip", "medium", "chest", 140, "w15", shake=["w15", "w18"]), sh("pip", "close", "chest", 140, "w20")])
# 14 every statue breathes again
b("And one by one, every statue in the cave started to breathe again.", set=GVF, look="ct_dusk",
  place={"kai": [-11, -4, 30], "tess": [11, -5, -30], "theo": [-18, 6, 60], "grandma": [18, 7, -60], "mayor": [-6, -14, 10], "aren": [1.5, 6, 180]},
  turkeys=[DRAG("happy", hover=0.3)],
  do=[P("kai", "both_arms_up", 0, face="shock"), F("kai", "joy", "w4"), P("tess", "hands_on_head", "w2", face="shock"), F("tess", "joy", "w6"),
      dict(who="theo", do="get_up", at="w4"), F("theo", "joy", "w8"), dict(who="grandma", do="look", nod=15, at="w5"), F("grandma", "happy", "w7"),
      P("mayor", "both_arms_up", "w8", face="joy"), F("aren", "happy", "w6")],
  fx=[dict(kind="aura", at=0, **{"from": "kai"}, color="#f2b632", dur=0.9, size=1.4), dict(kind="aura", at="w2", **{"from": "tess"}, color="#f2b632", dur=0.9, size=1.4),
      dict(kind="aura", at="w4", **{"from": "theo"}, color="#f2b632", dur=0.9, size=1.4), dict(kind="aura", at="w6", **{"from": "grandma"}, color="#f2b632", dur=0.9, size=1.4),
      dict(kind="aura", at="w8", **{"from": "mayor"}, color="#f2b632", dur=0.9, size=1.4)],
  life=[0, 0], sfx=[["sparkle", 0, 0.5], ["sparkle", "w4", 0.5], ["sparkle", "w8", 0.5]],
  shots=[sh("kai", "medium", "chest", 30, 0), sh("tess", "medium", "chest", -10, "w3"), spot(0, -2, "wide", "chest", at="w8", az=0, orbit=-24)])
# 15 Pip: I'm real again
b("I'm... I'm real again!", set=GVF, look="ct_dusk", place={"pip": [3.2, 4, 90], "aren": [-0.8, 4.5, -90]}, turkeys=[DRAG("happy")],
  do=[T("pip", "aren", "joy", "happy"), P("pip", "both_arms_up", "w2", face="joy"), dict(who="pip", do="jump", at="w3")], life=[1, 0],
  sfx=[["sparkle", "w2", 0.5]],
  shots=[spot(1.2, 4.3, "medium", "chest", az=0), sh("pip", "close", "chest", 20, "w2")])
# 16 the dragon: no one chose a person over gold
b("A thousand years, and no one ever chose a person over gold. Take this.", set=GVF, look="ct_dusk",
  place={"aren": [0, 4, 180], "pip": [4, 5.5, -160]}, turkeys=[DRAG("happy", pitch_keys=[[0, 0], ["w8", -6], ["w12", -16]])], frames=[DHEAD],
  do=[F("aren", "shock", 0), dict(who="aren", do="look", nod=-25, at=0.2), F("aren", "happy", "w9"), F("pip", "happy", 0)],
  life=[0, 0], shots=[prop("dhead", "medium", 0, az=0, h="ground"), sh("aren", "close", "chest", 180, "w6"), prop("dhead", "close", "w10", az=0, h="ground")])
# 17 the coin with old Aren's face
b("The dragon dropped one coin into Aren's hand. On the coin was a face. Aren's face. But old.", set=GVF, look=LK,
  place={"aren": [0, 4, 0], "pip": [3, 4.5, -60]}, turkeys=[DRAG("happy")],
  do=[dict(who="aren", do="hold", item="gold_coin", at="w5"), F("aren", "happy", 0), F("aren", "sus", "w9"), F("aren", "shock", "w14"), F("pip", "shock", "w15")],
  fx=[dict(kind="aura", at="w3", **{"from": "aren"}, color=GOLD, dur=0.8, size=0.9)],
  signs=[SIGN("OLD AREN?", over="aren", show="w15", color="#facc15", size=0.7)], life=[0, 0], sfx=[["ding", "w5", 0.6], ["rise", "w14", 0.7]],
  shots=[sh("aren", "medium", "chest", 0, 0), sh("aren", "xclose", "chest", 10, "w8"), sh("aren", "close", "chest", 0, "w14", crash=True)])
# 18 question
b("Who put Aren on the coin? Comment below.", set=GVF, look=LK, place={"aren": [0, 4, 0]}, turkeys=[DRAG("happy")],
  do=[dict(who="aren", do="hold", item="gold_coin", at=0), F("aren", "sus", 0)],
  signs=[dict(text="?", pos=[0, 4, 7], show="w3", size=1.3)], life=[0, 0],
  shots=[sh("aren", "medium", "chest", 0, 0)])

json.dump(dict(cine=True, cast={"aren": "criminal", "pip": "pip", "kai": "kai", "tess": "tess", "theo": "theo", "grandma": "grandma", "mayor": "mayor"},
               beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
