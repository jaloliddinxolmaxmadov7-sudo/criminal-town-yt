import json
# Standalone "The Market of Lost Things" (2026-12-15): in this town everything you lose falls UP into a market in the
# sky. A mountain of lost things for sale. I climb up for Grandma's gold watch; the Keeper (a stone giant who smells
# what you lost) wants $1000 or "something you'll never get back"; people pay with their laugh, their best memory.
# Half the mountain is stolen - by the Keeper. I pull a thread on his coat: everything rains back down to its owners.
# Mystery: the watch now has MY name on it, with tomorrow's date.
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
MC, NM = "ct_magiccity", "ct_nightmarket"
GOLD, RED, CYAN, PINK = "#ffcf6a", "#ff3b2f", "#5ad0ff", "#ff7ad9"
KX, KY, KS = -3, -14, 2.4
KEEP = lambda mood="", **k: dict({"id": "keep" + mood.replace(":", "_"), "at": [KX, KY, 0], "style": "gatekeeper" + mood, "scale": KS, "z": 0.0, "hover": 0.1}, **k)
KFR = dict(name="kfr", pos=[KX, KY, 7], size=[10, 6, 15])
KHEAD = dict(name="khead", pos=[KX, KY + 1.5, 11], size=[6, 5, 6])
PILE_AT = (-11, 2)
PILE = [dict(prop=p, pos=[PILE_AT[0] + dx, PILE_AT[1] + dy, dz]) for p, dx, dy, dz in [
    ("gold_pile", 0, 0, 0), ("money_bag", -1.6, 0.8, 0.75), ("money_bag", 1.5, -0.6, 0.75), ("shoes_pair", 2.2, 1.2, 0.1), ("soccer_ball", -2.4, -0.8, 0.5),
    ("skateboard", 0.8, 2.0, 0.1), ("remote", -0.6, 1.8, 0.1), ("controller", 2.6, -1.4, 0.1), ("mug", -2.8, 1.6, 0.1), ("homework", 1.2, 2.8, 0.05),
    ("map_paper", -1.4, 2.6, 0.05), ("tiny_clock", 0.2, -1.8, 0.0)]]
PFR = dict(name="pile", pos=[PILE_AT[0], PILE_AT[1], 2], size=[8, 6, 4])
UP = lambda t, x, y, c=GOLD: dict(kind="bolt", at=t, **{"from": [x, y]}, z=0.5, to=[x, y], z_to=40, color=c, dur=1.2, size=0.5, impact=False)
DOWN = lambda t, x, y, c=GOLD: dict(kind="bolt", at=t, **{"from": [KX, KY + 2]}, z=9, to=[x, y], z_to=0.3, color=c, dur=1.0, size=0.5, impact=False)

# 0 hook: everything you lose falls up into a market in the sky
b("In this town, everything you lose falls up. Into a market in the sky.", set=MC, look="ct_dusk",
  place={"mia": [-3, 3, 30], "theo": [3, 4, -30], "me": [0, 8, 180]},
  props=[dict(prop="soccer_ball", pos=[-2.4, 3.4, 0.5], hide="w1"), dict(prop="remote", pos=[2.4, 4.2, 0.1], hide="w3")],
  do=[F("mia", "shock", 0), dict(who="mia", do="look", nod=40, at=0.3), F("theo", "shock", "w3"), P("theo", "point", "w4", face="shock"), F("me", "sus", "w6")],
  fx=[UP(0, -2.4, 3.4, "#ffffff"), UP("w3", 2.4, 4.2, CYAN), UP("w5", -6, 0), UP("w7", 6, 1, PINK)],
  life=[3, 1], sfx=[["whoosh", 0, 0.7], ["whoosh", "w3", 0.6], ["rise", "w7", 0.6]],
  shots=[spot(0, 3, "medium", "chest", az=0, tilt=6), spot(0, 2, "wide", "high", at="w5", az=0, tilt=16), sh("me", "close", "chest", 180, "w9")])
# 1 lost keys, phones, dogs, money - a mountain for sale
b("Lost keys. Lost phones. Lost dogs. Even lost money. All of it piled into a mountain, waiting to be sold back.", set=NM, look="ct_dark",
  place={"kai": [-6, 5, -150]}, props=PILE, frames=[PFR],
  do=[F("kai", "shock", 0), P("kai", "point", "w6", face="shock")],
  signs=[SIGN("KEYS", pos=[-12.5, 2.5, 5], show="w1", color=GOLD, size=0.5), SIGN("PHONES", pos=[-9.5, 2, 5.6], show="w3", color=CYAN, size=0.5),
         SIGN("DOGS", pos=[-11.5, 1.5, 6.4], show="w5", color=PINK, size=0.5), SIGN("$$$", pos=[-10, 2.5, 7.2], show="w7", color="#4ade80", size=0.7),
         SIGN("FOR SALE", pos=[-11, 2, 8.4], show="w13", color=RED, size=0.8)],
  life=[3, 1], sfx=[["ding", "w1", 0.4], ["ding", "w3", 0.4], ["ding", "w5", 0.4], ["ding", "w7", 0.5], ["thud", "w13", 0.6]],
  shots=[prop("pile", "medium", 0, az=0, h="chest"), prop("pile", "wide", "w8", az=20, h="ground", orbit=12), sh("kai", "close", "chest", -150, "w13")])
# 2 I lost Grandma's gold watch
b("I lost something too. My grandma's gold watch. The last thing she ever gave me.", set=MC, look="ct_dark", place={"me": [0, 4, 0]},
  do=[F("me", "sad", 0), dict(who="me", do="look", nod=-25, at="w4"), F("me", "teary", "w10")],
  signs=[SIGN("GRANDMA'S WATCH", over="me", show="w5", hide="w10", color=GOLD, size=0.55)], life=[1, 1],
  shots=[sh("me", "medium", "chest", 0, 0), sh("me", "close", "chest", 10, "w5"), sh("me", "xclose", "chest", 0, "w10")])
# 3 I climbed the ladder of lanterns to the clouds
b("So I climbed the ladder of lanterns. All the way up to the clouds.", set=NM, look="ct_dark", place={"me": [6, 8, 180]},
  do=[dict(who="me", do="fly", to=[2, 4], height=6, at=0, until="w8", land=True), F("me", "angry", 0), F("me", "shock", "w9")],
  fx=[dict(kind="sparkle", at="w8", **{"from": [2, 4]}, z=1, color=GOLD, dur=0.8, size=1.2)],
  life=[2, 1], sfx=[["whoosh", 0, 0.6], ["thud", "w8", 0.6]],
  shots=[sh("me", "wide", "chest", 180, 0, follow=True), spot(0, -4, "wide", "chest", at="w8", az=0)])
# 4 the stone giant, the Keeper of Lost Things; he smells what you lost
b("The market was run by a stone giant. The Keeper of Lost Things. He could smell what you lost.", set=NM, look="ct_dark",
  place={"me": [2, 4, 180]}, turkeys=[KEEP(pitch_keys=[[0, 0], ["w13", -10], ["w15", 0], ["w17", -10]])], frames=[KFR, KHEAD],
  do=[F("me", "shock", 0.5), dict(who="me", do="backwards", dist=1.2, at="w4"), F("me", "terror", "w14")],
  signs=[SIGN("LOST THINGS", pos=[KX, -9, 7.5], show="w8", color=GOLD, size=0.7)],
  life=[2, 1], sfx=[["thud", 0, 0.8], ["rise", "w13", 0.6]],
  shots=[prop("kfr", "wide", 0, az=0, h="ground", tilt=-10), prop("khead", "medium", "w8", az=0, h="chest"), sh("me", "close", "chest", 180, "w14")])
# 5 Keeper: a gold watch from a grandmother; one thousand dollars
b("A gold watch. From a grandmother. That costs... one thousand dollars.", set=NM, look="ct_dark", place={"me": [2, 3, 180]},
  turkeys=[KEEP(pitch_keys=[[0, -10], ["w2", 0], ["w6", -6]])], frames=[KHEAD],
  do=[F("me", "worried", 0), F("me", "shock", "w6")],
  signs=[SIGN("$1000", pos=[KX, -11, 15.5], show="w6", color="#4ade80", size=1.2)], life=[2, 1], sfx=[["ding", "w6", 0.7]],
  shots=[prop("khead", "medium", 0, az=0, h="chest"), prop("khead", "medium", "w3", az=-15, h="chest"), sh("me", "close", "chest", 180, "w6")])
# 6 me: I don't have a thousand dollars
b("I don't have a thousand dollars!", set=NM, look="ct_dark", place={"me": [2, 3, 180]}, turkeys=[KEEP()],
  do=[T("me", None, "angry"), dict(who="me", do="look", nod=20, at=0.1), P("me", "shrug", "w3", face="angry")], life=[2, 1],
  shots=[sh("me", "close", "chest", 180, 0)])
# 7 Keeper: pay with something you'll never get back
b("Then pay with something you'll never get back.", set=NM, look="ct_dark", place={"me": [2, 3, 180]},
  turkeys=[KEEP(hide="w3"), KEEP(":reach", show="w3")], frames=[KHEAD, KFR],
  do=[F("me", "terror", "w4"), dict(who="me", do="backwards", dist=1.5, at="w4")], life=[2, 1], sfx=[["thud", "w3", 0.6]],
  shots=[prop("khead", "medium", 0, az=0, h="chest"), prop("kfr", "medium", "w3", az=0, h="chest", crash=True)])
# 8 people pay with strange things: a girl's laugh, an old man's best memory
b("Everyone around me was paying with strange things. A girl gave away her laugh. An old man gave away his best memory.", set=NM, look="ct_dark",
  place={"me": [-1, 5, 180], "mia": [4, 1, 160], "grandpa": [8, 2, 150]}, turkeys=[KEEP()], frames=[KFR],
  do=[F("mia", "joy", 0), F("mia", "sad", "w9"), F("grandpa", "happy", 0), F("grandpa", "dizzy", "w17"), F("me", "shock", "w10")],
  fx=[dict(kind="bolt", at="w8", **{"from": "mia"}, to=[KX, KY], z_to=14, color=PINK, dur=1.0, size=0.6, impact=False),
      dict(kind="bolt", at="w15", **{"from": "grandpa"}, to=[KX, KY], z_to=14, color=CYAN, dur=1.0, size=0.6, impact=False)],
  signs=[SIGN("HA HA", over="mia", show="w6", hide="w9", color=PINK, size=0.6), SIGN("MEMORY", over="grandpa", show="w14", hide="w17", color=CYAN, size=0.55)],
  life=[3, 1], sfx=[["sparkle", "w8", 0.6], ["sparkle", "w15", 0.6]],
  shots=[spot(3, 2, "wide", "chest", az=0), sh("mia", "close", "chest", 160, "w5"), sh("grandpa", "close", "chest", 150, "w13"), sh("me", "close", "chest", 180, "w18")])
# 9 half the mountain was stolen - by the Keeper; pockets full of yesterday
b("Then I looked closer at the mountain. Half of it wasn't lost. It was stolen. By the Keeper himself. His pockets were full of things people still had yesterday.",
  set=NM, look="ct_dark", place={"me": [-6.5, 5, -150]}, props=PILE, turkeys=[KEEP()], frames=[PFR, KFR],
  do=[F("me", "sus", 0), dict(who="me", do="look", nod=-30, at="w3"), F("me", "shock", "w9"), dict(who="me", do="turn", yaw=170, at="w13"), F("me", "angry", "w17")],
  signs=[SIGN("STOLEN", pos=[-11, 2, 7.5], show="w9", color=RED, size=0.8)],
  life=[2, 1], sfx=[["thud", "w9", 0.6], ["rise", "w17", 0.6]],
  shots=[prop("pile", "medium", 0, az=20, h="chest"), sh("me", "close", "chest", -150, "w8"), prop("kfr", "medium", "w14", az=0, h="chest"), sh("me", "close", "chest", 200, "w21")])
# 10 me: you're a thief, and I know thieves
b("You're not a shopkeeper. You're a thief. And I know thieves.", set=NM, look="ct_dark", place={"me": [0, 1, 180]}, turkeys=[KEEP()],
  do=[T("me", None, "smug"), dict(who="me", do="look", nod=25, at=0.1), P("me", "point", "w5", face="smug")], life=[2, 1],
  shots=[sh("me", "close", "chest", 180, 0), sh("me", "medium", "chest", 160, "w5")])
# 11a I pulled one thread; everything he stole came pouring out
b("I pulled one thread on his coat. And everything he stole came pouring out.", set=NM, look="ct_dark", place={"me": [-1, -5, 180]},
  turkeys=[KEEP(":wide", pitch_keys=[[0, 0], ["w6", -6]])], frames=[KFR],
  do=[P("me", "hold_forward", 0.1, face="angry", keep=True), dict(who="me", do="backwards", dist=2, at="w5"), F("me", "joy", "w8")],
  fx=[dict(kind="aura", at=0.2, **{"from": "me"}, color=RED, dur=1.0, size=0.8, sfx="whoosh"),
      dict(kind="bolt", at=0.3, **{"from": "me"}, to=[KX, KY + 1], z_to=6, color=RED, dur=0.6, size=0.3, impact=False)]
     + [DOWN(t, x, y, c) for t, x, y, c in [("w5", -6, 2, GOLD), ("w6", 3, 1, CYAN), ("w7", -1, 4, PINK), ("w8", 6, 3, GOLD), ("w9", -9, 1, "#ffffff")]],
  life=[2, 1], sfx=[["thud", 0.3, 0.6], ["rise", "w5", 0.9], ["ding", "w6", 0.4], ["ding", "w8", 0.4]],
  shots=[sh("me", "medium", "chest", 160, 0), prop("kfr", "wide", "w5", az=0, h="ground", shake=["w5", "w8"])])
# 11b raining down onto the town, back to their owners
b("Thousands of things, raining down onto the town below. Right back to their owners.", set=MC, look="ct_dusk",
  place={"mia": [-3, 3, 30], "theo": [3, 4, -30], "grandma": [-8.5, 7, 40], "kai": [7, 5, -40]},
  do=[dict(who="mia", do="hold", item="soccer_ball", at="w4"), F("mia", "joy", "w4"), dict(who="theo", do="hold", item="remote", at="w5"), F("theo", "joy", "w5"),
      P("grandma", "both_arms_up", "w7", face="joy"), P("kai", "both_arms_up", "w8", face="joy")],
  fx=[dict(kind="bolt", at=t, **{"from": [x, y]}, z=40, to=[x, y], z_to=1.5, color=c, dur=1.0, size=0.5, impact=False)
      for t, x, y, c in [(0.2, -3, 3, "#ffffff"), (0.5, 3, 4, CYAN), (0.8, -8.5, 7, GOLD), (1.1, 7, 5, PINK), (1.4, 0, 1, GOLD), (1.7, -10, 2, CYAN)]],
  life=[3, 1], sfx=[["sparkle", 0.2, 0.8], ["ding", "w4", 0.5], ["ding", "w5", 0.5]],
  shots=[spot(0, 3, "wide", "high", az=0), sh("mia", "close", "chest", 30, "w4"), spot(0, 3, "wide", "chest", at="w7", az=0, orbit=12)])
# 12 the Keeper's eyes turned red; the market watched; he sat down and cried stones
b("The Keeper's eyes turned red. But the whole market was watching him now. He sat down. And he cried stones.", set=NM, look="ct_dark",
  place={"me": [-1, 1, 180], "mia": [4, 3, 170], "grandpa": [8, 4, 160], "kai": [-6, 4, -170]},
  turkeys=[KEEP(hide="w0+0.3"), KEEP(":red", show="w0+0.3", hide="w13", pitch_keys=[[0, 0], ["w5", 6]]),
           KEEP(":red", show="w13", z_keys=[["w13", 0], ["w15", -5]], pitch_keys=[["w13", 6], ["w16", 18]])], frames=[KHEAD, KFR],
  do=[F("me", "terror", 0.3), F("mia", "angry", "w6"), F("grandpa", "angry", "w7"), F("kai", "angry", "w8"), F("me", "sad", "w17")],
  fx=[dict(kind="bolt", at="w17", **{"from": [KX - 1, KY + 2]}, z=10, to=[KX - 1.5, KY + 4], z_to=0.4, color="#9ca3af", dur=0.8, size=0.6, impact=False),
      dict(kind="bolt", at="w18", **{"from": [KX + 1, KY + 2]}, z=10, to=[KX + 1.5, KY + 4], z_to=0.4, color="#9ca3af", dur=0.8, size=0.6, impact=False)],
  life=[0, 0], sfx=[["rise", 0.3, 0.8], ["thud", "w14", 0.8], ["thud", "w17", 0.4], ["thud", "w18", 0.4]],
  shots=[prop("khead", "medium", 0, az=0, h="chest"), spot(2, 2, "wide", "chest", at="w5", az=0), prop("kfr", "medium", "w13", az=0, h="chest"), sh("me", "close", "chest", 180, "w17")])
# 13 in the pile, Grandma's watch, still ticking
b("And in the pile, I found it. Grandma's watch. Still ticking.", set=NM, look="ct_dusk", place={"me": [-7, 5, -150]}, props=PILE, frames=[PFR],
  do=[dict(who="me", do="look", nod=-30, at=0), dict(who="me", do="hold", item="gold_coin", at="w6"), F("me", "teary", "w6"), F("me", "joy", "w9")],
  fx=[dict(kind="aura", at="w6", **{"from": "me"}, color=GOLD, dur=1.6, size=0.8, sfx="sparkle")],
  signs=[SIGN("tick", over="me", show="w9", color=GOLD, size=0.6)], life=[2, 1], sfx=[["tick", "w9", 0.8], ["tick", "w10", 0.8]],
  shots=[prop("pile", "medium", 0, az=20, h="chest"), sh("me", "close", "chest", -150, "w6"), sh("me", "xclose", "chest", -150, "w9")])
# 14 a new name on the back: mine, with tomorrow's date
b("But on the back, there was a new name. Not hers. Mine. With tomorrow's date. Who is going to lose me tomorrow? Comment below.", set=NM, look="ct_dark",
  place={"me": [-7, 5, -150]},
  do=[dict(who="me", do="hold", item="gold_coin", at=0), P("me", "hold_forward", 0.2, face="sus", keep=True), F("me", "shock", "w9"), F("me", "terror", "w13")],
  signs=[SIGN("MY NAME", over="me", show="w9", hide="w12", color=RED, size=0.6), SIGN("TOMORROW", over="me", show="w12", color=RED, size=0.6)],
  life=[1, 1], sfx=[["rise", "w9", 0.8], ["thud", "w12", 0.7]],
  shots=[sh("me", "close", "chest", -150, 0), sh("me", "xclose", "chest", -150, "w9", handheld=True), spot(-7, 5, "wide", "high", at="w15", az=-150, orbit=12)])

json.dump(dict(cine=True, cast={"me": "criminal", "mia": "mia", "theo": "theo", "kai": "kai", "grandma": "grandma", "grandpa": "principal"}, beats=B),
          open("plan.json", "w"), indent=1)
print(len(B), "beats")
