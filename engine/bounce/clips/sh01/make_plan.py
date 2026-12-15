import json
# Standalone "Your Shadow Does Your Job" (2026-12-15): in this town your shadow works for you and brings home your
# paycheck. One night mine didn't come home. The trail leads to the Shadow Bank's vault: a mountain of paychecks and
# shadows in chains. The Shadow Banker (shadowking) offers a deal - work for him forever. "No deal." One match: every
# shadow stretches to the light, the chains snap, the banker shrinks into ink. Happy ending + mystery: the sun won't rise.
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
MC, GV = "ct_magiccity", "ct_goldvault"
RED, GOLD, PURPLE, FIRE, INK = "#ff3b2f", "#ffcf6a", "#9a5bff", "#ff9a3c", "#0a0612"
BANKSIGN = SIGN("SHADOW BANK", pos=[0, -16.4, 10.5], color="#b48cff", size=1.1)
BSF = dict(name="bsign", pos=[0, -16.4, 8], size=[14, 1, 6])
MOUNT = dict(name="mount", pos=[0, -26, 6], size=[30, 20, 12])
KY, KS = -14, 0.85
KING = lambda **k: dict({"id": "king", "at": [0, KY, 0], "style": "shadowking", "scale": KS, "z": 0.0, "hover": 0.2, "flap": 0.5}, **k)
KFR = dict(name="kfr", pos=[0, KY, 7], size=[14, 8, 14])
KHEAD = dict(name="khead", pos=[0, KY, 11.0], size=[6, 5, 6])
# paycheck stacks (paper) heaped in front of the coin mountain
PAY = [dict(prop="map_stack", pos=[x, y, 0]) for x, y in [(-6, -17), (-4, -19), (4.5, -18), (6.5, -16.5), (-8, -15), (8, -20), (-2.5, -21), (2.5, -21)]]
CHAINED = {"s1": [-7, -9, 90], "s2": [7, -9, -90], "s3": [-7, -4, 90], "s4": [7, -4, -90]}
def CHAINS(who, dur, at=0):
    x, y, _ = CHAINED[who]
    return dict(kind="bolt", at=at, **{"from": [x * 0.93, y]}, z=3, to=[x * 1.45, y], z_to=3, color=GOLD, dur=dur, size=0.22, aim=False, pose=False, impact=False)
SHADOWS_SAD = [F(s, "redeyes", 0) for s in CHAINED]

# 0 hook: your shadow goes to work and brings home your paycheck
b("In this town, your shadow goes to work for you. And every night, it brings home your paycheck.", set=MC, look="ct_dusk",
  place={"me": [-3, 7, 180], "shadow": [3, -6, 0], "kai": [6, 3, -120], "mia": [-7, 2, 150]},
  do=[F("me", "smug", 0), F("shadow", "redeyes", 0), dict(who="shadow", do="hold", item="money_bag", at=0), W("shadow", [0.5, 6.8], "w5"),
      W("kai", [8, -2], 0.3), F("mia", "sus", 0), P("me", "hold_forward", "w14", face="joy")],
  signs=[BANKSIGN, SIGN("PAYCHECK", over="shadow", show="w14", color="#4ade80", size=0.7)],
  life=[3, 1], sfx=[["rise", 0, 0.5], ["ding", "w14", 0.7]], frames=[BSF],
  shots=[spot(-2, -2, "wide", "chest", az=0, tilt=-6), spot(1, 2, "medium", "chest", at="w5", az=10), sh("me", "close", "chest", 200, "w13")])
# 1 hardest worker: three jobs, never late, never tired
b("Mine was the hardest worker in town. Three jobs. Never late. Never tired.", set=MC, look="ct_dusk",
  place={"shadow": [-2, -3, -40], "me": [-9, 9, 135]},
  do=[F("shadow", "redeyes", 0), W("shadow", [5, 5], 0.2, run=True), dict(who="shadow", do="hold", item="homework", at="w7"),
      F("me", "joy", 0), P("me", "arms_crossed", "w9", face="smug")],
  signs=[SIGN("3 JOBS", over="shadow", show="w7", hide="w9", color=GOLD, size=0.8), SIGN("NEVER LATE", over="shadow", show="w9", hide="w11", color="#4ade80", size=0.7),
         SIGN("NEVER TIRED", over="shadow", show="w11", color="#4ade80", size=0.7)],
  life=[3, 1], sfx=[["boing", "w7", 0.5], ["ding", "w9", 0.5], ["ding", "w11", 0.5]],
  shots=[sh("shadow", "medium", "chest", -40, 0, follow=True), sh("shadow", "close", "chest", -40, "w7"), sh("me", "close", "chest", 135, "w11")])
# 2 every shadow works for the Shadow Bank
b("Every shadow in this town works for the same place. The Shadow Bank.", set=MC, look="ct_dusk",
  place={"s1": [-6, 8, 180], "s2": [5, 9, 180], "s3": [-3, 12, 180], "s4": [7, 13, 180], "me": [-9, 5, 120]},
  do=[F("s1", "redeyes", 0), F("s2", "redeyes", 0), F("s3", "redeyes", 0), F("s4", "redeyes", 0),
      W("s1", [-3, -8], 0.1), W("s2", [3, -8], 0.3), W("s3", [-2, -6], 0.5), W("s4", [4, -6], 0.7), F("me", "sus", "w9")],
  signs=[BANKSIGN], frames=[BSF], life=[2, 1], sfx=[["rise", "w9", 0.7]],
  shots=[spot(0, 6, "wide", "high", az=180, orbit=10), prop("bsign", "wide", "w9", az=0, h="chest", crash=True)])
# 3 one night my shadow didn't come home
b("But one night, my shadow didn't come home.", set=MC, look="ct_dark", place={"me": [-3, 7, 180]},
  do=[F("me", "sus", 0), dict(who="me", do="look", turn=40, at=0.3), F("me", "worried", "w4"), F("me", "teary", "w6")],
  signs=[SIGN("12:00 AM", pos=[-3, 7, 8.4], show=0, color="#ffffff", size=0.6)], life=[0, 0], sfx=[["thud", "w6", 0.5]],
  shots=[spot(-3, 2, "wide", "chest", az=0), sh("me", "close", "chest", 180, "w4")])
# 4 followed the trail across the city to the vault
b("I followed its trail across the whole city, all the way down to the bank's vault.", set=MC, look="ct_dark", place={"me": [-3, 10, 180]},
  do=[F("me", "angry", 0), W("me", [-3, -9], 0.3, run=True)],
  fx=[dict(kind="bolt", at=0.1, **{"from": [-3, 12]}, z=0.1, to=[-3, -14], z_to=0.1, color=PURPLE, dur=4.0, size=0.35, aim=False, pose=False, impact=False)],
  signs=[BANKSIGN], frames=[BSF], life=[0, 0], sfx=[["whoosh", 0.3, 0.5], ["rise", "w12", 0.6]],
  shots=[sh("me", "medium", "chest", 160, 0, follow=True), sh("me", "medium", "chest", 180, "w6", follow=True), prop("bsign", "wide", "w12", az=0, h="chest")])
# 5 a mountain of paychecks; hundreds of shadows in chains
b("Inside was a mountain of paychecks. And hundreds of shadows, in chains.", set=GV, look="ct_dark",
  place=dict({"me": [-2.5, 8, 180]}, **CHAINED), props=PAY, frames=[MOUNT],
  do=[W("me", [-2.5, 5], 0.1), F("me", "shock", "w3")] + SHADOWS_SAD + [P("s1", "hands_on_head", "w8", face="teary"), P("s2", "both_arms_up", "w9", face="redeyes")],
  fx=[CHAINS(s, 4.6) for s in CHAINED],
  signs=[SIGN("$$$", pos=[0, -20, 9], show="w3", color="#4ade80", size=1.0)], life=[0, 0], sfx=[["rise", "w2", 0.6], ["thud", "w9", 0.6]],
  shots=[spot(0, 6, "wide", "high", az=0, tilt=-8), prop("mount", "medium", "w3", az=0, h="chest", orbit=10), sh("s1", "close", "chest", 90, "w8")])
# 6 there was mine, crying (close-up)
b("And there was mine. Crying.", set=GV, look="ct_dark", place=dict({"me": [-2.5, 4, 180], "shadow": [2, -3, 30]}, **CHAINED), props=PAY,
  do=[F("me", "shock", 0), F("shadow", "teary", 0), P("shadow", "hands_on_head", "w4", face="teary")] + SHADOWS_SAD,
  fx=[dict(kind="bolt", at=0, **{"from": [2.4, -3.3]}, z=3, to=[4.5, -5], z_to=3, color=GOLD, dur=2.0, size=0.22, aim=False, pose=False, impact=False)]
     + [CHAINS(s, 2.0) for s in CHAINED],
  life=[0, 0], sfx=[["sparkle", "w4", 0.4]],
  shots=[sh("me", "close", "chest", 180, 0), sh("shadow", "close", "chest", 30, "w3")])
# 7 SHADOW: they don't pay us, they keep it all, they never let us go home
b("They don't pay us. They keep it all. And they never let us go home.", set=GV, look="ct_dark",
  place=dict({"shadow": [1.8, -3, 90], "me": [-1.8, -3, -90]}, **CHAINED), props=PAY,
  do=[T("shadow", "me", "teary", "worried"), P("shadow", "point", "w5", face="angry"), F("shadow", "teary", "w9")] + SHADOWS_SAD,
  fx=[dict(kind="bolt", at=0, **{"from": "shadow"}, to=[4.5, -5], z_to=3, color=GOLD, dur=4.2, size=0.22, aim=False, pose=False, impact=False)],
  life=[0, 0],
  shots=[sh("shadow", "close", "chest", 30, 0), sh("me", "close", "chest", -30, "w5"), sh("shadow", "xclose", "chest", 25, "w9")])
# 8 the Shadow Banker stood up
b("Then the Shadow Banker stood up.", set=GV, look="ct_dark", place={"shadow": [1.8, -3, 90], "me": [-1.8, -3, 0]}, props=PAY, frames=[KFR, KHEAD],
  turkeys=[KING(z_keys=[[0, -8], ["w3", 0]], scale_keys=[[0, 0.6], ["w4", 1.0]])],
  do=[F("me", "shock", 0), F("shadow", "terror", 0), F("me", "terror", "w4")],
  life=[0, 0], sfx=[["rise", 0, 0.9], ["thud", "w4", 0.8]],
  shots=[spot(0, 3, "wide", "chest", az=0, tilt=-6, shake=[0.3, 1.6]), prop("khead", "medium", "w4", az=0, h="chest", crash=True)])
# 9 BANKER: you want your shadow back? work for me. forever.
b("You want your shadow back? Then work for me. Forever.", set=GV, look="ct_dark", place={"shadow": [3, -4, 90], "me": [-1.5, -3, 0]}, props=PAY,
  frames=[KFR, KHEAD], turkeys=[KING(pitch_keys=[[0, 0], ["w2", -8], ["w6", 4], ["w8", -12]])],
  do=[F("me", "worried", 0), F("shadow", "teary", 0), F("me", "angry", "w8")],
  signs=[SIGN("WORK FOREVER", pos=[0, KY + 4, 14], show="w6", color=RED, size=0.8)],
  life=[0, 0], sfx=[["thud", "w8", 0.7]],
  shots=[prop("khead", "close", 0, az=0, h="chest"), sh("me", "close", "chest", 0, "w4"), prop("khead", "close", "w8", az=10, h="chest", crash=True)])
# 10 ME: no deal
b("No deal.", set=GV, look="ct_dark", place={"shadow": [3, -4, 90], "me": [-1.5, -3, 0]}, props=PAY, turkeys=[KING()],
  do=[F("me", "furious", 0), P("me", "flex_r", 0.1, face="furious")], life=[0, 0], sfx=[["boing", 0.2, 0.4]],
  shots=[sh("me", "close", "chest", 0, 0, handheld=True)])
# 11 one match: every shadow stretches to the light, the chains snap
b("I lit a single match. Every shadow in the vault stretched toward the light, and their chains snapped.", set=GV, look="ct_dark",
  place=dict({"me": [-1.5, 1, 180], "shadow": [1.5, -3.5, 90]}, **CHAINED), props=PAY, turkeys=[KING()], frames=[KFR],
  do=[P("me", "hold_forward", 0.2, face="angry", keep=True), F("shadow", "shock", "w5")] + SHADOWS_SAD
     + [W(s, xy, "w12") for s, xy in zip(CHAINED, [[-5, -7.5], [5, -7.5], [-5, -2.5], [5.5, -1.5]])] + [F("shadow", "joy", "w12"), F("me", "joy", "w17")],
  fx=[dict(kind="aura", at="w3", **{"from": "me"}, color=FIRE, dur=1.2, size=0.45, sfx="whoosh"),
      dict(kind="aura", at="w5", **{"from": "me"}, color=GOLD, dur=2.6, size=2.0)]
     + [CHAINS(s, 3.6) for s in CHAINED]
     + [dict(kind="sparkle", at="w17", **{"from": s}, color=GOLD, dur=1.0, size=1.0) for s in CHAINED],
  life=[0, 0], sfx=[["sparkle", "w3", 0.6], ["rise", "w10", 0.7], ["thud", "w17", 0.9]],
  shots=[sh("me", "close", "chest", 180, 0, fx=True), spot(0, 6, "wide", "high", at="w5", az=0, tilt=-8), spot(0, -4, "wide", "high", at="w12", az=0), sh("me", "close", "chest", 180, "w17")])
# 12 the banker screamed and shrank into a puddle of ink
b("The Banker screamed, and shrank into a puddle of ink.", set=GV, look="ct_dark", place={"me": [-1.5, 1, 180], "shadow": [1.2, -1, 180]},
  props=PAY + [dict(pos=[-2.5, -11, 0.05], size=[5, 4, 0.12], color=INK, name="ink", show="w8")], frames=[KFR, KHEAD],
  turkeys=[KING(scale_keys=[[0, 1.0], ["w3", 1.05], ["w8", 0.06]], z_keys=[[0, 0], ["w8", 0]], hide="w9")],
  do=[F("me", "shock", 0), F("shadow", "shock", 0), F("me", "joy", "w9"), P("shadow", "both_arms_up", "w9", face="joy")],
  fx=[dict(kind="sparkle", at="w8", **{"from": [0, KY]}, z=1, color=PURPLE, dur=1.2, size=1.6)],
  life=[0, 0], sfx=[["rise", 0, 0.9], ["boing", "w8", 0.7]],
  shots=[prop("khead", "close", 0, az=0, h="chest", shake=[0.1, 1.0]), prop("kfr", "medium", "w4", az=0, h="chest"), sh("me", "close", "chest", 180, "w9")])
# 13 every shadow came home with paychecks; we split it fifty-fifty
b("That night, every shadow in town came home, carrying a mountain of paychecks. Mine and I split it. Fifty, fifty.", set=MC, look="ct_dusk",
  place={"me": [-2.3, 5, -90], "shadow": [2.3, 5, 90], "s1": [-9, 13, 180], "s2": [9, 13, 180], "kai": [-8, -1, 20], "mia": [8, -1, -20]},
  do=[F("s1", "redeyes", 0), F("s2", "redeyes", 0), dict(who="s1", do="hold", item="money_bag", at=0), dict(who="s2", do="hold", item="money_bag", at=0),
      W("s1", [-6, 9], 0.2), W("s2", [6, 9], 0.4), P("kai", "both_arms_up", "w6", face="joy"), P("mia", "both_arms_up", "w8", face="joy"),
      T("me", "shadow", "joy", "joy", at="w13"), P("me", "hold_forward", "w16", face="joy"), P("shadow", "hold_forward", "w18", face="joy")],
  props=[dict(prop="money_bag", pos=[-0.6, 5, 0.75]), dict(prop="money_bag", pos=[0.6, 5, 0.75])],
  signs=[BANKSIGN, SIGN("50 / 50", pos=[0, 5, 8.4], show="w18", color="#4ade80", size=0.9)],
  life=[3, 1], sfx=[["sparkle", 0.3, 0.6], ["ding", "w17", 0.8]],
  shots=[spot(0, 2, "wide", "high", az=180, orbit=12), sh("kai", "close", "chest", 20, "w6"), sh("shadow", "close", "chest", 120, "w13"), sh("me", "close", "chest", -120, "w15"), spot(0, 5, "medium", "chest", at="w18", az=180)])
# 14 mystery: tomorrow the sun won't rise
b("But tomorrow, the sun won't rise. Why won't the sun rise? Comment below.", set=MC, look="ct_dark",
  place={"me": [-2, 6, 180], "shadow": [2, 6, 180]},
  do=[F("me", "sus", 0), dict(who="me", do="look", nod=25, at=0.4), F("me", "shock", "w5"), F("shadow", "terror", "w5"), F("me", "angry", "w10")],
  signs=[SIGN("NO SUNRISE?", pos=[0, -20, 16], show="w4", color=RED, size=1.0)],
  life=[1, 1], sfx=[["rise", "w4", 0.8], ["thud", "w10", 0.6]],
  shots=[sh("me", "close", "chest", 180, 0), spot(0, 4, "wide", "ground", at="w4", az=180, tilt=12), sh("me", "close", "chest", 180, "w10"), sh("shadow", "medium", "chest", 180, 59.6 - 55.65 + 0.4)])

json.dump(dict(cine=True, cast={"me": "criminal", "shadow": "criminal", "s1": "criminal", "s2": "criminal", "s3": "criminal", "s4": "criminal",
                                "kai": "kai", "mia": "mia"}, beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
