import json
# Standalone "The Bank That Feeds Its Monster" (2026-12-15): the bank pays $100 a bag to feed a slime in its vault.
# The criminal looks it in the eye: the slime is crying, every coin inside it has a townsperson's name - the bank's
# stolen gold. Banker locks him in, slime attacks, magic from his hand cracks the vault open, the slime sneezes the
# stolen coins back onto the town. Mystery: "Feeders wanted. Bigger bags."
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
MC, GV, GVF = "ct_magiccity", "ct_goldvault", "ct_goldvault_free"
RED, GOLD, GOO, ICE = "#ff3b2f", "#ffcf6a", "#5ef2a0", "#9ad8ff"
BANKSIGN = SIGN("BANK OF NIGHT", pos=[0, -16.4, 10.5], color="#ffd257", size=1.1)
SY = -7
BSF = dict(name="bsign", pos=[0, -16.4, 8], size=[14, 1, 6])


def SLIME(mood="sleep", y=SY, **k):
    d = {"id": "slime_" + mood, "at": [0, y, 0], "style": "bigslime:" + mood, "scale": 3.2, "z": 4.6,
         "scale_keys": [[0, 1.0], [1.2, 1.05], [2.4, 1.0], [3.6, 1.05], [4.8, 1.0], [6.0, 1.05], [7.2, 1.0], [8.4, 1.05], [9.6, 1.0]]}
    d.update(k)
    return d


SL = dict(name="sl", pos=[0, SY, 5], size=[14, 12, 10])
MOUNT = dict(name="mount", pos=[0, -26, 6], size=[30, 20, 12])
BAGS = lambda hides: [dict(prop="money_bag", pos=[2.2 + 0.9 * (i % 3), 5.5 + 0.9 * (i // 3), 0.75], **({"hide": h} if h else {})) for i, h in enumerate(hides)]

# 0 hook: the bank pays you to feed its monster
b("In this town, the bank pays you to feed its monster. One hundred dollars a bag.", set=MC, look="ct_dark",
  place={"kai": [-4, 2, 180], "mia": [4, 3, 180], "theo": [-9, 6, 120], "me": [0.5, 6.5, 180]},
  do=[W("theo", [-8, 1.5], 0.2), dict(who="kai", do="hold", item="money_bag", at=0), P("mia", "point", "w3", face="shock"), F("me", "sus", "w6")],
  signs=[BANKSIGN, SIGN("FEED THE MONSTER", pos=[0, -16.4, 8.8], show="w4", color="#4ade80", size=0.8),
         SIGN("$100 / BAG", pos=[0, -16.4, 7.3], show="w9", color="#facc15", size=0.9)],
  life=[3, 1], sfx=[["rise", 0, 0.6], ["ding", "w9", 0.7]], frames=[BSF],
  shots=[spot(0, -6, "wide", "chest", az=0, tilt=-6), prop("bsign", "wide", "w4", az=0, h="chest"), sh("me", "close", "chest", 180, "w11")])
# 1 I was broke, so I signed up
b("I was broke. So I signed up.", set=MC, look="ct_dark", place={"me": [0, 6, 180], "banker": [2, -2, 0]},
  do=[F("me", "worried", 0), W("me", [0, 0], "w2"), F("banker", "smug", 0)], signs=[BANKSIGN], life=[2, 1],
  shots=[sh("me", "close", "chest", 180, 0), sh("me", "medium", "chest", 150, "w3", follow=True)])
# 2 banker: feed it gold, never look it in the eye
b("Feed it gold. Only gold. And never... look it in the eye.", set=MC, look="ct_dark", place={"banker": [1.8, 0, 90], "me": [-1.8, 0, -90]},
  do=[T("banker", "me", "smug", "worried"), P("banker", "point", "w6", face="angry")], signs=[BANKSIGN], life=[0, 0],
  props=[dict(prop="money_bag", pos=[-1.2, 0.6, 0.75])],
  shots=[sh("banker", "close", "chest", 30, 0), sh("me", "close", "chest", -50, "w4"), sh("banker", "xclose", "chest", 25, "w6")])
# 3 the vault: a mountain of coins, a slime as big as a house
b("The vault was under the bank. A mountain of coins up to the ceiling. And in front of it, sleeping, a slime as big as a house.",
  set=GV, look="ct_dark", place={"me": [0, 9, 180]}, turkeys=[SLIME()], frames=[MOUNT, SL], props=BAGS([None] * 6),
  do=[W("me", [0, 6], 0.2), F("me", "shock", "w7"), F("me", "terror", "w16")],
  life=[0, 0], sfx=[["rise", "w5", 0.6], ["boing", "w16", 0.4]],
  shots=[spot(0, 2, "wide", "chest", az=0, tilt=-6), spot(0, 3, "wide", "high", at="w5", az=0), prop("sl", "medium", "w14", az=0, crash=True),
         sh("me", "close", "chest", 180, "w20")])
# 4 one bag, two, ten; bags come back empty, slime bigger
b("I fed it one bag. Then two. Then ten. Every bag came back empty, and the slime got bigger.", set=GV, look="ct_dark",
  place={"me": [0, 5, 180]}, frames=[SL], props=BAGS(["w0+0.4", "w3", "w5", "w5+0.4", "w6", "w6+0.4"]),
  turkeys=[SLIME(scale_keys=[[0, 1.0], ["w3", 1.06], ["w6", 1.12], ["w10", 1.2], ["w14", 1.3], ["w16", 1.3]])],
  do=[P("me", "hold_forward", 0.1, face="sus"), P("me", "hold_forward", "w3", face="worried"), F("me", "shock", "w12")],
  fx=[dict(kind="bolt", at=t, **{"from": "me"}, to=[0, SY], z_to=4, color=GOLD, dur=0.45, size=0.6, impact=False) for t in ["w0+0.3", "w3", "w5", "w6"]],
  signs=[SIGN("$100", pos=[0, 5, 8.6], show="w1", hide="w3", color="#4ade80", size=0.8), SIGN("$1000", pos=[0, 5, 8.6], show="w6", hide="w10", color="#4ade80", size=0.9)],
  life=[0, 0], sfx=[["thud", "w0+0.4", 0.5], ["thud", "w3", 0.5], ["thud", "w5", 0.5], ["thud", "w6", 0.5], ["rise", "w12", 0.6]],
  shots=[sh("me", "medium", "chest", 150, 0), prop("sl", "medium", "w6", az=0, h="chest"), sh("me", "close", "chest", 180, "w12")])
# 5 I looked it in the eye
b("Then I did the one thing I shouldn't. I looked it in the eye.", set=GV, look="ct_dark", place={"me": [0, 3, 180]}, frames=[SL],
  turkeys=[SLIME(hide="w8", scale=4.0), SLIME("eye", show="w8", scale=4.0)],
  do=[F("me", "sus", 0), W("me", [0, 0.5], "w3"), dict(who="me", do="look", nod=-15, at="w7"), F("me", "shock", "w9")],
  life=[0, 0], sfx=[["rise", "w7", 0.6], ["boing", "w9", 0.5]],
  shots=[sh("me", "close", "chest", 180, 0), sh("me", "medium", "chest", 160, "w4"), prop("sl", "medium", "w8", az=0, h="chest", crash=True)])
# 6a it was crying
b("It wasn't a monster's eye. It was crying.", set=GV, look="ct_dusk", place={"me": [0, 0.5, 180]}, frames=[SL],
  turkeys=[SLIME("eye", scale=4.0)], do=[F("me", "worried", 0), F("me", "teary", "w5")],
  fx=[dict(kind="bolt", at="w5", **{"from": [-1.5, SY + 2]}, z=7.5, to=[-1.8, SY + 3], z_to=0.4, color=ICE, dur=0.9, size=0.35, impact=False),
      dict(kind="bolt", at="w6", **{"from": [1.5, SY + 2]}, z=7.5, to=[1.8, SY + 3], z_to=0.4, color=ICE, dur=0.9, size=0.35, impact=False)],
  life=[0, 0], sfx=[["sparkle", "w5", 0.4]],
  shots=[prop("sl", "close", 0, az=0, h="chest"), sh("me", "close", "chest", 180, "w5")])
# 6b coins with names: Grandma Rosa, Theo, Mia, my mom
b("And inside its body, I saw the coins. Every one had a name on it. Grandma Rosa. Theo. Mia. My mom.", set=GV, look="ct_dusk",
  place={"me": [0, 0.5, 180]}, frames=[SL], turkeys=[SLIME("eye", scale=4.0)], do=[F("me", "sus", 0), F("me", "shock", "w14"), F("me", "teary", "w19")],
  signs=[SIGN("ROSA", pos=[-2.5, SY + 3, 6], show="w14", color=GOLD, size=0.6), SIGN("THEO", pos=[2.5, SY + 3, 7], show="w16", color=GOLD, size=0.6),
         SIGN("MIA", pos=[-1, SY + 3, 8.5], show="w17", color=GOLD, size=0.6), SIGN("MOM", pos=[1.2, SY + 3, 5], show="w19", color=RED, size=0.8)],
  life=[0, 0], sfx=[["sparkle", "w14", 0.4], ["sparkle", "w16", 0.4], ["sparkle", "w17", 0.4], ["thud", "w19", 0.6]],
  shots=[prop("sl", "medium", 0, az=0, h="chest", orbit=10), prop("sl", "close", "w4", az=-25, h="chest"), prop("sl", "close", "w9", az=15, h="chest"),
         prop("sl", "medium", "w14", az=-8, h="chest"), sh("me", "close", "chest", 180, "w19")])
# 7 me: this isn't the bank's gold, it's ours
b("This isn't the bank's gold. It's ours.", set=GV, look="ct_dark", place={"me": [0, 0.5, 0]}, frames=[SL], turkeys=[SLIME("eye", scale=4.0)],
  do=[F("me", "angry", 0), P("me", "flex_r", "w4", face="angry")], life=[0, 0],
  shots=[sh("me", "close", "chest", 0, 0, handheld=True), sh("me", "medium", "chest", 30, "w4")])
# 8 door slammed, banker laughed: feed it or be the food
b("Behind me, the vault door slammed. The banker laughed. Feed it, or be the food.", set=GV, look="ct_dark",
  place={"me": [0, 0.5, 0], "banker": [0, 12, 180]}, frames=[SL], turkeys=[SLIME("eye", scale=4.0)],
  do=[F("me", "shock", 0.3), F("banker", "smug", 0), P("banker", "hips", "w6", face="joy"), dict(who="banker", do="hide", at="w9"), F("me", "terror", "w9")],
  signs=[SIGN("FEED IT OR BE THE FOOD", pos=[0, 9, 9], show="w10", color=RED, size=0.7)],
  life=[0, 0], sfx=[["thud", 0.2, 1.0], ["boing", "w6", 0.4], ["thud", "w9", 0.9]],
  shots=[sh("me", "close", "chest", 0, 0, shake=[0.2, 0.7]), sh("banker", "medium", "chest", 150, "w5"), sh("me", "close", "chest", 0, "w10")])
# 9 the slime woke up angry, rolled like a wave
b("The slime woke up angry. It rolled toward me like a wave.", set=GV, look="ct_dark", place={"me": [0, 0.5, 180]}, frames=[SL],
  turkeys=[SLIME("eye", scale=4.0, hide="w2"), SLIME("angry", scale=4.0, show="w2", y_keys=[[0, SY], ["w6", SY], ["w11", SY + 3.5]], hover=0.4)],
  do=[F("me", "shock", 0), F("me", "terror", "w3"), dict(who="me", do="backwards", dist=2.5, at="w6")],
  life=[0, 0], sfx=[["rise", "w2", 0.8], ["thud", "w6", 0.7]],
  shots=[prop("sl", "medium", 0, az=0, h="chest", crash=True), sh("me", "close", "chest", 180, "w3"), spot(0, -1, "wide", "chest", at="w6", az=0, shake=["w6", "w11"])])
# 10 me: I'm not feeding you, I'm getting you out
b("I'm not feeding you. I'm getting you out!", set=GV, look="ct_dark", place={"me": [0, 3, 180]}, frames=[SL],
  turkeys=[SLIME("angry", scale=4.0, y=SY + 3.5)],
  do=[F("me", "angry", 0), P("me", "hold_forward", "w4", face="angry", keep=True)],
  fx=[dict(kind="aura", at="w4", **{"from": "me"}, color=RED, dur=1.4, size=1.0, sfx="whoosh")], life=[0, 0],
  shots=[sh("me", "close", "chest", 180, 0), sh("me", "medium", "chest", 150, "w4")])
# 11 magic from the palm cracks the wall to the sky
b("I put my hand on the vault wall, and the magic burned out of my palm. The wall cracked open, all the way to the sky.", set=GV, look="ct_dark",
  place={"me": [0, 3, 180]}, frames=[SL, MOUNT], turkeys=[SLIME("angry", scale=4.0, hide="w14"), SLIME("eye", scale=4.0, show="w14")],
  do=[F("me", "angry", 0), P("me", "hold_forward", "w3", face="angry", keep=True), F("me", "joy", "w16")],
  fx=[dict(kind="aura", at="w3", **{"from": "me"}, color=RED, dur=2.0, size=1.2),
      dict(kind="bolt", at="w8", **{"from": "me"}, to=[6, -24], z_to=16, color=RED, dur=0.8, size=1.6),
      dict(kind="bolt", at="w12", **{"from": [6, -24]}, z=16, to=[4, -28], z_to=45, color=GOLD, dur=1.2, size=1.8),
      dict(kind="aura", at="w14", **{"from": [5, -26]}, z=22, color="#ffffff", dur=1.2, size=3.0, sfx="whoosh")],
  life=[0, 0], sfx=[["rise", "w3", 0.8], ["thud", "w12", 1.0], ["sparkle", "w16", 0.7]],
  shots=[sh("me", "close", "chest", 180, 0), sh("me", "medium", "chest", 150, "w6", fx=True), spot(0, 2, "wide", "chest", at="w11", az=0, tilt=-8, shake=["w12", "w15"]),
         sh("me", "close", "chest", 180, "w16")])
# 12a the slime bounced out into the street; it sneezed
b("The slime bounced out into the street. And it sneezed.", set=MC, look="ct_dusk",
  place={"me": [-3, 5, 160], "kai": [5, 4, -150], "mia": [9.5, 7, -140], "grandma": [-8, 6, 150], "theo": [2, 8, 180]},
  turkeys=[SLIME("eye", y=-8, z_keys=[[0, 9], ["w2", 4.6], ["w3", 7], ["w4", 4.6]], scale_keys=[[0, 1.0], ["w6", 1.0], ["w7", 1.25], ["w8", 0.95], ["w10", 1.0]])],
  frames=[dict(name="sl2", pos=[0, -8, 5], size=[14, 12, 10])],
  do=[F("me", "joy", 0), F("kai", "shock", 0), F("mia", "shock", 0), F("grandma", "shock", 0), F("theo", "shock", 0), P("theo", "hands_on_head", "w7", face="shock")],
  signs=[BANKSIGN], life=[2, 1], sfx=[["boing", "w2", 0.7], ["boing", "w4", 0.6], ["thud", "w7", 0.9]],
  shots=[prop("sl2", "wide", 0, az=0, h="ground", tilt=-8), prop("sl2", "medium", "w6", az=10, h="chest", crash=True)])
# 12b every stolen coin rained into the hands of its owners
b("Every stolen coin rained down on the town. Right into the hands of its owners.", set=MC, look="ct_dusk",
  place={"me": [-3, 5, 160], "kai": [5, 4, -150], "mia": [9.5, 7, -140], "grandma": [-8, 6, 150], "theo": [2, 8, 180]},
  turkeys=[SLIME("eye", y=-8)], frames=[dict(name="sl2", pos=[0, -8, 5], size=[14, 12, 10])],
  props=[dict(prop="gold_coin", pos=[x, y, 0.1]) for x, y in [(-5, 3), (-1, 7), (3, 2), (6, 8), (-7, 9), (1, 4), (9, 3), (-3, 1), (4, 10)]],
  do=[P("grandma", "both_arms_up", "w3", face="joy"), P("kai", "both_arms_up", "w4", face="joy"), dict(who="mia", do="hold", item="gold_coin", at="w9"),
      F("mia", "joy", "w9"), dict(who="theo", do="hold", item="gold_coin", at="w10"), F("theo", "joy", "w10"), F("me", "joy", 0)],
  fx=[dict(kind="bolt", at=t, **{"from": [0, -8]}, z=9, to=list(to), z_to=0.3, color=GOLD, dur=1.0, size=0.6, impact=False)
      for t, to in [(0.2, (-8, 6)), (0.6, (5, 4)), (1.0, (8, 6)), (1.4, (2, 8)), (1.8, (-3, 5)), (2.2, (-5, 3)), (2.6, (6, 8))]],
  signs=[SIGN("+$$$", over="grandma", show="w3", color="#4ade80", size=0.8), SIGN("+$$$", over="mia", show="w9", color="#4ade80", size=0.8)],
  life=[3, 1], sfx=[["sparkle", 0.2, 0.9], ["ding", "w3", 0.6], ["ding", "w9", 0.6]],
  shots=[spot(0, 2, "wide", "high", az=0, orbit=12), sh("grandma", "close", "chest", 150, "w3"), sh("mia", "close", "chest", -140, "w9")])
# 13 the bank still paid me $100; candy for the slime
b("The bank still paid me one hundred dollars. I spent it on a bag of candy. For the slime.", set=MC, look="ct_dusk",
  place={"me": [0, 6, 180]}, turkeys=[SLIME("eye", y=-8)], frames=[dict(name="sl2", pos=[0, -8, 5], size=[14, 12, 10])],
  do=[dict(who="me", do="hold", item="money_bag", at=0, until="w12"), F("me", "smug", 0), F("me", "joy", "w9"), P("me", "hold_forward", "w12", face="joy")],
  fx=[dict(kind="bolt", at="w13", **{"from": "me"}, to=[0, -8], z_to=5, color="#ff7ad9", dur=0.6, size=0.5, impact=False),
      dict(kind="sparkle", at="w14", **{"from": [0, -8]}, z=7, color="#ff7ad9", dur=1.2, size=1.4)],
  signs=[SIGN("$100", pos=[0, 6, 8.6], show="w2", hide="w7", color="#4ade80", size=0.8), SIGN("CANDY", pos=[0, 6, 8.6], show="w9", hide="w13", color="#ff7ad9", size=0.8)],
  life=[1, 1], sfx=[["ding", "w2", 0.6], ["sparkle", "w14", 0.8], ["boing", "w15", 0.5]],
  shots=[sh("me", "close", "chest", 180, 0), sh("me", "medium", "chest", 150, "w9"), prop("sl2", "medium", "w13", az=0, h="chest")])
# 14 that night: feeders wanted, bigger bags
b("But that night, the bank put up a new sign. Feeders wanted. Bigger bags. Who is the bank feeding now? Comment below.", set=MC, look="ct_dark",
  place={"me": [0, 6, 180], "banker": [3, -12, 0]},
  do=[F("me", "sus", 0), F("me", "shock", "w9"), F("banker", "smug", 0), P("banker", "arms_crossed", "w11", face="smug"), F("me", "angry", "w14")],
  signs=[BANKSIGN, SIGN("FEEDERS WANTED", pos=[0, -16.4, 8.8], show="w8", color=RED, size=0.8), SIGN("BIGGER BAGS", pos=[0, -16.4, 7.3], show="w10", color=RED, size=0.8)],
  life=[1, 1], sfx=[["thud", "w8", 0.6], ["rise", "w10", 0.8]], frames=[BSF],
  shots=[sh("me", "close", "chest", 180, 0), prop("bsign", "wide", "w7", az=0, h="chest"), sh("banker", "close", "chest", 0, "w11"), sh("me", "close", "chest", 180, "w14")])

json.dump(dict(cine=True, cast={"me": "criminal", "banker": "mayor", "kai": "kai", "mia": "mia", "theo": "theo", "grandma": "grandma"}, beats=B),
          open("plan.json", "w"), indent=1)
print(len(B), "beats")
