import json
# THE MONEY TOWER ep4 (2026-12-15): floor 4 = a black throne room with a cracked halo; a little red crown on the
# throne; a 20-foot smoke king stands up wearing it: "$10,000 - just take my crown". Empty money bags of everyone
# who tried. I ask instead: "How long have you been wearing it?" - 100 years, the first winner, never let go. I lift
# the crown off gently; the smoke falls away: a crying boy (Theo). $10,000 split. Mystery: floor five, the owner.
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
TS, TH = "ct_towerstairs", "ct_throne"
RED, GOLD, SMOKE = "#ff2236", "#ffcf6a", "#8a7aa8"
KY, KS = -24, 0.85
KING = lambda **k: dict({"id": "king", "at": [0, KY, 0], "style": "shadowking", "scale": KS, "z": 0.0, "hover": 0.2, "flap": 0.5}, **k)
KFR = dict(name="kfr", pos=[0, KY, 7], size=[14, 8, 14])
KHEAD = dict(name="khead", pos=[0, KY, 11.5], size=[6, 5, 6])
SEAT = dict(name="seat", pos=[0, -15.5, 5.2], size=[4, 3, 3])
CROWN_SEAT = dict(prop="red_crown", pos=[0, -15.2, 5.6])
BAGS = [dict(prop="money_bag", pos=[x, y, 0.75]) for x, y in [(-6, -6), (-4.5, -9), (5, -7), (6.5, -4), (-8, -2.5), (3.5, -10)]]
PL = {"me": [-1.6, 0, 180], "skye": [1.8, 1.2, 180]}

# 0 floor four: I came alone, Skye followed anyway
b("Floor four. I came alone, like the note said. But Skye followed me anyway.", set=TS, look="ct_dark",
  place={"me": [7, 4, -60], "skye": [12, 6, -60]},
  do=[dict(who="me", do="run", to=[0, -1], at=0), F("me", "angry", 0), dict(who="skye", do="walk", to=[4.5, 2], at="w8"), F("skye", "worried", "w8"),
      dict(who="me", do="turn", yaw=-60, at="w12"), F("me", "shock", "w12")],
  signs=[SIGN("FLOOR 4", pos=[0, -4, 9], color="#ffd257", size=1.1)], life=[0, 0], sfx=[["thud", 0.2, 0.6], ["thud", "w9", 0.4]],
  shots=[spot(2, 1, "wide", "high", az=30), sh("me", "close", "chest", 120, "w5"), spot(2.5, 1, "medium", "chest", at="w9", az=30)])
# 1 the throne room; black stone, a cracked halo, a little red crown on the throne
b("The stairs ended in a throne room. Black stone. A cracked halo. And on the throne, a little red crown.", set=TH, look="ct_dark",
  place={"me": [-1.6, 4, 180], "skye": [1.8, 5, 180]}, props=[CROWN_SEAT] + BAGS, frames=[SEAT],
  do=[W("me", [-1.6, 0], 0.1), W("skye", [1.8, 1.2], 0.3), F("me", "sus", "w6"), F("skye", "worried", "w8"), F("me", "shock", "w16")],
  fx=[dict(kind="aura", at="w14", **{"from": [0, -15.2]}, z=5.8, color=RED, dur=1.6, size=0.8, sfx="sparkle")],
  signs=[SIGN("RED CROWN", pos=[0, -14, 8.5], show="w15", color=RED, size=0.8)],
  life=[0, 0], sfx=[["rise", "w6", 0.6]],
  shots=[spot(0, -6, "wide", "chest", az=0), spot(0, -14, "wide", "high", at="w6", az=0, tilt=-8), spot(0, -9, "medium", "chest", at="w13", az=0, tilt=-6)])
# 2 the shadows stood up: a smoke king, twenty feet tall, wearing the tiny crown
b("Then the shadows stood up. A king made of smoke, twenty feet tall. Wearing that tiny crown.", set=TH, look="ct_dark",
  place=dict(PL), props=BAGS, frames=[KFR, KHEAD],
  turkeys=[KING(z_keys=[[0, -14], ["w3", 0]], scale_keys=[[0, 0.6], ["w3", 1.0]])],
  do=[F("me", "terror", "w2"), F("skye", "terror", "w2"), dict(who="skye", do="backwards", dist=2, at="w3"), P("skye", "hands_on_head", "w10", face="terror")],
  fx=[dict(kind="aura", at=0.1, **{"from": [0, KY]}, z=4, color=SMOKE, dur=2.0, size=3.0, sfx="whoosh"),
      dict(kind="aura", at="w12", **{"from": [0, KY]}, z=12.5, color=RED, dur=1.2, size=1.0)],
  life=[0, 0], sfx=[["rise", 0, 1.0], ["thud", "w3", 0.9]],
  shots=[prop("kfr", "wide", 0, az=0, h="ground", shake=[0.2, 1.4]), sh("me", "close", "chest", 180, "w6"), prop("khead", "medium", "w11", az=0, h="chest", crash=True)])
# 3 the king: ten thousand dollars, just take my crown
b("Ten thousand dollars. All you have to do... is take my crown.", set=TH, look="ct_dark", place=dict(PL), props=BAGS, frames=[KHEAD],
  turkeys=[KING(pitch_keys=[[0, 0], ["w2", -8], ["w6", 4], ["w9", -10]])],
  do=[F("me", "sus", 0), F("me", "shock", "w2"), F("skye", "worried", 0)],
  signs=[SIGN("$10,000", pos=[0, -12, 12], show="w1", color="#4ade80", size=1.2)], life=[0, 0], sfx=[["thud", 0, 0.5], ["ding", "w1", 0.7]],
  shots=[prop("khead", "medium", 0, az=0, h="chest"), sh("me", "close", "chest", 180, "w4"), prop("khead", "close", "w8", az=0, h="chest")])
# 4 Skye: it's a trap
b("It's a trap! Nobody takes a king's crown!", set=TH, look="ct_dark", place={"skye": [1.8, 0.5, 90], "me": [-1.8, 0.5, -90]}, props=BAGS, turkeys=[KING()],
  do=[T("skye", "me", "terror", "sus"), dict(who="skye", do="grab", target="me", at="w3") if False else P("skye", "point", "w4", face="terror")], life=[0, 0],
  shots=[sh("skye", "close", "chest", 30, 0), sh("me", "close", "chest", -30, "w4")])
# 5 everyone who tried left their money bags, empty
b("Everyone who tried before me had left something behind. Their money bags. Still on the floor. Empty.", set=TH, look="ct_dark",
  place=dict(PL), props=BAGS, turkeys=[KING()],
  do=[F("me", "sus", 0), dict(who="me", do="look", nod=-30, at="w8"), F("me", "worried", "w14"), F("skye", "sad", "w14")],
  signs=[SIGN("EMPTY", pos=[-5, -7.5, 3], show="w14", color="#94a3b8", size=0.7)], life=[0, 0], sfx=[["thud", "w14", 0.4]],
  shots=[sh("me", "close", "chest", 180, 0), spot(-5, -7, "medium", "chest", at="w8", az=0), spot(4, -8, "medium", "chest", at="w11", az=0, orbit=-10), sh("me", "close", "chest", 180, "w14")])
# 6 I didn't grab the crown; I asked a question
b("So I didn't grab the crown. I asked him a question.", set=TH, look="ct_dark", place=dict(PL), props=BAGS, turkeys=[KING()], frames=[KFR],
  do=[F("me", "smug", 0), W("me", [-0.5, -5], "w3"), F("me", "sus", "w7")], life=[0, 0],
  shots=[sh("me", "close", "chest", 180, 0), prop("kfr", "wide", "w4", az=0, h="ground")])
# 7 me: how long have you been wearing it?
b("How long have you been wearing it?", set=TH, look="ct_dark", place={"me": [-0.5, -5, 180], "skye": [1.8, 1.2, 180]}, props=BAGS, turkeys=[KING()],
  do=[T("me", None, "sus"), dict(who="me", do="look", nod=25, at=0.1)], life=[0, 0],
  shots=[sh("me", "close", "chest", 180, 0)])
# 8 the king: a hundred years, the first winner, never let me leave
b("A hundred years. I was the first one to climb this tower. I won. And it never let me leave.", set=TH, look="ct_dark",
  place={"me": [-0.5, -5, 180], "skye": [1.8, 1.2, 180]}, props=BAGS, frames=[KHEAD, KFR],
  turkeys=[KING(pitch_keys=[[0, 0], ["w3", 8], ["w10", 12], ["w16", 18]], z_keys=[[0, 0], ["w16", -1.2]])],
  do=[F("me", "shock", "w4"), F("me", "sad", "w16"), F("skye", "sad", "w16")],
  signs=[SIGN("100 YEARS", pos=[0, -12, 13], show="w2", hide="w9", color="#ffd257", size=0.9)], life=[0, 0], sfx=[["tick", "w2", 0.6], ["thud", "w16", 0.5]],
  shots=[prop("khead", "medium", 0, az=0, h="chest"), sh("me", "close", "chest", 180, "w6"), prop("kfr", "wide", "w13", az=0, h="ground", orbit=10), sh("me", "close", "chest", 180, "w18")])
# 9 he wasn't a king, he was a prisoner; the crown was the lock
b("He wasn't a king. He was a prisoner. And the crown was the lock.", set=TH, look="ct_dark", place={"me": [-0.5, -5, 180], "skye": [1.8, 1.2, 180]},
  props=BAGS, frames=[KHEAD], turkeys=[KING(pitch_keys=[[0, 18]], z=-1.2)],
  do=[F("me", "sad", 0), F("me", "angry", "w9")],
  fx=[dict(kind="aura", at="w9", **{"from": [0, KY]}, z=12.5, color=RED, dur=1.4, size=1.0)],
  signs=[SIGN("LOCK", pos=[0, -20, 15], show="w11", color=RED, size=0.8)], life=[0, 0], sfx=[["thud", "w11", 0.6]],
  shots=[sh("me", "close", "chest", 180, 0), prop("khead", "close", "w8", az=0, h="chest")])
# 10 I lifted it off his head, gently, like a gift
b("So I didn't steal it. I lifted it off his head. Gently. Like a gift.", set=TH, look="ct_dusk", place={"me": [-0.5, -8, 180], "skye": [1.8, 1.2, 180]},
  props=BAGS, frames=[KHEAD], turkeys=[KING(pitch_keys=[[0, 28]], z=-3.0)],
  do=[dict(who="me", do="fly", h=3.5, dur=1.0, at="w5"), P("me", "both_arms_up", "w5", face="sad", keep=True), dict(who="me", do="hold", item="red_crown", at="w9"),
      dict(who="me", do="land", at="w12"), F("me", "happy", "w12")],
  fx=[dict(kind="aura", at="w9", **{"from": "me"}, color=RED, dur=1.4, size=0.9, sfx="sparkle")],
  life=[0, 0], sfx=[["whoosh", "w5", 0.5]],
  shots=[spot(-0.5, -8, "wide", "chest", az=0, tilt=-10), prop("khead", "medium", "w8", az=0, h="chest"), spot(-0.5, -8, "medium", "chest", at="w12", az=20)])
# 11 the smoke fell away: a boy our age, crying
b("The smoke fell away. And under it was a boy. Our age. Crying.", set=TH, look="ct_dusk",
  place={"me": [-3.8, -6, 150], "skye": [3, -4, 180], "boy": [0.4, -10.5, 0]}, props=BAGS,
  turkeys=[KING(pitch_keys=[[0, 28]], z_keys=[[0, -3], ["w3", -16]], scale_keys=[[0, 1.0], ["w3", 0.3]], hide="w4")],
  do=[dict(who="boy", do="hide", at=0), dict(who="boy", do="show", at="w4"), F("boy", "teary", "w4"), dict(who="me", do="hold", item="red_crown", at=0),
      F("me", "shock", "w5"), F("skye", "shock", "w6"), F("boy", "teary", "w10")],
  fx=[dict(kind="aura", at=0.2, **{"from": [0, KY + 6]}, z=6, color=SMOKE, dur=2.4, size=3.0, sfx="whoosh")],
  life=[0, 0], sfx=[["rise", 0.2, 0.8]],
  shots=[spot(0, -10, "wide", "chest", az=0, shake=[0.2, 1.0]), sh("boy", "medium", "chest", 0, "w5"), sh("boy", "close", "chest", 10, "w9"), sh("me", "close", "chest", 150, "w12")])
# 12 boy: I can go home?
b("I can... go home?", set=TH, look="ct_dusk", place={"boy": [1.8, -9, 90], "me": [-1.8, -9, -90]}, props=BAGS,
  do=[T("boy", "me", "teary", "happy"), dict(who="me", do="hold", item="red_crown", at=0), dict(who="me", do="nod", at="w2")], life=[0, 0],
  shots=[sh("boy", "close", "chest", 30, 0)])
# 13 the wall printed $10,000; half to Skye, half to me
b("The wall printed ten thousand dollars. He gave half to Skye. And the other half to me.", set=TH, look="ct_dusk",
  place={"boy": [0.4, -6, 0], "skye": [4.2, -2.5, -120], "me": [-3.4, -2.5, 120]}, props=BAGS,
  do=[dict(who="boy", do="hold", item="money_bag", at=0), F("boy", "joy", 0), dict(who="boy", do="turn", yaw=-60, at="w6"),
      dict(who="skye", do="hold", item="money_bag", at="w8"), F("skye", "joy", "w8"), dict(who="boy", do="turn", yaw=60, at="w11"),
      dict(who="me", do="hold", item="money_bag", at="w14"), F("me", "joy", "w14")],
  signs=[SIGN("$10,000", pos=[0.4, -6, 8.6], show="w2", hide="w7", color="#4ade80", size=1.0), SIGN("+$5,000", over="skye", show="w8", color="#4ade80", size=0.8),
         SIGN("+$5,000", over="me", show="w14", color="#4ade80", size=0.8)],
  life=[0, 0], sfx=[["ding", "w2", 0.7], ["ding", "w8", 0.6], ["ding", "w14", 0.6]],
  shots=[sh("boy", "medium", "chest", 0, 0), sh("skye", "close", "chest", -120, "w7"), sh("me", "close", "chest", 120, "w13")])
# 14 the crown got warm; floor five, the owner is waiting
b("But the crown in my hand got warm. And a voice upstairs said: Floor five. The owner is waiting. Who built the Money Tower? Comment below.",
  set=TH, look="ct_dark", place={"me": [-1, -2, 180], "skye": [2.2, -1, 180]}, frames=[KHEAD],
  do=[dict(who="me", do="hold", item="red_crown", at=0), F("me", "sus", 0), F("me", "shock", "w6"), dict(who="me", do="look", nod=35, at="w10"),
      F("skye", "terror", "w12"), F("me", "angry", "w19")],
  fx=[dict(kind="aura", at="w4", **{"from": "me"}, color=RED, dur=2.0, size=0.9), dict(kind="bolt", at="w12", **{"from": [0, -16]}, z=30, to=[0, -16], z_to=8, color=RED, dur=1.4, size=0.8, impact=False)],
  signs=[SIGN("FLOOR 5", pos=[0, -16, 18], show="w12", color=RED, size=1.2), SIGN("THE OWNER", pos=[0, -16, 16.4], show="w14", color=RED, size=0.8)],
  life=[0, 0], sfx=[["rise", "w4", 0.6], ["thud", "w12", 0.8]],
  shots=[sh("me", "close", "chest", 180, 0), sh("me", "xclose", "chest", 180, "w6", handheld=True), prop("khead", "wide", "w11", az=0, h="chest"),
         sh("me", "close", "chest", 180, "w19")])

json.dump(dict(cine=True, cast={"me": "criminal", "skye": "skye", "boy": "theo"}, beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
