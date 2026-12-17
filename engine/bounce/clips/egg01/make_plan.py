import json
# EGG DAY (2026-12-17, owner's idea): at 18 everyone picks an egg and a giant guardian monster hatches. Leo gets a plain
# stick; the city laughs; best friend Max stays ("all the way to the end"). Vorn's winged demon drains every monster,
# burns its own master, swats Leo's stick into the river - the stick was a seed: a six-armed tree giant rises, crushes
# the demon, the power flies home, the giants stand again. Mystery: something new grows inside the tree.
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
R = lambda who, to, at=0, **k: dict(who=who, do="run", to=to, at=at, **k)
SIGN = lambda text, over=None, pos=None, show=0, hide=None, color="#facc15", size=0.9: dict(text=text, show=show, size=size, color=color,
        **({"over": over} if over else {"pos": pos}), **({"hide": hide} if hide else {}))
HALL, CITY, SHORE, YARD = "ct_arcane", "ct_magiccity", "aqua_shore", "ct_academy"
GOLD, GREEN, RED, PURPLE, ASH = "#ffd23a", "#7dff8a", "#ff3b2f", "#9a5bff", "#3a3036"

# ---- the Egg Hall: a ring of glowing eggs on the rune plaza
EGGROW = [("egg_red", -7, -7), ("egg_blue", -3.5, -8.5), ("egg_gold", 3.5, -8.5), ("egg_green", 7, -7), ("egg_purple", -10, -4), ("egg_small", 0, -6)]
BACKEGGS = [("egg_blue", -13, -10), ("egg_green", -9, -12), ("egg_purple", -4, -13), ("egg_red", 4, -13), ("egg_gold", 9, -12), ("egg_blue", 13, -10),
            ("egg_purple", 10, -4), ("egg_red", 14, -6), ("egg_green", -14, -6)]
def EGGS(skip=(), shell=None, show_shell="w0"):
    out = [dict(prop=p, name=p + "%d" % i, pos=[x, y]) for i, (p, x, y) in enumerate(EGGROW + BACKEGGS) if i not in skip]
    if shell is not None:
        out.append(dict(prop="egg_shell", name="shell", pos=shell, show=show_shell))
    return out
GK = lambda **k: dict({"id": "gk", "at": [-7, -10, 0], "style": "gatekeeper:reach", "scale": 2.2}, **k)          # Jax's stone giant
GKF = dict(name="gkfr", pos=[-7, -10, 6], size=[7, 5, 11])
GD = lambda **k: dict({"id": "gd", "at": [7, -16, 0], "style": "golddragon:happy", "scale": 1.3, "z": -1.0}, **k)  # Tess's gold dragon
GDF = dict(name="gdfr", pos=[7, -14.5, 9], size=[6, 6, 8])
KIDS = {"mia": [-13, 3, 180], "kai": [-8, 5.5, 180], "theo": [8, 5.5, 180], "zoe": [13, 3, 180]}

# ---- the night city / the river
DEMON = lambda **k: dict({"id": "dm", "at": [0, -8, 0], "style": "demon", "scale": 1.0, "z": 9.0, "hover": 0.5, "flap": 1.6, "flap_amp": 28}, **k)
DMF = lambda z=15.5, s=1.0: dict(name="dmfr", pos=[0, -8, z], size=[8 * s, 5 * s, 9 * s])
TREE = lambda **k: dict({"id": "tr", "at": [0, -46, 0], "style": "treegiant", "scale": 2.0}, **k)
TRF = dict(name="trfr", pos=[0, -45, 22], size=[28, 12, 40])
TRFACE = dict(name="trface", pos=[0, -40.5, 23.4], size=[7, 2, 6])

# 0 HOOK: an egg bursts, a stone giant rises over Jax; at 18 you choose one egg
b("In this world, on your eighteenth birthday, you choose one egg. And out of it hatches the monster that will protect you for the rest of your life.",
  set=HALL, look="ct_mystery", place={"jax": [-4, -2.5, 150], **KIDS}, props=EGGS(skip=(0,), shell=[-7, -7]),
  turkeys=[GK(scale_keys=[[0, 0.15], [0.9, 1.0]], show=0.05)], frames=[GKF],
  do=[F("jax", "shock", 0), dict(who="jax", do="fall_back", at=0.45), dict(who="jax", do="get_up", at="w6"), P("jax", "both_arms_up", "w11", face="joy")]
     + [F(k_, "shock", 0.3) for k_ in KIDS] + [P(k_, "point", "w12", face="joy") for k_ in ("mia", "zoe")] + [dict(who="kai", do="jump", at="w20")],
  fx=[dict(kind="aura", at=0, **{"from": [-7, -8]}, z=2.0, color=GOLD, dur=0.8, size=1.3, sfx="whoosh")],
  signs=[SIGN("EIGHTEEN", over="jax", show="w4", hide="w10", color=GOLD, size=0.8)], life=[0, 4], sfx=[["thud", 0.4, 0.9], ["sparkle", "w12", 0.7]],
  shots=[prop("gkfr", "wide", 0, az=25, h="ground", tilt=-14, shake=[0.2, 1.0]), sh("jax", "close", "chest", 150, "w8"), spot(0, -7, "wide", "chest", at="w12", az=10),
         prop("gkfr", "medium", "w20", az=-20, h="chest", tilt=-10)])
# 1 the Egg Hall in the center of the city: thousands of glowing eggs
b("In the center of the city stands the Egg Hall. Thousands of glowing eggs, and every kid in town waits years for this day.",
  set=HALL, look="ct_mystery", place={"leo": [-1.5, 8, 180], "max": [2, 8.5, 180], **KIDS}, props=EGGS(),
  do=[W("leo", [-1.5, 2], 0.1), W("max", [2, 2.5], 0.2), F("leo", "joy", "w8")] + [W(k_, [v[0] * 0.9, v[1] - 2.0], 0.3) for k_, v in KIDS.items()],
  fx=[dict(kind="aura", at="w6", **{"from": [0, -6]}, z=1.4, color=GOLD, dur=1.6, size=1.2)],
  life=[2, 3], sfx=[["sparkle", "w6", 0.6]],
  shots=[spot(0, -6, "wide", "high", az=0, tilt=-30), prop("egg_gold2", "close", "w8", az=20, h="chest"), sh("leo", "close", "chest", 180, "w13", follow=True),
         spot(0, -8, "wide", "chest", at="w19", az=-15)])
# 2 Jax's red egg -> a stone giant; Tess -> a golden dragon; the crowd cheers
b("Jax picked a red egg, and out stepped a giant made of stone. Tess got a golden dragon. The whole crowd cheered.",
  set=HALL, look="ct_mystery", place={"jax": [-5, -2.5, 160], "tess": [5, -2.5, 200], **KIDS}, props=EGGS(skip=(0, 3), shell=[-7, -7]) + [dict(prop="egg_shell", name="shell2", pos=[7, -7])],
  turkeys=[GK(), GD(z_keys=[["w11", -14], ["w14", -1.0]], show="w11")], frames=[GKF, GDF],
  do=[P("jax", "flex_r", "w2", face="smug"), F("tess", "shock", "w11"), P("tess", "both_arms_up", "w14", face="joy")]
     + [P(k_, "both_arms_up", "w17", face="joy") for k_ in KIDS] + [dict(who=k_, do="jump", at="w18") for k_ in ("kai", "theo")],
  fx=[dict(kind="aura", at="w11", **{"from": [7, -8]}, z=2.0, color=GOLD, dur=1.0, size=1.3, sfx="whoosh")],
  life=[0, 4], sfx=[["thud", "w6", 0.7], ["rise", "w11", 0.6], ["sparkle", "w17", 0.8]],
  shots=[prop("gkfr", "wide", 0, az=20, h="ground", tilt=-12), sh("jax", "close", "chest", 160, "w5"), prop("gdfr", "wide", "w11", az=-15, h="ground", tilt=-14),
         spot(0, 3.5, "wide", "chest", at="w17", az=180)])
# 3 Leo's turn: the smallest egg cracks... out comes a stick
b("Then it was Leo's turn. He picked the smallest egg. It cracked open, and out came a stick. Just one plain stick.",
  set=HALL, look="ct_mystery", place={"leo": [0, -1, 180], "max": [4, 1.5, 200], **KIDS}, props=EGGS(skip=(5,), shell=[0, -6], show_shell="w11") +
  [dict(prop="egg_small", name="smallegg", pos=[0, -6], hide="w11")],
  do=[W("leo", [0, -3.6], 0.2), F("leo", "sus", "w8"), F("leo", "shock", "w11"), dict(who="leo", do="hold", item="plain_stick", at="w15"),
      P("leo", "hold_forward", "w15", face="blank", keep=True), F("max", "worried", "w16")] + [F(k_, "sus", "w11") for k_ in KIDS],
  fx=[dict(kind="aura", at="w11", **{"from": [0, -6]}, z=1.2, color="#cfc8bb", dur=0.6, size=0.4)],
  life=[0, 3], sfx=[["ding", "w11", 0.5], ["boing", "w16", 0.6]],
  shots=[sh("leo", "medium", "chest", 180, 0, follow=True), sh("leo", "medium", "chest", 200, "w7"), sh("leo", "close", "chest", 180, "w14"),
         sh("leo", "xclose", "chest", 170, "w19", handheld=True)])
# 4 the whole city laughed
b("And the whole city laughed at him.",
  set=HALL, look="ct_mystery", place={"leo": [0, -3.6, 0], "jax": [-4, 2, 200], "tess": [4, 2, 160], **KIDS},
  do=[P("jax", "point", 0, face="grin"), P("tess", "point", 0, face="grin")] + [P(k_, "hips", 0.1, face="grin") for k_ in KIDS] + [F("leo", "sad", 0.2)],
  props=EGGS(skip=(5,), shell=[0, -6]), life=[0, 4], sfx=[["boing", 0.2, 0.5]],
  shots=[spot(0, 3, "wide", "chest", az=180), sh("leo", "close", "chest", 0, "w5")])
# 5 TESS: a stick? scratch the villain's back?
b("A stick? What is it gonna do, scratch the villain's back?",
  set=HALL, look="ct_mystery", place={"tess": [1.8, -1, 90], "leo": [-1.8, -1, -90]}, props=EGGS(skip=(5,), shell=[0, -6]),
  do=[dict(who="leo", do="hold", item="plain_stick", at=0), T("tess", "leo", "smug", "sad"), P("tess", "point", "w2", face="grin")], life=[0, 3],
  shots=[sh("tess", "close", "chest", 30, 0), sh("leo", "close", "chest", -30, "w6")])
# 6 Leo wanted to disappear; Max stepped in front of him
b("Leo wanted to disappear. But his best friend Max stepped in front of him.",
  set=HALL, look="ct_mystery", place={"leo": [0, 3, 180], "max": [6, 1.5, 90], "jax": [-3.5, -3, 0], "tess": [3.5, -3, 0]}, props=EGGS(skip=(5,), shell=[0, -6]),
  do=[dict(who="leo", do="hold", item="plain_stick", at=0), P("leo", "hands_on_face", 0.1, face="teary"), W("max", [0, 0.8], "w5"), dict(who="max", do="turn", yaw=180, at="w11"), F("max", "angry", "w11")]
     + [F(k_, "grin", 0) for k_ in ("jax", "tess")], life=[0, 3],
  shots=[sh("leo", "close", "chest", 180, 0), sh("max", "medium", "chest", 90, "w6", follow=True)])
# 7 MAX: you and me, together, all the way to the end
b("Come on, buddy. You and me, together. All the way to the end.",
  set=HALL, look="ct_mystery", place={"max": [2.2, -1, 90], "leo": [-2.2, -1, -90]}, props=EGGS(skip=(5,), shell=[0, -6]),
  do=[dict(who="leo", do="hold", item="plain_stick", at=0), T("max", "leo", "happy", "teary"), F("leo", "joy", "w9"), dict(who="max", do="high_five", to="leo", at="w9")],
  life=[0, 3], sfx=[["sparkle", "w9", 0.5]],
  shots=[sh("max", "xclose", "chest", 45, 0), sh("leo", "xclose", "chest", -45, "w5"), spot(0, -1, "medium", "chest", at="w9", az=180)])
# 8 training every day: the stick never did anything; Max never left
b("So they kept going. Every day Leo trained his stick. It never did anything. But Max never left his side.",
  set=YARD, look="ct_mystery", place={"leo": [-2, 0, 180], "max": [2.5, 1, 200]},
  do=[dict(who="leo", do="hold", item="plain_stick", at=0), P("leo", "point", "w5", face="angry"), P("leo", "point", "w9", face="furious"), F("leo", "sad", "w13"),
      P("max", "both_arms_up", "w5", face="joy"), dict(who="max", do="jump", at="w15"), F("leo", "happy", "w17")],
  fx=[dict(kind="aura", at="w10", **{"from": [-2.4, -2]}, z=3.4, color="#cfc8bb", dur=0.5, size=0.3)],
  life=[0, 2], sfx=[["boing", "w11", 0.6], ["boing", "w13", 0.4]],
  shots=[spot(0, 0, "wide", "chest", az=180), sh("leo", "close", "chest", 180, "w5"), sh("leo", "close", "chest", 160, "w11"), sh("max", "close", "chest", 200, "w15")])
# 9 the sky turned red; Vorn walks in; above him flies a winged demon
b("Then one night, the sky turned red. A man named Vorn walked into the city, and above him flew his monster: a winged demon.",
  set=CITY, look="ct_dark", place={"vorn": [-14, 3, -90], "jax": [8, 5, 90], "tess": [10, 7, 90]},
  turkeys=[DEMON(at=[-18, -2, 0], walk=[["w9", 4, -2]], z_keys=[[0, 22], ["w20", 11]])], frames=[DMF(z=17)],
  do=[W("vorn", [2, 3], "w9"), F("vorn", "smug", "w9"), F("jax", "shock", "w20"), F("tess", "terror", "w20"), dict(who="tess", do="backwards", dist=1.5, at="w21")],
  fx=[dict(kind="aura", at=0, **{"from": [0, -20]}, z=30, color=RED, dur=2.4, size=4.0)],
  life=[0, 0], sfx=[["rise", 0.2, 0.7], ["whoosh", "w20", 0.9]],
  shots=[spot(0, 0, "wide", "high", az=0, tilt=-28), sh("vorn", "medium", "chest", -90, "w9", follow=True), spot(-6, 0, "wide", "ground", at="w19", az=20, tilt=-24),
         sh("jax", "close", "chest", 90, "w22")])
# 10 VORN: your monsters belong to me now
b("Your monsters belong to me now. All of them.",
  set=CITY, look="ct_dark", place={"vorn": [-1.8, 3, -90], "jax": [1.8, 3, 90]}, turkeys=[DEMON(at=[0, -5, 0], z=11)], frames=[DMF(z=17)],
  do=[T("vorn", "jax", "furious", "terror"), P("vorn", "point", "w5", face="redeyes")], life=[2, 2],
  shots=[sh("vorn", "close", "chest", -40, 0), spot(0, -2, "wide", "ground", at="w5", az=10, tilt=-26)])
# 11 the demon drains every monster; the giants fall; everyone runs
b("The demon opened its mouth and sucked the power out of every monster in the city. The giants fell. The dragons went dark. Everyone ran.",
  set=CITY, look="ct_dark", place={"jax": [-6, 5, 180], "tess": [6, 5, 180], "mia": [-2, 7, 180], "kai": [2, 7, 180]},
  turkeys=[DEMON(at=[0, -6, 0], z=13, scale_keys=[[0, 1.0], ["w14", 1.25]]),
           dict(id="g1", at=[-14, -4, 30], style="gatekeeper", scale=2.0, scale_keys=[["w16", 1.0], ["w19", 0.35]]),
           dict(id="g2", at=[14, -12, -20], style="golddragon:sad", scale=1.0, z=-1.0, z_keys=[["w19", -1.0], ["w22", -9]]),
           dict(id="g3", at=[22, -6, -40], style="sandgolem", scale=0.5, scale_keys=[["w16", 1.0], ["w19", 0.3]])],
  frames=[DMF(z=19, s=1.2)],
  do=[F(w, "terror", "w5") for w in ("jax", "tess", "mia", "kai")] + [R("jax", [-28, 8], "w23"), R("tess", [28, 8], "w23"), R("mia", [-26, 9], "w23"), R("kai", [26, 9], "w23")],
  fx=[dict(kind="bolt", at="w6", **{"from": [-14, -4]}, z=9, to=[0, -6], z_to=19, color=GOLD, dur=1.6, size=1.1, impact=False),
      dict(kind="bolt", at="w7", **{"from": [14, -12]}, z=10, to=[0, -6], z_to=19, color="#5ad0ff", dur=1.6, size=1.1, impact=False),
      dict(kind="bolt", at="w8", **{"from": [22, -6]}, z=6, to=[0, -6], z_to=19, color=GREEN, dur=1.6, size=1.1, impact=False)],
  life=[5, 0], sfx=[["rise", "w5", 0.9], ["thud", "w18", 0.9], ["whoosh", "w23", 0.7]],
  shots=[prop("dmfr", "wide", 0, az=0, h="ground", tilt=-20), spot(-2, -6, "wide", "chest", at="w8", az=20), spot(-14, -4, "wide", "ground", at="w16", az=10, tilt=-10),
         sh("jax", "wide", "chest", 50, "w23", follow=True, shake=["w23", "w26"])])
# 12 the demon grew bigger... and burned its own master to ash
b("The demon grew bigger and bigger. Then it turned around, and burned its own master to ash.",
  set=CITY, look="ct_dark", place={"vorn": [0, 5, 180]},
  turkeys=[DEMON(at=[0, -7, 0], z=12, scale_keys=[[0, 1.25], ["w6", 1.7]])], frames=[DMF(z=21, s=1.5)],
  do=[F("vorn", "joy", 0), P("vorn", "both_arms_up", 0.2, face="joy"), F("vorn", "terror", "w9"), dict(who="vorn", do="backwards", dist=1.0, at="w10"), dict(who="vorn", do="vanish", at="w16")],
  fx=[dict(kind="fire", at="w12", **{"from": [0, -6]}, z=20, to=[0, 5], z_to=2.5, color="#ff7a1a", dur=0.9, size=1.4),
      dict(kind="aura", at="w16", **{"from": [0, 5]}, z=2.4, color=ASH, dur=1.6, size=1.5)],
  life=[0, 0], sfx=[["rise", 0.3, 0.7], ["whoosh", "w12", 0.9], ["thud", "w16", 0.7]],
  shots=[prop("dmfr", "wide", 0, az=0, h="ground", tilt=-22), sh("vorn", "medium", "chest", 200, "w7"), spot(0, 3, "wide", "ground", at="w12", az=200, tilt=-18)])
# 13 at the river: it came for Leo last, laughed at the stick
b("It came for Leo last. It looked at his little stick and laughed. It didn't even bother to take its power.",
  set=SHORE, look="ct_dark", place={"leo": [-3, -6, 180], "max": [1, -5.5, 180]},
  turkeys=[DEMON(at=[0, -22, 0], z_keys=[[0, 14], ["w4", 7]], scale=1.5, pitch_keys=[["w11", 0], ["w12", -12], ["w13", 6], ["w14", -10], ["w15", 0]])],
  frames=[dict(name="dmriver", pos=[0, -21, 15], size=[12, 8, 14])],
  do=[dict(who="leo", do="hold", item="plain_stick", at=0), P("leo", "hold_forward", 0.1, face="terror", keep=True), F("max", "terror", 0), F("leo", "sad", "w16")],
  life=[0, 0], sfx=[["whoosh", 0.2, 0.7], ["boing", "w12", 0.4]],
  shots=[spot(0, -12, "wide", "ground", az=0, tilt=-22), sh("leo", "close", "chest", 180, "w5"), prop("dmriver", "wide", "w11", az=20, h="chest"),
         sh("max", "close", "chest", 180, "w17")])
# 14 one swing of its wing: the stick flies into the river
b("One swing of its wing, and the stick flew out of Leo's hand, straight into the river.",
  set=SHORE, look="ct_dark", place={"leo": [-3, -6, 180], "max": [1, -5.5, 180]},
  turkeys=[DEMON(at=[0, -20, 0], z=7, scale=1.5, pitch_keys=[[0, 0], ["w3", -20], ["w5", 8], ["w7", 0]])], frames=[dict(name="dmriver", pos=[0, -19, 8], size=[12, 8, 14])],
  props=[dict(prop="plain_stick", name="stick", pos=[-3, -7, 3.2], show="w8",
              path=[["w8", -3, -7.2, 0, 3.4], ["w11", -2, -12, 200, 9.0], ["w15", -1, -18, 400, -0.6]])],
  do=[dict(who="leo", do="hold", item="plain_stick", at=0, until="w8"), dict(who="leo", do="fall_back", at="w7"), F("max", "shock", "w8"), dict(who="max", do="backwards", dist=1.5, at="w7")],
  fx=[dict(kind="aura", at="w15", **{"from": [-1, -18]}, z=0.2, color="#5ad0ff", dur=0.8, size=1.0)],
  life=[0, 0], sfx=[["whoosh", "w4", 1.0], ["thud", "w7", 0.8], ["whoosh", "w10", 0.6], ["boing", "w15", 0.5]],
  shots=[spot(2, -12, "wide", "ground", az=20, tilt=-16, shake=["w5", "w7"]), sh("leo", "medium", "chest", 180, "w6"), prop("stick", "medium", "w10", az=60, h="chest", follow=True)])
# 15 Leo fell to his knees and cried
b("Leo fell to his knees and cried. He had nothing left.",
  set=SHORE, look="ct_dark", place={"leo": [-3, -6, 180], "max": [1.2, -4.6, 200]},
  do=[dict(who="leo", do="fall", at=0.3), dict(who="leo", do="struggle_up", stage="kneel", at=1.0), F("leo", "sob", 1.2), F("max", "teary", 0.2), P("max", "hands_on_face", "w6", face="teary")],
  life=[0, 0], sfx=[],
  shots=[sh("leo", "wide", "ground", 180, 0), sh("leo", "close", "ground", 170, "w5", handheld=True), sh("max", "close", "chest", 200, "w9")])
# 16 the water glows, the ground shakes, a giant six-armed tree rises from the river
b("Then the water started to glow. The ground shook. And out of the river rose a tree. A giant tree with six enormous arms.",
  set=SHORE, look="ct_dark", place={"leo": [-8, -5, 180], "max": [8, -5, 180]},
  turkeys=[TREE(z_keys=[[0, -52], ["w9", -52], ["w17", -1.0]])], frames=[TRF],
  do=[F("leo", "shock", 0.3), F("max", "shock", 0.3), dict(who="leo", do="look", nod=-25, at="w10"), dict(who="max", do="look", nod=-25, at="w10"),
      P("leo", "both_arms_up", "w19", face="joy"), dict(who="max", do="backwards", dist=1.0, at="w8")],
  fx=[dict(kind="aura", at=0, **{"from": [-1, -20]}, z=0.3, color=GREEN, dur=1.6, size=0.6, sfx="rise"),
      dict(kind="aura", at="w9", **{"from": [0, -42]}, z=1.0, color=GREEN, dur=2.0, size=1.2)],
  life=[0, 0], sfx=[["rise", 0.2, 0.8], ["thud", "w7", 1.0], ["thud", "w12", 0.9], ["sparkle", "w19", 0.8]],
  shots=[spot(-1, -12, "wide", "ground", az=0, tilt=-10), sh("leo", "close", "chest", 180, "w5", shake=["w6", "w9"]), spot(0, -10, "wide", "ground", at="w10", az=0, tilt=-26),
         spot(0, -14, "wide", "ground", at="w18", az=-10, tilt=-32)])
# 17 the stick was a seed, waiting for the day the city needed it
b("The stick was never weak. It was a seed, waiting for the day the city would need it.",
  set=SHORE, look="ct_dark", place={"leo": [-8, -5, 180], "max": [8, -5, 180]}, turkeys=[TREE(z=-1.0)], frames=[TRF, TRFACE],
  do=[F("leo", "teary", 0), F("leo", "joy", "w8"), F("max", "joy", "w8")],
  fx=[dict(kind="aura", at="w6", **{"from": [0, -40]}, z=23, color=GREEN, dur=1.2, size=0.9)],
  life=[0, 0], sfx=[["sparkle", "w6", 0.6]],
  shots=[spot(0, -24, "wide", "ground", az=0, tilt=-34), sh("leo", "close", "chest", 180, "w8"), spot(0, -12, "wide", "ground", at="w13", az=10, tilt=-30)])
# 18 the tree grabs the demon with all six hands; the stolen power flies home
b("The tree grabbed the demon with all six hands and squeezed. Every bit of stolen power flew back to the monsters it belonged to.",
  set=SHORE, look="ct_dark", place={"leo": [-8, -5, 180], "max": [8, -5, 180]},
  turkeys=[TREE(z=-1.0), DEMON(at=[0, -37, 0], z=18, scale=1.5, hover=0.0, pitch_keys=[[0, 0], ["w5", -15], ["w6", 10], ["w7", -12], ["w8", 8], ["w9", -6]])],
  frames=[TRF, dict(name="dmtree", pos=[0, -37, 28], size=[12, 8, 14])],
  do=[P("leo", "both_arms_up", "w4", face="joy"), P("max", "both_arms_up", "w4", face="joy"), dict(who="max", do="jump", at="w14")],
  fx=[dict(kind="bolt", at="w12", **{"from": [0, -37]}, z=28, to=[-40, 30], z_to=8, color=GOLD, dur=1.4, size=1.0, impact=False),
      dict(kind="bolt", at="w13", **{"from": [0, -37]}, z=28, to=[40, 30], z_to=8, color="#5ad0ff", dur=1.4, size=1.0, impact=False),
      dict(kind="bolt", at="w14", **{"from": [0, -37]}, z=28, to=[0, 40], z_to=8, color=GREEN, dur=1.4, size=1.0, impact=False),
      dict(kind="aura", at="w9", **{"from": [0, -37]}, z=28, color=GREEN, dur=1.2, size=1.1)],
  life=[0, 0], sfx=[["thud", "w2", 0.9], ["thud", "w9", 0.9], ["sparkle", "w12", 0.9]],
  shots=[spot(0, -10, "wide", "ground", az=0, tilt=-30), prop("dmtree", "wide", "w6", az=0, h="chest", shake=["w7", "w10"]), spot(0, -12, "wide", "ground", at="w12", az=-12, tilt=-32),
         sh("leo", "close", "chest", 180, "w18")])
# 19 the demon crumbles to ash; the stone giants stand up; the dragons glow again
b("The demon crumbled to ash. The stone giants stood up again. The dragons began to glow.",
  set=CITY, look="ct_dusk", place={"jax": [-7, 5, 180], "tess": [7, 5, 180], "mia": [-2.5, 8.5, 180], "kai": [2.5, 8.5, 180]},
  turkeys=[DEMON(at=[0, -16, 0], z=20, scale=1.0, scale_keys=[[0, 1.0], ["w4", 0.02]], hover=0.0),
           dict(id="g1", at=[-12, -5, 30], style="gatekeeper:wide", scale=2.0, scale_keys=[["w5", 0.35], ["w8", 1.0]]),
           dict(id="g2", at=[13, -12, -20], style="golddragon:happy", scale=1.0, z_keys=[["w11", -9], ["w14", -1.0]])],
  frames=[dict(name="dmash", pos=[0, -16, 26], size=[8, 6, 9]), dict(name="g1fr", pos=[-12, -5, 5], size=[7, 5, 10])],
  do=[F(w, "shock", 0) for w in ("jax", "tess", "mia", "kai")] + [P(w, "both_arms_up", "w8", face="joy") for w in ("jax", "tess", "mia", "kai")] + [dict(who="mia", do="jump", at="w12")],
  fx=[dict(kind="aura", at="w2", **{"from": [0, -16]}, z=26, color=ASH, dur=1.8, size=2.8)],
  life=[4, 3], sfx=[["whoosh", "w2", 0.8], ["thud", "w8", 0.7], ["sparkle", "w12", 0.9]],
  shots=[prop("dmash", "wide", 0, az=0, h="ground", tilt=-20), prop("g1fr", "wide", "w5", az=20, h="ground", tilt=-12), spot(10, -10, "wide", "ground", at="w11", az=-15, tilt=-14),
         spot(0, 5, "wide", "chest", at="w13", az=180)])
# 20 MAX: told you, buddy! all the way to the end
b("Told you, buddy. All the way to the end!",
  set=SHORE, look="ct_dusk", place={"max": [1.6, -5, 90], "leo": [-1.6, -5, -90]}, turkeys=[TREE(z=-1.0)],
  do=[T("max", "leo", "joy", "joy"), dict(who="max", do="hug", to="leo", at="w4")], life=[0, 0], sfx=[["sparkle", "w4", 0.5]],
  shots=[sh("max", "close", "chest", 30, 0), spot(0, -5, "medium", "chest", at="w4", az=180)])
# 21 nobody laughs at the stick now; something new grows inside the tree
b("Now nobody laughs at Leo's stick. But deep inside the tree, something new is growing. What do you think it is? Comment below.",
  set=SHORE, look="ct_dusk", place={"leo": [-8.5, -5, 180], "max": [-4.5, -5, 180], "jax": [4.5, -4, 200], "tess": [8.5, -4.5, 200]}, turkeys=[TREE(z=-1.0)], frames=[TRF, TRFACE],
  do=[F("leo", "joy", 0), F("jax", "happy", 0.2), P("jax", "wave", "w2", face="happy"), F("tess", "joy", 0.2), F("leo", "sus", "w13")],
  fx=[dict(kind="aura", at="w9", **{"from": [0, -42]}, z=14, color=GOLD, dur=2.0, size=0.9)],
  life=[0, 0], sfx=[["sparkle", "w9", 0.7], ["rise", "w12", 0.6]],
  shots=[spot(0, -5, "wide", "chest", az=180), spot(0, -11, "wide", "ground", at="w6", az=-8, tilt=-30), spot(0, -24, "wide", "ground", at="w11", az=0, tilt=-34),
         sh("leo", "close", "chest", 180, "w15"), spot(0, -12, "wide", "ground", at="w19", az=10, tilt=-30, orbit=12)])

json.dump(dict(cine=True, cast={"leo": "criminal", "max": "milo", "jax": "jax", "tess": "tess", "mia": "mia", "kai": "kai", "theo": "theo", "zoe": "zoe",
                                "vorn": "mayor"}, beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
