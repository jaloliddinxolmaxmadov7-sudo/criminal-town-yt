"""kinetic.json for THE LAST HERO: big lyric words synced to the song (times from timings.json)."""
import json
tm = json.load(open("timings.json"))
W = [w.strip('.,!?').lower() for w in tm["words"]]
T = tm["times"]
cur = [0]


def wt(word, after=None):
    """start time of the next occurrence of `word` (searching forward)."""
    i = cur[0] if after is None else after
    while W[i] != word:
        i += 1
    cur[0] = i + 1
    return T[i][0], T[i][1], i


RED, YEL, WHT, ORG, CY = "#ff2a3a", "#ffd23a", "#ffffff", "#ff8a1a", "#7ad7ff"
txt = []


def put(t0, t1, text, color=WHT, y=0.42, size=0.13, style="pop", **k):
    txt.append(dict(t0=round(t0, 3), t1=round(t1, 3), text=text, color=color, y=y, size=size, style=style, **k))


# ---- narrator intro: small typewriter titles
a = wt("world")[0]; put(a - 0.5, a + 1.6, "IN THIS WORLD", WHT, 0.2, 0.075, "type", dur=0.5)
a = wt("hero")[0]; put(a - 0.2, a + 1.0, "EVERY TOWN HAD A HERO", YEL, 0.2, 0.07, "type", dur=0.6)
a = wt("one")[0]; put(a - 0.5, a + 0.9, "ONLY ONE", RED, 0.24, 0.12, "pop")
a = wt("criminal")[0]; put(a, a + 0.85, "A CRIMINAL", RED, 0.72, 0.14, "slam")
a = wt("liked")[0]; put(a - 0.2, a + 0.7, "NOBODY LIKED HIM", WHT, 0.2, 0.08, "type", dur=0.4)
a = wt("thanked")[0]; put(a - 0.2, a + 0.7, "NOBODY THANKED HIM", WHT, 0.2, 0.08, "type", dur=0.4)
a = wt("shadow")[0]; put(a - 0.1, a + 0.9, "THE SHADOW CAME", RED, 0.2, 0.1, "pop")
a, _, _ = wt("war"); put(a - 0.2, a + 1.2, "WAR", RED, 0.45, 0.3, "slam")
# ---- verse
a = wt("black")[0]; put(a, a + 0.9, "BLACK HOOD", WHT, 0.22)
a = wt("red")[0]; put(a, wt("hands")[1] + 0.3, "RED FIRE\nIN MY HANDS", RED, 0.24, 0.13)
a = wt("shadow")[0]; put(a, a + 1.4, "SHADOW", RED, 0.2, 0.2, "slam")
a = wt("coming")[0]; put(a, wt("land")[1] + 0.3, "COMING FOR\nTHIS LAND", WHT, 0.2, 0.11)
a = wt("every")[0]; put(a, wt("out")[1] + 0.2, "EVERY LIGHT\nGOES OUT", YEL, 0.2, 0.11)
a = wt("every")[0]; put(a, wt("shut")[1] + 0.4, "EVERY DOOR\nIS SHUT", WHT, 0.2, 0.11)
a = wt("everybody's")[0]; put(a, a + 1.2, "RUN!", RED, 0.22, 0.22, "slam")
a = wt("standing")[0]; put(a, a + 1.6, "I'M STANDING UP", YEL, 0.2, 0.1)
# ---- pre-chorus
a = wt("don't")[0]; put(a, wt("back")[1] + 0.4, "DON'T\nLOOK BACK", WHT, 0.2, 0.13, "side", align="l", x=0.07)
a = wt("don't")[0]; put(a, wt("lose")[1] + 0.4, "DON'T YOU\nDARE LOSE", RED, 0.2, 0.13)
a = wt("they")[0]; put(a, wt("hero")[1] + 0.5, "THEY NEED\nA HERO", YEL, 0.2, 0.13)
a = wt("it")[0]; put(a, wt("you")[1] + 1.2, "IT HAS TO\nBE YOU", WHT, 0.62, 0.14, "slam")
# ---- chorus
for k in range(2):
    a = wt("stand")[0]; put(a, a + 0.9, "STAND UP!", RED, 0.22, 0.16, "slam")
    a = wt("stand")[0]; put(a, a + 1.0, "STAND UP!", YEL, 0.3, 0.18, "slam")
    if k == 0:
        a = wt("this")[0]; put(a, wt("now")[1] + 0.5, "THIS TOWN\nNEEDS YOU NOW", WHT, 0.2, 0.12)
    else:
        a = wt("never")[0]; put(a, wt("bow")[1] + 0.3, "NEVER\nTAKE A BOW", WHT, 0.2, 0.13)
a = wt("all")[0]; put(a, a + 2.6, "ALL", WHT, 0.16, 0.1, "type", align="l", x=0.07, dur=0.1)
a = wt("my")[0]; put(a, a + 2.4, "MY", WHT, 0.24, 0.1, "type", align="l", x=0.07, dur=0.1)
a = wt("life")[0]; put(a, a + 2.2, "LIFE", WHT, 0.32, 0.1, "type", align="l", x=0.07, dur=0.1)
a = wt("nobody")[0]; put(a, a + 1.6, "NOBODY", CY, 0.66, 0.15, "pop")
a = wt("now")[0]; put(a, wt("got")[1] + 1.2, "NOW I'M ALL\nTHEY'VE GOT", RED, 0.2, 0.12, "slam")
# ---- breakdown
a = wt("hear")[0]; put(a, a + 2.8, "HEAR THE CITY...", WHT, 0.2, 0.09, "type", dur=1.0)
a = wt("calling")[0]; put(a, wt("name")[1] + 1.0, "CALLING\nYOUR NAME", YEL, 0.2, 0.12, "type", dur=0.8)
# ---- final chorus
a = wt("one")[0]; put(a, a + 1.4, "ONE HERO", WHT, 0.2, 0.15, "slam")
a = wt("one")[0]; put(a, a + 1.4, "ONE FIRE", ORG, 0.2, 0.15, "slam")
a = wt("one")[0]; put(a, wt("protect")[1] + 0.6, "ONE TOWN\nTO PROTECT", YEL, 0.2, 0.13, "slam")
a = wt("burn")[0]; put(a, wt("down")[1] + 1.0, "BURN THE\nSHADOW\nDOWN", RED, 0.24, 0.15, "slam")
a, b_, _ = wt("criminal")
for j, ch in enumerate("CRIMINAL"):                    # letter by letter slam, each fills the screen
    put(a + j * 0.09, a + j * 0.09 + 0.12 if j < 7 else a + 0.85, ch, RED if j % 2 else YEL, 0.45, 0.5, "slam")
a = wt("town")[0]; put(a, a + 1.6, "TOWN", YEL, 0.45, 0.32, "slam")
a = wt("in")[0]; put(a, tm["duration"], "IN THIS TOWN", WHT, 0.2, 0.09, "type", dur=0.7)

txt.sort(key=lambda d: d["t0"])
for i, d in enumerate(txt[:-1]):
    n = txt[i + 1]
    if d.get("align") == "l" and n.get("align") == "l":
        continue
    if d.get("align") == "l" and n["text"] == "NOBODY":
        continue
    d["t1"] = round(min(d["t1"], n["t0"]), 3)
hits = [t["t0"] for t in txt if t["style"] == "slam"]
war = [t["t0"] for t in txt if t["text"] == "WAR"][0]
fin = [t["t0"] for t in txt if t["text"] == "ONE HERO"][0]
kin = dict(
    text=txt,
    flash=[[war, 0.9], [22.48 + 5.6, 0.8], [fin - 0.05, 1.0], [72.4, 0.9], [76.0, 1.0]] + [[h, 0.35] for h in hits],
    shake=[[war, 26, 0.6], [22.48 + 5.6, 30, 0.7], [72.4, 34, 1.0], [73.6, 24, 0.6], [76.0, 20, 0.5]] + [[h, 10, 0.25] for h in hits],
    lines=[[25.4, 26.6, "#ff7a1a"], [45.2, 46.4, "#ff2a3a"], [62.4, 64.4, "#ff2a3a"], [64.5, 66.0, "#ffd23a"], [72.4, 73.4, "#ffd23a"]],
    rgb=[[war, 0.3], [22.48 + 5.6, 0.35], [fin, 0.3], [72.4, 0.4]],
    vignette=0.35)
json.dump(kin, open("kinetic.json", "w"), indent=1)
print(len(txt), "text items")
