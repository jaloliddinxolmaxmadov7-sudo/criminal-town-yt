import json
# RIFTWALKER ep6 "The Vault of Stolen Years" (2026-12-14): the coin with old Aren's face pulls him into a city where
# everyone is old; Mira (the only young one) says their years are stolen nightly; the vault under the clock tower:
# a mountain of hourglasses with a sand golem on top; Aren's own hourglass is almost empty; he throws the dragon's
# coin into the golem's chest, the golem crumbles, every hourglass flies home, the city turns young again.
# Mystery: Aren's hourglass stays empty - "Paid in full. By the Ticking King."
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
SIGN = lambda text, over=None, pos=None, show=0, hide=None, color="#facc15", size=0.9: dict(text=text, show=show, size=size, color=color,
        **({"over": over} if over else {"pos": pos}), **({"hide": hide} if hide else {}))
HM, DS, YV = "ct_hourglass", "ct_desert", "ct_yearvault"
GOLD, PURPLE, BLUE, SAND = "#ffcf6a", "#9a5bff", "#5ad0ff", "#d9b56a"
GY, GZ = -22, 2.0
GOLEM = lambda **k: dict({"id": "golem", "at": [0, GY, 0], "style": "sandgolem", "scale": 2.0, "z": GZ, "hover": 0.25, "flap": 0.5}, **k)
GHEAD = dict(name="ghead", pos=[0, GY, 33], size=[10, 8, 10])
MOUNT = dict(name="mount", pos=[0, -26, 6], size=[30, 20, 12])
OLD = {"grandma": [-6, 2, 20], "mayor": [6, 3, -20], "principal": [-11, 5, 40], "doctor": [11, 6, -40]}

# 0 the coin pulls him into a new rift
b("Aren held the gold coin with his own old face on it. Then the coin started to pull. Right into a new rift.", set=HM, look="ct_dark",
  place={"aren": [0, 3, 0]},
  do=[dict(who="aren", do="hold", item="gold_coin", at=0), F("aren", "sus", 0), F("aren", "shock", "w13"), P("aren", "hold_forward", "w13", face="terror", keep=True),
      dict(who="aren", do="vanish", at="w19")],
  fx=[dict(kind="aura", at="w12", **{"from": "aren"}, color=GOLD, dur=1.0, size=1.0), dict(kind="aura", at="w16", **{"from": "aren"}, color=PURPLE, dur=1.6, size=2.2, sfx="whoosh")],
  life=[2, 1], sfx=[["rise", "w12", 0.7]],
  shots=[sh("aren", "close", "chest", 0, 0, still=True), sh("aren", "xclose", "chest", 10, "w5"), sh("aren", "medium", "chest", 0, "w12", shake=["w13", "w19"], dutch=True), sh("aren", "wide", "chest", 10, "w17")])
# 1 a city where everyone was old; not one child
b("He landed in a city where everyone was old. Grandmas. Grandpas. Not one single child.", set=DS, look="ct_dusk",
  place=dict({"aren": [0, 0, 0]}, **OLD),
  do=[dict(who="aren", do="drop", height=12, at=0.1, face="dizzy"), dict(who="aren", do="get_up", at="w4"), F("aren", "shock", "w8"),
      F("grandma", "sus", 0), F("mayor", "sus", 0), F("principal", "worried", 0), F("doctor", "worried", 0),
      dict(who="grandma", do="look", nod=10, at="w8"), dict(who="principal", do="nod", at="w9")],
  fx=[dict(kind="aura", at=0, **{"from": [0, 0]}, z=12, color=PURPLE, dur=0.8, size=0.9, sfx="whoosh")], life=[0, 0], sfx=[["thud", 0.8, 0.6]],
  shots=[spot(0, 0, "wide", "chest", az=0, orbit=22), sh("grandma", "medium", "chest", 20, "w8"), sh("mayor", "medium", "chest", -20, "w10"), sh("aren", "close", "chest", 0, "w13")])
# 2 Aren: why is everybody so old
b("Why is everybody so old?", set=DS, look="ct_dusk", place={"aren": [-1.8, 2, -90], "grandma": [1.8, 2, 90]},
  do=[T("aren", "grandma", "sus", "sad")], life=[0, 0],
  shots=[spot(0, 2, "medium", "chest", az=0), sh("aren", "close", "chest", -50, "w3")])
# 3 an old woman points at Mira, the only young person
b("An old woman pointed at a girl. The only young person in the whole city. Mira.", set=DS, look="ct_dusk",
  place={"aren": [-3, 3, 0], "grandma": [0, 3, 90], "mira": [5, -1, 0]},
  do=[P("grandma", "point", "w3", face="sad"), F("aren", "sus", "w4"), F("mira", "worried", 0), dict(who="mira", do="look", nod=-10, at="w9")],
  life=[0, 0],
  shots=[sh("grandma", "medium", "chest", 90, 0), sh("mira", "medium", "chest", 0, "w5"), sh("mira", "close", "chest", 10, "w12")])
# 4 Mira: someone steals our years every night, in the vault
b("Someone steals our years. Every night. Down in the vault.", set=DS, look="ct_dusk", place={"mira": [1.8, 1, 90], "aren": [-1.8, 1, -90]},
  do=[T("mira", "aren", "teary", "worried"), P("mira", "hands_on_face", "w5", face="teary")], life=[0, 0],
  shots=[sh("mira", "close", "chest", 130, 0), spot(0, 1, "medium", "chest", at="w5", az=0)])
# 5 the vault: a mountain of hourglasses; on top, a golem of sand
b("The vault was under the clock tower. A mountain of hourglasses. Millions of them. Every one, someone's stolen years. And on top sat a golem made of sand. Every grain, a stolen minute.",
  set=YV, look="ct_dark", place={"aren": [-2, 6, 180], "mira": [2.4, 6.5, 180]}, frames=[MOUNT, GHEAD],
  turkeys=[GOLEM(pitch_keys=[[0, 0], ["w22", -8]])],
  do=[F("aren", "sus", 0), F("mira", "terror", 0), dict(who="aren", do="look", nod=-25, at="w6"), F("aren", "shock", "w23"), P("mira", "hands_on_head", "w23", face="terror")],
  fx=[dict(kind="aura", at="w24", **{"from": [0, GY]}, z=20, color=BLUE, dur=1.4, size=2.2)],
  life=[0, 0], sfx=[["sparkle", "w6", 0.6], ["rise", "w22", 0.8]],
  shots=[sh("aren", "close", "chest", 180, 0), prop("mount", "wide", "w6", az=0, h="chest", orbit=22), sh("mira", "close", "chest", 180, "w10"), prop("mount", "medium", "w14", az=0, h="chest", orbit=-14),
         spot(0, 4, "wide", "ground", at="w21", az=0), prop("ghead", "medium", "w27", az=0, h="ground", crash=True)])
# 6 the golem: every year has an owner, find yours
b("Every year here has an owner. Find yours, little thief, and you may leave.", set=YV, look="ct_dark",
  place={"aren": [-2, 6, 180], "mira": [2.4, 6.5, 180]}, frames=[GHEAD], turkeys=[GOLEM(pitch_keys=[[0, 0], ["w4", -10], ["w10", 5]])],
  do=[F("aren", "shock", 0), dict(who="aren", do="look", nod=-30, at=0.2), F("aren", "sus", "w8"), F("mira", "terror", 0)], life=[0, 0],
  sfx=[["thud", 0, 0.6]],
  shots=[prop("ghead", "medium", 0, az=0, h="ground", dutch=True), sh("aren", "close", "chest", 180, "w5"), prop("ghead", "medium", "w10", az=-10, h="ground")])
# 7 one hourglass had his name; almost empty
b("Aren looked closer. One hourglass had his name on it. And it was almost empty.", set=YV, look="ct_dark", place={"aren": [0.5, -6, 180]},
  turkeys=[GOLEM()], props=[dict(prop="hourglass", name="mine", pos=[0.5, -9.5, 1.2])],
  do=[F("aren", "sus", 0), dict(who="aren", do="look", nod=20, at=0.2), F("aren", "shock", "w8"), F("aren", "worried", "w12")],
  signs=[SIGN("AREN", pos=[0.5, -9.5, 3.6], show="w6", color="#facc15", size=0.6), SIGN("3 MIN", pos=[0.5, -9.5, 4.6], show="w11", color="#ef4444", size=0.6)],
  life=[0, 0], sfx=[["ding", "w6", 0.5], ["rise", "w11", 0.6]],
  shots=[sh("aren", "medium", "chest", 180, 0), dict(on="prop:mine", size="close", height="chest", at="w6", az=0, world_az=True), sh("aren", "close", "chest", 180, "w12")])
# 8 Aren: that's my life?
b("That's... my life?", set=YV, look="ct_dark", place={"aren": [0.5, -6, 180]}, turkeys=[GOLEM()],
  do=[F("aren", "teary", 0), dict(who="aren", do="hold", item="hourglass", at=0.2)], life=[0, 0],
  shots=[sh("aren", "xclose", "chest", 180, 0, handheld=True)])
# 9a the golem reaches; Aren doesn't run; he throws the coin into its chest
b("The golem reached for it. Aren didn't run. He threw the gold coin straight into the golem's chest.",
  set=YV, look="ct_dark", place={"aren": [0.5, -2, 180], "mira": [4, 3, 160]}, frames=[GHEAD, MOUNT],
  turkeys=[GOLEM(pitch_keys=[[0, 0], ["w2", -24]])],
  do=[F("aren", "terror", 0), F("aren", "angry", "w5"), dict(who="aren", do="hold", item="gold_coin", at="w6"), P("aren", "hold_forward", "w10", face="furious", keep=True),
      F("mira", "terror", 0)],
  fx=[dict(kind="bolt", at="w10", **{"from": "aren"}, to=[0, GY + 2], z_to=20, color=GOLD, dur=1.0, size=0.8, power=1.4)],
  life=[0, 0], sfx=[["thud", "w2", 0.8], ["whoosh", "w10", 0.8]],
  shots=[prop("ghead", "medium", 0, az=0, h="ground", crash=True), sh("aren", "close", "chest", 180, "w4"),
         dict(on="fx:0", size="wide", height="chest", at="w10+0.05", az=20, follow=True, world_az=True)])
# 9b light; the golem falls apart into sand; every hourglass flies home
b("The coin exploded into light. The golem fell apart into sand, and every hourglass flew home. Up the stairs, through the windows, into every old hand.",
  set=YV, look="ct_dark", place={"aren": [0.5, -2, 180], "mira": [4, 3, 160]}, frames=[GHEAD, MOUNT],
  turkeys=[GOLEM(hide="w8", pitch_keys=[[0, -24], ["w1", 6]], scale_keys=[["w3", 1.0], ["w8", 0.1]], z_keys=[["w3", GZ], ["w8", 8]])],
  do=[P("aren", "hold_forward", 0, face="furious", keep=True), F("aren", "shock", "w4"), F("aren", "joy", "w14"), F("mira", "shock", 0), F("mira", "joy", "w13")],
  fx=[dict(kind="aura", at=0.1, **{"from": [0, GY]}, z=20, color=GOLD, dur=1.4, size=3.0, sfx="whoosh"),
      dict(kind="aura", at="w4", **{"from": [0, GY]}, z=10, color=SAND, dur=2.0, size=3.0)] +
     [dict(kind="bolt", at="w%d" % (11 + k), **{"from": [(-8 + 5 * k), -22]}, z=8, to=[(-14 + 9 * k), 30], z_to=24, color=SAND, dur=1.2, size=0.5, impact=False) for k in range(4)],
  life=[0, 0], sfx=[["rise", 0, 0.9], ["thud", "w4", 1.0], ["sparkle", "w11", 0.8]],
  shots=[prop("ghead", "medium", 0, az=0, h="ground", shake=[0, 0.8]), spot(0, 2, "wide", "ground", at="w4", az=0), prop("mount", "wide", "w10", az=0, h="chest", orbit=-20),
         sh("mira", "close", "chest", 100, "w18")])
# 10 the whole city gets younger in one second; Mira laughs
b("The whole city got younger in one second. Grandmas turned into girls. Grandpas into boys. And Mira laughed for the first time.", set=DS, look="ct_dusk",
  place={"grandma": [-6, 2, 20], "mayor": [6, 3, -20], "tess": [-6, 2, 20], "kai": [6, 3, -20], "mira": [0, 4, 0], "aren": [-2.5, 6, 20]},
  do=[dict(who="tess", do="hide", at=0), dict(who="kai", do="hide", at=0), F("grandma", "shock", 0), F("mayor", "shock", 0),
      dict(who="grandma", do="hide", at="w6"), dict(who="tess", do="show", at="w6"), P("tess", "both_arms_up", "w7", face="joy"),
      dict(who="mayor", do="hide", at="w9"), dict(who="kai", do="show", at="w9"), dict(who="kai", do="jump", at="w10"), F("kai", "joy", "w9"),
      F("mira", "joy", "w14"), P("mira", "both_arms_up", "w16", face="joy"), F("aren", "happy", "w14")],
  fx=[dict(kind="aura", at="w5", **{"from": [-6, 2]}, z=2, color=SAND, dur=1.0, size=1.6, sfx="whoosh"),
      dict(kind="aura", at="w8", **{"from": [6, 3]}, z=2, color=SAND, dur=1.0, size=1.6, sfx="whoosh")],
  life=[0, 0], sfx=[["sparkle", "w6", 0.7], ["sparkle", "w9", 0.7], ["boing", "w16", 0.4]],
  shots=[spot(0, 3, "wide", "chest", az=0, orbit=-18), sh("tess", "medium", "chest", 20, "w5"), sh("kai", "medium", "chest", -20, "w8"), sh("mira", "close", "chest", 0, "w14")])
# 11 Mira: you gave everybody their years back
b("You gave everybody their years back!", set=DS, look="ct_dusk", place={"mira": [1.8, 3, 90], "aren": [-1.8, 3, -90]},
  do=[T("mira", "aren", "joy", "happy"), dict(who="mira", do="jump", at="w3")], life=[2, 1],
  shots=[sh("mira", "close", "chest", 30, 0), spot(0, 3, "medium", "chest", at="w4", az=0)])
# 12 but Aren's hourglass stayed empty: paid in full by the Ticking King
b("But Aren's hourglass stayed. Still almost empty. And on the bottom, in tiny letters: Paid in full. By the Ticking King. What did the Ticking King buy with Aren's years? Comment below.",
  set=DS, look="ct_dark", place={"aren": [0, 3, 0]},
  do=[dict(who="aren", do="hold", item="hourglass", at=0), F("aren", "sus", 0), F("aren", "sad", "w6"), F("aren", "shock", "w14"), F("aren", "angry", "w22")],
  signs=[SIGN("PAID IN FULL", over="aren", show="w12", color="#ef4444", size=0.7), SIGN("- THE TICKING KING", pos=[0, 3, 6.0], show="w15", color="#facc15", size=0.6),
         dict(text="?", pos=[0, 3, 8.2], show="w26", size=1.2)],
  life=[0, 0], sfx=[["rise", "w12", 0.7], ["thud", "w16", 0.6]],
  shots=[sh("aren", "medium", "chest", 0, 0), sh("aren", "xclose", "chest", 10, "w5"), sh("aren", "close", "chest", 0, "w12", crash=True), sh("aren", "xclose", "chest", -10, "w17"), sh("aren", "medium", "chest", 0, "w22", orbit=14)])

json.dump(dict(cine=True, cast={"aren": "criminal", "mira": "ivy", "grandma": "grandma", "mayor": "mayor", "principal": "principal", "doctor": "doctor",
                                "tess": "tess", "kai": "kai"}, beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
