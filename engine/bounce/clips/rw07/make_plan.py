import json
# RIFTWALKER ep7 "The Ticking King" (2026-12-15): Aren's near-empty hourglass pulls him back to the Hourglass
# Market; the Ticking King is back, rebuilt with Aren's years; quest: buy them back, one gold coin per year, sixty;
# the treasury is a mountain of ticking coins - each one someone's last minute; Aren refuses, turns his hourglass
# upside down, red magic from his palm runs time backwards; coins melt to sand and fly home, the King shrinks to a
# baby clock; Aren's hourglass is full. Mystery: a letter on the throne signed with a little red crown ("floor four").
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
HG = lambda who, at=0, **k: dict(who=who, do="hold", item="hourglass", at=at, **k)
SIGN = lambda text, over=None, pos=None, show=0, hide=None, color="#facc15", size=0.9: dict(text=text, show=show, size=size, color=color,
        **({"over": over} if over else {"pos": pos}), **({"hide": hide} if hide else {}))
HM, GV = "ct_hourglass", "ct_goldvault"
GOLD, RED, SAND = "#ffcf6a", "#ff3b2f", "#d9b56a"
KING = lambda **k: dict({"id": "king", "at": [0, -29.6, 0], "style": "warden", "scale": 1.15, "z": 10.6, "hover": 0.15,
                         "pitch_keys": [[0, 0], [1.5, -4], [3, 2], [4.5, -4], [6, 2], [8, -3], [10, 2]]}, **k)
THRONE = dict(name="throne", pos=[0, -30, 0], size=[14, 8, 20])
KHEAD = dict(name="khead", pos=[0, -29.4, 14], size=[4, 3, 4])
MOUNT = dict(name="mount", pos=[0, -26, 6], size=[30, 20, 12])
UP = lambda at, x, y: dict(kind="bolt", at=at, **{"from": [x, y]}, z=3, to=[0, -29], z_to=12, color=SAND, dur=1.6, size=0.5, impact=False)

# 0 hook: the near-empty hourglass pulls him through a rift
b("Aren's hourglass was almost empty. Paid in full, by the Ticking King. And then the glass started to pull. Back into the Hourglass Market.",
  set=HM, look="ct_dark", place={"aren": [0, -2, 0]},
  do=[HG("aren", 0), dict(who="aren", do="run", to=[0, 3], at=0), F("aren", "worried", 0), F("aren", "shock", "w13"), dict(who="aren", do="fall", at="w17")],
  fx=[dict(kind="bolt", at=0, **{"from": "aren"}, to=[0, -6], z_to=8, color=SAND, dur=1.0, size=0.8, aim=False, pose=False, impact=False),
      dict(kind="aura", at="w12", **{"from": "aren"}, color=GOLD, dur=1.6, size=1.2, sfx="whoosh"),
      dict(kind="sparkle", at="w17", **{"from": "aren"}, color="#9a5bff", dur=1.2, size=1.6)],
  signs=[SIGN("PAID IN FULL", pos=[0, 3, 8.4], show="w5", hide="w12", color=RED, size=0.7)],
  life=[0, 0], sfx=[["tick", 0.2, 0.8], ["tick", 0.9, 0.8], ["rise", "w12", 0.8], ["thud", "w18", 0.7]],
  shots=[sh("aren", "close", "chest", 0, 0), sh("aren", "xclose", "chest", 20, "w5", handheld=True), sh("aren", "medium", "chest", -20, "w12", shake=["w13", "w17"]),
         spot(0, 0, "wide", "high", at="w18", az=0)])
# 1 the market is dark; all the sand flows up into the throne
b("The market was dark. Every stall was closed. And all the sand in the city was flowing up. Into the throne.", set=HM, look="ct_dark",
  place={"aren": [0, -2, 180]}, turkeys=[KING()], frames=[THRONE],
  do=[F("aren", "sus", 0), dict(who="aren", do="look", turn=-50, at="w3"), dict(who="aren", do="look", turn=0, nod=-20, at="w9"), F("aren", "shock", "w15")],
  fx=[UP("w9", -14, -8), UP("w10", 14, -8), UP("w11", -22, -16), UP("w12", 22, -16), UP("w13", 8, -6)],
  life=[0, 0], sfx=[["rise", "w9", 0.7]],
  shots=[spot(0, -6, "wide", "chest", az=0, orbit=10), sh("aren", "close", "chest", 180, "w5"), prop("throne", "wide", "w9", az=0, h="ground", tilt=-8), sh("aren", "close", "chest", 180, "w15")])
# 2 the Ticking King, bigger, made of a thousand clocks
b("On the throne sat the Ticking King. Bigger than before. Made of a thousand clocks.", set=HM, look="ct_dark",
  place={"aren": [0, -14, 180]}, turkeys=[KING()], frames=[THRONE, KHEAD],
  do=[F("aren", "terror", "w6"), dict(who="aren", do="backwards", dist=1.5, at="w7")],
  life=[0, 0], sfx=[["thud", 0, 0.6], ["tick", "w8", 0.8], ["tick", "w9", 0.8], ["tick", "w10", 0.8]],
  shots=[spot(0, -18, "wide", "chest", az=0, tilt=-12), prop("khead", "medium", "w4", az=0, h="ground"), sh("aren", "close", "chest", 180, "w8")])
# 3 the King: you broke my clock, I rebuilt it with your years
b("You broke my clock, little thief. So I rebuilt it. With your years.", set=HM, look="ct_dark", place={"aren": [0, -16, 180]},
  turkeys=[KING(pitch_keys=[[0, 0], ["w2", -10], ["w6", 4], ["w10", -12]])], frames=[KHEAD],
  do=[HG("aren", 0), F("aren", "shock", "w6"), F("aren", "angry", "w10")],
  fx=[dict(kind="bolt", at="w8", **{"from": "aren"}, to=[0, -29], z_to=13, color=GOLD, dur=1.6, size=0.5, aim=False, pose=False, impact=False)],
  life=[0, 0], sfx=[["thud", 0, 0.5], ["rise", "w8", 0.7]],
  shots=[prop("khead", "medium", 0, az=0, h="ground"), sh("aren", "close", "chest", 180, "w5"), dict(on="fx:0", size="wide", height="chest", at="w8", az=150, follow=True, world_az=True)])
# 4 Aren: give them back
b("Give them back!", set=HM, look="ct_dark", place={"aren": [0, -16, 180]}, turkeys=[KING()],
  do=[T("aren", None, "furious"), dict(who="aren", do="look", nod=-18, at=0.1), P("aren", "point", 0.3, face="furious")], life=[0, 0],
  shots=[sh("aren", "close", "chest", 180, 0, handheld=True)])
# 5 the King: buy them back, one coin per year, sixty
b("Buy them back. One gold coin for every year. Bring me sixty.", set=HM, look="ct_dark", place={"aren": [0, -16, 180]},
  turkeys=[KING(pitch_keys=[[0, 0], ["w3", -8], ["w8", 3]])], frames=[KHEAD],
  do=[F("aren", "sus", 0), dict(who="aren", do="hold", item="gold_coin", at="w5"), F("aren", "shock", "w9")],
  signs=[SIGN("1 COIN = 1 YEAR", pos=[0, -28, 19.5], show="w3", color=GOLD, size=0.9), SIGN("x60", pos=[0, -28, 17.6], show="w9", color=RED, size=1.2)],
  life=[0, 0], sfx=[["ding", "w3", 0.6], ["thud", "w9", 0.7]],
  shots=[prop("khead", "medium", 0, az=0, h="ground", tilt=4), sh("aren", "close", "chest", 180, "w8")])
# 6 the treasury: a mountain of gold coins; every coin ticking
b("Under the throne was his treasury. A mountain of gold coins, up to the roof. But every coin was ticking.", set=GV, look="ct_dark",
  place={"aren": [0, 8, 180], "mira": [4, 9, 180]}, frames=[MOUNT],
  do=[W("aren", [0, 5], 0.2), W("mira", [3.5, 6], 0.4), F("aren", "shock", "w7"), F("mira", "worried", "w7"), F("aren", "sus", "w14")],
  fx=[dict(kind="sparkle", at=t, **{"from": [x, -22]}, z=z, color=GOLD, dur=0.6, size=0.8) for t, x, z in [("w14", -6, 6), ("w15", 4, 9), ("w16", 0, 11), ("w17", -9, 4)]],
  life=[0, 0], sfx=[["rise", "w6", 0.6], ["tick", "w14", 0.9], ["tick", "w15", 0.9], ["tick", "w16", 0.9], ["tick", "w17", 0.9]],
  shots=[spot(0, 2, "wide", "chest", az=0, tilt=-6), spot(0, 3, "wide", "high", at="w6", az=0), sh("aren", "close", "chest", 180, "w14")])
# 7 Mira: don't touch them, every coin is somebody's last minute
b("Aren, don't touch them! Every coin is somebody's last minute!", set=GV, look="ct_dark", place={"mira": [1.8, 5, 90], "aren": [-1.8, 5, -90]},
  do=[T("mira", "aren", "terror", "worried"), P("mira", "hands_on_head", "w5", face="terror")], life=[0, 0],
  shots=[sh("mira", "close", "chest", 30, 0), sh("aren", "close", "chest", -30, "w5")])
# 8 Aren picks up one coin, hears a little boy crying inside
b("Aren picked up one coin. And heard a little boy crying inside it.", set=GV, look="ct_dark", place={"aren": [0, 4, 180], "mira": [3.5, 5, 160]},
  do=[dict(who="aren", do="look", nod=-30, at=0.1), dict(who="aren", do="hold", item="gold_coin", at="w3"), P("aren", "hold_forward", "w4", face="sus", keep=True),
      F("aren", "teary", "w9"), F("mira", "sad", "w9")],
  fx=[dict(kind="aura", at="w4", **{"from": "aren"}, color=GOLD, dur=1.2, size=0.5)],
  signs=[SIGN("*sob*", pos=[0, 3.4, 7.8], show="w9", color="#9ad8ff", size=0.6)],
  life=[0, 0], sfx=[["ding", "w3", 0.5], ["sparkle", "w9", 0.4]],
  shots=[sh("aren", "medium", "chest", 160, 0), sh("aren", "close", "chest", 180, "w4"), sh("aren", "xclose", "chest", 180, "w9")])
# 9 Aren: not buying my life with somebody else's
b("I'm not buying my life with somebody else's.", set=GV, look="ct_dusk", place={"aren": [-1.8, 5, -90], "mira": [1.8, 5, 90]},
  do=[T("aren", "mira", "sad", "teary"), dict(who="aren", do="hold", item="gold_coin", at=0, until="w5"), F("mira", "happy", "w6")], life=[0, 0],
  shots=[sh("aren", "close", "chest", -30, 0), sh("mira", "close", "chest", 30, "w5")])
# 10 hourglass upside down; red magic from the palm; time runs backwards
b("Aren turned his hourglass upside down. Red magic burst out of his palm. And for the first time, time ran backwards.", set=GV, look="ct_dark",
  place={"aren": [0, 4, 180], "mira": [4, 6, 160]}, frames=[MOUNT],
  do=[HG("aren", 0), P("aren", "hold_forward", "w1", face="angry", keep=True), F("aren", "furious", "w7"), F("mira", "shock", "w8")],
  fx=[dict(kind="aura", at="w6", **{"from": "aren"}, color=RED, dur=2.4, size=1.4, sfx="whoosh"),
      dict(kind="bolt", at="w9", **{"from": "aren"}, to=[0, -24], z_to=10, color=RED, dur=1.0, size=1.8),
      dict(kind="aura", at="w12", **{"from": [0, -24]}, z=9, color=RED, dur=2.0, size=3.2)],
  life=[0, 0], sfx=[["rise", "w6", 0.9], ["thud", "w9", 1.0], ["rise", "w14", 0.8]],
  shots=[sh("aren", "close", "chest", 180, 0), sh("aren", "medium", "chest", 150, "w6", fx=True), spot(0, 6, "wide", "chest", at="w9", az=0, shake=["w9", "w11"]),
         spot(0, 2, "wide", "high", at="w14", az=0, orbit=-14)])
# 11a coins melt into sand and fly home
b("The coins melted back into sand. The sand flew out of the treasury, back to every home.", set=GV, look="ct_dusk",
  place={"aren": [0, 4, 180], "mira": [4, 6, 160]}, frames=[MOUNT],
  do=[F("aren", "shock", 0), F("mira", "joy", "w8"), P("mira", "both_arms_up", "w9", face="joy")],
  fx=[dict(kind="bolt", at=t, **{"from": [x, -24]}, z=8, to=[x * 3, 30], z_to=40, color=SAND, dur=1.4, size=0.8, impact=False)
      for t, x in [(0.3, -6), (0.7, 0), (1.1, 6), ("w6", -9), ("w7", 9), ("w8", -3), ("w9", 3)]],
  life=[0, 0], sfx=[["rise", 0.2, 0.8], ["sparkle", "w6", 0.8]],
  shots=[spot(0, 3, "wide", "high", az=0), dict(on="fx:3", size="wide", height="chest", at="w6", az=20, follow=True, world_az=True), sh("mira", "close", "chest", 160, "w9")])
# 11b the King shrinks, smaller and smaller
b("And the Ticking King started to shrink. Smaller. And smaller.", set=HM, look="ct_dusk", place={"aren": [3, -20, 160]},
  turkeys=[KING(scale_keys=[[0, 1.0], ["w4", 0.75], ["w6", 0.45], ["w8", 0.2]])], frames=[THRONE],
  do=[F("aren", "shock", 0), F("aren", "grin", "w6")],
  fx=[dict(kind="aura", at="w2", **{"from": [0, -29.6]}, z=12, color=SAND, dur=2.0, size=1.8, sfx="whoosh")],
  life=[0, 0], sfx=[["tick", "w4", 0.8], ["tick", "w6", 0.7], ["tick", "w8", 0.6]],
  shots=[prop("throne", "wide", 0, az=0, h="ground"), sh("aren", "close", "chest", 160, "w5"), prop("throne", "medium", "w7", az=0, h="chest")])
# 12 a baby clock: tick, tock, tick
b("Until he was a baby clock. Going tick... tock... tick.", set=HM, look="ct_dusk", place={"aren": [3, -24, 160]},
  props=[dict(prop="tiny_clock", pos=[0, -29.6, 10.6])],
  do=[F("aren", "joy", "w4"), P("aren", "hips", "w6", face="smug")],
  signs=[SIGN("tick", pos=[0, -29, 13], show="w5", hide="w6", color=GOLD, size=0.6), SIGN("tock", pos=[0, -29, 13], show="w6", hide="w7", color=GOLD, size=0.6),
         SIGN("tick", pos=[0, -29, 13], show="w7", color=GOLD, size=0.6)],
  life=[0, 0], sfx=[["tick", "w5", 0.8], ["tick", "w6", 0.8], ["tick", "w7", 0.8]],
  shots=[dict(on="prop:tiny_clock", size="medium", height="chest", at=0, az=0, world_az=True), sh("aren", "close", "chest", 160, "w6")])
# 13 Mira: your hourglass is full
b("Your hourglass! It's full!", set=HM, look="ct_dusk", place={"mira": [1.8, 2, 90], "aren": [-1.8, 2, -90]},
  do=[T("mira", "aren", "joy", "shock"), HG("aren", 0), P("mira", "point", "w1", face="joy")],
  fx=[dict(kind="aura", at=0.2, **{"from": "aren"}, color=GOLD, dur=1.5, size=0.8, sfx="sparkle")],
  signs=[SIGN("FULL", over="aren", show="w2", color="#4ade80")], life=[0, 0],
  shots=[sh("mira", "close", "chest", 30, 0), sh("aren", "close", "chest", -30, "w2")])
# 14 whole life back; the market lights up
b("Aren had his whole life back. And the market lit up again.", set=HM, look="ct_dusk",
  place={"aren": [0, 2, 0], "mira": [3.8, 3.5, -20], "kai": [-7, 5, 30], "tess": [8, 6, -30], "theo": [-12, 1, 60]},
  do=[HG("aren", 0), F("aren", "joy", 0), P("aren", "both_arms_up", "w5", face="joy"), F("mira", "joy", 0), P("kai", "both_arms_up", "w7", face="joy"), W("theo", [-11, -1], "w6")],
  fx=[dict(kind="sparkle", at="w7", **{"from": [x, -10]}, z=6, color=GOLD, dur=1.2, size=1.4) for x in (-16, -6, 6, 16)],
  life=[3, 1], sfx=[["sparkle", "w7", 0.8]],
  shots=[sh("aren", "close", "chest", 0, 0), spot(0, 2, "wide", "chest", at="w6", az=180, orbit=12)])
# 15 the letter on the empty throne, signed with a red crown
b("But on the empty throne lay a letter. Thanks for the years. See you on floor four. Signed with a little red crown. Who is the red crown? Comment below.",
  set=HM, look="ct_dark", place={"aren": [3, -24, 160]}, props=[dict(prop="tiny_clock", pos=[0, -29.6, 10.6])], frames=[THRONE],
  do=[F("aren", "sus", 0), dict(who="aren", do="hold", item="ticket", at="w6"), F("aren", "shock", "w9"), F("aren", "angry", "w20")],
  signs=[SIGN("THANKS FOR THE YEARS", pos=[3, -24, 8.8], show="w9", color=RED, size=0.5), SIGN("FLOOR 4", pos=[3, -24, 7.9], show="w13", color=RED, size=0.55),
         SIGN("RED CROWN", pos=[3, -24, 7.1], show="w18", color=RED, size=0.5)],
  life=[0, 0], sfx=[["rise", "w9", 0.7], ["thud", "w18", 0.7]],
  shots=[prop("throne", "wide", 0, az=0, h="ground"), sh("aren", "close", "chest", 160, "w6"), sh("aren", "xclose", "chest", 160, "w13", handheld=True),
         sh("aren", "close", "chest", 140, "w20")])

json.dump(dict(cine=True, cast={"aren": "criminal", "mira": "ivy", "kai": "kai", "tess": "tess", "theo": "theo"}, beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
