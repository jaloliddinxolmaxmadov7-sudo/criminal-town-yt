import json
# THE MONEY TOWER ep2 (2026-12-14): floor 2 = hall of mirrors + a mountain of crystals. Quest: "take one crystal,
# but first beat yourself". The criminal's reflection steps out (red eyes) and copies every move; he wins by saying
# the one thing it can't copy ("I'm scared"). $500. Then every crystal shows Skye, crying, trapped on floor 3.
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
F3, F3O = "ct_tower_f3", "ct_tower_f3_open"
RED, ICE, GOLD, CASH = "#ff3b2f", "#9ad8ff", "#ffcf6a", "#5fb36a"
SAFE = lambda mood="angry", **k: dict({"id": "safe_" + mood, "at": [0, -12, 0], "style": "safemonster:" + mood, "scale": 2.2, "z": 2.5, "hover": 0.2,
                                      "scale_keys": [[0, 1.0], [1.0, 1.04], [2.0, 1.0], [3.0, 1.04], [4.0, 1.0], [5.0, 1.04], [6.0, 1.0], [7.0, 1.04], [8.0, 1.0]]}, **k)
SAFEF = dict(name="safef", pos=[0, -9, 5.0], size=[12, 4, 13])
QSIGN = dict(name="qsign", pos=[0, -28.6, 15.5], size=[16, 1, 7])
FLOOR3 = SIGN("FLOOR 3", pos=[0, -28.6, 15], color="#ffd257", size=1.1)
ME = {"me": [0, 4, 180]}

# 0 floor three: a bank, cash to the ceiling, a giant breathing safe; Skye knocking inside
b("Floor three looked like a bank. Stacks of cash up to the ceiling. And in the middle, a giant safe. Breathing. Skye was locked inside it. I could hear her knocking.",
  set=F3, look="ct_dark", place={"me": [0, 12, 180]}, turkeys=[SAFE()], frames=[SAFEF],
  do=[W("me", [0, 5], 0.1), F("me", "shock", "w6"), F("me", "sus", "w14"), F("me", "worried", "w22")],
  signs=[FLOOR3, SIGN("KNOCK", pos=[0, -7.5, 9], show="w26", hide="w29", color="#ffffff", size=0.6)],
  life=[0, 0], sfx=[["sparkle", "w6", 0.6], ["boing", "w14", 0.4], ["thud", "w26", 0.6], ["thud", "w27", 0.6]],
  shots=[spot(0, 0, "wide", "chest", az=0), spot(-22, -14, "medium", "chest", at="w6", az=0), prop("safef", "medium", "w12", az=0, h="chest", crash=True),
         sh("me", "close", "chest", 180, "w18"), prop("safef", "medium", "w24", az=0, h="chest", shake=["w26", "w29"])])
# 1 Skye inside: get me out, it eats money
b("Get me out! It eats money! And anyone who touches it!", set=F3, look="ct_dark", place=dict(ME), turkeys=[SAFE()], frames=[SAFEF],
  do=[F("me", "terror", 0), P("me", "hands_on_head", "w4", face="terror")],
  signs=[SIGN("HELP!", pos=[0, -7.5, 9.5], show=0, color="#ef4444", size=0.8)], life=[0, 0], sfx=[["thud", 0, 0.6], ["thud", 0.5, 0.6]],
  shots=[prop("safef", "medium", 0, az=0, h="chest", handheld=True), sh("me", "close", "chest", 180, "w4")])
# 2 the tower voice: feed the vault and it opens, one thousand dollars
b("Floor three. Feed the vault, and it opens. One thousand dollars.", set=F3, look="ct_dark", place=dict(ME), turkeys=[SAFE()], frames=[QSIGN],
  do=[F("me", "sus", 0), dict(who="me", do="look", nod=-20, at=0.2), F("me", "shock", "w8")],
  signs=[FLOOR3, SIGN("FEED THE VAULT", pos=[0, -28.6, 17.6], show="w2", color="#4ade80", size=0.9), SIGN("$1000", pos=[0, -28.6, 19.4], show="w8", color="#facc15", size=1.1)],
  life=[0, 0], sfx=[["thud", 0, 0.5], ["ding", "w8", 0.6]],
  shots=[prop("qsign", "medium", 0, az=0, h="chest"), sh("me", "close", "chest", 180, "w5")])
# 3 six hundred dollars; the safe opens like a mouth; coin teeth
b("I had exactly six hundred dollars. Everything I won on floors one and two. The safe opened its door like a mouth. Teeth made of coins.",
  set=F3, look="ct_dark", place=dict(ME), turkeys=[SAFE(hide="w15"), SAFE("open", show="w15")], frames=[SAFEF],
  do=[dict(who="me", do="hold", item="money_bag", at=0), F("me", "sus", 0), F("me", "terror", "w16")],
  signs=[SIGN("$600", pos=[0, 4, 8.6], show="w3", hide="w14", color="#4ade80", size=1.0)], life=[0, 0], sfx=[["ding", "w3", 0.5], ["rise", "w15", 0.8]],
  shots=[sh("me", "medium", "chest", 180, 0), sh("me", "close", "chest", 170, "w7"), prop("safef", "medium", "w14", az=0, h="chest", crash=True), sh("me", "close", "chest", 180, "w22")])
# 4 me: six hundred, that's all I've got
b("Six hundred. That's all I've got.", set=F3, look="ct_dark", place={"me": [0, 1, 180]}, turkeys=[SAFE("open")], frames=[SAFEF],
  do=[dict(who="me", do="hold", item="money_bag", at=0), P("me", "hold_forward", 0.2, face="worried", keep=True)], life=[0, 0],
  shots=[sh("me", "close", "chest", 180, 0), prop("safef", "medium", "w3", az=0, h="chest")])
# 5a it ate it in one bite; wanted more; the dial spun like an angry eye
b("It ate it in one bite. And it wanted more. The dial on its face spun like an angry eye.", set=F3, look="ct_dark", place={"me": [0, 1, 180]},
  turkeys=[SAFE("open", hide="w2"), SAFE(show="w2", hide="w9", pitch_keys=[[0, 0], ["w1", -14], ["w3", 4]]), SAFE("open", show="w9", hover=0.6)], frames=[SAFEF],
  do=[dict(who="me", do="hold", item="money_bag", at=0, until="w1"), F("me", "shock", "w2"), dict(who="me", do="backwards", dist=2, at="w9"), F("me", "terror", "w9")],
  fx=[dict(kind="bolt", at=0.2, **{"from": "me"}, to=[0, -9], z_to=5, color=CASH, dur=0.5, size=0.7, impact=False)],
  signs=[SIGN("MORE", pos=[0, -7.5, 12], show="w8", color="#ef4444", size=1.0)], life=[0, 0], sfx=[["thud", "w1", 0.9], ["boing", "w3", 0.4], ["rise", "w12", 0.7]],
  shots=[prop("safef", "medium", 0, az=0, h="chest", shake=[0.3, 0.8]), sh("me", "close", "chest", 180, "w5"), prop("safef", "close", "w12", az=0, h="chest", dutch=True)])
# 5b I gave it something better than money: a mirror shard; it saw its own face, how hungry it was
b("So I gave it something better than money. A mirror shard from floor two. The safe saw its own face. And for the first time in a hundred years, it saw how hungry it was.",
  set=F3, look="ct_dark", place={"me": [0, 3, 180]}, turkeys=[SAFE("open", hide="w18"), SAFE(show="w18")], frames=[SAFEF],
  do=[F("me", "sus", 0), P("me", "hold_forward", "w7", face="sus", keep=True), F("me", "worried", "w18")],
  fx=[dict(kind="aura", at="w7", **{"from": "me"}, color=ICE, dur=2.4, size=0.8), dict(kind="aura", at="w15", **{"from": [0, -9]}, z=7, color=ICE, dur=1.4, size=1.6, sfx="whoosh")],
  life=[0, 0], sfx=[["sparkle", "w7", 0.7], ["rise", "w15", 0.6]],
  shots=[sh("me", "close", "chest", 180, 0), sh("me", "medium", "chest", 160, "w7"), prop("safef", "medium", "w15", az=0, h="chest", orbit=-12), prop("safef", "close", "w26", az=0, h="chest")])
# 5c it cried; coins poured like tears; Skye tumbled out
b("It cried. Coins poured out of its mouth like tears. And Skye tumbled out with them.", set=F3, look="ct_dark",
  place={"me": [-2.5, 3, 180], "skye": [1.5, -5, 0]}, turkeys=[SAFE("cry", hover=0.5)], frames=[SAFEF],
  do=[dict(who="skye", do="hide", at=0), F("me", "shock", 0), dict(who="skye", do="show", at="w10"), dict(who="skye", do="fall", at="w10"), F("skye", "dizzy", "w10"),
      F("me", "joy", "w12")],
  fx=[dict(kind="bolt", at="w3", **{"from": [0, -8]}, z=4, to=[-3, -2], z_to=0.3, color=GOLD, dur=0.8, size=0.6, impact=False),
      dict(kind="bolt", at="w4", **{"from": [0, -8]}, z=4, to=[3, -2], z_to=0.3, color=GOLD, dur=0.8, size=0.6, impact=False),
      dict(kind="bolt", at="w5", **{"from": [0, -8]}, z=4, to=[0, -1], z_to=0.3, color=GOLD, dur=0.8, size=0.6, impact=False),
      dict(kind="aura", at="w10", **{"from": "skye"}, color=GOLD, dur=1.0, size=1.2)],
  life=[0, 0], sfx=[["sparkle", "w3", 0.8], ["boing", "w10", 0.6]],
  shots=[prop("safef", "medium", 0, az=0, h="chest"), spot(0, -3, "medium", "ground", at="w3", az=0), sh("skye", "close", "ground", 0, "w11")])
# 6 Skye: you spent all your money on me?
b("You spent all your money... on me?", set=F3, look="ct_dusk", place={"skye": [1.8, 0, 90], "me": [-1.8, 0, -90]}, turkeys=[SAFE("cry")],
  do=[T("skye", "me", "teary", "happy")], life=[0, 0],
  shots=[sh("skye", "close", "chest", 30, 0), spot(0, 0, "medium", "chest", at="w4", az=0)])
# 7 me: money comes back, friends don't
b("Money comes back. Friends don't.", set=F3, look="ct_dusk", place={"skye": [1.8, 0, 90], "me": [-1.8, 0, -90]}, turkeys=[SAFE("cry")],
  do=[T("me", "skye", "smug", "joy"), P("skye", "both_arms_up", "w3", face="joy")], life=[0, 0],
  shots=[sh("me", "close", "chest", -30, 0), spot(0, 0, "medium", "chest", at="w3", az=0)])
# 8a floor three complete, $1000 for both of us
b("The wall printed a paper. Floor three complete. One thousand dollars. For both of us.",
  set=F3O, look="ct_dark", place={"me": [-1.8, 2, 180], "skye": [2.8, 2.5, 180]}, frames=[QSIGN],
  do=[dict(who="me", do="hold", item="ticket", at="w3"), F("me", "joy", "w4"), F("skye", "joy", "w9"), P("skye", "both_arms_up", "w10", face="joy")],
  signs=[SIGN("FLOOR 3 COMPLETE", pos=[0, -28.6, 18], show="w4", color="#4ade80", size=1.0), SIGN("$1000", pos=[0.5, 2, 8.6], show="w8", color="#facc15", size=1.0)],
  life=[0, 0], sfx=[["ding", "w3", 0.6], ["sparkle", "w8", 0.7]],
  shots=[prop("qsign", "medium", 0, az=0, h="chest"), sh("me", "close", "chest", 180, "w7"), spot(0.5, 2, "medium", "chest", at="w11", az=180)])
# 8b the note: floor four is mine, come alone, a red crown
b("But under the numbers, someone had written: Floor four is mine. Come alone. Signed with a little red crown. Who is waiting on floor four? Comment below.",
  set=F3O, look="ct_dark", place={"me": [-1.2, 2, 180], "skye": [2.2, 2.5, 180]},
  do=[dict(who="me", do="hold", item="ticket", at=0), F("me", "sus", 0), F("me", "shock", "w7"), F("skye", "worried", "w10"), F("me", "angry", "w17")],
  signs=[SIGN("FLOOR 4 IS MINE", pos=[-1.8, 2, 9.0], show="w7", color="#ef4444", size=0.6), SIGN("COME ALONE", pos=[-1.8, 2, 8.0], show="w12", color="#ef4444", size=0.55),
         SIGN("RED CROWN", pos=[-1.8, 2, 7.1], show="w14", color="#ef4444", size=0.5), dict(text="?", pos=[2.2, 2.5, 7], show="w19", size=1.2)],
  life=[0, 0], sfx=[["rise", "w7", 0.8], ["thud", "w14", 0.6]],
  shots=[sh("me", "close", "chest", 180, 0), sh("me", "xclose", "chest", 180, "w6", handheld=True), sh("skye", "close", "chest", 180, "w10"), spot(0, -10, "wide", "chest", at="w14", az=0, orbit=14), sh("me", "close", "chest", 180, "w20")])

json.dump(dict(cine=True, cast={"me": "criminal", "skye": "skye"}, beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
