import json
# SIDE CHARACTER ep4 (2026-12-14): Soul's glowing footprints lead out of Aurelis to a hidden gold cave. The biggest
# gold pile stands up: a Shadow King wearing the gold as armor ("Soul sealed me... his heirs come to feed me").
# Fire wall + Ren's red light together crack the armor; coins rain down; a stone door with Soul's and Ren's names.
B = []
def b(text, **k): B.append(dict(text=text, **k))
def sh(on=None, size="medium", h="chest", az=0, at=0, **k):
    d = dict(size=size, height=h, az=az, at=at, world_az=True, **k)
    if on is not None: d["on"] = on
    return d
def spot(x, y, size="wide", h="ground", at=0, **k): return dict(on=dict(x=x, y=y), size=size, height=h, at=at, **k)
def prop(name, size, at=0, az=0, h="chest", **k): return dict(on="prop:" + name, size=size, height=h, at=at, az=az, world_az=True, **k)
F = lambda who, face, at=0: dict(who=who, do="face", face=face, at=at)
P = lambda who, pose, at=0, face=None, **k: dict(who=who, do="pose", pose=pose, at=at, **({"face": face} if face else {}), **k)
T = lambda who, to, face, lf=None, at=0, **k: dict(who=who, do="talk", to=to, at=at, face=face, **({"listen_face": lf} if lf else {}), **k)
W = lambda who, to, at=0, **k: dict(who=who, do="walk", to=to, at=at, **k)
SIGN = lambda text, over=None, pos=None, show=0, hide=None, color="#facc15", size=0.9: dict(text=text, show=show, size=size, color=color,
        **({"over": over} if over else {"pos": pos}), **({"hide": hide} if hide else {}))
WINGS = lambda show="w0", **k: {**dict(id="wings", at="ren", trail="ren", style="wings", scale=1.0, show=show, flap=1.1, flap_amp=12, flap_base=26), **k}
TOMB = "ct_soultomb"
RED, ORANGE, GOLD, ICE = "#ff2a3a", "#ff7a1a", "#ffd23a", "#9ad8ff"
GY, GS = -12, 1.5
GUARD = lambda open_=False, **k: dict({"id": "guard_o" if open_ else "guard", "at": [0, GY, 0], "style": "boneguardian_open" if open_ else "boneguardian",
                                       "scale": GS, "z": 0.0, "hover": 0.35, "flap": 0.45}, **k)
GHEAD = dict(name="ghead", pos=[0, GY + 2, 19.5], size=[8, 7, 8])
GCHEST = dict(name="gchest", pos=[0, GY + 1, 10.5], size=[10, 6, 9])
MOUNT = dict(name="mount", pos=[0, -26, 6], size=[30, 20, 12])
SOUL = dict(name="soul", pos=[0, -42, 26], size=[14, 10, 26])
PL = {"me": [-2.4, 6, 180], "ren": [2.4, 6.5, 180]}

# 0a Ren touches the door with his name; it opens; Soul's tomb
b("Ren touched the door with his name on it. And it opened by itself. Behind it was Soul's tomb.",
  set="ct_goldvault_free", look="ct_dark", place={"ren": [1.2, -4.5, 180], "me": [-3.2, -3.5, 160]}, props=[dict(prop="door_leaf", pos=[0, -9, 0], yaw=0, hide="w9")],
  do=[dict(who="ren", do="walk", to=[0.6, -7.2], at=0), P("ren", "hold_forward", "w2", face="sus"), F("me", "worried", 0), F("ren", "shock", "w9"), F("me", "shock", "w10")],
  fx=[dict(kind="aura", at=0.1, **{"from": [0, -8.6]}, z=2, color=RED, dur=0.8, size=1.0),
      dict(kind="aura", at="w8", **{"from": [0, -9]}, z=2, color=ICE, dur=1.4, size=2.4, sfx="whoosh")],
  signs=[SIGN("SOUL", pos=[-0.9, -8.6, 3.4], hide="w9", color="#9ad8ff", size=0.6), SIGN("REN", pos=[0.9, -8.6, 3.4], hide="w9", color="#ff4a5a", size=0.6)],
  life=[0, 0], sfx=[["thud", 0.1, 0.6], ["rise", "w8", 0.8]],
  shots=[spot(0, -3, "wide", "chest", az=0, shake=[0, 0.6]), spot(0.6, -6, "medium", "chest", at="w4", az=0), spot(0, -5, "medium", "chest", at="w9", az=0), sh("me", "close", "chest", 160, "w13")])
# 0b the crystal mountain; the statue of Soul
b("A mountain of crystals, each one glowing like a memory. And above it stood Soul himself. The real statue.",
  set=TOMB, look="ct_dark", place=dict(PL), turkeys=[WINGS(flap=0.8, flap_amp=8)], frames=[MOUNT, SOUL],
  do=[F("ren", "shock", 0), F("me", "shock", 0), dict(who="ren", do="look", nod=-35, at="w11"), dict(who="me", do="look", nod=-30, at="w12")],
  fx=[dict(kind="aura", at="w10", **{"from": [0, -40]}, z=30, color=ICE, dur=3.0, size=3.2, sfx="whoosh")],
  life=[0, 0], sfx=[["sparkle", 0, 0.7], ["rise", "w11", 0.8]],
  shots=[prop("mount", "wide", 0, az=0, h="chest", orbit=22), sh("me", "close", "chest", 180, "w6"), prop("mount", "wide", "w10", az=0, h="ground", tilt=-14),
         sh("ren", "close", "chest", 180, "w16")])
# 1 Ren: he looks like me
b("He looks... like me.", set=TOMB, look="ct_dark", place=dict(PL), turkeys=[WINGS(flap=0.8, flap_amp=8)], frames=[SOUL],
  do=[F("ren", "teary", 0), dict(who="ren", do="look", nod=-30, at=0.1), F("me", "shock", "w2")], life=[0, 0],
  shots=[sh("ren", "xclose", "chest", 180, 0, handheld=True)])
# 2 the floor shook: a giant of bones rises from the crystals
b("Then the floor shook. Something huge had been sleeping under the crystals. A giant made of bones. The tomb guardian.", set=TOMB, look="ct_dark",
  place=dict(PL), turkeys=[WINGS(flap=2.0, flap_amp=16), GUARD(show="w5", z_keys=[["w5", -26], ["w12", 0]])], frames=[GHEAD, GCHEST, MOUNT],
  do=[F("me", "shock", 0), F("ren", "shock", 0), P("me", "hands_on_head", "w2", face="terror"), dict(who="ren", do="backwards", dist=2, at="w8"),
      F("ren", "terror", "w8"), dict(who="me", do="look", nod=-35, at="w13")],
  fx=[dict(kind="aura", at="w5", **{"from": [0, GY]}, z=4, color=ICE, dur=1.6, size=3.0, sfx="whoosh")],
  life=[0, 0], sfx=[["thud", 0, 1.0], ["rise", "w5", 0.9], ["thud", "w12", 1.0]],
  shots=[spot(0, 4, "wide", "ground", az=0, shake=[0, 1.2]), prop("mount", "medium", "w5", az=0, h="chest", shake=["w5", "w12"]),
         prop("ghead", "medium", "w12", az=0, h="ground", crash=True), sh("ren", "close", "chest", 180, "w16")])
# 3 the guardian: only Soul's blood may pass
b("Only Soul's blood may pass. Prove it... or join the bones.", set=TOMB, look="ct_dark", place=dict(PL),
  turkeys=[WINGS(flap=2.0, flap_amp=16), GUARD(pitch_keys=[[0, 0], ["w3", -10], ["w8", 6]])], frames=[GHEAD],
  do=[F("me", "terror", 0), F("ren", "terror", 0), dict(who="ren", do="look", nod=-35, at=0.2)], life=[0, 0], sfx=[["thud", 0, 0.6]],
  shots=[prop("ghead", "medium", 0, az=0, h="ground", dutch=True), sh("me", "close", "chest", 180, "w4"), prop("ghead", "medium", "w7", az=-10, h="ground")])
# 4 I lit my hands; but Ren stepped in front of me
b("I lit my hands. But this time, Ren stepped in front of me.", set=TOMB, look="ct_dark", place=dict(PL),
  turkeys=[WINGS(flap=1.6, flap_amp=14), GUARD()], frames=[GHEAD],
  do=[P("me", "hold_forward", 0.1, face="furious", keep=True), dict(who="ren", do="walk", to=[0.8, 3.0], at="w5"), F("ren", "angry", "w8"), F("me", "shock", "w9")],
  fx=[dict(kind="aura", at=0.1, **{"from": "me"}, color=ORANGE, dur=2.0, size=1.6, sfx="whoosh")], life=[0, 0],
  shots=[sh("me", "close", "chest", 180, 0), spot(0, 4.5, "medium", "chest", at="w5", az=0)])
# 5 Ren: it's my turn
b("It's my turn.", set=TOMB, look="ct_dark", place={"me": [-2.4, 6, 180], "ren": [0, 3.2, 180]}, turkeys=[WINGS(flap=2.0, flap_amp=18), GUARD()],
  do=[F("ren", "angry", 0), P("ren", "rest", 0, face="angry")], life=[0, 0],
  shots=[sh("ren", "close", "chest", 180, 0)])
# 6 wings wide; red light; Ren catches the fist with one hand; the bones shake; the guardian kneels
b("His wings opened wider than ever. Red light poured out of every feather. The guardian swung its giant fist, and Ren caught it. With one hand. The bones started to shake. And the guardian knelt down in front of him.",
  set=TOMB, look="ct_dark", place={"me": [-2.4, 6, 180], "ren": [0, 3.2, 180]}, frames=[GHEAD, GCHEST],
  turkeys=[WINGS(show=0, flap=2.6, flap_amp=26, scale_keys=[[0, 1.0], ["w4", 1.5]]),
           GUARD(pitch_keys=[[0, 0], ["w14", -26], ["w22", -26], ["w26", -8], ["w34", -30]], z_keys=[["w32", 0], ["w37", -6]])],
  do=[P("ren", "both_arms_up", "w2", face="redeyes", keep=True), P("ren", "hold_forward", "w19", face="redeyes", keep=True), F("me", "shock", "w20"),
      F("me", "joy", "w34")],
  fx=[dict(kind="aura", at="w2", **{"from": "ren"}, color=RED, dur=3.0, size=2.6, sfx="whoosh"),
      dict(kind="aura", at="w20", **{"from": "ren"}, color=RED, dur=1.2, size=1.4),
      dict(kind="aura", at="w26", **{"from": [0, GY]}, z=8, color=ICE, dur=1.2, size=2.0)],
  life=[0, 0], sfx=[["rise", "w2", 0.8], ["thud", "w19", 1.0], ["thud", "w27", 0.7], ["thud", "w36", 1.0]],
  shots=[sh("ren", "medium", "chest", 180, 0), spot(0, 4, "wide", "ground", at="w7", az=0, orbit=-20), prop("gchest", "medium", "w14", az=0, h="ground", shake=["w19", "w22"]),
         sh("ren", "close", "chest", 180, "w20"), spot(0, 2, "wide", "ground", at="w26", az=0, shake=["w26", "w30"]), spot(0, 3, "wide", "chest", at="w34", az=0)])
# 7 the guardian: welcome home, heir of Soul
b("Welcome home... heir of Soul.", set=TOMB, look="ct_dark", place={"me": [-2.4, 6, 180], "ren": [0, 3.2, 180]}, frames=[GHEAD],
  turkeys=[WINGS(flap=1.0, flap_amp=12), GUARD(pitch_keys=[[0, -30]], z=-6)],
  do=[F("ren", "teary", 0), P("ren", "rest", 0, face="teary"), F("me", "shock", 0)], life=[0, 0],
  shots=[spot(0, 1, "wide", "chest", az=0), sh("ren", "close", "chest", 180, "w3")])
# 8a the ribs open: Soul's treasure, gold, crowns, a glowing letter with Ren's name
b("Its ribs opened like a door. Inside was Soul's treasure. A mountain of gold, crowns, and one glowing letter with Ren's name on it.",
  set=TOMB, look="ct_dark", place={"me": [-2.4, 5, 180], "ren": [0.4, 2, 180]}, frames=[GCHEST],
  turkeys=[GUARD(hide="w2", pitch_keys=[[0, -30]], z=-6), GUARD(True, show="w2", pitch_keys=[[0, -30]], z=-6)],
  do=[F("ren", "shock", 0), F("me", "shock", "w3"), F("me", "joy", "w10"), dict(who="ren", do="hold", item="map_paper", at="w20"), F("ren", "sus", "w22")],
  fx=[dict(kind="aura", at="w2", **{"from": [0, GY + 1]}, z=8, color=GOLD, dur=1.4, size=2.4, sfx="whoosh"),
      dict(kind="aura", at="w20", **{"from": "ren"}, color=GOLD, dur=1.0, size=0.8)],
  signs=[SIGN("$$$", pos=[0, GY + 3, 13], show="w9", hide="w20", color="#4ade80", size=1.2)],
  life=[0, 0], sfx=[["rise", "w2", 0.8], ["sparkle", "w9", 0.8], ["ding", "w20", 0.6]],
  shots=[spot(0, 0, "wide", "chest", az=0, shake=[0.2, 0.9]), spot(0, -2, "wide", "ground", at="w9", az=0, orbit=-12), sh("me", "close", "chest", 180, "w13"),
         spot(0.4, 3, "medium", "chest", at="w18", az=0)])
# 8b the letter: "Your father is still alive"
b("The letter said only five words. Your father is still alive. Who is Ren's father? Comment below.",
  set=TOMB, look="ct_dark", place={"me": [-2.4, 5, 180], "ren": [0.4, 2, 180]}, turkeys=[GUARD(True, pitch_keys=[[0, -30]], z=-6)],
  do=[dict(who="ren", do="hold", item="map_paper", at=0), F("ren", "sus", 0), F("ren", "shock", "w6"), F("me", "shock", "w7"), F("ren", "teary", "w11")],
  signs=[SIGN("YOUR FATHER IS STILL ALIVE", over="ren", show="w6", color="#ffd23a", size=0.55), dict(text="?", pos=[-2.4, 5, 7.2], show="w12", size=1.2)],
  life=[0, 0], sfx=[["rise", "w6", 0.8]],
  shots=[sh("ren", "close", "chest", 180, 0), sh("ren", "xclose", "chest", 180, "w6", handheld=True), sh("me", "close", "chest", 180, "w11")])

json.dump(dict(cine=True, cast={"me": "criminal", "ren": "milo"}, beats=B), open("plan.json", "w"), indent=1)
print(len(B), "beats")
