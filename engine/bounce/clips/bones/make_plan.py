import json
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
EAT = lambda who, at=0, until=None: dict(who=who, do="eat", item="bone_small", at=at, **({"until": until} if until else {}))
HOLD = lambda who, item, at=0, **k: dict(who=who, do="hold", item=item, at=at, **k)
DOG = lambda id, x, y, yaw=0, **k: dict(id=id, at=[x, y, yaw], style="dog", scale=1.0, **k)
SIGN = lambda text, over=None, pos=None, show=0, hide=None, color="#facc15", size=0.9: dict(text=text, show=show, size=size, color=color,
        **({"over": over} if over else {"pos": pos}), **({"hide": hide} if hide else {}))
BT, DR = "ct_bonetown", "dining_room"
CH = {"chair1": -8, "chair2": -4, "chair3": 0, "chair4": 4, "chair5": 8}
SIT = lambda who, chair, at=0: dict(who=who, do="sit", on=chair, at=at)
SEATED = lambda **w: {k: [CH[c], -10, 0] for k, c in w.items()}
PLATES = lambda *chairs: [dict(prop="plate_bone", pos=[CH[c], -6.4, 3.05], yaw=15 * i) for i, c in enumerate(chairs)]
def DINE(who, chair, face="happy", at=0, until=None):
    """seated at the table: sit, fork in the right hand, spoon in the left, chewing (mouth + head bobs)"""
    plus = lambda dt: (at + "+%g" % dt) if isinstance(at, str) else at + dt
    d = [SIT(who, chair, at), dict(who=who, do="hold", item="fork", at=plus(0.3), swing=55), dict(who=who, do="hold", item="l:spoon", at=plus(0.3), swing=55),
         dict(who=who, do="talk", to=None, at=plus(0.5), face=face, **({"until": until} if until else {}))]
    return d
BTE = "ct_bonetown_empty"
CRATER = dict(name="crater", pos=[0, -40, 0], size=[40, 30, 6])

HW = "ct_halloween"
MOUNTAIN = dict(name="mountain", pos=[0, -46, 0], size=[40, 30, 36])
GUARD = dict(name="guard", pos=[0, -22, 0], size=[10, 5, 18])
HEAD = dict(name="head", pos=[0, -20.5, 13], size=[5, 4, 5])
CHEST = dict(name="chest", pos=[0, -21, 7], size=[7, 4, 6])
GUARDIAN = lambda **k: dict({"id": "guard", "at": [0, -22, 0], "style": "boneguardian", "scale": 1.0, "hover": 0.35, "flap": 0.45}, **k)
GUARDIAN_OPEN = lambda **k: dict({"id": "guardo", "at": [0, -22, 0], "style": "boneguardian_open", "scale": 1.0, "hover": 0.35, "flap": 0.45}, **k)
TABLE = lambda: [dict(prop="bone_big", on="dining_table", x=-6), dict(prop="bone_big", on="dining_table", x=0), dict(prop="bone_big", on="dining_table", x=6)]

# 0 hook: a giant bone rolls down the street, kids chase it
b("In this world, everyone is busy with one thing. Bones. Giant bones.", set=BT, look=HW,
  place={"pip": [-14, 3, -90], "theo": [-16, 5, -90]},
  props=[dict(prop="bone_big", pos=[-10, 3, 0], scale=2.2, path=[[0, -10, 3, 0], ["w11", 8, 3, 140]])],
  do=[dict(who="pip", do="run", to=[6, 4], at=0.1), dict(who="theo", do="run", to=[1, 9], at=0.3), F("pip", "joy", 0), F("theo", "grin", 0)],
  life=[4, 1], sfx=[["thud", 0, 0.6]],
  shots=[spot(-4, 3, "wide", "chest", az=0), sh("pip", "medium", "chest", -50, "w6", follow=True), spot(4, 3, "wide", "high", at="w10", az=0)])
# 1 bones on roofs, streets, mountains
b("Bones on the roofs. Bones in the streets. Whole mountains of bones, glued together from tiny ones.", set=BT, look=HW, place={},
  frames=[MOUNTAIN, dict(name="house", pos=[-11, -21, 0], size=[9, 8, 10])], life=[5, 2],
  shots=[prop("house", "wide", 0, az=0), spot(0, 2, "wide", "chest", at="w4", az=-15), prop("mountain", "wide", "w8", az=0, h="ground")])
# 2 football with skulls; dogs stare at us
b("Kids played football with skulls. And every dog in town looked at us like we were lunch.", set=BT, look=HW,
  place={"pip": [-6, 3, 60], "theo": [0, 5, -60], "me": [4, 1, -20], "sis": [7.6, 1.5, -20]},
  props=[dict(prop="soccer_ball", pos=[-5, 3, 0], path=[[0, -5, 3, 0], [0.8, -1, 4.5, 200], [1.6, -4, 3.5, 400]])],
  turkeys=[DOG("d1", 0, -4, 20), DOG("d2", 9, -5, -30), DOG("d3", 13, -2, -60)],
  do=[F("pip", "joy", 0), F("theo", "grin", 0), dict(who="pip", do="hop", at=0.6), F("me", "worried", "w8"), F("sis", "terror", "w9"),
      dict(who="me", do="look", turn=-30, at="w9")], life=[2, 1], sfx=[["boing", 0.6, 0.6]],
  shots=[spot(-3, 4, "medium", "chest", az=0), spot(6, -2, "wide", "chest", at="w7", az=0)])
# 3 my sister and I ate bones every day
b("Me and my little sister ate bones every single day.", set=DR, place=SEATED(me="chair2", sis="chair4"), props=PLATES("chair2", "chair4"),
  do=DINE("me", "chair2", "happy") + DINE("sis", "chair4", "joy"), life=[0, 0], sfx=[["crunch", "w3", 0.6]],
  shots=[spot(0, -9, "medium", "chest", az=0), sh("sis", "close", "chest", 0, "w5")])
# 4 the legend of the treasure
b("Because the old legend says: when the last bone is gone, a treasure will appear.", set=BT, look=HW,
  place={"me": [-2, 4, 180], "sis": [1.5, 4, 180]}, frames=[MOUNTAIN],
  do=[F("me", "sus", 0), F("sis", "happy", "w9")],
  fx=[dict(kind="eye", at="w9", **{"from": [0, -44]}, z=36, color="#ffd36a", dur=3.0, size=1.6, sfx="sparkle")], life=[0, 0],
  shots=[prop("mountain", "wide", 0, az=0, h="ground"), spot(0, 4, "medium", "chest", at="w6", az=180)])
# 5 breakfast, lunch, dinner: bones
b("So we chewed. Breakfast, bones. Lunch, bones. Dinner... you guessed it.", set=DR, place=SEATED(me="chair2", sis="chair4"), props=PLATES("chair2", "chair4"),
  do=DINE("me", "chair2", "happy", until="w4") + DINE("sis", "chair4", "happy", until="w6") + [F("me", "blank", "w4"), F("sis", "blank", "w6"), F("me", "dizzy", "w9")],
  signs=[SIGN("BREAKFAST", pos=[-2, -5, 7.5], show="w3", hide="w5"), SIGN("LUNCH", pos=[-2, -5, 7.5], show="w5", hide="w7"),
         SIGN("DINNER", pos=[0, -5, 7.5], show="w7")], life=[0, 0], sfx=[["crunch", "w4", 0.6], ["crunch", "w6", 0.6], ["crunch", "w8", 0.6]],
  shots=[spot(0, -9, "medium", "chest", az=0), sh("sis", "close", "chest", 0, "w5"), sh("me", "close", "chest", 0, "w7")])
# 6 our teeth got weird
b("And our teeth got really, really weird.", set=DR, place=SEATED(me="chair2", sis="chair4"), props=PLATES("chair2", "chair4"),
  do=[SIT("me", "chair2"), SIT("sis", "chair4"), dict(who="me", do="hold", item="fork", at=0.2, swing=55), F("me", "squareteeth", "w3"), F("sis", "squareteeth", "w4")],
  life=[0, 0], sfx=[["boing", "w3", 0.6]],
  shots=[sh("me", "xclose", "chest", 0, 0)])
# 7 sister's line
b("Brother! My teeth are square now!", set=DR, place=SEATED(sis="chair2", me="chair4"), props=PLATES("chair2", "chair4"),
  do=[SIT("sis", "chair2"), SIT("me", "chair4"), T("sis", "me", "squareteeth", cheat=1.0, listen=False), F("me", "shock", 0.2),
      dict(who="sis", do="look", turn=-40, at=0.1), dict(who="me", do="look", turn=40, at=0.3), P("sis", "hands_on_face", "w3", face="squareteeth")], life=[0, 0],
  shots=[spot(0, -9, "medium", "chest", az=0), sh("sis", "close", "chest", -20, "w2")])
# 8 mom, dad, grandma eat bones; grandma's teeth crack a car
b("Mom ate bones. Dad ate bones. Grandma ate one hundred bones a day. Her teeth could crack a car.", set=DR,
  place=SEATED(mom="chair1", dad="chair3", grandma="chair5"), props=PLATES("chair1", "chair3", "chair5") + [dict(prop="plate_bone", pos=[CH["chair5"] + 1.6, -6.0, 3.05]), dict(prop="plate_bone", pos=[CH["chair5"] - 1.6, -5.6, 3.05])],
  do=DINE("mom", "chair1", "happy") + DINE("dad", "chair3", "happy", at="w3") + DINE("grandma", "chair5", "squareteeth", at="w6", until="w14") +
     [P("grandma", "flex_r", "w14", face="squareteeth")],
  signs=[SIGN("100/day", over="grandma", show="w8", color="#ffffff")], life=[0, 0], sfx=[["crunch", "w2", 0.6], ["crunch", "w5", 0.6], ["thud", "w17", 0.8]],
  shots=[sh("mom", "medium", "chest", 0, 0), sh("dad", "medium", "chest", 0, "w3"), sh("grandma", "medium", "chest", 0, "w6"),
         sh("grandma", "xclose", "chest", 0, "w14")])
# 9 the mayor never ate one
b("But the mayor never ate a single one.", set=BT, look=HW, place={"mayor": [0, 3, 0]},
  do=[P("mayor", "arms_crossed", 0, face="smug"), dict(who="mayor", do="look", turn=-20, at="w4")], life=[2, 0],
  shots=[sh("mayor", "medium", "chest", 0, 0), sh("mayor", "close", "chest", 20, "w4")])
# 10 he sold our bones to the next town's dogs
b("He sold our bones to the dogs of the next town. And got very, very rich.", set=BT, look=HW,
  place={"mayor": [-2, 2, -60]}, turkeys=[DOG("d1", 8, 0, 90, walk=[[0.3, 2, 2]]), DOG("d2", 10, 4, 90, walk=[[0.6, 3, 4.5]]), DOG("d3", 12, -2, 90, walk=[[0.9, 4, 0]])],
  props=[dict(prop="gold_pile", pos=[-5, -1, 0], show="w10"), dict(prop="money_bag", pos=[-4.5, 3, 0], show="w11")],
  do=[P("mayor", "hold_forward", "w1", face="grin"), F("mayor", "joy", "w10"), P("mayor", "ta-da", "w11", face="joy")],
  signs=[SIGN("$$$", over="mayor", show="w11", color="#4ade80", size=1.1)], life=[0, 0], sfx=[["sparkle", "w11", 0.7]],
  shots=[spot(2, 2, "wide", "chest", az=0), sh("mayor", "medium", "chest", -30, "w9")])
# 11 his wagons roll out full of our bones
b("Every night, his wagons rolled out of the gate, full of our bones.", set=BT, look=HW, place={"mayor": [6, 6, -40]},
  props=[dict(prop="bone_big", pos=[0, 2, 0], scale=1.6, path=[[0, 0, 2, 0], ["end", -40, 2, 0]]),
         dict(prop="bone_big", pos=[6, 1, 0], scale=1.6, path=[[0, 6, 1, 0, 1.3], ["end", -34, 1, 0, 1.3]]),
         dict(prop="bone_big", pos=[12, 2, 0], scale=1.6, path=[[0, 12, 2, 0], ["end", -28, 2, 0]])],
  do=[dict(who="mayor", do="wave", at="w3", face="smug")], life=[0, 0],
  shots=[spot(0, 2, "wide", "chest", az=-20), sh("mayor", "medium", "chest", -20, "w8")])
# 12 sister finds the last bone under the biggest pile
b("One night, my sister found the last bone. Under the biggest pile in town.", set=BTE, look=HW,
  place={"sis": [0, -18, 0], "me": [4, -15, -60]}, frames=[CRATER],
  do=[P("sis", "headscrub", 0, face="sus"), HOLD("sis", "bone_small", "w6"), P("sis", "ta-da", "w6", face="joy"), F("me", "shock", "w7")],
  fx=[dict(kind="aura", at="w6", **{"from": "sis"}, color="#ffd36a", dur=1.4, size=0.9, sfx="sparkle")], life=[0, 0],
  shots=[prop("crater", "wide", 0, az=0), sh("sis", "medium", "chest", 0, "w5")])
# 13 it was warm and ticking
b("It was warm. And it was ticking.", set=BTE, look=HW, place={"sis": [0, -20, 0], "me": [3.2, -19, -50]},
  do=[HOLD("sis", "bone_small", 0), F("sis", "sus", 0), F("me", "worried", "w4")],
  fx=[dict(kind="aura", at=0, **{"from": "sis"}, color="#ffd36a", dur=2.4, size=0.6, sfx="ding")], life=[0, 0],
  sfx=[["ding", "w4", 0.5], ["ding", "w5", 0.5], ["ding", "w6", 0.5]],
  shots=[sh("sis", "close", "chest", 10, 0), sh("me", "close", "chest", -20, "w4")])
# 14 she bit it
b("She bit it.", set=BTE, look=HW, place={"sis": [0, -20, 0], "me": [3.2, -19, -50]},
  do=[EAT("sis", 0), F("sis", "squareteeth", 0.3), F("me", "terror", 0.5)], life=[0, 0], sfx=[["crunch", 0.4, 1.0]],
  shots=[sh("sis", "xclose", "chest", 0, 0)])
# 15 the ground shakes; the mountain cracks; something climbs out
b("The ground shook. The bone mountain cracked open... and something climbed out.", set=BTE, look=HW,
  place={"sis": [-2.4, 0, 180], "me": [2.4, 0, 180]}, frames=[CRATER, GUARD],
  turkeys=[GUARDIAN(show="w7", z_keys=[["w7", -18], ["end", 0]])],
  do=[dict(who="sis", do="backwards", at=0, dist=4, dur=1.2), dict(who="me", do="backwards", at=0.1, dist=4, dur=1.2), F("sis", "terror", 0), F("me", "terror", 0),
      dict(who="me", do="fall_back", at="w8")],
  fx=[dict(kind="bolt", at="w5", **{"from": [0, -30]}, z=30, to=[0, -24], z_to=0, color="#ffd36a", dur=0.35, size=1.0),
      dict(kind="aura", at="w7", **{"from": [0, -22]}, color="#ffd36a", dur=2.0, size=2.4)], life=[0, 0],
  sfx=[["thud", 0, 1.0], ["thud", "w4", 1.0], ["rise", "w7", 1.0]],
  shots=[spot(0, 1, "wide", "chest", az=180, kick="w1"), prop("crater", "wide", "w4", az=0, h="ground"), prop("guard", "wide", "w8", az=0, h="ground")])
# 16 pumpkins roll; the whole town screams and runs
b("Pumpkins rolled down the street. The whole town woke up screaming.", set=BTE, look=HW,
  place={"pip": [-4, -2, 0], "theo": [3, -3, 0], "mom": [-8, -4, 20], "dad": [8, -3, -20], "grandma": [0, -6, 0]},
  turkeys=[GUARDIAN()],
  do=[F("pip", "scream", 0), dict(who="pip", do="run", to=[-10, 22], at=0, stop=False), F("theo", "terror", 0),
      dict(who="theo", do="run", to=[5, 8], at=0.2), dict(who="theo", do="fall", at="w5", face="pain"),
      F("mom", "scream", 0), dict(who="mom", do="run", to=[-20, 20], at=0.1, stop=False), F("dad", "scream", 0),
      dict(who="dad", do="run", to=[22, 20], at=0.15, stop=False), F("grandma", "smug", 0), EAT("grandma", "w6")],
  props=[dict(prop="soccer_ball", pos=[-6, -6, 0], path=[[0, -6, -6, 0], ["end", 4, 16, 720]])], life=[3, 0], sfx=[["thud", "w5", 0.7]],
  shots=[spot(0, 2, "wide", "chest", az=0), sh("grandma", "medium", "chest", 0, "w6")])
# 17 a monster made of every bone we ate
b("A monster. Made of every bone we ever ate.", set=BTE, look=HW, place={"sis": [-2.4, -3, 180], "me": [2.4, -3, 180]},
  turkeys=[GUARDIAN()], frames=[GUARD, HEAD],
  do=[F("sis", "terror", 0), F("me", "terror", 0), P("sis", "hands_on_head", "w4", face="terror")], life=[0, 0], sfx=[["rise", 0, 0.8]],
  shots=[prop("guard", "wide", 0, az=0, h="ground"), prop("head", "close", "w4", az=0)])
# 18 the mayor runs first with all his money
b("The mayor screamed and ran first, with all his money.", set=BTE, look=HW, place={"mayor": [-3, -4, 120], "pip": [4, -2, 150]},
  turkeys=[GUARDIAN()],
  do=[F("mayor", "scream", 0), HOLD("mayor", "money_bag", 0), dict(who="mayor", do="run", to=[-24, 14], at=0.2, stop=False),
      F("pip", "terror", 0), dict(who="pip", do="run", to=[20, 14], at=0.3, stop=False)],
  props=[dict(prop="money_bag", pos=[-6, -3, 0], path=[[0, -6, -3, 0], ["end", -18, 8, 300]])], life=[0, 0],
  shots=[sh("mayor", "medium", "chest", 50, 0, follow=True), spot(-6, 2, "wide", "chest", at="w5", az=0)])
# 19 it looked at me, my sister, our square teeth
b("The monster looked at me. At my sister. At our square teeth.", set=BTE, look=HW, place={"sis": [-2.4, -10, 180], "me": [2.4, -10, 180]},
  turkeys=[GUARDIAN()], frames=[HEAD],
  do=[F("me", "terror", 0), F("sis", "terror", "w5"), F("me", "squareteeth", "w8"), F("sis", "squareteeth", "w8")], life=[0, 0],
  shots=[prop("head", "close", 0, az=0), sh("me", "close", "chest", 180, "w3"), sh("sis", "close", "chest", 180, "w5"), spot(0, -10, "medium", "chest", at="w8", az=180)])
# 20 it smiled with the same teeth
b("And then... it smiled. With the exact same teeth.", set=BTE, look=HW, place={"sis": [-2.4, -10, 180], "me": [2.4, -10, 180]},
  turkeys=[GUARDIAN()], frames=[HEAD],
  fx=[dict(kind="eye", at="w3", **{"from": [-1.0, -20.1]}, z=16.2, color="#ffd36a", dur=2.0, size=0.6, sfx="sparkle"),
      dict(kind="eye", at="w3", **{"from": [1.0, -20.1]}, z=16.2, color="#ffd36a", dur=2.0, size=0.6, sfx="sparkle")],
  life=[0, 0], sfx=[["sparkle", "w5", 0.6]],
  shots=[prop("head", "close", 0, az=0), prop("head", "xclose", "w5", az=0)])
# 21 Criminal: are you the treasure?
b("Wait... are you the treasure?", set=BTE, look=HW, place={"me": [2.4, -10, 180], "sis": [-2.4, -10, 180]},
  turkeys=[GUARDIAN()],
  do=[T("me", None, "squareteeth"), dict(who="sis", do="look", turn=20, at=0.3), F("sis", "sus", 0.3)], life=[0, 0],
  shots=[sh("me", "close", "chest", 180, 0)])
# 22 it opened its ribcage: mountains of gold
b("It opened its giant ribcage. Inside, there was gold. Mountains of gold.", set=BTE, look=HW, place={"sis": [-2.4, -10, 180], "me": [2.4, -10, 180]},
  turkeys=[GUARDIAN(hide="w2"), GUARDIAN_OPEN(show="w2")], frames=[CHEST, GUARD],
  fx=[dict(kind="aura", at="w2", **{"from": [0, -21]}, z=7, color="#ffd36a", dur=2.5, size=2.0, sfx="sparkle")],
  do=[F("me", "shock", "w2"), F("sis", "joy", "w6"), P("sis", "both_arms_up", "w8", face="joy"), P("me", "both_arms_up", "w9", face="joy")],
  life=[0, 0], sfx=[["sparkle", "w2", 0.9], ["rise", "w2", 0.7]],
  shots=[prop("guard", "wide", 0, az=0, h="ground"), prop("chest", "medium", "w2", az=0), spot(0, -10, "medium", "chest", at="w8", az=180)])
# 23 never a monster: the guardian of the bones
b("It was never a monster. It was the guardian of the bones, waiting for someone to finish the job.", set=BTE, look="ct_dusk",
  place={"sis": [-2.4, -12, 180], "me": [2.4, -12, 180]}, turkeys=[GUARDIAN_OPEN()], frames=[GUARD],
  do=[F("me", "happy", 0), F("sis", "happy", 0), dict(who="sis", do="hop", at="w9"), dict(who="me", do="look", turn=-25, at="w12", face="smug")],
  life=[0, 0], shots=[prop("guard", "wide", 0, az=-20, h="ground"), spot(0, -12, "medium", "chest", at="w10", az=150)])
# 24 the richest family; the mayor eats bones
b("Now we are the richest family in town. And the mayor? He eats bones.", set=BT, look="ct_dusk",
  place={"me": [-8, 2, 20], "sis": [-2.2, 2, 0], "mom": [2.2, 2.5, -10], "dad": [6.5, 2.5, -15], "mayor": [9, 5, -40]},
  props=[dict(prop="gold_pile", pos=[-2, -2, 0]), dict(prop="gold_pile", pos=[3, -2.5, 0])],
  do=[P("me", "ta-da", 0, face="joy"), F("sis", "squareteeth", 0), P("sis", "both_arms_up", 0.3, face="joy"), F("mom", "joy", 0), F("dad", "joy", 0),
      EAT("mayor", "w8"), F("mayor", "sad", "w8")], life=[2, 1], sfx=[["sparkle", 0, 0.7], ["crunch", "w11", 0.7]],
  shots=[spot(0, 2, "wide", "chest", az=0), sh("mayor", "close", "chest", -20, "w8")])
# 25 grandma still eats 100 a day, for fun
b("Grandma still eats a hundred bones a day. Just for fun.", set=DR, place=SEATED(grandma="chair3"),
  props=PLATES("chair3") + [dict(prop="plate_bone", pos=[1.8, -5.8, 3.05]), dict(prop="plate_bone", pos=[-1.8, -5.8, 3.05]), dict(prop="plate_bone", pos=[3.6, -6.4, 3.05])],
  do=DINE("grandma", "chair3", "squareteeth", until="w9") + [P("grandma", "flex_r", "w9", face="squareteeth")], life=[0, 0],
  sfx=[["crunch", "w3", 0.6], ["crunch", "w6", 0.6]],
  shots=[sh("grandma", "medium", "chest", 0, 0), sh("grandma", "close", "chest", 0, "w7")])
# 26 question
b("Would YOU eat bones for a treasure? Comment below.", set=BT, look="ct_dusk", place={"me": [-2.3, 2, 10], "sis": [2.3, 2, -10]},
  do=[HOLD("me", "bone_small", 0), F("me", "squareteeth", 0), F("sis", "squareteeth", 0), dict(who="sis", do="wave", at="w6", face="joy")],
  signs=[dict(text="?", pos=[0, 2, 7], show="w2", size=1.3)], life=[1, 0],
  shots=[spot(0, 2, "medium", "chest", az=0)])

json.dump(dict(cast={"me": "criminal", "sis": "holly", "mom": "mom", "dad": "dad", "grandma": "grandma", "mayor": "mayor",
                     "pip": "pip", "theo": "theo"}, beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
