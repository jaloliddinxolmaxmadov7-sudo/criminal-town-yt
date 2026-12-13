import json
# THE LAST HERO - song music video (AMV style). Narrator intro (Adrian x1.4), then the song carries the story.
B = []
def b(text, **k): B.append(dict(text=text, **k))
def sh(on=None, size="medium", h="chest", az=0, at=0, **k):
    d = dict(size=size, height=h, az=az, at=at, world_az=True, **k)
    if on is not None: d["on"] = on
    return d
def spot(x, y, size="wide", h="ground", at=0, **k): return dict(on=dict(x=x, y=y), size=size, height=h, at=at, **k)
F = lambda who, face, at=0: dict(who=who, do="face", face=face, at=at)
P = lambda who, pose, at=0, face=None, **k: dict(who=who, do="pose", pose=pose, at=at, **({"face": face} if face else {}), **k)
PL, LN, TT = "ct_plaza", "ct_lane", "ct_towertop"
RED, ORANGE, GOLD = "#ff2a3a", "#ff7a1a", "#ffd23a"
MY, MZ = -34, 29                      # the shadow king stands at (0, MY); chest height MZ
KING = lambda **k: dict({"id": "king", "at": [0, MY, 0], "style": "shadowking", "scale": 2.8, "hover": 0.0, "flap": 0.6}, **k)
KFR = dict(name="king", pos=[0, MY, 0], size=[24, 10, 54])
KHEAD = dict(name="khead", pos=[0, MY, 44], size=[12, 9, 12])
CROWD = {"jax": [-9, 4, 20], "remy": [-4, 6, 0], "skye": [4, 6, 0], "kai": [9, 4, -20], "tess": [-13, 7, 30], "mia": [1, 3, 0]}
def crowd_face(face, at=0, who=("jax", "remy", "skye", "kai", "tess")):
    return [F(w, face, at) for w in who]

# ---------------- narrator intro ----------------
b("In this world, every town had a hero.", set=TT, look="ct_dark", place={"me": [0, -2, 0]},
  do=[F("me", "blank", 0), dict(who="me", do="look", turn=-25, at="w3"), dict(who="me", do="look", turn=20, at="w6")], life=[0, 0],
  fx=[dict(kind="bolt", at=0, **{"from": [7, -12]}, z=40, to=[7, -12], z_to=2, color="#bfe3ff", dur=0.45, size=1.0, power=1.6)],
  sfx=[["thud", 0, 0.9]],
  shots=[sh("me", "wide", "high", 0, 0), sh("me", "medium", "ground", -20, "w4")])
b("Ours had only one.", set=TT, look="ct_dark", place={"me": [0, -2, 0]},
  do=[F("me", "worried", 0), dict(who="me", do="look", turn=-10, nod=10, at="w2")], life=[0, 0],
  shots=[sh("me", "close", "chest", 20, 0)])
b("A criminal.", set=TT, look="ct_dark", place={"me": [0, -2, 0]},
  do=[F("me", "smug", 0)], life=[0, 0], sfx=[["thud", "w1", 0.7]],
  shots=[sh("me", "xclose", "chest", -10, 0)])
b("Nobody liked him. Nobody thanked him.", set=PL, look="ct_dark",
  place={"me": [-14, 2, 90], "jax": [-4, -4, 0], "skye": [4, -3, 0], "kai": [9, -5, 0]},
  do=[dict(who="me", do="walk", to=[4, 2], at=0), F("me", "sad", 0),
      dict(who="jax", do="turn", yaw=180, at=0.3), F("jax", "angry", 0.3),
      P("skye", "point", "w2", face="angry"), dict(who="kai", do="turn", yaw=180, at="w4"), F("kai", "disgust", "w4")],
  life=[3, 1], shots=[sh("me", "medium", "chest", -90, 0, follow=True), sh("skye", "medium", "chest", 0, "w2"), sh("me", "medium", "chest", -80, "w4")])
b("Then one night... the shadow came.", set=PL, look="ct_dark",
  place={"jax": [-6, 5, 180], "skye": [3, 6, 180], "kai": [9, 4, 170], "mia": [0, 3, 180]},
  turkeys=[KING(z_keys=[["w0", -50], ["w5", 0]])],
  do=crowd_face("terror", "w3", ("jax", "skye", "kai")) + [F("mia", "terror", "w3"), dict(who="jax", do="look", turn=0, nod=-20, at="w2")],
  life=[0, 0], sfx=[["rise", "w2", 0.9], ["thud", "w5", 1.0]], frames=[KFR, KHEAD],
  shots=[spot(0, 4, "wide", "chest", az=0), dict(on="prop:khead", size="medium", height="ground", at="w4", az=0)])
b("And the war began.", set=PL, look="ct_dark", place={"mia": [0, 3, 180], "jax": [-6, 5, 180]},
  turkeys=[KING(flap=1.2)], do=[F("mia", "scream", 0), F("jax", "scream", 0)],
  fx=[dict(kind="bolt", at="w2", **{"from": [0, MY]}, z=MZ + 14, to=[-8, -6], z_to=0, color=RED, dur=0.5, size=1.0, power=1.6),
      dict(kind="bolt", at="w3", **{"from": [0, MY]}, z=MZ + 14, to=[9, -4], z_to=0, color=RED, dur=0.5, size=1.0, power=1.6)],
  life=[0, 0], sfx=[["thud", "w3", 1.0]], frames=[KFR, KHEAD],
  shots=[dict(on="prop:khead", size="medium", height="ground", at=0, az=0), sh("mia", "close", "chest", 180, "w2"), dict(on="prop:khead", size="close", height="chest", at="w3", az=10),
         spot(0, 4, "wide", "chest", at=2.2, az=0), dict(on="prop:khead", size="medium", height="ground", at=3.3, az=-15)])

# ---------------- song ----------------
# 13.2 verse 1
b("Black hood, red fire in my hands.", set=TT, look="ct_dark", place={"me": [0, -2, 0]},
  do=[F("me", "angry", 0), P("me", "hold_forward", "w2", face="furious", keep=True)],
  fx=[dict(kind="aura", at="w2", **{"from": "me"}, color=RED, dur=1.6, size=1.2)], life=[0, 0], sfx=[["sparkle", "w3", 0.7]],
  shots=[sh("me", "close", "chest", 0, 0), sh("me", "medium", "ground", 30, "w2"), sh("me", "xclose", "chest", -15, "w5")])
b("Shadow on the skyline, coming for this land.", set=PL, look="ct_dark", place={},
  turkeys=[KING(at=[0, MY - 5, 0], walk=[["end", 0, MY + 1]], speed=2.0, flap=0.9)], life=[0, 0],
  sfx=[["thud", "w1", 0.9], ["thud", "w5", 0.9]], frames=[dict(name="king", pos=[0, MY - 7, 0], size=[24, 18, 54]), KHEAD],
  shots=[spot(0, 4, "wide", "chest", az=0), spot(0, -4, "wide", "ground", at="w4", az=20)])
b("Every light goes out, every door is shut.", set=LN, look="ct_dark",
  place={"jax": [-10, 4, 90], "skye": [6, 3, -90], "kai": [12, 6, -90], "tess": [-16, 7, 90]},
  do=[F("jax", "terror", 0), dict(who="jax", do="run", to=[-3, 9], at=0), dict(who="jax", do="hide", at="w4"),
      F("skye", "scream", 0), dict(who="skye", do="run", to=[3, 10], at=0.2), dict(who="skye", do="hide", at="w6"),
      F("kai", "terror", 0), dict(who="kai", do="run", to=[20, 12], at=0, stop=False),
      F("tess", "scream", 0), dict(who="tess", do="run", to=[-26, 10], at=0.1, stop=False)],
  life=[0, 0], sfx=[["thud", "w4", 0.7], ["thud", "w7", 0.7]],
  shots=[spot(-2, 6, "wide", "chest", az=0), spot(1, 9, "wide", "chest", at="w3", az=20), spot(4, 8, "wide", "chest", at="w6", az=0)])
# 22.5 .. 29.8: panic, he walks against the crowd, the first attack, he is thrown down
b("Everybody's running, but I'm standing up.", set=PL, look="ct_dark",
  place={"jax": [-6, -6, 0], "remy": [-1, -7, 0], "skye": [4, -6, 0], "kai": [9, -7, 0], "tess": [-11, -5, 0], "me": [0, 9, 180]},
  turkeys=[KING(flap=1.0)],
  do=crowd_face("scream") + [dict(who="jax", do="run", to=[-10, 20], at=0, stop=False), dict(who="remy", do="run", to=[-6, 3], at=0.1),
      dict(who="remy", do="fall", at="w2", face="pain"), dict(who="skye", do="run", to=[8, 22], at=0.15, stop=False),
      dict(who="kai", do="run", to=[16, 20], at=0, stop=False), dict(who="tess", do="run", to=[-20, 18], at=0.2, stop=False),
      F("me", "angry", 0), dict(who="me", do="walk", to=[0, 0], at="w3"), F("me", "furious", "w5"),
      dict(who="me", do="jump", dx=0, dy=-4, height=7, at=2.6),
      dict(who="me", do="fall_back", at=5.6)],
  fx=[dict(kind="fire", at=3.0, **{"from": "me"}, to=[0, MY + 2], z_to=MZ, color=ORANGE, dur=0.6, size=1.4, power=1.6, cast_pose="hold_forward"),
      dict(kind="fire", at=3.8, **{"from": "me"}, to=[0, MY + 2], z_to=MZ + 4, color=ORANGE, dur=0.6, size=1.4, power=1.6, cast_pose="point"),
      dict(kind="bolt", at=5.3, **{"from": [0, MY]}, z=MZ, to="me", color=RED, dur=0.5, size=1.2, power=1.8)],
  life=[0, 0], sfx=[["whoosh", 2.6, 0.9], ["thud", 5.6, 1.0]], frames=[KFR, KHEAD],
  shots=[spot(0, 0, "wide", "chest", az=0), sh("me", "medium", "chest", 180, "w3", follow=True), sh("me", "medium", "ground", 160, 2.6, follow=True),
         spot(0, -8, "wide", "chest", at=3.05, az=150), dict(on="prop:khead", size="medium", height="ground", at=4.6, az=0),
         sh("me", "wide", "high", 180, 5.5)])
# 29.8 pre-chorus: round two - he springs up and dodges the king's fist strikes, fires back
b("Don't look back. Don't you dare lose.", set=PL, look="ct_dark", place={"me": [0, 2, 180]},
  turkeys=[KING(flap=1.6, flap_amp=32)],
  do=[F("me", "furious", 0), dict(who="me", do="jump", dx=5, dy=0, height=3, at=0.25), dict(who="me", do="jump", dx=-6, dy=0, height=3, at=1.65)],
  fx=[dict(kind="bolt", at=0.3, **{"from": [-15, MY + 4]}, z=30, to=[0, 2], z_to=0, color=RED, dur=0.45, size=1.3, power=1.8),
      dict(kind="fire", at=1.05, **{"from": "me"}, to=[0, MY + 2], z_to=MZ, color=ORANGE, dur=0.6, size=1.5, power=1.7, cast_pose="hold_forward"),
      dict(kind="bolt", at=1.7, **{"from": [15, MY + 4]}, z=30, to=[5, 2], z_to=0, color=RED, dur=0.45, size=1.3, power=1.8),
      dict(kind="fire", at=2.45, **{"from": "me"}, to=[0, MY + 2], z_to=MZ + 4, color=GOLD, dur=0.6, size=1.5, power=1.7, cast_pose="point")],
  life=[0, 0], sfx=[["thud", 0.35, 1.0], ["whoosh", 1.05, 0.8], ["thud", 1.75, 1.0], ["whoosh", 2.45, 0.8]], frames=[KFR, KHEAD],
  shots=[spot(0, -12, "wide", "chest", az=90), dict(on="fx:1", size="wide", height="chest", at=1.1, az=25, follow=True, world_az=True),
         dict(on="prop:khead", size="medium", height="ground", at=1.6, az=0), sh("me", "medium", "chest", 180, 2.3)])
# 33.0 the king's double-fist slam throws him down; Mia cries
b("They need a hero, and it has to be you.", set=PL, look="ct_dark",
  place={"me": [0, 2, 180], "mia": [4, -3, -30], "jax": [-8, -7, 10], "skye": [8, -8, -10], "kai": [-3, -10, 0]},
  turkeys=[KING(flap=2.0, flap_amp=34)],
  do=[F("me", "furious", 0), dict(who="me", do="fall_back", at=0.5), F("me", "pain", 0.5), F("mia", "scream", 0.5), F("mia", "sob", "w4"),
      P("mia", "hands_on_head", "w4", face="sob")] + crowd_face("terror", 0.5, ("jax", "skye", "kai")) + crowd_face("worried", "w5", ("jax", "skye", "kai")),
  fx=[dict(kind="bolt", at=0.2, **{"from": [-15, MY + 4]}, z=30, to=[0, 1], z_to=0, color=RED, dur=0.5, size=1.5, power=1.9),
      dict(kind="bolt", at=0.3, **{"from": [15, MY + 4]}, z=30, to=[1, 2], z_to=0, color=RED, dur=0.5, size=1.5, power=1.9)],
  life=[0, 0], sfx=[["thud", 0.4, 1.0], ["thud", 0.55, 1.0]], frames=[KFR, KHEAD],
  shots=[dict(on="prop:khead", size="medium", height="ground", at=0, az=0), spot(0, -2, "wide", "chest", at=0.35, az=90),
         sh("mia", "xclose", "chest", -30, "w4"), sh("jax", "close", "chest", 10, "w7"), sh("me", "medium", "high", 10, "w8")])
# 38.8 chorus: he gets up SLOWLY, hurting - kneel, slip, rise
b("Stand up, stand up.", set=PL, look="ct_dark",
  place={"me": [0, 2, 0], "mia": [4, -3, -30], "jax": [-8, -7, 10], "skye": [8, -8, -10], "kai": [-3, -10, 0], "tess": [-13, -9, 15]},
  do=[dict(who="me", do="lie", at=0, face="pain", dur=0.04), dict(who="me", do="struggle_up", stage="kneel", at=0.1, dur=3.1)]
     + crowd_face("scream", 0, ("jax", "skye", "kai", "tess")) + [P("jax", "both_arms_up", 0, face="scream"), P("skye", "both_arms_up", "w2", face="scream")],
  life=[0, 0], sfx=[["thud", 2.6, 0.5]],
  shots=[sh("me", "close", "high", 0, 0), sh("jax", "close", "chest", 10, 1.2), sh("me", "medium", "chest", 0, 2.1)])
b("This town needs you now.", set=PL, look="ct_dark",
  place={"me": [0, 2, 0], "mia": [4, -3, -30], "jax": [-8, -7, 10], "skye": [8, -8, -10], "kai": [-3, -10, 0], "tess": [-13, -9, 15]},
  do=[dict(who="me", do="struggle_up", stage="slip", at=0, dur=3.0), F("mia", "teary", 0)]
     + [P(w, "both_arms_up", 0.1 * i, face="scream") for i, w in enumerate(("jax", "skye", "kai", "tess"))],
  life=[0, 0], shots=[spot(0, -5, "wide", "chest", az=0), sh("me", "close", "chest", 0, 0.9), sh("mia", "close", "chest", -30, 2.0)])
b("Stand up, stand up. Never take a bow.", set=PL, look="ct_dark", place={"me": [0, 2, 0]},
  turkeys=[KING(flap=1.0)],
  do=[dict(who="me", do="struggle_up", stage="rise", at=0, dur=3.2), P("me", "both_arms_up", "w4", face="furious", keep=True)],
  fx=[dict(kind="aura", at="w3", **{"from": "me"}, color=RED, dur=2.6, size=1.1)], life=[0, 0], sfx=[["rise", "w2", 0.8]], frames=[KFR, KHEAD],
  shots=[sh("me", "medium", "ground", 0, 0), sh("me", "close", "chest", 20, 1.5), sh("me", "wide", "ground", -20, "w4")])
b("All my life, I was nobody.", set=TT, look="ct_dark", place={"me": [0, -2, 0]},
  do=[F("me", "teary", 0), dict(who="me", do="look", turn=-15, nod=15, at="w3")], life=[0, 0],
  shots=[sh("me", "close", "chest", 15, 0), sh("me", "xclose", "chest", -10, "w3")])
b("Now I'm all they've got.", set=PL, look="ct_dark", place={"me": [0, 2, 180]}, turkeys=[KING(flap=1.0)],
  do=[F("me", "furious", 0), P("me", "hold_forward", "w3", face="furious", keep=True)],
  fx=[dict(kind="aura", at=0, **{"from": "me"}, color=ORANGE, dur=2.6, size=0.9)], life=[0, 0], frames=[KFR, KHEAD],
  shots=[sh("me", "xclose", "chest", 180, 0), sh("me", "medium", "ground", 150, "w3")])
# 56.8 breakdown, silence, flash
b("Hear the city calling, calling out your name.", set=PL, look="ct_dark", place={"me": [0, 2, 180]},
  turkeys=[KING(flap=1.4, flap_amp=30)],
  do=[F("me", "angry", 0), P("me", "both_arms_up", 0, face="furious", keep=True)],
  fx=[dict(kind="aura", at=0, **{"from": "me"}, color=RED, dur=7.5, size=1.1),
      dict(kind="bolt", at="w4", **{"from": [0, MY]}, z=MZ + 6, to=[6, -10], z_to=0, color=RED, dur=0.6, size=1.0, power=1.6)],
  life=[0, 0], sfx=[["rise", "w4", 0.8]], frames=[KFR, KHEAD],
  shots=[sh("me", "wide", "ground", 160, 0), sh("me", "medium", "chest", 200, "w2"), dict(on="prop:khead", size="medium", height="ground", at="w4", az=0), dict(on="prop:khead", size="close", height="chest", at="w5", az=0), sh("me", "close", "chest", 170, "w6"),
         sh("me", "xclose", "chest", 180, 6.2)])
# 64.5 final chorus: he flies at the king, giant fire from both hands
b("One hero, one fire, one town to protect.", set=PL, look="ct_dark", place={"me": [0, 2, 180]}, turkeys=[KING(flap=1.4)],
  do=[F("me", "furious", 0), dict(who="me", do="fly", to=[0, -16], height=16, at=0, until="end", land=False)],
  fx=[dict(kind="fire", at="w2", **{"from": "me"}, to=[0, MY + 2], z_to=MZ + 2, color=ORANGE, dur=0.7, size=1.8, power=1.8, cast_pose="hold_forward"),
      dict(kind="fire", at="w4", **{"from": "me"}, to=[0, MY + 2], z_to=MZ + 6, color=GOLD, dur=0.7, size=1.8, power=1.8, cast_pose="point"),
      dict(kind="fire", at="w6", **{"from": "me"}, to=[0, MY + 2], z_to=MZ + 4, color=RED, dur=0.9, size=2.0, power=1.8, cast_pose="hold_forward")],
  life=[0, 0], sfx=[["whoosh", 0, 1.0]], frames=[KFR, KHEAD],
  shots=[sh("me", "medium", "ground", 170, 0, follow=True), dict(on="fx:0", size="wide", height="chest", at="w2+0.05", az=25, follow=True, world_az=True),
         sh("me", "medium", "chest", 140, "w4", follow=True), dict(on="fx:2", size="wide", height="chest", at="w6+0.05", az=-25, follow=True, world_az=True),
         dict(on="prop:khead", size="medium", height="ground", at=6.4, az=0)])
b("Burn the shadow down.", set=PL, look="ct_dark", place={},
  turkeys=[KING(flap=2.0, flap_amp=30, scale_keys=[["w2", 1.0], ["end", 0.05]], z_keys=[["w2", 0], ["end", -6]])],
  fx=[dict(kind="fire", at=0, **{"from": [0, MY + 8]}, z=MZ, to=[0, MY], z_to=MZ, color=GOLD, dur=2.6, size=2.4, power=2.0, aim=False),
      dict(kind="aura", at="w2", **{"from": [0, MY + 4]}, color=GOLD, dur=2.2, size=2.6)],
  life=[0, 0], sfx=[["thud", 0, 1.0], ["thud", "w3", 1.0]], frames=[KFR, KHEAD],
  shots=[dict(on="prop:khead", size="medium", height="ground", at=0, az=0), spot(0, 0, "wide", "chest", at="w2", az=0), spot(0, -6, "wide", "ground", at="w3", az=-20)])
# 76.0 sunrise: the town cheers
b("Criminal town", set=PL, look="ct_dusk",
  place={"me": [0, 3, 0], "mia": [4, 1, -30], "jax": [-7, -5, 10], "skye": [7, -6, -10], "kai": [-2, -8, 0], "tess": [-12, -6, 15], "remy": [12, -5, -15]},
  do=[dict(who="me", do="drop", height=12, at=0), F("me", "happy", 0.6), P("me", "both_arms_up", "w1", face="happy")]
     + [dict(who=w, do="jump", dx=0, dy=0, height=2.5, at=0.4 + 0.15 * i) for i, w in enumerate(("jax", "skye", "kai", "tess", "remy"))]
     + crowd_face("happy", 0, ("jax", "skye", "kai", "tess", "remy")) + [F("mia", "happy", 0)],
  life=[0, 0], sfx=[["sparkle", "w1", 0.8]],
  shots=[spot(0, 5, "wide", "chest", az=0), sh("me", "medium", "chest", 0, "w1")])
b("in this town.", set=TT, look="ct_dusk", place={"me": [-1.2, -2, 0], "mia": [2.2, -1.5, -20]},
  do=[F("me", "happy", 0), F("mia", "happy", 0), dict(who="me", do="look", turn=20, at="w1")], life=[0, 0],
  shots=[sh("me", "medium", "chest", 0, 0), spot(0, -2, "wide", "high", at="w2", az=0)])

json.dump(dict(cast={"me": "criminal", "mia": "mia", "jax": "jax", "remy": "remy", "skye": "skye", "kai": "kai", "tess": "tess"},
               beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
