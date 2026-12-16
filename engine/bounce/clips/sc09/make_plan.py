import json, math
# SIDE CHARACTER ep9 (2026-12-16): "Where is our mom?" Jon's last coin has their mother's face and points at the moon every
# midnight. Ren's father flies them up to the moon: a palace of silver coins, Mom in a cage of light. The stone Keeper of the
# Moon: she owes ten years of coins. Jon pays with every coin he ever sent - a mountain of gold. One coin missing: the one
# with her face. Jon throws it at the lock wrapped in red fire, the cage melts, Mom hugs both sons; home to a cheering street.
# Mystery: Mom sees Ren's father - "you're the one who locked me up."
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
WINGS = lambda **k: {**dict(id="wings", at="ren", trail="ren", style="wings", scale=1.0, flap=1.0, flap_amp=10, flap_base=24), **k}
DWINGS = lambda **k: {**dict(id="dwings", at="dad", trail="dad", style="wings", scale=0.9, flap=0.8, flap_amp=10, flap_base=18), **k}
MC, PAL = "ct_magiccity", "ct_cloudpalace"
RED, ORANGE, GOLD, MOON = "#ff2a3a", "#ff7a1a", "#ffd23a", "#cfe6ff"
CX, CY = -4, -20
def BARS(hide=None):
    h = {"hide": hide} if hide else {}
    return [dict(pos=[CX + 2.2 * math.cos(i * math.pi / 4), CY + 2.2 * math.sin(i * math.pi / 4), 1.5], size=[0.25, 0.25, 7.5], color="#dfe9ff", **h)
            for i in range(8)] + [dict(pos=[CX, CY, 9.0], size=[5, 5, 0.3], color="#dfe9ff", **h)]
CAGE = dict(name="cage", pos=[CX, CY, 4.0], size=[5, 5, 8])
KX, KY, KS = 5, -24, 2.4
KEEP = lambda mood="", **k: dict({"id": "keep" + mood.replace(":", "_"), "at": [KX, KY, 0], "style": "gatekeeper" + mood, "scale": KS, "z": 0.0, "hover": 0.1}, **k)
KFR = dict(name="kfr", pos=[KX, KY, 7], size=[10, 6, 15])
KHEAD = dict(name="khead", pos=[KX, KY + 1.5, 11], size=[6, 5, 6])
SKYMOON = dict(prop="moon_orb", name="skymoon", pos=[0, -40, 26])
PILE = [dict(prop="gold_pile", name="pile", pos=[KX + 4, KY + 7, 0])]
BAGPROPS = [dict(prop="money_bag", pos=[x, -10.5, 0.75]) for x in (-1.5, -0.6, 0.3)]
PL = {"me": [-2.5, -10, 180], "jon": [1.5, -10, 180], "ren": [-12, -15, 120], "dad": [11, -15, 240]}
COIN = lambda who, at=0: dict(who=who, do="hold", item="gold_coin", at=at)

# 0 Jon's coin had mom's face; every midnight it pointed at the moon
b("Jon's last coin had our mother's face on it. And every night at midnight, it pointed at the moon.", set=MC, look="ct_dark",
  place={"jon": [2.4, 2, -20], "me": [-2.4, 2, 20]}, props=[SKYMOON],
  do=[COIN("jon", 0), P("jon", "hold_forward", 0, face="sad", keep=True), dict(who="me", do="jump", at=0), F("me", "shock", 0.1),
      F("jon", "shock", "w13"), dict(who="jon", do="look", nod=-35, at="w15"), dict(who="me", do="look", nod=-35, at="w16")],
  fx=[dict(kind="aura", at=0, **{"from": "jon"}, color=GOLD, dur=1.6, size=0.9, sfx="whoosh"),
      dict(kind="bolt", at="w15", **{"from": [1.6, 2]}, z=2.5, to=[0, -40], z_to=27, color=MOON, dur=1.8, size=0.6, impact=False)],
  signs=[SIGN("MOM", over="jon", show="w5", hide="w12", color=GOLD, size=0.8)], life=[2, 1], sfx=[["rise", "w13", 0.7]],
  shots=[sh("jon", "close", "chest", -10, 0), sh("me", "close", "chest", 10, "w9"), prop("skymoon", "wide", "w15", az=0, h="chest")])
# 1 Ren's father opened his wings and flew us up, past the clouds, to the moon
b("So Ren's father opened his wings and flew us up. Past the clouds. All the way to the moon.", set=MC, look="ct_dark",
  place={"dad": [0, 3, 180], "ren": [-5, 4, 180], "me": [-1, 6, 180], "jon": [3, 6, 180]}, props=[SKYMOON],
  turkeys=[DWINGS(flap=2.0, flap_amp=26, flap_base=30), WINGS(flap=2.0, flap_amp=22)],
  do=[P("dad", "both_arms_up", 0.1, face="happy"), F("me", "shock", "w3"), F("jon", "joy", "w5")]
     + [dict(who=w, do="fly", to=to, height=14, at="w7", until="end", land=False) for w, to in [("dad", [0, -9]), ("ren", [-7, -6]), ("me", [-2, -3]), ("jon", [4, -4])]],
  fx=[dict(kind="aura", at=0.1, **{"from": "dad"}, color="#ffffff", dur=1.4, size=1.4, sfx="whoosh")], life=[2, 1], sfx=[["whoosh", "w7", 0.9]],
  shots=[sh("dad", "medium", "chest", 180, 0), spot(0, 3, "wide", "ground", at="w7", az=180, tilt=-20), prop("skymoon", "wide", "w13", az=0, h="chest")])
# 2 the moon: a palace of silver coins; a cage of light; Mom inside
b("The moon was a palace made of silver coins. And in the middle, a cage of light. Mom was inside.", set=PAL, look="ct_mystery",
  place={**PL, "mom": [CX, CY, 0]}, props=BARS(), frames=[CAGE], turkeys=[DWINGS(), WINGS()],
  do=[dict(who=w, do="drop", height=10, at=0.1 + 0.1 * i) for i, w in enumerate(("dad", "ren", "me", "jon"))]
     + [F("me", "shock", "w9"), F("jon", "shock", "w10"), F("mom", "sad", 0), P("mom", "hands_on_face", "w17", face="teary")],
  fx=[dict(kind="aura", at="w13", **{"from": [CX, CY]}, z=4, color=MOON, dur=2.0, size=2.4, sfx="sparkle")],
  life=[0, 0], sfx=[["thud", 0.9, 0.6]],
  shots=[spot(0, -10, "wide", "high", az=0), prop("cage", "medium", "w12", az=0, h="chest"), sh("mom", "close", "chest", 0, "w17")])
# 3 MOM: Soul? Jon? My boys... you grew up.
b("Soul? Jon? My boys... you grew up.", set=PAL, look="ct_mystery", place={**PL, "me": [-7.5, -14.5, 180], "jon": [-0.5, -14.5, 180], "mom": [CX, CY, 0]},
  props=BARS(), frames=[CAGE], turkeys=[DWINGS(), WINGS()],
  do=[T("mom", None, "teary"), F("me", "teary", 0.4), F("jon", "teary", 0.6), P("mom", "hold_forward", "w2", face="teary")], life=[0, 0],
  shots=[sh("mom", "close", "chest", 0, 0), sh("me", "close", "chest", 180, "w2"), sh("jon", "close", "chest", 180, "w4")])
# 4 the floor shook; a stone giant stood up: the Keeper of the Moon
b("Then the floor shook. A stone giant stood up. The Keeper of the Moon.", set=PAL, look="ct_dark", place={**PL, "mom": [CX, CY, 0]},
  props=BARS(), turkeys=[KEEP(show="w5", z_keys=[["w5", -10], ["w8", 0]]), DWINGS(), WINGS()], frames=[KFR, KHEAD],
  do=[F("me", "terror", "w2"), F("jon", "terror", "w2"), dict(who="ren", do="backwards", dist=1.5, at="w6"), F("ren", "terror", "w6"), F("dad", "angry", "w8")],
  signs=[SIGN("KEEPER OF THE MOON", pos=[KX, KY + 3, 16.5], show="w10", color=MOON, size=0.9)],
  life=[0, 0], sfx=[["thud", 0.3, 0.9], ["thud", "w7", 1.0]],
  shots=[spot(0, -10, "wide", "chest", az=0, shake=[0.2, 1.2]), prop("kfr", "medium", "w5", az=0, h="chest"), prop("khead", "medium", "w10", az=0, h="chest")])
# 5 KEEPER: she owes the moon ten years of coins
b("She owes the moon ten years of coins. Pay, or she stays forever.", set=PAL, look="ct_dark", place={**PL, "mom": [CX, CY, 0]}, props=BARS(),
  turkeys=[KEEP(":reach", pitch_keys=[[0, 0], ["w4", -8], ["w9", 4]]), DWINGS(), WINGS()], frames=[KHEAD],
  do=[F("me", "angry", 0), F("jon", "worried", 0)], life=[0, 0], sfx=[["thud", "w8", 0.6]],
  shots=[prop("khead", "medium", 0, az=0, h="chest"), sh("me", "close", "chest", 180, "w5"), prop("khead", "close", "w9", az=15, h="chest")])
# 6 JON: then we'll pay, with every coin I ever sent you
b("Then we'll pay. With every coin I ever sent you.", set=PAL, look="ct_dark", place={**PL, "me": [-1.8, -10, -90], "jon": [1.8, -10, 90], "mom": [CX, CY, 0]},
  props=BARS(), turkeys=[KEEP(), DWINGS(), WINGS()],
  do=[T("jon", "me", "furious", "shock"), dict(who="jon", do="hold", item="money_bag", at="w3"), P("jon", "hold_forward", "w4", face="furious")], life=[0, 0],
  shots=[sh("jon", "close", "chest", 30, 0), sh("me", "close", "chest", -30, "w6")])
# 7 ten years of coins pour out of our bags into a mountain of gold
b("Ten years of coins, one for every night. They poured out of our bags into a mountain of gold.", set=PAL, look="ct_dark",
  place={**PL, "mom": [CX, CY, 0]}, props=BARS() + [dict(PILE[0], show="w9")], turkeys=[KEEP(), DWINGS(), WINGS()],
  do=[dict(who="me", do="hold", item="money_bag", at=0), dict(who="jon", do="hold", item="money_bag", at=0),
      P("me", "hold_forward", "w8", face="furious", keep=True), P("jon", "hold_forward", "w8", face="furious", keep=True), F("ren", "shock", "w16"), F("dad", "shock", "w16")],
  fx=[dict(kind="bolt", at="w9", **{"from": [-2.5, -10.5]}, z=2, to=[KX + 4, KY + 7], z_to=2, color=GOLD, dur=1.6, size=1.2, impact=False),
      dict(kind="bolt", at="w9", **{"from": [1.5, -10.5]}, z=2, to=[KX + 4, KY + 7], z_to=2, color=GOLD, dur=1.6, size=1.2, impact=False),
      dict(kind="sparkle", at="w15", **{"from": [KX + 4, KY + 7]}, z=2, color=GOLD, dur=1.4, size=2.4)],
  life=[0, 0], sfx=[["sparkle", "w9", 0.9], ["ding", "w16", 0.6]],
  shots=[spot(0, -8, "wide", "chest", az=0), spot(0, -8, "wide", "chest", at="w8", az=0, fx=True), prop("pile", "medium", "w15", az=0, h="chest")])
# 8 the Keeper counted them all; smiled; one coin missing - the one with her face
b("The Keeper counted them all. Then he smiled. One coin is missing. The one with her face.", set=PAL, look="ct_dark",
  place={**PL, "mom": [CX, CY, 0]}, props=BARS() + PILE, turkeys=[KEEP(":wide"), DWINGS(), WINGS()], frames=[KHEAD],
  do=[F("me", "worried", "w8"), F("jon", "shock", "w11"), COIN("jon", "w12"), P("jon", "hold_forward", "w13", face="sad", keep=True)],
  signs=[SIGN("1 MISSING", pos=[KX, KY + 3, 16.5], show="w8", color=RED, size=0.9)], life=[0, 0], sfx=[["thud", "w8", 0.6]],
  shots=[prop("khead", "medium", 0, az=0, h="chest"), sh("jon", "close", "chest", 200, "w11")])
# 9 Jon throws the last coin at the lock, wrapped in red fire
b("So Jon threw that last coin. Not to the giant. Straight at the lock, wrapped in red fire.", set=PAL, look="ct_dark",
  place={**PL, "mom": [CX, CY, 0]}, props=BARS() + PILE, turkeys=[KEEP(":red"), DWINGS(), WINGS()], frames=[CAGE],
  do=[COIN("jon", 0), F("jon", "furious", 0), P("jon", "hold_forward", "w10", face="redeyes", keep=True), F("me", "shock", "w11")],
  fx=[dict(kind="fire", at="w10", **{"from": "jon"}, to=[CX, CY + 2], z_to=3, color=RED, dur=1.6, size=2.2, power=1.6, cast_pose="hold_forward")],
  life=[0, 0], sfx=[["whoosh", "w10", 1.0]],
  shots=[sh("jon", "close", "chest", 200, 0), spot(-1, -9, "wide", "high", at="w10", az=0), prop("cage", "medium", "w14", az=0, h="chest")])
# 10 the cage melted; Mom hugged both her sons
b("The cage melted. And for the first time in ten years, Mom hugged both her sons.", set=PAL, look="ct_dusk",
  place={"mom": [CX - 1.2, -15, 90], "me": [CX + 1.0, -15, -90], "jon": [CX + 3.9, -13.6, -60], "ren": [-13, -15, 120], "dad": [11, -15, 240]},
  props=BARS(hide="w2") + PILE, turkeys=[KEEP(), DWINGS(), WINGS()], frames=[CAGE],
  fx=[dict(kind="aura", at=0.1, **{"from": [CX, CY]}, z=3, color=ORANGE, dur=1.2, size=3.0, sfx="whoosh")],
  do=[dict(who="mom", do="hug", to="me", at="w4", until="end"), F("mom", "teary", "w4"), F("me", "teary", "w4"), F("jon", "teary", "w10")],
  life=[0, 0], sfx=[["sparkle", "w12", 0.6]],
  shots=[prop("cage", "medium", 0, az=0, h="chest"), spot(CX, -15, "medium", "chest", at="w5", az=0, orbit=10), sh("jon", "close", "chest", -60, "w12")])
# 11 Ren's family flew us home; the whole street was waiting, cheering
b("Ren's family flew us home. And the whole street was waiting for us, cheering.", set=MC, look="ct_dusk",
  place={"dad": [7, -7, 0], "ren": [-7, -7, 0], "mom": [0, -1.5, 0], "me": [-3.2, -4.5, 0], "jon": [3.2, -4.5, 0],
         "kai": [-8, 5, 150], "mia": [8, 5, -150], "theo": [-2.5, 9.5, 170], "grandma": [3.5, 8.5, -170]},
  turkeys=[DWINGS(), WINGS()],
  do=[dict(who="me", do="jump", at=0.2), dict(who="jon", do="jump", at=0.3), F("ren", "joy", 0), F("dad", "happy", 0)] + [P("kai", "both_arms_up", "w8", face="joy"), P("mia", "both_arms_up", "w8", face="joy"), dict(who="theo", do="jump", at="w9"), F("grandma", "joy", "w9"),
        F("mom", "happy", "w9"), F("me", "joy", "w10")],
  life=[2, 1], sfx=[["thud", 1.0, 0.5], ["sparkle", "w9", 0.7]],
  shots=[spot(0, -3, "wide", "chest", az=0), spot(0, -5, "wide", "chest", at="w5", az=0), sh("mom", "close", "chest", 0, "w10")])
# 12 Mom sees Ren's father, goes pale: you're the one who locked me up
b("But when Mom saw Ren's father, she went pale. You... you're the one who locked me up. Is she right? Comment below.", set=MC, look="ct_dark",
  place={"mom": [-1.8, 2, -90], "dad": [1.8, 2, 90], "ren": [4, 5, 150]}, turkeys=[DWINGS(), WINGS()],
  do=[F("mom", "happy", 0), F("mom", "shock", "w7"), P("mom", "point", "w10", face="angry"), F("dad", "worried", "w11"), F("ren", "shock", "w14")],
  fx=[dict(kind="aura", at="w14", **{"from": "dad"}, color=RED, dur=1.4, size=1.0)], life=[1, 1], sfx=[["rise", "w7", 0.8], ["thud", "w14", 0.8]],
  shots=[sh("mom", "close", "chest", -30, 0), sh("dad", "close", "chest", 30, "w9"), sh("mom", "close", "chest", -30, "w12"), sh("ren", "close", "chest", 150, 5.6),
         sh("dad", "xclose", "chest", 30, 7.0, handheld=True)])

json.dump(dict(cine=True, cast={"me": "criminal", "jon": "criminal", "ren": "milo", "dad": "dad", "mom": "mom", "kai": "kai", "mia": "mia", "theo": "theo", "grandma": "grandma"},
               beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
