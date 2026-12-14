import json
# SIDE CHARACTER ep3: the academy hunts Ren; Criminal must choose a side.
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
WINGS = lambda show="w0", **k: {**dict(id="wings", at="ren", trail="ren", style="wings", scale=1.0, show=show, flap=1.1, flap_amp=12, flap_base=26), **k}
MC, TT, TS, AE = "ct_magiccity", "ct_towertop", "ct_towerstairs", "ct_arcane_empty"
BLUE, RED, ORANGE = "#7ad7ff", "#ff2a3a", "#ff7a1a"
WANTED = [dict(text="WANTED: REN", pos=[-14, -16.6, 8.5], size=0.9, color="#ef4444"), dict(text="WANTED: REN", pos=[16, -16.6, 8.5], size=0.9, color="#ef4444")]

# 0 hook: teachers fly over the city hunting
b("The next morning, the whole academy was hunting Ren.", set=MC, look="ct_dusk",
  place={"t1": [-20, -6, -90], "t3": [18, -4, 90], "jax": [-4, 3, 20], "skye": [3, 4, -20]},
  do=[dict(who="t1", do="fly", to=[-2, -6], height=10, take_off=False, land=False, at=0, until="end"), F("t1", "angry", 0), P("t1", "hold_forward", 0.3, face="angry"),
      dict(who="t3", do="fly", to=[6, -5], height=12, take_off=False, land=False, at=0.2, until="end"), F("t3", "angry", 0),
      F("jax", "shock", 0), dict(who="jax", do="look", turn=0, nod=-25, at=0.3), F("skye", "worried", 0), dict(who="skye", do="look", turn=-20, nod=-20, at=0.5)],
  life=[5, 2], sfx=[["whoosh", 0, 0.9]],
  shots=[sh("t1", "wide", "ground", -70, 0, follow=True), spot(0, 2, "wide", "ground", at="w5", az=0)])
# 1 wanted posters, reward
b("Wanted posters on every wall. Reward: a free pass on every exam.", set=MC, look="ct_dusk",
  place={"jax": [-2, 2, 180], "skye": [2, 2.5, 180], "remy": [7.5, 3.5, 160]}, signs=WANTED,
  do=[F("jax", "shock", 0), P("jax", "point", 0.4, face="shock"), F("skye", "happy", "w4"), P("skye", "both_arms_up", "w6", face="happy"),
      dict(who="remy", do="jump", dx=0, dy=0, height=2, at="w7"), F("remy", "happy", "w7")],
  life=[3, 1], shots=[spot(0, -8, "wide", "chest", az=0), sh("skye", "medium", "chest", 180, "w5"), sh("remy", "close", "chest", 160, "w8")])
# 2 guess who knew: me
b("And guess who knew where he was hiding? Me.", set=MC, look="ct_dusk", place={"me": [-6, 4, -90]},
  do=[dict(who="me", do="walk", to=[1, 4], at=0), F("me", "sus", 0), F("me", "smug", "w8"), dict(who="me", do="look", turn=15, at="w8")],
  life=[3, 1], shots=[sh("me", "medium", "chest", -60, 0, follow=True), sh("me", "close", "chest", -20, "w8")])
# 3 hid him on the clock tower roof
b("I hid him on the roof of the old clock tower.", set=TT, look="ct_dark", place={"ren": [2, -3, 0], "me": [-9, 2, -90]},
  turkeys=[WINGS(hide="w0")],
  do=[dict(who="ren", do="sit", at=0), F("ren", "sad", 0), dict(who="me", do="walk", to=[-1.5, -1.5], at=0.2), F("me", "worried", 0)],
  life=[0, 0], shots=[spot(0, -2, "wide", "high", az=0), sh("ren", "medium", "chest", 0, "w6")])
# 4 Ren: why are you helping me?
b("Why are you helping me?", set=TT, look="ct_dark", place={"ren": [1.6, -1.2, 90], "me": [-1.6, -2.4, -90]},
  do=[T("ren", "me", "teary", "worried")], life=[0, 0],
  shots=[sh("ren", "close", "chest", 50, 0)])
# 5 me: because nobody ever helped me
b("Because nobody ever helped me.", set=TT, look="ct_dark", place={"ren": [1.6, -2.4, 90], "me": [-1.6, -2.2, -90]},
  do=[T("me", "ren", "sad", "teary"), F("me", "smug", "w4")], life=[0, 0],
  shots=[sh("me", "close", "chest", -40, 0), spot(0, -2.3, "medium", "chest", at="w3", az=0)])
# 6 the door burst open: teachers storm up the stairs
b("Then the door burst open.", set=TS, look="ct_dark", place={"t2": [7, 4, -60], "t1": [10, 6, -60], "t3": [12, 3, -60]},
  do=[dict(who="t2", do="run", to=[-2, -1], at=0), F("t2", "furious", 0), dict(who="t1", do="run", to=[2, 2], at=0.15), F("t1", "angry", 0),
      dict(who="t3", do="run", to=[5.5, -2.5], at=0.3), F("t3", "angry", 0)],
  life=[0, 0], sfx=[["thud", "w3", 1.0]],
  shots=[sh("t2", "wide", "chest", 110, 0, follow=True)])
# 7 the principal and ten teachers
b("The principal. And ten teachers behind him.", set=TT, look="ct_dark",
  place={"t2": [-12, 1, -90], "t1": [-14, 4, -90], "t3": [-14, -2, -90], "t4": [-16, 2, -90], "t5": [-16, -4, -90], "me": [1, -2, 90], "ren": [4, -3, 90]},
  do=[dict(who="t2", do="walk", to=[-5, 0], at=0), F("t2", "furious", 0), dict(who="t1", do="walk", to=[-7, 3], at=0.2), dict(who="t3", do="walk", to=[-7, -3], at=0.3),
      dict(who="t4", do="walk", to=[-9, 1.5], at="w2"), dict(who="t5", do="walk", to=[-9, -4], at="w3"), F("t1", "angry", 0), F("t3", "angry", 0), F("t4", "angry", 0), F("t5", "angry", 0),
      F("me", "shock", 0), F("ren", "terror", 0)],
  life=[0, 0], shots=[sh("t2", "medium", "chest", -60, 0, follow=True), spot(-5, 0, "wide", "chest", at="w2", az=-30)])
# 8 principal: step away from him, boy
b("Step away from him, boy. Or you go down with him.", set=TT, look="ct_dark",
  place={"t2": [-4, -0.5, -90], "me": [1, -1.5, 90], "ren": [4, -3, 90]},
  do=[T("t2", "me", "furious", "worried"), P("t2", "point", "w5", face="furious"), F("ren", "terror", 0)], life=[0, 0],
  shots=[sh("t2", "medium", "chest", -50, 0), sh("me", "close", "chest", 25, "w5")])
# 9 a choice: hand Ren over, become the hero
b("He gave me a choice. Hand Ren over, and become the hero of the academy.", set=TT, look="ct_dark",
  place={"t2": [-4, -0.5, -90], "me": [1, -1.8, 90], "ren": [4.2, -1.0, 90]},
  do=[P("t2", "hold_forward", "w4", face="smug"), F("me", "worried", 0), dict(who="me", do="look", turn=-60, at="w5"), dict(who="me", do="look", turn=0, at="w8")],
  life=[0, 0], shots=[sh("me", "close", "chest", 25, 0), sh("t2", "medium", "chest", -50, "w4"), sh("ren", "close", "chest", 40, "w8")])
# 10 for one second I wanted it: the cheering crowd daydream
b("For one second... I wanted it. Everyone would finally know my name.", set=MC, look="ct_weird",
  place={"me": [0, 2, 0], "jax": [-4.5, -2, 20], "skye": [4.5, -2.5, -20], "remy": [-9, -4.5, 30], "tess": [10.5, -5, -30], "kai": [0, -6, 0]},
  do=[F("me", "happy", 0), P("me", "both_arms_up", "w5", face="happy")]
     + [P(w, "both_arms_up", 0.1 * i, face="happy") for i, w in enumerate(("jax", "skye", "remy", "tess", "kai"))]
     + [dict(who=w, do="jump", dx=0, dy=0, height=2, at=0.8 + 0.2 * i) for i, w in enumerate(("jax", "skye", "kai"))],
  life=[0, 0], sfx=[["sparkle", "w5", 0.7]],
  shots=[sh("me", "close", "chest", 0, 0), spot(0, -1, "wide", "chest", at="w5", az=0)])
# 11 Ren didn't fight, just nodded
b("Ren didn't fight. He just nodded.", set=TT, look="ct_dark", place={"ren": [4.2, -1.0, 90], "me": [1, -1.8, -90]},
  do=[F("ren", "sad", 0), dict(who="ren", do="nod", at="w4"), F("me", "worried", 0)], life=[0, 0],
  shots=[sh("ren", "close", "chest", 50, 0)])
# 12 Ren: it's okay. go.
b("It's okay. Go.", set=TT, look="ct_dark", place={"ren": [3.4, -1.0, 90], "me": [0.4, -2.0, -90]},
  do=[T("ren", "me", "cry", "sad")], life=[0, 0],
  shots=[sh("ren", "close", "chest", 35, 0), sh("ren", "xclose", "chest", 30, "w2")])
# 13 I lit my hands: not handing anyone over
b("That's when I lit my hands. I'm not handing anyone over.", set=TT, look="ct_dark",
  place={"me": [0.5, -1.8, -90], "ren": [3.4, -2.8, -90], "t2": [-5, -0.5, -90], "t1": [-7, 3, -90], "t3": [-7, -3, -90]},
  do=[F("me", "angry", 0), dict(who="me", do="turn", yaw=90, at="w1"), P("me", "hold_forward", "w3", face="furious", keep=True), F("t2", "shock", "w5")],
  fx=[dict(kind="aura", at="w3", **{"from": "me"}, color=ORANGE, dur=2.4, size=1.1)], life=[0, 0], sfx=[["rise", "w3", 0.8]],
  shots=[sh("me", "close", "chest", -40, 0), sh("me", "medium", "ground", 20, "w3"), sh("t2", "close", "chest", -60, "w6")])
# 14 blue chains; wall of fire
b("Blue chains flew at us. I blocked them with a wall of fire.", set=TT, look="ct_dark",
  place={"me": [0.5, -1.8, 90], "ren": [3.4, -2.8, 90], "t2": [-4.5, 0, -90], "t1": [-7, 3.8, -90], "t3": [-7, -4.8, -90]},
  do=[F("t1", "furious", 0), F("t2", "furious", 0), F("t3", "furious", 0), F("me", "furious", 0)],
  fx=[dict(kind="bolt", at=0.1, **{"from": "t1"}, to="me", color=BLUE, dur=1.0, size=0.8, power=1.4, cast_pose="hold_forward", impact=False),
      dict(kind="bolt", at=0.25, **{"from": "t3"}, to="me", color=BLUE, dur=1.0, size=0.8, power=1.4, cast_pose="hold_forward", impact=False),
      dict(kind="bolt", at=0.4, **{"from": "t2"}, to="me", color=BLUE, dur=1.0, size=0.8, power=1.4, cast_pose="point", impact=False),
      dict(kind="fire", at="w7", **{"from": "me"}, to=[-2.5, -1.2], z_to=2, color=ORANGE, dur=1.4, size=2.0, power=1.8, cast_pose="hold_forward")],
  life=[0, 0], sfx=[["sparkle", 0.1, 0.7], ["whoosh", "w7", 1.0]],
  shots=[sh("t1", "medium", "chest", -80, 0), dict(on="fx:0", size="wide", height="chest", at=0.15, az=-20, follow=True, world_az=True),
         sh("me", "medium", "chest", 60, "w6"), dict(on="fx:3", size="wide", height="chest", at="w7+0.05", az=20, follow=True, world_az=True)])
# 15 Ren's wings open; red light + orange fire
b("Ren's wings opened. Red light and orange fire, together.", set=TT, look="ct_dark",
  place={"ren": [3.0, -0.6, 90], "me": [0.3, -2.2, 90]}, turkeys=[WINGS(show="w1", flap=2.2, flap_amp=22)],
  do=[F("ren", "angry", 0), P("ren", "both_arms_up", "w1", face="redeyes", keep=True), P("me", "hold_forward", 0, face="furious", keep=True)],
  fx=[dict(kind="aura", at="w1", **{"from": "ren"}, color=RED, dur=2.6, size=1.6), dict(kind="aura", at="w4", **{"from": "me"}, color=ORANGE, dur=2.0, size=1.2)],
  life=[0, 0], sfx=[["whoosh", "w1", 0.9], ["rise", "w4", 0.8]],
  shots=[sh("ren", "medium", "ground", 60, 0), spot(1.4, -2.2, "wide", "ground", at="w4", az=40)])
# 16 the whole tower shook
b("The whole tower shook.", set=TT, look="ct_dark", place={"ren": [2.6, -2.8, 90], "me": [0.3, -1.6, 90], "t1": [-7, 3, -90], "t3": [-7, -3, -90]},
  turkeys=[WINGS(flap=2.2, flap_amp=22)],
  do=[P("ren", "both_arms_up", 0, face="redeyes", keep=True), P("me", "hold_forward", 0, face="furious", keep=True), F("t1", "terror", 0), F("t3", "terror", 0)],
  fx=[dict(kind="aura", at=0, **{"from": "ren"}, color=RED, dur=1.8, size=2.0), dict(kind="bolt", at=0.3, **{"from": [0, -14]}, z=40, to=[0, -2], z_to=1, color=RED, dur=0.5, size=1.2)],
  life=[0, 0], sfx=[["thud", 0.2, 1.0], ["thud", 0.6, 0.9]],
  shots=[spot(0, -4, "wide", "high", az=0)])
# 17 chains shatter, teachers fly back down the stairs
b("The chains shattered, and the teachers flew back down the stairs.", set=TS, look="ct_dark",
  place={"t1": [-2, -1, -120], "t3": [-0.5, 3.5, -120], "t2": [6.5, -0.5, -120]},
  do=[F("t1", "terror", 0), F("t3", "terror", 0), F("t2", "terror", 0), dict(who="t1", do="fall_back", at="w4"), dict(who="t3", do="fall", at="w5", face="pain"),
      dict(who="t2", do="fall_back", at="w6")],
  fx=[dict(kind="bolt", at=0, **{"from": [0, -4]}, z=12, to=[0, 2], z_to=2, color=BLUE, dur=0.4, size=0.8)],
  life=[0, 0], sfx=[["thud", "w4", 0.8], ["thud", "w6", 0.8]],
  shots=[spot(0, -1, "wide", "high", az=-30)])
# 18 smoke clears, principal on his knees
b("When the smoke cleared, the principal was on his knees.", set=TT, look="ct_dusk", place={"t2": [-3, -0.5, -90], "me": [1.4, -1.6, 90]},
  do=[dict(who="t2", do="struggle_up", stage="slip", at=0, dur=2.6), F("me", "angry", 0)], life=[0, 0],
  shots=[spot(-1, -1, "wide", "chest", az=-20), sh("t2", "close", "chest", -50, "w6")])
# 19 principal: what are you two?
b("What... are you two?", set=TT, look="ct_dusk", place={"t2": [-3, -0.5, -90], "me": [1.4, -1.6, 90], "ren": [3.6, -2.6, 90]},
  turkeys=[WINGS(flap=1.2)],
  do=[dict(who="t2", do="struggle_up", stage="kneel", at=0, dur=0.1), T("t2", "me", "shock", "smug"), F("ren", "happy", 0)], life=[0, 0],
  shots=[sh("t2", "close", "high", -50, 0), spot(2.5, -2.1, "medium", "chest", at="w2", az=40)])
# 20 friends, I said
b("Friends, I said.", set=TT, look="ct_dusk", place={"me": [-1.5, -1.5, 20], "ren": [2.1, -1.8, -20]}, turkeys=[WINGS(flap=1.0)],
  do=[F("me", "smug", 0), F("ren", "happy", 0), dict(who="me", do="look", turn=-25, at=0.4)], life=[0, 0], sfx=[["sparkle", 0.4, 0.5]],
  shots=[spot(0.3, -1.6, "medium", "chest", az=0)])
# 21 sun comes up over the academy
b("And the sun came up over the academy.", set=TT, look="ct_weird", place={"me": [-1.5, -1.5, 0], "ren": [2.1, -1.8, 0]}, turkeys=[WINGS(flap=1.0)],
  do=[F("me", "happy", 0), F("ren", "happy", 0), dict(who="ren", do="look", turn=20, at="w3")], life=[0, 0],
  shots=[spot(0.3, -1.6, "wide", "high", az=0)])
# 22 statue of Soul is gone
b("But in the plaza, the statue of Soul... was gone.", set=AE, look="ct_dark", place={"jax": [-5, 2, 180], "skye": [4, 2.5, 180]},
  do=[F("jax", "shock", "w5"), F("skye", "terror", "w6"), P("jax", "hands_on_head", "w7", face="shock")],
  life=[2, 0], sfx=[["rise", "w5", 0.8]], frames=[dict(name="ped", pos=[0, -34, 0], size=[9, 9, 8])],
  shots=[dict(on="prop:ped", size="wide", height="chest", at=0, az=0), sh("skye", "close", "chest", 180, "w6")])
# 23 glowing footprints leading out of the city
b("Only glowing footprints, leading out of the city.", set=AE, look="ct_dark", place={},
  life=[0, 0], frames=[dict(name="steps", pos=[0, -24, 0], size=[4, 14, 2])],
  shots=[dict(on="prop:steps", size="medium", height="high", at=0, az=0), dict(on="prop:steps", size="wide", height="chest", at="w3", az=20)])
# 24 where did Soul go?
b("Where did Soul go? Comment below.", set=AE, look="ct_dark", place={}, life=[0, 0],
  signs=[dict(text="?", pos=[0, -34, 9], show="w2", size=1.6)], frames=[dict(name="ped", pos=[0, -34, 0], size=[9, 9, 8])],
  shots=[dict(on="prop:ped", size="medium", height="chest", at=0, az=0)])

json.dump(dict(cast={"me": "criminal", "ren": "milo", "t1": "teacher", "t2": "principal", "t3": "mayor", "t4": "doctor_suit", "t5": "lunchlady",
                     "jax": "jax", "skye": "skye", "remy": "remy", "tess": "tess", "kai": "kai"}, beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
