import json
# Standalone "The River of Gold" (2026-12-14): at midnight the river turns to gold; the town fills buckets, the mayor
# builds a gold mountain. Crying under the gold: a dragon rises - the gold is its scales and it freezes. The criminal
# pours his bucket back first, then everyone; the scales fly back, the dragon smiles and turns every street lamp to
# real gold for every family. Last whisper: "the tower in the city took my mother" (links to THE MONEY TOWER).
B = []
def b(text, **k): B.append(dict(text=text, **k))
def sh(on=None, size="medium", h="chest", az=0, at=0, **k):
    d = dict(size=size, height=h, az=az, at=at, world_az=True, **k)
    if on is not None: d["on"] = on
    return d
def spot(x, y, size="wide", h="ground", at=0, **k): return dict(on=dict(x=x, y=y), size=size, height=h, at=at, world_az=True, **k)
F = lambda who, face, at=0: dict(who=who, do="face", face=face, at=at)
P = lambda who, pose, at=0, face=None, **k: dict(who=who, do="pose", pose=pose, at=at, **({"face": face} if face else {}), **k)
BK = lambda who, at=0, **k: dict(who=who, do="hold", item="bucket", arm="down", at=at, **k)
BU = lambda who, at=0, **k: dict(who=who, do="hold", item="bucket", at=at, **k)
POUR = lambda who, at: dict(who=who, do="pose", pose={"rarm.swing": 118, "torso.pitch": 20, "rarm.raise": -4}, at=at, keep=True)
SIGN = lambda text, over=None, pos=None, show=0, hide=None, color="#facc15", size=0.9: dict(text=text, show=show, size=size, color=color,
        **({"over": over} if over else {"pos": pos}), **({"hide": hide} if hide else {}))
GR, LK = "ct_goldriver", "alien_night"
GOLD = "#ffcf6a"
DR = lambda mood="sad", z=-9.0, **k: dict(id="dr_" + mood, at=[0, -48, 0], style="dragon:" + mood, scale=4.5, z=z, hover=0.4, **k)
LEAN = dict(pitch_keys=[[0, -22]])
DBOX = dict(name="ajdar", pos=[0, -44, -9], size=[22, 30, 52])
HEAD = dict(name="bosh", pos=[0, -23, 25], size=[12, 18, 14])
PILE = dict(prop="gold_pile", name="mountain", pos=[11, -4, 0])
TOWN = {"kai": [-7, 2, 20], "grandma": [-12, 5, 30], "mayor": [8, 3, -20], "pip": [-4, 7, 10], "mia": [4, 7, -10]}

# 0 hook: midnight, the river turns to gold, everybody runs with buckets; neighbor ten buckets; the mayor's mountain
b("In this town, at exactly midnight, the river turns to gold. Real gold. Everybody runs to the water with buckets. My neighbor filled ten buckets. The mayor built a gold mountain in front of his house.",
  set=GR, look=LK, place={"me": [-1, 3, 0], "kai": [-9, 0, -90], "mayor": [8, 3, -20]}, props=[PILE, dict(prop="bucket_row", name="ten", pos=[-6, -2, 0])],
  do=[BK("me", 0), F("me", "joy", 0), dict(who="kai", do="run", to=[-8, -10], at=0.2), BU("kai", 0), F("kai", "joy", 0),
      P("mayor", "hips", "w26", face="smug"), dict(who="me", do="turn", yaw=180, at="w9")],
  fx=[dict(kind="aura", at=0.2, **{"from": [0, -20]}, z=0, color=GOLD, dur=1.2, size=3.0, sfx="whoosh")],
  signs=[SIGN("00:00", pos=[0, -16, 8], show=0, hide="w9", color="#ffffff", size=1.2), SIGN("x10", pos=[-6, -2, 3], show="w20", color="#4ade80", size=1.0)],
  life=[3, 0], life_item="bucket", sfx=[["ding", 0, 0.5], ["sparkle", 0.4, 0.8]],
  shots=[sh("me", "wide", "ground", 0, 0), sh("me", "medium", "chest", 0, "w5"), sh("me", "medium", "chest", 170, "w10"), spot(-6, -2, "medium", "chest", at="w16", az=0),
         spot(11, -4, "medium", "ground", at="w23", az=0, orbit=16), sh("mayor", "close", "chest", -20, "w30")])
# 1 every night colder and quieter; tonight crying under the gold
b("But every night, the river got a little colder. And a little quieter. Tonight, I heard crying. Under the gold.", set=GR, look=LK,
  place={"me": [0, -8, 180]},
  do=[BK("me", 0), F("me", "sus", 0), dict(who="me", do="look", nod=25, at="w13"), F("me", "worried", "w13")],
  fx=[dict(kind="aura", at="w14", **{"from": [0, -20]}, z=0, color="#bfe6ff", dur=1.6, size=2.0)],
  life=[0, 0], sfx=[["rise", "w13", 0.6]],
  shots=[spot(0, -14, "wide", "chest", az=0, orbit=18), sh("me", "medium", "chest", 180, "w8"), sh("me", "close", "chest", 180, "w13", handheld=True)])
# 2 me: hello? who's down there?
b("Hello? Who's down there?", set=GR, look=LK, place={"me": [0, -9, 180]},
  do=[BK("me", 0), F("me", "worried", 0), dict(who="me", do="look", nod=30, at=0.2)], life=[0, 0],
  shots=[sh("me", "close", "chest", 180, 0)])
# 3 something huge rose: a dragon, crying
b("Something huge rose out of the river. A dragon. And it was crying.", set=GR, look=LK, place={"me": [0, -6, 180]},
  turkeys=[DR(z_keys=[[0, -80], ["w5", -9]])], frames=[DBOX, HEAD],
  do=[BK("me", 0), F("me", "terror", "w2"), dict(who="me", do="backwards", dist=3, at="w3")],
  life=[0, 0], sfx=[["rise", 0, 0.9], ["thud", "w5", 1.0]],
  shots=[sh("me", "wide", "ground", 160, 0, shake=[0.3, 1.6]), dict(on="prop:ajdar", size="wide", height="ground", at="w5", az=0, world_az=True),
         sh("me", "close", "chest", 180, "w8")])
# 4 the dragon: the gold is my scales; every night I freeze
b("The gold is my scales. Every night you take them. And every night, I freeze.", set=GR, look=LK, place={"me": [0, -6, 180]},
  turkeys=[DR(**LEAN)], frames=[HEAD],
  do=[BK("me", 0), F("me", "shock", 0), dict(who="me", do="look", nod=-25, at=0.2), F("me", "sad", "w9")],
  life=[0, 0],
  shots=[dict(on="prop:bosh", size="medium", height="chest", at=0, az=0, world_az=True), sh("me", "close", "chest", 180, "w5"),
         dict(on="prop:bosh", size="close", height="chest", at="w9", az=10, world_az=True)])
# 5 the town stares at their buckets; I went first and poured mine back
b("The whole town stared at their buckets. Nobody moved. So I went first. I poured my bucket back into the river.", set=GR, look=LK,
  place=dict({"me": [0, 1, 180]}, **TOWN), turkeys=[DR(**LEAN)],
  do=[BK("me", 0), BK("kai", 0), BK("grandma", 0), BK("pip", 0), BK("mia", 0), F("kai", "sad", 0), F("grandma", "sad", 0), F("mayor", "sus", 0),
      F("pip", "sad", 0), F("mia", "sad", 0), BU("me", "w8"), dict(who="me", do="walk", to=[0, -11], at="w9"), POUR("me", "w17"), F("me", "happy", "w17")],
  fx=[dict(kind="bolt", at="w18", **{"from": [0, -12]}, z=2, to=[0, -40], z_to=14, color=GOLD, dur=1.2, size=0.6, impact=False)],
  life=[0, 0], sfx=[["sparkle", "w18", 0.7]],
  shots=[spot(0, 4, "wide", "chest", az=0), sh("kai", "close", "chest", 20, "w4"), sh("me", "medium", "chest", 160, "w9", follow=True),
         sh("me", "close", "chest", 172, "w14", follow=True)])
# 6 me: sorry, we didn't know
b("Sorry. We didn't know.", set=GR, look=LK, place={"me": [0, -11, 180]}, turkeys=[DR(**LEAN)],
  do=[F("me", "sad", 0), dict(who="me", do="look", nod=-25, at=0.2)], life=[0, 0],
  shots=[sh("me", "close", "chest", 180, 0)])
# 7 then everyone; even the mayor's mountain; the scales fly back; the dragon smiles
b("Then my neighbor. Then the kids. Then even the mayor, with his whole mountain. The scales flew back onto the dragon, one by one. It stopped shaking. And it smiled.",
  set=GR, look=LK, place={"me": [-2.5, -10, 180], "kai": [3, -10, 180], "pip": [-8, -9, 180], "mia": [8.5, -9, 180], "mayor": [10, -6, 180]},
  turkeys=[DR(hide="w27", **LEAN), DR("happy", show="w27", **LEAN)], props=[dict(prop="gold_pile", name="mountain", pos=[16, -2, 0], hide="w14")], frames=[DBOX, HEAD],
  do=[BU("kai", 0), POUR("kai", "w1"), BU("pip", "w2"), POUR("pip", "w3"), BU("mia", "w3"), POUR("mia", "w4"), F("mayor", "sad", "w5"),
      P("mayor", "both_arms_up", "w8", face="sad"), F("me", "happy", "w20"), F("kai", "joy", "w27"), F("pip", "joy", "w27"), F("mia", "joy", "w27"),
      F("mayor", "happy", "w27"), F("me", "joy", "w27")],
  fx=[dict(kind="bolt", at="w1", **{"from": [3, -12]}, z=2, to=[0, -40], z_to=14, color=GOLD, dur=1.0, size=0.6, impact=False),
      dict(kind="bolt", at="w3", **{"from": [-8, -11]}, z=2, to=[0, -40], z_to=16, color=GOLD, dur=1.0, size=0.6, impact=False),
      dict(kind="bolt", at="w4", **{"from": [8.5, -11]}, z=2, to=[0, -40], z_to=18, color=GOLD, dur=1.0, size=0.6, impact=False),
      dict(kind="bolt", at="w11", **{"from": [16, -2]}, z=3, to=[0, -40], z_to=20, color=GOLD, dur=1.4, size=1.4, impact=False),
      dict(kind="aura", at="w16", **{"from": [0, -44]}, z=14, color=GOLD, dur=2.4, size=4.0, sfx="whoosh")],
  life=[0, 0], sfx=[["sparkle", "w1", 0.5], ["sparkle", "w11", 0.8], ["sparkle", "w16", 0.8], ["ding", "w27", 0.6]],
  shots=[sh("kai", "medium", "chest", 160, 0), spot(0, -8, "wide", "chest", at="w3", az=0), dict(on="prop:mountain", size="medium", height="chest", at="w7", az=0, world_az=True),
         dict(on="prop:ajdar", size="wide", height="ground", at="w16", az=0, world_az=True), dict(on="prop:bosh", size="medium", height="chest", at="w26", az=0, world_az=True)])
# 8 the dragon: thank you, let me pay you back the right way
b("Thank you. Now let me pay you back. The right way.", set=GR, look=LK, place={"me": [-3, -10, 180], "kai": [3, -10, 180]},
  turkeys=[DR("happy", **LEAN)], frames=[HEAD],
  do=[F("me", "happy", 0), dict(who="me", do="look", nod=-25, at=0.2), F("kai", "happy", 0)], life=[0, 0],
  shots=[dict(on="prop:bosh", size="medium", height="chest", at=0, az=0, world_az=True), sh("me", "close", "chest", 180, "w5")])
# 9 golden breath: every lamp turns to real gold, one per family; the whisper; the question
b("It breathed one golden breath over the town, and every street lamp turned to real gold. One for every family. But before it sank, it whispered to me. The tower in the city took my mother. Who built the Money Tower? Comment below.",
  set=GR, look=LK, place=dict({"me": [0, 1, 0]}, **TOWN), turkeys=[DR("happy", hide="w26", **LEAN), DR("sad", show="w26", z_keys=[["w26", -9], ["w36", -60]])],
  do=[F("me", "shock", "w3"), P("kai", "both_arms_up", "w12", face="joy"), P("pip", "both_arms_up", "w12", face="joy"), P("mia", "both_arms_up", "w13", face="joy"),
      P("grandma", "hips", "w13", face="joy"), P("mayor", "both_arms_up", "w14", face="joy"), F("me", "joy", "w12"), F("me", "sus", "w20"), F("me", "shock", "w26")],
  fx=[dict(kind="aura", at="w3", **{"from": [0, -10]}, z=6, color=GOLD, dur=2.0, size=6.0, sfx="whoosh")] +
     [dict(kind="aura", at="w%d" % (8 + k), **{"from": [x, y]}, z=7, color=GOLD, dur=1.6, size=1.0) for k, (x, y) in enumerate(((-16, 6), (16, 6), (-24, 10), (24, 10)))],
  signs=[SIGN("$$$", pos=[0, 2, 9], show="w12", hide="w20", color="#4ade80", size=1.3), SIGN("MONEY TOWER?", pos=[0, 1, 7.5], show="w37", color="#ffd257", size=0.9)],
  life=[0, 0], sfx=[["whoosh", "w3", 0.8], ["sparkle", "w10", 0.8], ["rise", "w26", 0.7]],
  shots=[spot(0, 0, "wide", "chest", az=0, orbit=20), sh("kai", "medium", "chest", 20, "w12"), sh("me", "close", "chest", 0, "w20"),
         sh("me", "xclose", "chest", 0, "w27", handheld=True), sh("me", "medium", "chest", 0, "w37")])

json.dump(dict(cine=True, cast={"me": "criminal", "kai": "kai", "grandma": "grandma", "mayor": "mayor", "pip": "pip", "mia": "mia"},
               beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
