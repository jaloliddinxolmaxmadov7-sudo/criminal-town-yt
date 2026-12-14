import json
# THE MONEY TOWER ep1 (new serial, 2026-12-14): a tower in the middle of the city pays real money; every floor is
# a quest with a monster guarding gold. Floor 1: take one coin without waking the slime guardian. Skye slips and
# gets swallowed; the criminal uses red fire magic to melt one coin out and float it over; $100 reward; the door
# to floor 2 opens and someone upstairs calls his name.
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
MT, F1, F1O = "ct_moneytower", "ct_tower_f1", "ct_tower_f1_open"
RED, GOLD, GOO = "#ff3b2f", "#ffcf6a", "#5ef2a0"
TOWER = dict(name="tower", pos=[0, -26, 40], size=[18, 18, 80])
TOP = dict(name="top", pos=[0, -26, 140], size=[10, 10, 24])
PILE = dict(name="pile", pos=[0, -12, 4], size=[16, 14, 8])
DOOR2 = dict(name="door2", pos=[0, -28.5, 6], size=[9, 2, 12])
PRINTER = dict(name="printer", pos=[30.5, 2, 4], size=[3, 5, 7])
TOWERSIGN = SIGN("MONEY TOWER", pos=[0, -16.6, 10.5], color="#ffd257", size=1.2)


def SLIME(mood="sleep", **k):
    d = {"id": "slime_" + mood, "at": [0, -12, 0], "style": "bigslime:" + mood, "scale": 3.2, "z": 4.6,
         "scale_keys": [[0, 1.0], [1.2, 1.05], [2.4, 1.0], [3.6, 1.05], [4.8, 1.0], [6.0, 1.05], [7.2, 1.0], [8.4, 1.05], [9.6, 1.0]]}
    d.update(k)
    return d


# 0 hook: the tower that pays real money
b("In the middle of my city stands a tower that pays real money.", set=MT, look="ct_dusk",
  place={"me": [-3, 4, 10], "kai": [6, 6, -40], "theo": [-14, 7, 90], "tess": [14, 3, -90]}, frames=[TOWER],
  do=[F("me", "sus", 0), W("theo", [-9, 9], 0.2), W("tess", [8, 0], 0.4), P("kai", "point", "w5", face="joy")],
  signs=[TOWERSIGN, SIGN("$$$", pos=[0, -16.6, 14], show="w9", color="#4ade80", size=1.4)], life=[3, 1], sfx=[["rise", 0, 0.6], ["sparkle", "w9", 0.6]],
  shots=[prop("tower", "wide", 0, az=0, h="ground", tilt=-10), sh("me", "medium", "chest", 10, "w7")])
# 1 every floor a quest; the tower pays
b("Every floor has a quest. Finish it, and the tower pays you.", set=MT, look="ct_dusk",
  place={"mia": [1, -13, 0], "jax": [-6, -6, 20], "me": [-7, 6, 20]},
  do=[W("mia", [3, -4], 0.1), P("mia", "both_arms_up", "w6", face="joy"), dict(who="mia", do="hold", item="money_bag", at="w6"),
      P("jax", "point", "w3", face="shock"), F("me", "shock", "w8")],
  signs=[TOWERSIGN, SIGN("+$500", over="mia", show="w7", color="#4ade80", size=1.0)], life=[4, 2], sfx=[["ding", "w7", 0.7]],
  shots=[sh("mia", "wide", "chest", 0, 0), sh("mia", "close", "chest", 10, "w6"), sh("me", "close", "chest", 20, "w9")])
# 2 nobody knows who built it; nobody came back from the top
b("Nobody knows who built it. And nobody who reached the top ever came back down.", set=MT, look="ct_dark", place={"me": [-2, 4, 20]},
  frames=[TOP, TOWER], do=[F("me", "sus", 0), dict(who="me", do="look", nod=-35, at=0.3), F("me", "worried", "w9")],
  signs=[TOWERSIGN], life=[2, 1], sfx=[["rise", "w8", 0.7]],
  shots=[prop("tower", "wide", 0, az=0, h="ground", tilt=-12, orbit=16), prop("top", "medium", "w8", az=0, h="chest", crash=True), sh("me", "close", "chest", 20, "w12")])
# 3 I needed money; I walked in
b("I needed money. So I walked in.", set=MT, look="ct_dark", place={"me": [-3, 4, 150]},
  do=[F("me", "angry", 0), W("me", [0, -14.5], "w3")], signs=[TOWERSIGN], life=[2, 1], sfx=[["thud", "w6", 0.5]],
  shots=[sh("me", "close", "chest", 150, 0), sh("me", "wide", "chest", 165, "w3", follow=True)])
# 4 floor one: a room of gold, a slime sleeping on top
b("Floor one. A whole room full of gold coins. And on top of the gold, a slime. A big, hungry, sleeping slime.", set=F1, look="ct_dark",
  place={"me": [0, 14, 180]}, turkeys=[SLIME()], frames=[PILE],
  do=[W("me", [0, 6], 0.2), F("me", "shock", "w4"), F("me", "sus", "w11"), F("me", "worried", "w17")],
  signs=[SIGN("FLOOR 1", pos=[0, -28.6, 15], color="#ffd257", size=1.1)], life=[0, 0], sfx=[["sparkle", "w4", 0.6], ["boing", "w14", 0.4]],
  shots=[spot(0, -2, "wide", "chest", az=0, orbit=20), sh("me", "close", "chest", 180, "w6"), prop("pile", "medium", "w11", az=0, h="chest", crash=True), sh("me", "close", "chest", 180, "w17")])
# 5 the tower's voice: the quest
b("Floor one. Take one coin... without waking the guardian.", set=F1, look="ct_dark",
  place={"me": [-1.5, 6, 180], "skye": [2.5, 7, 200]}, turkeys=[SLIME()],
  do=[F("me", "shock", 0), dict(who="me", do="look", nod=-20, at=0.2), F("skye", "sus", 0), dict(who="skye", do="look", nod=-20, at=0.3),
      F("skye", "smug", "w6")],
  signs=[SIGN("TAKE 1 COIN", pos=[0, -28.6, 18], show="w2", color="#ffd257", size=1.0), SIGN("DON'T WAKE IT", pos=[0, -28.6, 16.2], show="w5", color="#ef4444", size=0.9)],
  life=[0, 0], sfx=[["thud", 0, 0.5]],
  shots=[spot(0, -26, "medium", "chest", az=0), sh("me", "close", "chest", 180, "w3"), sh("skye", "close", "chest", 200, "w6")])
# 6 Skye tries first; slips on the coins
b("Easy, right? A girl named Skye tried first. Her foot slipped on the coins.", set=F1, look="ct_dark",
  place={"me": [-3, 6, 170], "skye": [1.5, 6, 180]}, turkeys=[SLIME()],
  do=[F("skye", "smug", 0), W("skye", [1.5, -0.5], "w4", gait="sneak"), dict(who="skye", do="fall", at="w11"), F("skye", "shock", "w11"),
      F("me", "worried", "w11")],
  life=[0, 0], sfx=[["boing", "w11", 0.6]],
  shots=[sh("skye", "medium", "chest", 180, 0), sh("skye", "wide", "chest", 150, "w4", follow=True), sh("skye", "close", "ground", 90, "w11")])
# 7 Skye: oops
b("Oops.", set=F1, look="ct_dark", place={"skye": [1.5, -0.5, 20]}, turkeys=[SLIME()],
  do=[dict(who="skye", do="get_up", at=0), F("skye", "terror", 0)], life=[0, 0],
  shots=[sh("skye", "close", "chest", 20, 0)])
# 8 the slime wakes, swallows her, spits her out at the door
b("The slime woke up. It swallowed her whole. Then it spat her out at the door. Covered in goo. With nothing.", set=F1, look="ct_dark",
  place={"skye": [1.5, -1, 20], "skye2": [0, 17, 180], "me": [-4, 6, 160]},
  turkeys=[SLIME(hide="w2"), SLIME("angry", show="w2", scale_keys=[[0, 1.0], ["w3", 1.3], ["w5", 1.45], ["w7", 1.1], ["w10", 1.35], ["w11", 1.0]], hover=0.4)], frames=[PILE],
  do=[dict(who="skye2", do="hide", at=0), F("skye", "terror", 0), P("skye", "hands_on_head", "w1", face="scream"), dict(who="skye", do="vanish", at="w6"),
      dict(who="skye2", do="show", at="w11"), dict(who="skye2", do="fall", at="w11"), F("skye2", "dizzy", "w11"),
      P("me", "hands_on_head", "w5", face="shock")],
  fx=[dict(kind="aura", at="w5", **{"from": "skye"}, color=GOO, dur=0.8, size=1.6, sfx="whoosh"),
      dict(kind="bolt", at="w10", **{"from": [0, -10]}, z=6, to=[0, 17], z_to=1.5, color=GOO, dur=0.7, size=1.0, impact=True),
      dict(kind="aura", at="w12", **{"from": "skye2"}, color=GOO, dur=2.0, size=1.1)],
  life=[0, 0], sfx=[["boing", 0.2, 0.8], ["thud", "w6", 0.7], ["boing", "w11", 0.8]],
  shots=[prop("pile", "medium", 0, az=0, h="chest", shake=[0.2, 1.0]), sh("skye", "medium", "chest", -25, "w3"),
         dict(on="fx:1", size="wide", height="chest", at="w10+0.05", az=150, follow=True, world_az=True), sh("skye2", "close", "chest", 180, "w14")])
# 9 Skye: ew, my hair
b("Ew! My hair!", set=F1, look="ct_dark", place={"skye": [0, 17, 180]}, turkeys=[SLIME()],
  do=[F("skye", "angry", 0), P("skye", "hands_on_head", 0.2, face="angry")],
  fx=[dict(kind="aura", at=0, **{"from": "skye"}, color=GOO, dur=1.6, size=1.1)], life=[0, 0],
  shots=[sh("skye", "close", "chest", 180, 0)])
# 10 my turn: red fire magic melts one coin out and floats it over
b("My turn. I used my magic. Red fire in my hand. Not to fight. To melt one coin out of the pile, and float it to me.", set=F1, look="ct_dark",
  place={"me": [-2, 5, 180]}, turkeys=[SLIME()], frames=[PILE],
  do=[F("me", "smug", 0), P("me", "hold_forward", "w4", face="angry", keep=True), F("me", "sus", "w12")],
  fx=[dict(kind="aura", at="w4", **{"from": "me"}, color=RED, dur=3.6, size=1.3),
      dict(kind="fire", at="w8", **{"from": "me"}, to=[3, -5], z_to=2.0, color=RED, dur=1.2, size=1.4, power=1.4, cast_pose="hold_forward"),
      dict(kind="bolt", at="w19", **{"from": [3, -5]}, z=2.0, to="me", color=GOLD, dur=1.6, size=0.5, impact=False)],
  life=[0, 0], sfx=[["rise", "w4", 0.7], ["whoosh", "w8", 0.8], ["sparkle", "w19", 0.7]],
  shots=[sh("me", "close", "chest", 180, 0), sh("me", "medium", "chest", 150, "w6"), dict(on="fx:1", size="wide", height="chest", at="w8+0.05", az=-25, follow=True, world_az=True),
         dict(on="fx:2", size="medium", height="chest", at="w19+0.05", az=20, follow=True, world_az=True)])
# 11 the slime opens one eye; I froze
b("The slime opened one eye. It stared right at me. I froze.", set=F1, look="ct_dark", place={"me": [-2, 5, 180]},
  turkeys=[SLIME(hide="w2"), SLIME("eye", show="w2", scale_keys=[[0, 1.0], ["w4", 1.1]])], frames=[PILE],
  do=[P("me", "hold_forward", 0, face="terror", keep=True), F("me", "terror", "w9")],
  fx=[dict(kind="aura", at=0, **{"from": "me"}, color=RED, dur=1.0, size=1.0)], life=[0, 0], sfx=[["rise", "w2", 0.6], ["thud", "w9", 0.6]],
  shots=[prop("pile", "close", 0, az=0, h="chest", crash=True), sh("me", "xclose", "chest", 180, "w6", handheld=True)])
# 12 me: good slime, nice slime
b("Good slime. Nice slime.", set=F1, look="ct_dark", place={"me": [-2, 5, 180]}, turkeys=[SLIME("eye")], frames=[PILE],
  do=[F("me", "worried", 0), P("me", "hold_forward", 0, face="worried", keep=True), dict(who="me", do="nod", at="w2")], life=[0, 0],
  shots=[sh("me", "close", "chest", 180, 0), prop("pile", "medium", "w2", az=0, h="chest")])
# 13 it yawns and sleeps; the coin lands; the wall prints $100
b("It yawned, and went back to sleep. The coin landed in my hand. Then the wall printed a paper. Floor one complete. Reward: one hundred dollars.",
  set=F1, look="ct_dark", place={"me": [-2, 5, 180]}, turkeys=[SLIME("eye", hide=1.0, scale_keys=[[0, 1.0], [0.5, 1.2]]), SLIME(show=1.0)], frames=[PRINTER, PILE],
  do=[F("me", "shock", 0), dict(who="me", do="hold", item="gold_coin", at="w6"), F("me", "joy", "w8"), W("me", [26, 2], "w10"),
      dict(who="me", do="hold", item="ticket", at="w17"), F("me", "joy", "w17")],
  fx=[dict(kind="aura", at="w6", **{"from": "me"}, color=GOLD, dur=0.7, size=0.8)],
  signs=[SIGN("FLOOR 1 COMPLETE", pos=[30, 2, 8.6], show="w15", color="#4ade80", size=0.8), SIGN("+$100", pos=[30, 2, 7.2], show="w20", color="#facc15", size=1.0)],
  life=[0, 0], sfx=[["boing", 0.2, 0.4], ["ding", "w6", 0.6], ["ding", "w14", 0.5], ["sparkle", "w20", 0.7]],
  shots=[prop("pile", "medium", 0, az=0, h="chest"), sh("me", "close", "chest", 180, "w5"), sh("me", "wide", "chest", -60, "w10", follow=True),
         prop("printer", "medium", "w15", az=-80, h="chest"), sh("me", "close", "chest", -90, "w21")])
# 14 me: a hundred dollars for one coin
b("A hundred dollars! For one coin!", set=F1, look="ct_dusk", place={"me": [26, 2, -90]}, turkeys=[SLIME()],
  do=[F("me", "joy", 0), dict(who="me", do="hold", item="ticket", at=0), dict(who="me", do="jump", at="w2"), dict(who="me", do="jump", at="w5")],
  signs=[SIGN("$100", over="me", show="w1", color="#4ade80", size=1.1)], life=[0, 0], sfx=[["sparkle", "w1", 0.6]],
  shots=[sh("me", "close", "chest", -90, 0), sh("me", "medium", "ground", -70, "w3")])
# 15 the door to floor two opens; someone calls my name
b("Then the door to floor two opened by itself. And from upstairs, someone was calling my name. Who is waiting on floor two? Comment below.",
  set=F1O, look="ct_dark", place={"me": [0, -1, 180]}, turkeys=[SLIME()], frames=[DOOR2],
  do=[F("me", "shock", 0), dict(who="me", do="look", nod=-10, at=0.3), F("me", "sus", "w12"), W("me", [0, -4], "w18"), F("me", "worried", "w20")],
  fx=[dict(kind="aura", at="w5", **{"from": [0, -28.5]}, z=6, color="#ffeeb0", dur=1.0, size=1.6, sfx="whoosh")],
  signs=[SIGN("FLOOR 2", pos=[0, -28.6, 15], color="#ffd257", size=1.1), SIGN("...!", pos=[0, -30, 12], show="w12", hide="w18", color="#ffffff", size=0.9),
         dict(text="?", pos=[0, -1, 7], show="w20", size=1.3)],
  life=[0, 0], sfx=[["rise", "w4", 0.7]],
  shots=[prop("door2", "medium", 0, az=0, h="chest", crash=True), sh("me", "close", "chest", 180, "w11"), prop("door2", "wide", "w18", az=20, h="chest", orbit=-14)])

json.dump(dict(cine=True, cast={"me": "criminal", "skye": "skye", "skye2": "skye", "kai": "kai", "theo": "theo", "tess": "tess", "mia": "mia", "jax": "jax"},
               beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
