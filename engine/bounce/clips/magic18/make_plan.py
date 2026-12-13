import json
# MAGIC AT 18 (owner scenario 2026-12-14): magic comes on your 18th birthday; villain-magic = Magic Police take you.
B = []
def b(text, **k): B.append(dict(text=text, **k))
def sh(on=None, size="medium", h="chest", az=0, at=0, **k):
    d = dict(size=size, height=h, az=az, at=at, world_az=True, **k)
    if on is not None: d["on"] = on
    return d
def spot(x, y, size="wide", h="chest", at=0, **k): return dict(on=dict(x=x, y=y), size=size, height=h, at=at, **k)
F = lambda who, face, at=0: dict(who=who, do="face", face=face, at=at)
P = lambda who, pose, at=0, face=None, **k: dict(who=who, do="pose", pose=pose, at=at, **({"face": face} if face else {}), **k)
T = lambda who, to, face, lf=None, at=0, **k: dict(who=who, do="talk", to=to, at=at, face=face, **({"listen_face": lf} if lf else {}), **k)
W = lambda who, to, at=0, **k: dict(who=who, do="walk", to=to, at=at, **k)
MC, HQ = "ct_magiccity", "ct_magiccity_hq"
RED, BLUE, WATER, GOLD, GREEN, ICE = "#ff2a3a", "#5ab0ff", "#4fc8ff", "#ffd23a", "#7aff7a", "#bff4ff"

# 0 hook: the city full of magic
b("In this world, nobody is born with magic.", set=MC, look="ct_dusk",
  place={"rosa": [-6, 1, 30], "kai": [6, 4, -30], "me": [-9, 6.5, -90]},
  do=[F("rosa", "happy", 0), P("rosa", "hold_forward", 0, face="happy"), F("kai", "smug", 0), P("kai", "both_arms_up", "w2", face="smug"),
      W("me", [-1, 6.5], 0.2), F("me", "blank", 0)],
  fx=[dict(kind="fire", at=0, **{"from": "rosa"}, to=[-3, -4], z_to=5, color=WATER, dur=1.2, size=0.9, power=1.0, aim=False),
      dict(kind="aura", at="w2", **{"from": "kai"}, color=GOLD, dur=1.6, size=0.9)],
  life=[5, 2], sfx=[["sparkle", 0, 0.7]],
  shots=[spot(0, 2, "wide", "high", az=0), sh("me", "medium", "chest", -60, "w4")])
# 1 18th birthday at midnight
b("You get it on your eighteenth birthday. At midnight.", set=MC, look="ct_dark",
  place={"theo": [0, 3, 0], "mia": [-3.8, 4.5, 30], "jax": [4.2, 5, -30]},
  props=[dict(prop="birthday_cake", pos=[0, 5.6, 0])],
  do=[F("theo", "happy", 0), F("mia", "happy", 0), F("jax", "happy", 0), P("jax", "both_arms_up", 0.3, face="happy"),
      P("theo", "both_arms_up", "w8", face="shock", keep=True), F("mia", "shock", "w8")],
  fx=[dict(kind="aura", at="w8", **{"from": "theo"}, color=GOLD, dur=1.6, size=1.1)],
  signs=[dict(text="00:00", pos=[0, -3, 9], show="w7", size=1.2)], life=[0, 0], sfx=[["sparkle", "w8", 0.8]],
  shots=[sh("theo", "medium", "chest", 0, 0), sh("theo", "close", "chest", 10, "w8")])
# 2 everyone got something
b("Everyone in my city got something.", set=MC, look="ct_dusk",
  place={"rosa": [-9, 3, 40], "kai": [8, 4, -40], "skye": [-3, 6, 10], "remy": [3, 6, -10]},
  do=[P("skye", "hold_forward", 0, face="happy"), P("remy", "point", 0.3, face="smug"), F("rosa", "happy", 0), F("kai", "happy", 0),
      dict(who="rosa", do="look", turn=30, at=0.5), dict(who="kai", do="wave", at=0.6)],
  fx=[dict(kind="aura", at=0, **{"from": "skye"}, color=GREEN, dur=1.8, size=0.8),
      dict(kind="bolt", at=0.4, **{"from": "remy"}, to=[3, -4], z_to=8, color=ICE, dur=0.6, size=0.7, power=1.0, aim=False)],
  life=[6, 2], shots=[spot(0, 4, "wide", "chest", az=0)])
# 3 Rosa waters the trees with water hands
b("Rosa got water hands.", set=MC, look="ct_dusk", place={"rosa": [2, -12.8, 90]},
  do=[F("rosa", "happy", 0), P("rosa", "hold_forward", 0.2, face="happy")],
  fx=[dict(kind="fire", at=0.3, **{"from": "rosa"}, to=[3.0, -14.2], z_to=3.5, color=WATER, dur=1.2, size=0.8, power=1.0, aim=False)],
  life=[2, 1], shots=[sh("rosa", "medium", "chest", 60, 0)])
# 4 Kai lifts a car with one finger
b("Kai can lift a car with one finger.", set=MC, look="ct_dusk", place={"kai": [0, 2, 0], "jax": [-4, 4, 40]},
  props=[dict(prop="city_car", pos=[0, -1.2, 0], path=[[0, 0, -1.2, 0, 0.0], ["w4", 0, -1.2, 0, 0.0], ["w7", 0, -1.2, 0, 6.0], ["end", 0, -1.2, 8, 6.4]])],
  do=[F("kai", "smug", 0), dict(who="kai", do="pose", pose="point", at="w3", face="smug", keep=True), F("jax", "shock", "w5"),
      P("jax", "hands_on_head", "w6", face="shock")],
  fx=[dict(kind="aura", at="w4", **{"from": "kai"}, color=GOLD, dur=1.4, size=0.8)],
  life=[2, 1], shots=[spot(0, 2, "wide", "ground", az=20), sh("jax", "close", "chest", 20, "w6")])
# 5 Mia's brother makes light
b("Little Mia's brother makes light.", set=MC, look="ct_dark", place={"theo": [2.2, 3, 90], "mia": [-2.2, 3.4, -90]},
  do=[T("mia", "theo", "happy", "happy"), P("theo", "hold_forward", "w3", face="happy")],
  fx=[dict(kind="aura", at="w3", **{"from": "theo"}, color=GOLD, dur=1.6, size=0.9)], life=[0, 0], sfx=[["sparkle", "w4", 0.6]],
  shots=[spot(0, 3.2, "medium", "chest", az=0), sh("theo", "close", "chest", 40, "w4")])
# 6 but one rule
b("But there is one rule.", set=HQ, look="ct_dusk", place={"cop": [-3, 2, 20], "cop2": [3, 2, -20]},
  do=[P("cop", "arms_crossed", 0, face="angry"), P("cop2", "hips", 0, face="angry"), dict(who="cop", do="look", turn=-15, at=0.6)],
  life=[2, 0], shots=[spot(0, 2, "wide", "ground", az=0)])
# 7 villain magic = police take you
b("If your magic matches the magic of an old villain... the Magic Police take you away. Forever.", set=HQ, look="ct_dark",
  place={"cop": [-4.5, 2, -90], "cop2": [4.5, 2, 90], "remy": [0, 2, 0]},
  do=[F("remy", "terror", 0), P("remy", "hold_forward", "w4", face="terror"), dict(who="cop", do="walk", to=[-3.2, 2], at="w8"),
      dict(who="cop2", do="walk", to=[3.2, 2], at="w8"), dict(who="remy", do="hold", item="cuffs", at="w10"), F("remy", "cry", "w12"),
      dict(who="remy", do="walk", to=[0, -14], at="w13", stop=False), dict(who="cop", do="walk", to=[-3.2, -13], at="w13", stop=False),
      dict(who="cop2", do="walk", to=[3.2, -13], at="w13", stop=False)],
  fx=[dict(kind="bolt", at="w4", **{"from": "remy"}, to=[0, -2], z_to=5, color="#8a3aff", dur=0.6, size=0.8, power=1.2, aim=False),
      dict(kind="bolt", at="w10", **{"from": "cop"}, to="remy", color=BLUE, dur=1.2, size=0.7, power=1.2, cast_pose="hold_forward")],
  life=[0, 0], sfx=[["thud", "w10", 0.7]],
  shots=[sh("remy", "medium", "chest", 0, 0), sh("remy", "close", "chest", 0, "w10"), spot(0, 0, "wide", "chest", at="w13", az=0)])
# 8 everyone believes
b("Because everyone believes you'll become just like him.", set=MC, look="ct_dusk",
  place={"rosa": [-4, 3, 50], "kai": [4, 3.5, -50], "skye": [0, 5, 0]},
  do=[T("rosa", "kai", "worried", "angry"), F("skye", "worried", 0), dict(who="skye", do="look", turn=-20, at="w4")],
  life=[3, 1], shots=[spot(0, 3.5, "medium", "chest", az=0), sh("skye", "close", "chest", 0, "w5")])
# 9 my birthday, the clock hits midnight
b("Tonight was my eighteenth birthday. The clock hit midnight.", set=MC, look="ct_dark",
  place={"me": [0, 3, 0], "mia": [-3.2, 5, 30], "jax": [3.6, 5, -30], "skye": [-6.8, 6.5, 30]},
  props=[dict(prop="birthday_cake", pos=[0, 5.4, 0])],
  do=[F("me", "happy", 0), F("mia", "happy", 0), F("jax", "happy", 0), F("skye", "happy", 0), P("jax", "both_arms_up", 0.2, face="happy"),
      dict(who="me", do="look", turn=-15, nod=-10, at="w5")],
  signs=[dict(text="00:00", pos=[0, -3, 9], show="w7", size=1.2)], life=[0, 0], sfx=[["tick", "w6", 0.6], ["tick", "w8", 0.8]],
  shots=[spot(0, 4, "medium", "chest", az=0), sh("me", "close", "chest", 0, "w6")])
# 10 my hands caught fire. Red fire.
b("And my hands... caught fire. Red fire.", set=MC, look="ct_dark", place={"me": [0, 3, 0]},
  do=[F("me", "shock", 0), P("me", "hold_forward", 0.3, face="shock", keep=True), F("me", "terror", "w4")],
  fx=[dict(kind="aura", at="w2", **{"from": "me"}, color=RED, dur=2.4, size=1.1),
      dict(kind="fire", at="w4", **{"from": "me"}, to=[0, 0], z_to=6, color=RED, dur=0.8, size=1.0, power=1.2, aim=False)],
  life=[0, 0], sfx=[["rise", "w2", 0.8]],
  shots=[sh("me", "close", "chest", 0, 0), sh("me", "medium", "ground", 15, "w2"), sh("me", "xclose", "chest", -10, "w4")])
# 11 same as the Ash King, who burned half this city (old mural on the billboard: red rune flare)
b("The same red fire as the Ash King. The villain who burned half this city.", set=MC, look="ct_dark",
  place={"me": [0, 3, 0]},
  do=[F("me", "terror", 0), P("me", "hands_on_head", "w8", face="terror")],
  fx=[dict(kind="fire", at="w5", **{"from": [-20, -20]}, z=24, to=[20, -20], z_to=18, color=RED, dur=1.6, size=2.0, power=1.6, aim=False),
      dict(kind="fire", at="w10", **{"from": [10, -22]}, z=20, to=[-15, -22], z_to=10, color=RED, dur=1.4, size=1.8, power=1.6, aim=False)],
  life=[0, 0], sfx=[["thud", "w5", 0.8]],
  shots=[spot(0, -8, "wide", "ground", az=0), sh("me", "close", "chest", 0, "w8")])
# 12 friends stepped back. Even Mia.
b("My friends stepped back. Even Mia.", set=MC, look="ct_dark",
  place={"me": [0, 2, 180], "mia": [-2, -1.5, -20], "jax": [2.4, -1.2, 20], "skye": [-5.6, -0.5, -40]},
  do=[F("mia", "terror", 0), F("jax", "terror", 0), F("skye", "terror", 0), dict(who="jax", do="backwards", dist=2.5, at=0.2),
      dict(who="skye", do="backwards", dist=2.5, at=0.3), dict(who="mia", do="backwards", dist=2.2, at="w5"), F("mia", "cry", "w5"),
      P("me", "hold_forward", 0, face="sad", keep=True)],
  fx=[dict(kind="aura", at=0, **{"from": "me"}, color=RED, dur=2.4, size=0.7)], life=[0, 0],
  shots=[sh("jax", "medium", "chest", 0, 0), sh("mia", "close", "chest", 0, "w5")])
# 13 sirens
b("Then I heard the sirens.", set=HQ, look="ct_dark", place={"me": [0, 3, 180]},
  do=[F("me", "shock", 0), dict(who="me", do="look", turn=-40, at=0.3), F("me", "terror", "w3")],
  life=[0, 0], sfx=[["rise", 0.2, 0.8]],
  shots=[spot(5, -8, "wide", "chest", az=0), sh("me", "close", "chest", 180, "w3")])
# 14 police line
b("Magic Police! Hands where we can see them!", set=HQ, look="ct_dark",
  place={"cop": [-4, 1, -90], "cop2": [-7.5, -2.5, -70], "me": [3, 1.5, 90]},
  do=[T("cop", "me", "furious", "terror"), P("cop", "point", "w2", face="furious"), P("cop2", "hold_forward", 0.3, face="angry"),
      P("me", "hold_forward", "w2", face="terror")],
  fx=[dict(kind="aura", at=0, **{"from": "cop2"}, color=BLUE, dur=2.6, size=0.7)],
  life=[0, 0], shots=[sh("cop", "medium", "chest", -50, 0), sh("me", "close", "chest", 60, "w3")])
# 15 I ran: across the street, past the shops, under the lanterns
b("I ran. Across the street, past the shops, under the floating lanterns.", set=MC, look="ct_dark",
  place={"me": [-24, -6, -90], "cop": [-34, -6, -90], "cop2": [-37, -9, -90]},
  do=[F("me", "terror", 0), dict(who="me", do="run", to=[30, -6], at=0, stop=False), F("cop", "furious", 0),
      dict(who="cop", do="run", to=[20, -6], at=0.4, stop=False), F("cop2", "angry", 0), dict(who="cop2", do="run", to=[18, -9], at=0.6, stop=False)],
  life=[4, 1], sfx=[["whoosh", 0, 0.6]],
  shots=[sh("me", "medium", "chest", -70, 0, follow=True), sh("cop", "medium", "chest", -60, "w5", follow=True), sh("me", "wide", "high", -80, "w8", follow=True)])
# 16 blue chains fly over my head
b("Blue chains flew over my head.", set=MC, look="ct_dark", place={"me": [-6, -6, -90], "cop": [-16, -6, -90]},
  do=[F("me", "terror", 0), dict(who="me", do="run", to=[16, -6], at=0, stop=False), F("cop", "furious", 0),
      dict(who="cop", do="run", to=[2, -6], at=0, stop=False), dict(who="me", do="jump", dx=3, dy=0, height=2.5, at="w2")],
  fx=[dict(kind="bolt", at="w1", **{"from": "cop"}, to=[4, -6], z_to=4, color=BLUE, dur=0.6, size=0.8, power=1.3, cast_pose="point"),
      dict(kind="bolt", at="w4", **{"from": "cop"}, to=[9, -6], z_to=3, color=BLUE, dur=0.6, size=0.8, power=1.3, cast_pose="point")],
  life=[0, 0], shots=[dict(on="fx:0", size="wide", height="chest", at="w1", az=70, follow=True, world_az=True), sh("me", "medium", "chest", -60, "w4", follow=True)])
# 17 cornered at HQ
b("They cornered me in front of their headquarters.", set=HQ, look="ct_dark",
  place={"me": [0, -6, 0], "cop": [-6, -1, -120], "cop2": [6, -1, 120], "chief": [9, 2, 120]},
  do=[F("me", "terror", 0), dict(who="me", do="backwards", dist=2.0, at=0.2), F("cop", "angry", 0), F("cop2", "angry", 0),
      P("cop", "hold_forward", 0.3, face="angry"), P("cop2", "hold_forward", 0.4, face="angry"), W("chief", [2.4, 2.2], "w3"), F("chief", "angry", 0)],
  fx=[dict(kind="aura", at=0, **{"from": "cop"}, color=BLUE, dur=3.0, size=0.6), dict(kind="aura", at=0, **{"from": "cop2"}, color=BLUE, dur=3.0, size=0.6)],
  life=[0, 0], shots=[spot(0, -4, "wide", "chest", az=0), sh("me", "close", "chest", -10, "w4")])
# 18 chief: turn yourself in
b("Just turn yourself in, kid.", set=HQ, look="ct_dark", place={"chief": [-2, -3, -90], "me": [2, -3.4, 90]},
  do=[T("chief", "me", "angry", "terror"), dict(who="chief", do="hold", item="cuffs", at=0.3)], life=[0, 0],
  shots=[sh("chief", "medium", "chest", -40, 0), sh("me", "close", "chest", 40, "w3")])
# 19 gas truck explodes behind them
b("And then, behind them, a gas truck exploded.", set=HQ, look="ct_dark",
  place={"chief": [-2, -3, -90], "me": [2, -3.4, 90], "cop": [-6, -1, -60], "cop2": [6, -1, 60]},
  props=[dict(prop="gas_truck", pos=[14, -9, 0], yaw=0)],
  do=[F("me", "shock", "w6"), dict(who="chief", do="turn", yaw=0, at="w6"), dict(who="cop", do="fall_back", at="w6+0.2"),
      dict(who="cop2", do="fall", at="w6+0.25", face="pain"), F("chief", "shock", "w6")],
  fx=[dict(kind="fire", at="w6", **{"from": [14, -9]}, z=2, to=[14, -9], z_to=12, color="#ff7a1a", dur=2.0, size=2.6, power=2.0, aim=False),
      dict(kind="aura", at="w6", **{"from": [14, -9]}, color="#ff7a1a", dur=2.0, size=2.4)],
  life=[0, 0], sfx=[["thud", "w6", 1.0]],
  shots=[sh("chief", "medium", "chest", -70, 0), spot(10, -6, "wide", "chest", at="w6", az=0)])
# 20 fire everywhere, a bus full of kids in the middle
b("Fire everywhere. And a bus full of kids right in the middle.", set=HQ, look="ct_dark", bus_park=[[-16, -9, 0]],
  place={"mia": [-8, -4.6, 0], "theo": [-4.6, -4.8, 10]},
  props=[dict(prop="gas_truck", pos=[14, -9, 0], yaw=0)],
  do=[F("mia", "scream", 0), F("theo", "terror", 0), P("mia", "hands_on_head", "w4", face="scream")],
  fx=[dict(kind="fire", at=0, **{"from": [14, -9]}, z=2, to=[14, -9], z_to=10, color="#ff7a1a", dur=3.5, size=2.2, power=1.8, aim=False),
      dict(kind="fire", at=0.4, **{"from": [6, -10]}, z=0, to=[2, -9], z_to=5, color="#ff7a1a", dur=3.0, size=1.6, power=1.6, aim=False),
      dict(kind="fire", at=1.0, **{"from": [0, -11]}, z=0, to=[-4, -10], z_to=4, color="#ff7a1a", dur=2.5, size=1.6, power=1.6, aim=False)],
  life=[0, 0], shots=[spot(-6, -5, "wide", "chest", az=15), sh("mia", "close", "chest", 0, "w4")])
# 21 their water magic wasn't enough
b("Their water magic wasn't enough.", set=HQ, look="ct_dark", place={"cop": [7, -2, -135], "rosa": [10.5, -0.5, -135]},
  props=[dict(prop="gas_truck", pos=[14, -9, 0], yaw=0)],
  do=[P("cop", "hold_forward", 0, face="angry"), P("rosa", "hold_forward", 0.2, face="terror")],
  fx=[dict(kind="fire", at=0, **{"from": [14, -9]}, z=2, to=[14, -9], z_to=10, color="#ff7a1a", dur=2.0, size=2.2, power=1.8, aim=False),
      dict(kind="fire", at=0.2, **{"from": "cop"}, to=[14, -9], z_to=3, color=WATER, dur=1.2, size=0.7, power=1.0, aim=False),
      dict(kind="fire", at=0.5, **{"from": "rosa"}, to=[13, -9], z_to=3, color=WATER, dur=1.2, size=0.7, power=1.0, aim=False)],
  life=[0, 0], shots=[spot(9, -1, "medium", "chest", az=-60)])
# 22 I didn't think. raised my red fire, pulled every flame
b("I didn't think. I raised my red fire... and pulled every flame in the street into my hands.", set=HQ, look="ct_dark",
  place={"me": [0, -4, 90]}, props=[dict(prop="gas_truck", pos=[14, -9, 0], yaw=0)],
  do=[F("me", "angry", 0), P("me", "both_arms_up", "w3", face="furious", keep=True), P("me", "hold_forward", "w9", face="furious", keep=True)],
  fx=[dict(kind="aura", at="w3", **{"from": "me"}, color=RED, dur=3.0, size=1.3),
      dict(kind="fire", at="w8", **{"from": [14, -9]}, z=6, to="me", color="#ff7a1a", dur=0.9, size=1.8, power=1.6, aim=False),
      dict(kind="fire", at="w10", **{"from": [-4, -10]}, z=4, to="me", color="#ff7a1a", dur=0.9, size=1.6, power=1.6, aim=False),
      dict(kind="fire", at="w12", **{"from": [6, -11]}, z=4, to="me", color=RED, dur=0.9, size=1.6, power=1.6, aim=False)],
  life=[0, 0], sfx=[["rise", "w3", 0.9], ["whoosh", "w8", 0.8]],
  shots=[sh("me", "close", "chest", 90, 0), sh("me", "wide", "ground", 60, "w3"), dict(on="fx:1", size="wide", height="chest", at="w8+0.05", az=20, follow=True, world_az=True),
         sh("me", "medium", "chest", 100, "w12")])
# 23 every single one
b("Every single one.", set=HQ, look="ct_dark", place={"me": [0, -4, 0]},
  do=[P("me", "hold_forward", 0, face="furious", keep=True), F("me", "angry", "w2")],
  fx=[dict(kind="aura", at=0, **{"from": "me"}, color=RED, dur=1.4, size=1.4)], life=[0, 0], sfx=[["thud", "w2", 0.8]],
  shots=[sh("me", "xclose", "chest", 0, 0)])
# 24 smoke clears, kids safe
b("When the smoke cleared, the kids were safe.", set=HQ, look="ct_dusk", bus_park=[[-16, -9, 0]],
  place={"mia": [-5.5, -4, 30], "theo": [-1, -4.4, 0], "jax": [-10, -3.6, 40]},
  do=[F("mia", "happy", "w4"), F("theo", "happy", "w4"), F("jax", "happy", "w4"), P("theo", "both_arms_up", "w5", face="happy"),
      dict(who="mia", do="jump", dx=0, dy=0, height=2, at="w6")],
  life=[0, 0], shots=[spot(-4, -4, "wide", "chest", az=0), sh("mia", "close", "chest", 20, "w6")])
# 25 chief walks up, takes off cuffs
b("The chief walked up to me. And took off my cuffs.", set=HQ, look="ct_dusk",
  place={"chief": [-5, -1, -90], "me": [1.8, -1.5, 90]},
  do=[W("chief", [-1.2, -1.2], 0), F("chief", "worried", 0), F("me", "sad", 0), dict(who="me", do="hold", item="cuffs", at=0, until="w7"),
      dict(who="chief", do="hold", item="cuffs", at="w7"), F("me", "shock", "w8")],
  life=[0, 0], sfx=[["pop", "w8", 0.5]],
  shots=[spot(-1, -1.3, "medium", "chest", az=0), sh("me", "close", "chest", 25, "w7")])
# 26 chief: magic doesn't decide who you are
b("Magic doesn't decide who you are, son. You do.", set=HQ, look="ct_dusk", place={"chief": [-1.4, -1.2, -90], "me": [1.6, -1.4, 90]},
  do=[T("chief", "me", "happy", "teary"), P("chief", "point", "w6", face="smug")], life=[0, 0],
  shots=[sh("chief", "medium", "chest", -40, 0), sh("me", "close", "chest", 10, "w6")])
# 27 now I wear a badge
b("Now I wear a badge.", set=HQ, look="ct_weird", place={"me": [0, 2, 0], "cop": [-3, 3, 20], "chief": [3.8, 3, -20]},
  do=[F("me", "smug", 0), dict(who="me", do="hold", item="badge", at=0.2), P("cop", "arms_crossed", 0, face="happy"), F("chief", "happy", 0)],
  life=[2, 1], sfx=[["sparkle", 0.3, 0.7]], shots=[sh("me", "medium", "chest", 0, 0), sh("me", "close", "chest", 10, 0.9)])
# 28 tonight another kid turns 18
b("But tonight, another kid turns eighteen. And this time, I'm the one with the cuffs.", set=MC, look="ct_dark",
  place={"remy": [0, 3, 0], "me": [-6, 6, 60]},
  props=[dict(prop="birthday_cake", pos=[0, 5.6, 0])],
  do=[F("remy", "happy", 0), P("remy", "both_arms_up", "w5", face="shock", keep=True), F("me", "worried", "w7"), dict(who="me", do="hold", item="cuffs", at="w9")],
  fx=[dict(kind="aura", at="w5", **{"from": "remy"}, color="#8a3aff", dur=2.0, size=1.0)],
  signs=[dict(text="00:00", pos=[0, -3, 9], show="w3", size=1.2)], life=[0, 0], sfx=[["rise", "w5", 0.7]],
  shots=[sh("remy", "medium", "chest", 0, 0), sh("me", "close", "chest", 50, "w8")])
# 29 would you trust him?
b("Would you trust him? Comment below.", set=MC, look="ct_dark", place={"me": [-1.8, 3, -60], "remy": [1.9, 3.2, 60]},
  do=[T("me", "remy", "worried", "teary"), P("remy", "hold_forward", "w2", face="teary")],
  fx=[dict(kind="aura", at=0, **{"from": "remy"}, color="#8a3aff", dur=2.0, size=0.6)],
  signs=[dict(text="?", pos=[0, 1, 8], show="w3", size=1.4)], life=[0, 0],
  shots=[spot(0, 3, "medium", "chest", az=0), spot(0, 3, "wide", "high", at="w3", az=0)])

json.dump(dict(cast={"me": "criminal", "rosa": "rosa", "kai": "kai", "mia": "mia", "theo": "theo", "jax": "jax", "skye": "skye",
                     "remy": "remy", "cop": "cop", "cop2": "cop2", "chief": "chief"},
               extras=["ben", "dad", "mom", "lily", "nora", "zoe", "pip", "holly", "ivy", "gary", "dex", "grandma"],
               beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
