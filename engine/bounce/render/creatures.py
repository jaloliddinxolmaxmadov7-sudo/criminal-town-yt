"""Bug creatures for the cooties story (2026-11-19): chunky Roblox-style bugs built from bevelled parts.

Styles (all face +y at yaw 0, base at z = 0, kid-sized so `scale` sets the size the same way turkeys do):
  beetle      a kid turned into a beetle: green shell, big cartoon eyes      ("beetle:#ef4444" adds a cap in that colour)
  ladybug     red shell with black dots                                       ("ladybug:sash" adds the mayor's sash)
  firefly     dark body, glowing yellow tail, flapping wings (fly it with "z")
  cootie      the small cootie bug that spreads it (green, big eyes); scale 0.3-0.5 for swarms
  queen       the Cootie Queen: crowned, angry face, purple-spotted, big wings; use scale 3.5-4.5
  dog         a friendly brown dog with floppy ears and a red collar (scale 0.8)
  gatekeeper  the maze's stone giant ("gatekeeper[:reach|:wide][:red]"); use scale 3.5-4.5

Wing pivots are empties named "bugwing_L/R"; sets.prop() keyframes their flap along the prop's path.
Used through the turkey/creature system: plan beat "turkeys": [{"id": "q", "style": "queen", "scale": 4, ...}].
"""
import math

import proplib

STYLES = ("shadowking", "sandgolem", "boneguardian", "boneguardian_open", "wings", "imp", "slime", "warden", "beetle", "ladybug", "firefly", "cootie", "queen", "dog", "gatekeeper", "dragon", "golddragon", "bigslime", "safemonster", "heli", "bubbles", "demon", "treegiant")


def _eyes(k, x0, y, z, r=0.32, angry=False):
    for sx in (-1, 1):
        k.sphere(r, (sx * x0, y, z), "#ffffff", scale=(1, 0.55, 1.15), rough=0.3)
        k.sphere(r * 0.48, (sx * x0 * 0.92, y + r * 0.42, z - r * 0.15), "#111111", scale=(1, 0.5, 1), rough=0.2)
        k.sphere(r * 0.14, (sx * x0 * 0.86, y + r * 0.62, z), "#ffffff", rough=0.2)           # catch-light
        if angry:
            k.box((r * 2.2, 0.18, 0.2), (sx * x0, y + 0.05, z + r * 1.25), "#111111", rot=(0, sx * 22, 0), bevel=0.05)


def _legs(k, color, n=3, half_w=1.1, ys=(0.9, 0.0, -0.9), z=0.75, thick=0.22, reach=0.9):
    for sx in (-1, 1):
        for y in ys[:n]:
            k.box((reach, thick, thick), (sx * (half_w + reach / 2 - 0.1), y, z), color, rot=(0, sx * -20, 0), bevel=0.06)
            k.box((thick, thick, z + 0.1), (sx * (half_w + reach - 0.15), y, (z + 0.1) / 2), color, bevel=0.06)


def _antennae(k, x0, y, z, color, tip, length=1.1):
    for sx in (-1, 1):
        k.box((0.1, 0.1, length), (sx * x0, y + 0.25, z + length / 2), color, rot=(-25, sx * 20, 0), bevel=0.03)
        k.sphere(0.16, (sx * (x0 + 0.2), y + 0.55, z + length * 0.95), tip)


def _wings(k, x0, y, z, L, W, color="#dff6ff", emit=0.35, tilt=20):
    """Two wing pivots (bugwing_L / bugwing_R) at the back; each holds a translucent-looking pane + a vein."""
    import bpy
    for sx, nm in ((-1, "L"), (1, "R")):
        piv = bpy.data.objects.new("bugwing_" + nm, None)
        bpy.context.scene.collection.objects.link(piv)
        piv.parent = k.root
        piv.location = (sx * x0, y, z)
        piv["side"] = sx
        w = k.sphere(1.0, (0, 0, 0), color, scale=(L / 2, W / 2, 0.05), emit=emit, rough=0.2)   # oval wing
        v = k.box((L * 0.85, 0.08, 0.07), (0, 0, 0), "#7dd3fc", bevel=0.02)                     # vein
        for o in (w, v):
            o.parent = piv
            o.location = (sx * L / 2, -W * 0.3, 0.0 if o is w else 0.05)
            o.rotation_euler = (0, 0, math.radians(sx * -tilt))


def beetle(k, cap=None, shell="#2fa84f", dots=None):
    dark = "#14532d" if not dots else "#111111"
    k.box((2.3, 3.0, 0.6), (0, -0.1, 0.75), "#1f2937", bevel=0.2)                          # belly
    k.sphere(1.45, (0, -0.25, 1.35), shell, scale=(0.95, 1.2, 0.62), rough=0.25)           # shell
    k.box((0.09, 3.2, 0.12), (0, -0.25, 2.25), dark, rot=(0, 0, 0), bevel=0.02)             # wing-case split
    if dots:
        for (x, y) in ((-0.7, 0.4), (0.7, 0.4), (-0.85, -0.7), (0.85, -0.7), (-0.4, -1.5), (0.4, -1.5), (0, 0.9)):
            k.sphere(0.28, (x, y - 0.25, 2.0 - 0.15 * abs(x)), "#111111", scale=(1, 1, 0.45), rough=0.3)
    k.box((1.5, 1.2, 1.15), (0, 1.7, 1.3), "#1f2937", bevel=0.3)                            # head
    _eyes(k, 0.42, 2.25, 1.55, r=0.3)
    k.box((0.5, 0.1, 0.12), (0, 2.32, 0.95), "#111111", bevel=0.03)                         # mouth
    _antennae(k, 0.35, 1.9, 1.85, "#111111", "#111111")
    _legs(k, "#111111", half_w=1.0, ys=(0.8, -0.1, -1.0), z=0.7)
    if cap:                                                                                 # the kid's cap
        k.box((1.3, 1.2, 0.45), (0, 1.65, 2.05), cap, bevel=0.15)
        k.box((1.2, 0.8, 0.12), (0, 2.4, 1.86), cap, bevel=0.04)


def ladybug(k, sash=False):
    beetle(k, shell="#e11d2e", dots=True)
    if sash:
        k.box((0.35, 0.12, 2.6), (0, 0.5, 1.75), "#facc15", rot=(55, 0, 90), bevel=0.04)


def firefly(k):
    k.box((1.3, 1.4, 1.1), (0, 0.4, 1.5), "#3f2a1d", bevel=0.3)                             # thorax
    k.box((1.15, 1.8, 1.0), (0, -1.1, 1.35), "#fde047", emit=3.0, bevel=0.35)               # glowing tail
    k.box((1.1, 1.0, 1.0), (0, 1.5, 1.6), "#1f2937", bevel=0.3)                             # head
    k.box((1.25, 0.5, 0.25), (0, 1.3, 2.15), "#ef4444", bevel=0.08)                         # red head shield
    _eyes(k, 0.32, 2.0, 1.65, r=0.26)
    _antennae(k, 0.25, 1.6, 2.0, "#111111", "#111111", length=1.0)
    _legs(k, "#111111", half_w=0.6, ys=(0.7, 0.2, -0.3), z=0.85, thick=0.16, reach=0.6)
    _wings(k, 0.35, 0.2, 2.1, 2.3, 1.3)


def cootie(k):
    k.sphere(1.0, (0, -0.1, 1.15), "#5fd13f", scale=(1.0, 1.2, 0.85), rough=0.4)            # round body
    for (x, y, z) in ((-0.55, -0.6, 1.7), (0.6, -0.2, 1.8), (0.0, -1.1, 1.3), (0.7, -0.9, 1.1)):
        k.sphere(0.22, (x, y, z), "#3c9a2a", scale=(1, 1, 0.5), rough=0.4)
    k.sphere(0.75, (0, 1.05, 1.4), "#7ee05a", rough=0.4)                                     # head
    _eyes(k, 0.3, 1.62, 1.55, r=0.3)
    k.box((0.45, 0.1, 0.1), (0, 1.78, 1.05), "#14532d", bevel=0.03)
    _antennae(k, 0.3, 1.05, 2.0, "#14532d", "#a3e635", length=0.9)
    _legs(k, "#14532d", half_w=0.85, ys=(0.6, -0.1, -0.8), z=0.6, thick=0.17, reach=0.7)


def queen(k):
    body, spot, dark = "#4fbf35", "#7c3aed", "#14532d"
    k.sphere(1.3, (0, -1.4, 1.5), body, scale=(1.0, 1.35, 0.8), rough=0.35)                 # abdomen
    k.box((2.1, 1.6, 1.6), (0, 0.4, 1.7), body, bevel=0.4)                                   # thorax
    for (x, y, z) in ((-0.7, -1.2, 2.3), (0.75, -1.8, 2.1), (0.1, -2.5, 1.8), (-0.9, -2.2, 1.3), (0.9, -0.7, 2.2)):
        k.sphere(0.3, (x, y, z), spot, scale=(1, 1, 0.5), rough=0.3)
    k.box((2.0, 1.7, 1.7), (0, 1.75, 2.35), "#5fd13f", bevel=0.45)                           # big head
    _eyes(k, 0.48, 2.6, 2.55, r=0.38, angry=True)
    k.box((1.0, 0.12, 0.2), (0, 2.66, 1.85), "#111111", bevel=0.04)                          # frown
    for sx in (-1, 1):                                                                       # mandibles
        k.box((0.25, 0.8, 0.25), (sx * 0.45, 2.75, 1.55), dark, rot=(0, 0, sx * 25), bevel=0.08)
    gold = "#facc15"
    k.box((1.5, 1.2, 0.3), (0, 1.75, 3.35), gold, bevel=0.08)                                # crown band
    for i, x in enumerate((-0.55, 0.0, 0.55)):
        k.cyl(0.22, 0.6, (x, 1.75 + (0.35 if i == 1 else 0.0), 3.75), gold, r2=0.02, sides=4, bevel=0.0)
        k.sphere(0.1, (x, 2.3, 3.4), ("#ef4444", "#3b82f6", "#ef4444")[i])
    _antennae(k, 0.55, 1.75, 3.3, dark, "#a3e635", length=1.3)
    _legs(k, dark, half_w=1.0, ys=(0.9, 0.0, -0.9), z=1.0, thick=0.3, reach=1.2)
    _wings(k, 0.6, -0.2, 2.6, 3.2, 1.8, color="#e9d5ff", emit=0.4, tilt=25)


def dog(k, coat="#c58a50"):
    k.box((1.3, 2.6, 1.2), (0, 0, 1.55), coat, bevel=0.3)                                  # body
    k.box((1.15, 1.1, 1.05), (0, 1.55, 2.35), coat, bevel=0.3)                             # head
    k.box((0.7, 0.7, 0.5), (0, 2.25, 2.15), "#e8c79c", bevel=0.18)                         # snout
    k.sphere(0.16, (0, 2.62, 2.3), "#111111", rough=0.3)                                   # nose
    k.box((0.4, 0.04, 0.12), (0, 2.6, 1.98), "#7f1d1d", bevel=0.03)                        # mouth
    k.box((0.3, 0.15, 0.32), (0, 2.5, 1.8), "#f472b6", bevel=0.08)                         # tongue
    for sx in (-1, 1):
        k.sphere(0.13, (sx * 0.3, 2.1, 2.6), "#111111", rough=0.2)                         # eyes
        k.sphere(0.04, (sx * 0.27, 2.21, 2.65), "#ffffff", rough=0.2)
        k.box((0.3, 0.45, 0.7), (sx * 0.62, 1.4, 2.5), "#7c4a24", rot=(0, sx * -15, 0), bevel=0.1)   # floppy ears
        for y in (0.9, -0.9):
            k.box((0.38, 0.38, 1.0), (sx * 0.4, y, 0.5), coat, bevel=0.1)                  # legs
            k.box((0.42, 0.5, 0.18), (sx * 0.4, y + 0.08, 0.09), "#e8c79c", bevel=0.06)    # paws
    k.box((0.22, 0.9, 0.22), (0, -1.6, 2.2), coat, rot=(-40, 0, 0), bevel=0.08)            # tail
    k.box((1.2, 0.2, 0.25), (0, 1.0, 2.0), "#ef4444", bevel=0.06)                          # collar


def gatekeeper(k, pose="down", red=False):
    """The maze's Gatekeeper (2026-11-20): a hunched stone giant, mossy, heavy brow, glowing eyes (cyan, or red when
    it hunts), a big nose (it sniffs) and arms so long the fists hang by its ankles. Kid-sized like the other
    creatures: about 7.3 tall at scale 1, so scale 3.5-4.5 makes it 26-33 studs (the maze walls are 36).
    pose: "down" (arms hanging), "reach" (both arms straight forward, hands open), "wide" (arms out to the sides,
    wall to wall). Build variants and swap them with show/hide to change pose or eye colour."""
    import bpy
    st, st2, moss = "#a2a6aa", "#b3b6b8", "#4f9a3f"
    eye = "#ff2a2a" if red else "#5ef2ff"
    dark = eye                                                         # cracks glow with the eyes (reads at night)
    for sx in (-1, 1):                                                                    # legs + feet
        k.box((1.2, 1.3, 2.4), (sx * 0.8, -0.1, 1.3), st, rough=0.9, bevel=0.12)
        k.box((1.5, 1.9, 0.6), (sx * 0.8, 0.15, 0.3), st2, rough=0.9, bevel=0.12)
        k.box((0.7, 0.12, 0.07), (sx * 0.8, 0.56, 1.6), dark, emit=2.5, rough=0.9, bevel=0.0)       # knee crack
    k.box((2.9, 1.5, 0.9), (0, -0.1, 2.9), st2, rough=0.9, bevel=0.15)                   # hips
    k.box((3.8, 2.1, 2.9), (0, 0.1, 4.7), st, rot=(10, 0, 0), rough=0.9, bevel=0.2)       # hunched torso
    k.box((1.6, 0.12, 0.08), (0.6, 1.2, 4.2), dark, rot=(10, 0, 20), emit=2.5, rough=0.9, bevel=0.0)    # cracks
    k.box((0.08, 0.12, 1.0), (-0.9, 1.2, 5.2), dark, rot=(10, 12, 0), emit=2.5, rough=0.9, bevel=0.0)
    for sx in (-1, 1):                                                                    # mossy shoulders
        k.box((1.5, 1.9, 0.5), (sx * 1.6, 0.0, 6.25), moss, rough=0.95, bevel=0.15)
    k.box((2.2, 2.0, 1.8), (0, 0.75, 6.8), st2, rough=0.9, bevel=0.2)                     # head
    k.box((2.4, 0.7, 0.55), (0, 1.75, 7.35), st, rough=0.9, bevel=0.12)                   # heavy brow
    for sx in (-1, 1):
        k.box((0.6, 0.12, 0.3), (sx * 0.5, 1.78, 6.95), eye, emit=9.0, rough=0.4, bevel=0.03)   # glowing eyes
    k.box((0.55, 0.7, 0.75), (0, 1.95, 6.55), st, rough=0.9, bevel=0.12)                  # big nose
    k.box((1.3, 0.12, 0.14), (0, 1.77, 6.0), "#2b2f36", rough=0.9, bevel=0.0)                  # stone mouth slit
    k.box((1.2, 1.4, 0.4), (0.2, 0.6, 7.85), moss, rough=0.95, bevel=0.12)                # moss on its head
    for sx, nm in ((-1, "L"), (1, "R")):                                                  # long arms on pivots
        piv = bpy.data.objects.new("gk_arm_" + nm, None)
        bpy.context.scene.collection.objects.link(piv)
        piv.parent = k.root
        piv.location = (sx * 2.35, 0.2, 6.0)
        parts = [k.box((1.1, 1.1, 2.8), (0, 0, -1.4), st, rough=0.9, bevel=0.12),        # upper arm
                 k.box((1.2, 1.2, 2.6), (0, 0.05, -4.0), st2, rough=0.9, bevel=0.12),     # forearm
                 k.box((1.6, 1.4, 1.3), (0, 0.1, -5.9), st, rough=0.9, bevel=0.15),       # big hand
                 k.box((0.35, 0.4, 0.8), (-0.5, 0.55, -6.7), st2, rough=0.9, bevel=0.06),  # fingers
                 k.box((0.35, 0.4, 0.8), (0.0, 0.6, -6.75), st2, rough=0.9, bevel=0.06),
                 k.box((0.35, 0.4, 0.8), (0.5, 0.55, -6.7), st2, rough=0.9, bevel=0.06),
                 k.box((0.6, 0.12, 0.07), (0.1, 0.6, -2.6), dark, emit=2.5, rough=0.9, bevel=0.0)]    # elbow crack
        for o in parts:
            loc = o.location.copy()
            o.parent = piv
            o.location = loc
        if pose == "reach":
            piv.rotation_euler = (math.radians(95), 0, math.radians(sx * 6))
        elif pose == "wide":
            piv.rotation_euler = (math.radians(-15), math.radians(sx * 95), 0)
        else:
            piv.rotation_euler = (math.radians(6), math.radians(sx * 6), 0)


def dragon(k, mood="angry", gold=False):
    """The lake dragon (2026-12-12): a long-necked water serpent rising out of the water, head ~11 up at scale 1
    (use scale 4-5), coils breaking the surface behind it. mood: "angry" (glowing orange eyes, heavy brows),
    "sad" (droopy brows, big blue tears), "happy" (closed smiling eyes, grin). Faces +y."""
    body, belly, fin, dark = "#1aa7b0", "#c8f7ea", "#7c3aed", "#0b5f6e"
    if gold:   # 2026-12-14 golddragon: the treasure dragon lying on its gold mountain
        body, belly, fin, dark = "#d9a21e", "#fff0b0", "#b3261e", "#5a3a08"
    n = 12
    pts = []
    for i in range(n + 1):
        u = i / n
        z = -1.0 + 11.0 * u
        y = 1.5 * math.sin(u * math.pi * 1.35) - 0.4 + 1.4 * u * u
        pts.append((y, z, 1.45 - 0.5 * u))
    for i, (y, z, r) in enumerate(pts):
        k.sphere(r, (0, y, z), body, scale=(1.0, 1.0, 1.15), rough=0.35, emit=0.12)
        k.sphere(r * 0.8, (0, y + r * 0.42, z), belly, scale=(0.85, 0.75, 1.1), rough=0.4, emit=0.1)
        if i % 2 == 0 and i < n:
            k.box((0.16, 1.1, 1.0), (0, y - r - 0.3, z + 0.2), fin, rot=(35, 0, 0), emit=0.6, bevel=0.05)   # dorsal fins
    hy, hz = pts[-1][0] + 0.9, pts[-1][1] + 0.5
    k.box((2.4, 2.6, 1.9), (0, hy, hz), body, rough=0.35, emit=0.12, bevel=0.45)                    # skull
    k.box((1.8, 2.2, 1.0), (0, hy + 2.0, hz - 0.15), body, rough=0.35, emit=0.12, bevel=0.3)        # snout
    k.box((1.6, 2.6, 0.5), (0, hy + 1.5, hz - 0.95), belly, rough=0.4, emit=0.1, bevel=0.18)        # jaw
    for sx in (-1, 1):
        k.sphere(0.14, (sx * 0.45, hy + 3.1, hz + 0.1), "#083344")                                  # nostrils
        k.cyl(0.26, 2.0, (sx * 0.8, hy - 1.2, hz + 1.5), "#fde68a", rot=(-40, sx * 14, 0), r2=0.03, sides=8, emit=0.3, bevel=0.0)  # horns
        k.sphere(1.0, (sx * 1.55, hy - 0.5, hz + 0.1), fin, scale=(0.14, 1.0, 1.25), emit=0.6)      # ear frills
        k.box((0.07, 0.07, 2.2), (sx * 0.95, hy + 2.6, hz - 1.4), "#a5f3fc", rot=(20, sx * 28, 0), emit=0.5, bevel=0.0)  # whiskers
        ex, ey, ez = sx * 0.78, hy + 1.02, hz + 0.45
        if mood == "happy":
            k.box((0.7, 0.16, 0.16), (ex, ey + 0.32, ez + 0.05), "#083344", rot=(0, sx * -12, 0), bevel=0.05)
            k.box((0.3, 0.16, 0.16), (ex - sx * 0.3, ey + 0.32, ez - 0.1), "#083344", rot=(0, sx * 40, 0), bevel=0.05)
            k.box((0.3, 0.16, 0.16), (ex + sx * 0.3, ey + 0.32, ez - 0.1), "#083344", rot=(0, sx * -40, 0), bevel=0.05)
            k.sphere(0.3, (sx * 1.0, hy + 1.2, hz - 0.3), "#f9a8d4", scale=(1, 0.4, 0.7), emit=0.4)  # blush
        else:
            col = "#ffb020" if mood == "angry" else "#7dd3fc"
            k.sphere(0.48, (ex, ey, ez), col, scale=(1, 0.6, 1.1), rough=0.2, emit=5.0 if mood == "angry" else 2.5)
            k.sphere(0.2, (ex * 0.95, ey + 0.26, ez - (0.0 if mood == "angry" else 0.12)), "#111111", scale=(0.7, 0.5, 1.4), rough=0.2)
            k.sphere(0.07, (ex * 0.9, ey + 0.35, ez + 0.15), "#ffffff", emit=1.0)
            tilt = 24 if mood == "angry" else -22                                                   # brows
            k.box((1.0, 0.5, 0.28), (ex, ey + 0.1, ez + 0.62), dark, rot=(0, sx * tilt, 0), bevel=0.08)
            if mood == "sad":                                                                       # tears
                for j, (dz, r) in enumerate(((-0.75, 0.26), (-1.6, 0.34), (-2.9, 0.42))):
                    k.sphere(r, (ex * (1.05 + 0.08 * j), ey + 0.35, ez + dz), "#60d5ff", scale=(0.8, 0.8, 1.35), rough=0.1, emit=2.2)
    if mood == "happy":                                                                             # grin
        k.box((1.3, 0.14, 0.16), (0, hy + 3.12, hz - 0.62), "#083344", bevel=0.04)
        for sx in (-1, 1):
            k.box((0.45, 0.14, 0.16), (sx * 0.78, hy + 3.05, hz - 0.5), "#083344", rot=(0, sx * -35, 0), bevel=0.04)
    elif mood == "sad":
        k.box((1.1, 0.14, 0.14), (0, hy + 3.12, hz - 0.68), "#083344", bevel=0.04)
        for sx in (-1, 1):
            k.box((0.4, 0.14, 0.14), (sx * 0.68, hy + 3.05, hz - 0.8), "#083344", rot=(0, sx * 35, 0), bevel=0.04)
    else:
        for x in (-0.6, -0.2, 0.2, 0.6):                                                            # teeth
            k.cyl(0.13, 0.45, (x, hy + 2.95, hz - 0.72), "#ffffff", r2=0.01, sides=6, rot=(180, 0, 0), bevel=0.0)
    for (y, R, r) in ((-6.0, 3.2, 1.15), (-12.5, 2.5, 0.95), (-18.0, 1.8, 0.75)):                   # coils behind
        k.torus(R, r, (0, y, -0.9), body, rot=(0, 90, 0), seg=24, ring=10, rough=0.35, emit=0.12)
        k.box((0.16, 1.3, 1.0), (0, y, R + r - 0.9), fin, emit=0.6, bevel=0.05)
    k.box((0.2, 2.6, 2.4), (0, -22.0, 0.6), fin, rot=(-30, 0, 0), emit=0.6, bevel=0.08)             # tail fin
    for a in range(0 if gold else 10):                                                              # foam ring
        ang = a * 0.628
        k.sphere(0.6, (math.cos(ang) * 2.2, math.sin(ang) * 2.2, -0.85), "#e0fbff", scale=(1, 1, 0.4), emit=0.6)


def bigslime(k, mood="sleep"):
    """THE MONEY TOWER floor-1 guardian (2026-12-14): a huge glossy green slime blob (~2.6 wide, 2 tall at scale 1),
    gold coins and a crown stuck inside it, drips down the sides. mood: "sleep" (closed eyes, drool bubble),
    "eye" (one big eye open, one shut), "angry" (both eyes wide, mouth open). Faces +y."""
    body, deep, coin = "#3fe08a", "#1fa860", "#ffd257"
    k.sphere(1.35, (0, 0, 1.0), body, scale=(1.0, 0.95, 0.78), rough=0.08, emit=0.35)
    k.sphere(0.95, (0, 0, 1.75), body, scale=(1.0, 0.95, 0.85), rough=0.08, emit=0.35)
    k.sphere(1.45, (0, 0, 0.25), deep, scale=(1.05, 1.0, 0.25), rough=0.1, emit=0.25)          # puddle base
    for (x, y, z) in ((-0.6, 0.3, 0.9), (0.5, -0.2, 1.2), (0.1, 0.5, 0.6), (-0.2, -0.6, 1.5), (0.7, 0.4, 0.5)):
        k.cyl(0.18, 0.04, (x, y, z), coin, rot=(60, 20, 0), emit=1.0)                         # coins inside
    k.cyl(0.3, 0.25, (0.2, -0.3, 1.9), coin, emit=0.8)                                        # a swallowed crown
    for a in range(7):                                                                        # drips
        ang = a * 0.9
        k.sphere(0.22, (math.cos(ang) * 1.25, math.sin(ang) * 1.2, 0.55), body, scale=(1, 1, 1.6), emit=0.35, rough=0.08)
    ey, ez = 1.05, 1.55
    for sx in (-1, 1):
        shut = mood == "sleep" or (mood == "eye" and sx < 0)
        if shut:
            k.box((0.5, 0.08, 0.1), (sx * 0.45, ey, ez), "#0e3a22", bevel=0.03)
            k.box((0.18, 0.08, 0.1), (sx * 0.45 + 0.24, ey, ez - 0.07), "#0e3a22", rot=(0, 40, 0), bevel=0.03)
            k.box((0.18, 0.08, 0.1), (sx * 0.45 - 0.24, ey, ez - 0.07), "#0e3a22", rot=(0, -40, 0), bevel=0.03)
        else:
            r = 0.36 if mood == "eye" else 0.3
            k.sphere(r, (sx * 0.45, ey - 0.05, ez), "#ffffff", scale=(1, 0.5, 1.1), rough=0.2)
            k.sphere(r * 0.5, (sx * 0.45, ey + 0.1, ez - 0.03), "#101010", scale=(1, 0.5, 1.1), rough=0.2)
            k.sphere(r * 0.15, (sx * 0.42, ey + 0.16, ez + 0.08), "#ffffff", emit=1.0)
            if mood == "angry":
                k.box((0.55, 0.1, 0.12), (sx * 0.45, ey, ez + 0.42), "#0e3a22", rot=(0, sx * 25, 0), bevel=0.03)
    if mood == "angry":
        k.sphere(0.45, (0, ey - 0.1, 1.0), "#0e3a22", scale=(1.2, 0.4, 0.7))                     # open mouth
    else:
        k.box((0.6, 0.08, 0.08), (0, ey, 1.08), "#0e3a22", bevel=0.03)
        if mood == "sleep":
            k.sphere(0.22, (0.45, ey + 0.1, 1.05), "#bfffe0", rough=0.05, emit=0.6)              # drool bubble


def safemonster(k, mood="angry"):
    """THE MONEY TOWER floor-3 guardian (2026-12-14): a living bank vault - a huge steel safe on stubby legs with
    a combination dial for a nose, two glowing eyes, rivets, gold trim and a mouth of coin teeth. ~4.4 wide, 5 tall
    at scale 1. mood: "angry" (red eyes, jaw shut), "open" (jaw dropped, dark mouth full of coin teeth),
    "cry" (blue eyes, big tears, coins pouring out of the open mouth). Faces +y."""
    steel, dark, trim, coin = "#5e6670", "#2c3138", "#d9a62a", "#ffd257"
    for sx in (-1, 1):                                                       # stubby legs
        k.box((1.0, 1.2, 0.9), (sx * 1.4, 0, 0.45), dark, bevel=0.2)
    k.box((4.4, 3.6, 4.0), (0, 0, 2.9), steel, rough=0.3, bevel=0.35)        # body
    k.box((4.5, 3.7, 0.25), (0, 0, 4.85), trim, rough=0.25, emit=0.3, bevel=0.08)
    k.box((4.5, 3.7, 0.25), (0, 0, 0.95), trim, rough=0.25, emit=0.3, bevel=0.08)
    for x in (-1.9, 1.9):
        for z in (1.4, 2.4, 3.4, 4.4):
            k.sphere(0.1, (x, 1.82, z), trim, emit=0.4)                       # rivets
    eye_col = {"angry": "#ff3344", "open": "#ff3344", "cry": "#7dd3fc"}[mood]
    for sx in (-1, 1):
        k.cyl(0.42, 0.12, (sx * 1.0, 1.82, 4.1), dark, rot=(90, 0, 0))
        k.sphere(0.3, (sx * 1.0, 1.9, 4.1), eye_col, scale=(1, 0.4, 1), emit=6.0)
        if mood in ("angry", "open"):
            k.box((0.9, 0.12, 0.2), (sx * 1.0, 1.9, 4.6), dark, rot=(0, sx * 20, 0), bevel=0.03)
        else:
            k.box((0.9, 0.12, 0.2), (sx * 1.0, 1.9, 4.6), dark, rot=(0, sx * -18, 0), bevel=0.03)
            for j, (dz, r) in enumerate(((-0.55, 0.18), (-1.2, 0.24), (-2.1, 0.3))):
                k.sphere(r, (sx * 1.05, 1.95, 4.1 + dz), "#60d5ff", scale=(0.8, 0.8, 1.3), rough=0.1, emit=2.2)
    k.torus(0.55, 0.08, (0, 1.86, 3.1), trim, rot=(90, 0, 0), emit=0.6)       # the dial (nose)
    k.cyl(0.45, 0.15, (0, 1.85, 3.1), "#c0c6cc", rot=(90, 0, 0), rough=0.2)
    for a in range(8):
        k.box((0.05, 0.05, 0.22), (0.3 * math.cos(a * 0.785), 1.95, 3.1 + 0.3 * math.sin(a * 0.785)), dark, rot=(0, -a * 45, 0), bevel=0.0)
    if mood == "angry":
        k.box((3.0, 0.15, 0.6), (0, 1.85, 1.9), dark, bevel=0.05)             # shut jaw seam
        for x in (-1.2, -0.6, 0.0, 0.6, 1.2):
            k.cone(0.16, 0.4, (x, 1.95, 2.05), coin, rot=(180, 0, 0), emit=0.8)
    else:
        k.box((3.2, 1.0, 1.4), (0, 1.5, 1.75), "#0a0a10", bevel=0.1)          # open mouth
        for x in (-1.3, -0.65, 0.0, 0.65, 1.3):
            k.cone(0.2, 0.5, (x, 1.98, 2.4), coin, rot=(180, 0, 0), emit=0.9)  # upper coin teeth
            k.cone(0.2, 0.45, (x + 0.3, 1.98, 1.1), coin, emit=0.9)             # lower coin teeth
        k.box((3.4, 1.6, 0.3), (0, 2.3, 1.0), steel, rot=(-25, 0, 0), bevel=0.1)   # dropped jaw plate
        if mood == "cry":
            for j in range(10):                                                # coins pouring out
                k.cyl(0.22, 0.06, (-0.9 + 0.2 * j, 2.6 + 0.25 * (j % 3), 1.4 - 0.12 * j), coin, rot=(70, j * 20, 0), emit=1.0)


def heli(k, tank=False):
    """The mayor's golden water helicopter (2026-12-12): ~13 long, skids at z = 0, faces +y. Rotors are named
    spin_* and spin on their own. "heli:tank" hangs a big water tank on a cable under it."""
    import bpy
    gold, dark, glass = "#facc15", "#3f3f5a", "#7dd3fc"
    k.box((3.4, 5.6, 3.2), (0, 0.4, 2.6), gold, rough=0.25, emit=0.15, bevel=0.7)                    # cabin
    k.box((3.0, 2.2, 1.9), (0, 2.5, 3.0), glass, rough=0.1, emit=0.35, bevel=0.5)                    # windshield
    for sx in (-1, 1):
        k.box((0.12, 2.0, 1.4), (sx * 1.72, 0.6, 3.0), glass, rough=0.1, emit=0.35, bevel=0.05)
        k.box((0.3, 6.0, 0.3), (sx * 1.6, 0.5, 0.15), dark, bevel=0.1)                               # skids
        for y in (-1.2, 2.0):
            k.box((0.2, 0.2, 1.0), (sx * 1.5, y, 0.65), dark, bevel=0.05)
    k.box((1.0, 6.5, 1.0), (0, -5.0, 3.3), gold, rough=0.25, emit=0.15, bevel=0.3)                   # tail boom
    k.box((0.3, 1.6, 2.4), (0, -8.0, 4.3), "#ef4444", bevel=0.1)                                     # tail fin
    k.box((3.42, 1.0, 0.5), (0, 0.2, 1.5), "#ef4444", bevel=0.08)                                    # stripe
    k.cyl(0.35, 0.9, (0, 0.2, 4.65), dark, sides=10)                                                 # mast
    for nm, loc, L, rot in (("spin_main", (0, 0.2, 5.15), 13.0, (0, 0, 0)), ("spin_tail", (0.5, -8.0, 4.3), 3.0, (0, math.radians(90), 0))):
        piv = bpy.data.objects.new(nm, None)
        bpy.context.scene.collection.objects.link(piv)
        piv.parent = k.root
        piv.location = loc
        piv.rotation_euler = rot
        for a in (0, 90):
            o = k.box((L, 0.5 if L > 5 else 0.3, 0.1), (0, 0, 0), dark, bevel=0.03)
            o.parent = piv
            o.location = (0, 0, 0)
            o.rotation_euler = (0, 0, math.radians(a))
        d = k.cyl(L / 2, 0.04, (0, 0, 0), "#cbd5e1", sides=24, rough=0.3, emit=0.15, bevel=0.0)      # blur disc
        d.parent = piv
        d.location = (0, 0, -0.05)
    if tank:
        k.box((0.1, 0.1, 4.6), (0, 0.2, -1.6), dark, bevel=0.0)                                      # cable
        k.cyl(1.9, 2.8, (0, 0.2, -5.2), "#f97316", r2=2.3, sides=16, rough=0.4, bevel=0.1)           # big bucket
        k.cyl(2.2, 0.2, (0, 0.2, -3.85), "#38d6f2", sides=16, rough=0.1, emit=0.8, bevel=0.0)
        k.torus(2.3, 0.14, (0, 0.2, -3.8), dark, seg=24, ring=6)


def bubbles(k):
    """Boiling water: a patch of white-cyan bubbles and foam on the surface (scale 3-6, hover it)."""
    import random
    rng = random.Random(5)
    for i in range(26):
        a, r = rng.uniform(0, 6.283), rng.uniform(0.2, 3.2)
        s = rng.uniform(0.25, 0.75)
        k.sphere(s, (math.cos(a) * r, math.sin(a) * r, rng.uniform(-0.1, 0.5)), rng.choice(("#e0fbff", "#a5f3fc", "#ffffff")),
                 rough=0.15, emit=1.2)
    k.cyl(3.6, 0.1, (0, 0, 0.0), "#bff6ff", sides=20, rough=0.2, emit=0.8, bevel=0.0)


def warden(k):
    """RIFTWALKER's Sand Warden (2026-12-12): a giant brass clock robot. Boxy brass body with a clock face on the chest,
    gear shoulders, a cracked glass head with two red lamp eyes, long piston arms with claw hands. About 8 tall at
    scale 1 (scale 3-4 for a giant)."""
    br, br2, dk, glass = "#c9973a", "#8a6a2a", "#2b2230", "#ffe9b0"
    for sx in (-1, 1):
        k.box((1.1, 1.2, 2.8), (sx * 0.9, 0, 1.4), br2, rough=0.5, bevel=0.1)
        k.box((1.5, 1.8, 0.5), (sx * 0.9, 0.2, 0.25), dk, rough=0.6, bevel=0.1)
    k.box((3.6, 2.2, 3.4), (0, 0, 4.6), br, rough=0.35, bevel=0.2)
    k.box((2.2, 0.2, 2.2), (0, 1.15, 4.8), glass, emit=0.6, rough=0.3, bevel=0.05)      # clock face
    k.box((0.18, 0.1, 0.9), (0, 1.27, 5.1), dk, bevel=0.0)
    k.box((0.7, 0.1, 0.18), (0.3, 1.27, 4.8), dk, bevel=0.0)
    for sx in (-1, 1):
        k.box((1.4, 1.4, 1.4), (sx * 2.3, 0, 6.0), br2, rough=0.4, bevel=0.2)            # gear shoulders
        k.box((0.7, 0.7, 3.6), (sx * 2.5, 0.3, 3.9), br, rough=0.4, bevel=0.1)          # piston arms
        k.box((1.1, 1.0, 0.8), (sx * 2.5, 0.5, 1.8), dk, rough=0.5, bevel=0.1)          # claws
    k.box((2.2, 2.0, 1.8), (0, 0.2, 7.3), br2, rough=0.4, bevel=0.2)                    # head
    for sx in (-1, 1):
        k.box((0.5, 0.12, 0.4), (sx * 0.5, 1.25, 7.4), "#ff3a2a", emit=8.0, rough=0.3, bevel=0.02)
    k.box((0.25, 0.25, 1.2), (0, 0.2, 8.7), br, bevel=0.05)                              # antenna key
    k.box((0.8, 0.2, 0.5), (0, 0.2, 9.4), br, bevel=0.05)


def _feather(k, L, W, color, emit=0.0, bend=0.18, cup=0.12, thick=0.06, rough=0.55):
    """One 3D feather: a tapered, pointed vane that curves along its length and cups across its width, with
    real thickness (solidify) and a raised shaft. Built along local +X (base at 0, tip at L), width along Z."""
    import bpy
    import bmesh
    bm = bmesh.new()
    nu, nv = 10, 5
    rows = []
    for a in range(nu + 1):
        u = a / nu
        prof = math.sin(math.pi * min(1.0, u * 1.08) ** 0.75) * (1 - 0.25 * u)       # narrow base, full middle, pointed tip
        w = W * max(0.04, prof)
        row = []
        for b in range(nv + 1):
            v = b / nv * 2 - 1
            x = u * L
            z = v * w / 2
            y = -bend * L * u * u - cup * W * (1 - v * v)                                 # curve back + cup
            row.append(bm.verts.new((x, y, z)))
        rows.append(row)
    for a in range(nu):
        for b in range(nv):
            bm.faces.new((rows[a][b], rows[a + 1][b], rows[a + 1][b + 1], rows[a][b + 1]))
    me = bpy.data.meshes.new("feather")
    bm.to_mesh(me)
    bm.free()
    for poly in me.polygons:
        poly.use_smooth = True
    from proplib import _m
    me.materials.append(_m(color, rough, emit))
    ob = bpy.data.objects.new("feather", me)
    bpy.context.scene.collection.objects.link(ob)
    sol = ob.modifiers.new("solid", "SOLIDIFY")
    sol.thickness = thick
    sol.offset = 0.0
    ob.parent = k.root
    return ob


def wings(k, color="#1a0f1f"):
    """Jon's wings v2 (2026-12-13): real 3D feathered wings on two flapping pivots (bugwing_L / bugwing_R).
    Each wing: a curved three-bone arm, two rows of rounded coverts, 9 secondaries and 9 long primaries that
    fan out, dark at the root fading to deep crimson, with glowing red tips. z 0 = the actor's feet."""
    import bpy
    dark, mid, crim, tip = color, "#3a0f22", "#7a1028", "#ff2a3a"
    for sx, nm in ((-1, "L"), (1, "R")):
        piv = bpy.data.objects.new("bugwing_" + nm, None)
        bpy.context.scene.collection.objects.link(piv)
        piv.parent = k.root
        piv.location = (sx * 0.75, -0.62, 4.15)
        piv["side"] = sx

        piv.scale = (sx, 1, 1)                      # the left wing is the right wing mirrored

        def put(ob, x, z, ang, roll=0.0, yoff=0.0):
            ob.parent = piv
            ob.location = (x, yoff, z)
            ob.rotation_euler = (math.radians(roll), math.radians(-ang), 0)
            return ob
        # the arm: shoulder -> elbow -> wrist -> tip, as tapered bones
        bones = [((0.0, 0.0), (1.9, 1.2)), ((1.9, 1.2), (4.1, 1.6)), ((4.1, 1.6), (5.9, 0.9))]
        for (x0, z0), (x1, z1) in bones:
            Lb = math.hypot(x1 - x0, z1 - z0)
            ang = math.degrees(math.atan2(z1 - z0, x1 - x0))
            b = k.cyl(0.26, Lb, (0, 0, 0), dark, r2=0.18, sides=12, rough=0.6)
            b.parent = piv
            b.location = ((x0 + x1) / 2, 0.0, (z0 + z1) / 2)
            b.rotation_euler = (0, math.radians(90 - ang), 0)
        # primaries: long, fanned from the wrist/hand, pointing outward and down
        for n in range(9):
            t = n / 8
            bx, bz = 4.1 + 1.8 * t, 1.6 - 0.7 * t
            ang = 20 - 75 * t                       # degrees from horizontal (outward up -> down)
            L = 3.8 + 1.6 * math.sin(math.pi * (0.25 + 0.6 * t))
            f = _feather(k, L, 0.85, crim if n % 2 else mid, bend=0.12, cup=0.15)
            put(f, bx, bz, ang, roll=6, yoff=-0.05 * n)
            g = _feather(k, L * 0.32, 0.6, tip, emit=3.5, bend=0.05, cup=0.1, thick=0.04)   # glowing tip
            ra = math.radians(ang)
            put(g, bx + math.cos(ra) * L * 0.7, bz + math.sin(ra) * L * 0.7, ang, roll=6, yoff=0.12 - 0.05 * n)
        # secondaries: along the forearm, hanging down and back
        for n in range(9):
            t = n / 8
            bx, bz = 1.6 + 2.5 * t, 1.1 + 0.5 * t
            ang = -95 + 30 * t
            f = _feather(k, 3.0 + 0.4 * t, 0.9, mid if n % 2 else dark, bend=0.1, cup=0.14)
            put(f, bx, bz, ang, roll=4, yoff=0.12)
        # coverts: two rows of short rounded feathers over the arm
        for row, (Lc, zoff) in enumerate(((1.7, -0.1), (1.1, 0.25))):
            for n in range(8):
                t = n / 7
                bx, bz = 0.6 + 4.8 * t, 1.1 + 0.5 * math.sin(math.pi * t) + zoff
                f = _feather(k, Lc, 0.75, dark if row else mid, bend=0.06, cup=0.12, thick=0.07)
                put(f, bx, bz, -80 + 25 * t, roll=3, yoff=0.2 + 0.08 * row)
    # glowing red eyes are drawn on the face texture now (face "redeyes"), not floating boxes


def imp(k):
    """A small townsfolk imp: purple body, horns, yellow eyes, little tail (knee-high to a person)."""
    body, horn, eye = "#7a3fb0", "#f1e6c8", "#ffe14a"
    k.box((1.0, 0.8, 1.1), (0, 0, 0.75), body, rough=0.6, bevel=0.15)
    k.box((1.1, 0.95, 0.9), (0, 0.05, 1.7), body, rough=0.6, bevel=0.2)
    for sx in (-1, 1):
        k.box((0.18, 0.18, 0.5), (sx * 0.35, 0.05, 2.35), horn, rot=(0, sx * -20, 0), bevel=0.05)
        k.box((0.22, 0.08, 0.16), (sx * 0.22, 0.52, 1.8), eye, emit=4.0, bevel=0.02)
        k.box((0.25, 0.25, 0.5), (sx * 0.3, 0, 0.25), body, bevel=0.05)
    k.box((0.12, 0.9, 0.12), (0, -0.7, 0.6), body, rot=(30, 0, 0), bevel=0.04)


def slime(k):
    """A friendly glowing slime that hops around the market."""
    k.box((1.4, 1.4, 1.0), (0, 0, 0.5), "#5ef2a0", emit=0.6, rough=0.2, bevel=0.35)
    for sx in (-1, 1):
        k.box((0.18, 0.08, 0.25), (sx * 0.3, 0.71, 0.65), "#123020", bevel=0.02)



def boneguardian(k, open_=False):
    """BONE TOWN guardian: a 15-stud giant built entirely from bones - thick bone legs, a vertebra spine, a ribcage
    (closed, or swung open with a mountain of glowing gold inside), long arms with bony hands, and a big skull
    with glowing eyes and a wide grin of SQUARE teeth (the same teeth as the bone-eating kids). +y = its front."""
    B, Bd, gold = "#efe4c8", "#cfc2a0", "#ffcf3a"
    for sx in (-1, 1):                                       # legs
        k.cyl(0.55, 4.8, (sx * 1.6, 0, 2.6), B, r2=0.55, rough=0.5)
        for z in (0.25, 5.0):
            k.sphere(0.8, (sx * 1.6, 0, z), B, rough=0.5)
        k.box((1.6, 2.4, 0.5), (sx * 1.6, 0.6, 0.25), Bd, rough=0.6)                # feet
    k.box((4.6, 2.0, 1.4), (0, 0, 5.6), Bd, rough=0.6, bevel=0.3)                    # pelvis
    for j in range(7):                                       # spine
        k.box((0.9, 0.9, 0.7), (0, -0.9, 6.6 + j * 0.85), B, rough=0.5, bevel=0.15)
    import math as _m
    for j in range(5):                                       # ribcage: 5 rib pairs
        z = 8.0 + j * 0.95
        R = 2.6 - abs(j - 1.5) * 0.25
        for sx in (-1, 1):
            for q in range(7):
                a = _m.radians(-90 + q * 28)                 # from the spine (back) round to the front
                swing = 55 if open_ else 0                   # the cage opens like doors
                ax = sx * R * _m.cos(a)
                ay = -0.9 + R * (1 + _m.sin(a)) * 0.6
                if open_:
                    ca, sa = _m.cos(_m.radians(sx * swing)), _m.sin(_m.radians(sx * swing))
                    px, py = sx * 0.5, -0.9
                    ax, ay = px + (ax - px) * ca - (ay - py) * sa, py + (ax - px) * sa + (ay - py) * ca
                k.box((0.45, 0.45, 0.35), (ax, ay, z), B, rough=0.5, bevel=0.12)
    if not open_:
        k.box((0.6, 0.4, 4.2), (0, 2.25, 9.9), B, rough=0.5, bevel=0.15)            # sternum
    else:
        for j in range(26):                                  # the treasure inside the chest
            gx = ((j * 37) % 17) / 17.0 * 3.2 - 1.6
            gy = ((j * 53) % 13) / 13.0 * 1.6 - 0.3
            gz = 7.6 + ((j * 29) % 11) / 11.0 * 3.6
            k.box((0.55, 0.55, 0.3), (gx, gy, gz), gold, rot=(0, 0, j * 23), emit=2.5, bevel=0.05)
        k.sphere(1.1, (0, 0.2, 8.3), gold, scale=(1.4, 0.9, 0.8), emit=2.0)
    import bpy as _bpy
    for sx in (-1, 1):                                       # shoulders, arms, hands (on swinging pivots)
        before = set(_bpy.data.objects)
        k.sphere(0.85, (sx * 3.0, -0.4, 12.6), B, rough=0.5)
        k.cyl(0.42, 4.0, (sx * 3.6, -0.2, 10.4), B, rot=(0, sx * 12, 0), r2=0.42, rough=0.5)
        k.sphere(0.6, (sx * 4.0, -0.1, 8.4), B, rough=0.5)
        k.cyl(0.36, 3.6, (sx * 4.3, 0.4, 6.6), B, rot=(-12, sx * 6, 0), r2=0.36, rough=0.5)
        k.box((1.2, 1.0, 0.9), (sx * 4.5, 0.8, 4.7), Bd, rough=0.6, bevel=0.2)
        for f in range(3):
            k.box((0.25, 0.25, 1.0), (sx * 4.5 + (f - 1) * 0.35, 1.1, 3.9), B, rough=0.5, bevel=0.08)
        piv = _bpy.data.objects.new("bugwing_arm" + ("L" if sx < 0 else "R"), None)
        _bpy.context.scene.collection.objects.link(piv)
        piv.parent = k.root
        piv.location = (sx * 3.0, -0.4, 12.6)
        piv["side"] = sx
        piv["axis"] = "x"
        piv["amp"] = 16.0
        piv["rate"] = 0.45
        for ob in set(_bpy.data.objects) - before - {piv}:
            ob.parent = piv
            ob.location = (ob.location[0] - sx * 3.0, ob.location[1] + 0.4, ob.location[2] - 12.6)
    k.box((0.8, 0.8, 1.0), (0, -0.5, 13.3), B, rough=0.5)                            # neck
    k.box((4.4, 3.8, 3.6), (0, 0, 15.6), B, rough=0.45, bevel=0.6)                   # skull
    for sx in (-1, 1):
        k.box((1.2, 0.3, 1.2), (sx * 1.0, 1.82, 16.2), "#1a1020", rough=0.9, bevel=0.2)   # eye sockets
        k.sphere(0.32, (sx * 1.0, 1.95, 16.2), "#ffd36a", emit=12.0)                     # glowing eyes
    k.box((0.5, 0.3, 0.7), (0, 1.85, 15.3), "#1a1020", rough=0.9, bevel=0.1)              # nose hole
    k.box((3.4, 0.4, 1.5), (0, 1.75, 14.2), "#1a1020", rough=0.9, bevel=0.2)              # mouth
    for q in range(6):                                       # SQUARE teeth, top and bottom
        x = -1.35 + q * 0.54
        k.box((0.46, 0.25, 0.55), (x, 1.98, 14.6), "#ffffff", rough=0.3, bevel=0.04)
        k.box((0.46, 0.25, 0.5), (x, 1.98, 13.85), "#ffffff", rough=0.3, bevel=0.04)


def shadowking(k, sand=False):
    """THE LAST HERO villain: a 20-stud shadow titan over the city - smoky black armour with glowing red cracks,
    a horned crown, burning red eyes, a torn cape and huge clawed arms that swing (bugwing_arm pivots, axis x).
    +y = its front."""
    import bpy as _bpy
    import math as _m
    D, D2, R = "#2a2033", "#3d2c4a", "#ff2236"
    if sand:   # 2026-12-14 RIFTWALKER ep6: the sand golem of the vault of stolen years (sandstone, glowing blue cracks)
        D, D2, R = "#c9a265", "#a8844a", "#5ad0ff"
    for sx in (-1, 1):                                       # legs
        k.box((1.9, 2.0, 6.0), (sx * 1.7, 0, 3.0), D, rough=0.7, bevel=0.4)
        k.box((2.3, 2.9, 0.9), (sx * 1.7, 0.5, 0.45), D2, rough=0.6, bevel=0.3)           # boots
        k.box((2.1, 2.2, 1.0), (sx * 1.7, 0.15, 5.4), D2, rough=0.6, bevel=0.3)           # knee plates
        k.box((0.18, 0.08, 3.2), (sx * 1.7, 1.03, 3.0), R, emit=8.0)                     # leg cracks
    k.box((5.4, 2.6, 1.6), (0, 0, 6.6), D2, rough=0.6, bevel=0.4)                        # belt
    k.box((1.4, 0.2, 1.0), (0, 1.35, 6.6), R, emit=6.0, bevel=0.1)                        # buckle
    k.box((6.4, 3.4, 6.2), (0, 0, 10.4), D, rough=0.65, bevel=0.9)                        # chest
    for j, (cx, cz, rz) in enumerate([(-1.2, 11.2, 25), (0.9, 10.2, -30), (0.2, 12.4, 70), (-0.6, 9.1, -60), (1.8, 12.0, 15)]):
        k.box((0.16, 0.08, 1.9), (cx, 1.74, cz), R, rot=(0, rz, 0), emit=9.0)            # glowing chest cracks
    k.sphere(0.9, (0, 1.6, 10.6), R, scale=(1, 0.4, 1), emit=10.0)                       # heart core
    for sx in (-1, 1):                                       # cape (torn strips behind)
        for q in range(4):
            x = sx * (0.6 + q * 0.75)
            k.box((0.7, 0.15, 7.5 - q * 0.9 - (q % 2) * 0.8), (x, -1.9, 9.3 - q * 0.3), "#8a6a38" if sand else "#2a0a12", rough=0.9, rot=(8, 0, 0))
    for sx in (-1, 1):                                       # shoulders + arms + claws on pivots
        before = set(_bpy.data.objects)
        k.sphere(1.5, (sx * 3.9, 0, 12.9), D2, rough=0.6)
        for q in range(3):
            k.cone(0.35, 1.3, (sx * (3.6 + q * 0.5), -0.2 + q * 0.2, 14.3), D, rot=(0, sx * -25, 0))   # shoulder spikes
        k.cyl(0.85, 4.4, (sx * 4.6, 0.2, 10.4), D, r2=0.75, rot=(0, sx * 10, 0), rough=0.7)
        k.box((0.12, 0.06, 2.8), (sx * 4.6, 1.0, 10.4), R, emit=7.0)
        k.sphere(0.9, (sx * 5.0, 0.4, 8.0), D2, rough=0.6)
        k.cyl(0.75, 3.8, (sx * 5.3, 1.0, 6.1), D, r2=0.9, rot=(-14, sx * 5, 0), rough=0.7)
        k.box((2.0, 1.8, 1.4), (sx * 5.5, 1.6, 3.9), D2, rough=0.6, bevel=0.3)           # fist
        for f in range(4):
            k.cone(0.22, 1.3, (sx * 5.5 + (f - 1.5) * 0.45, 2.4, 3.2), R, rot=(-150, 0, 0), emit=4.0)   # red claws
        piv = _bpy.data.objects.new("bugwing_arm" + ("L" if sx < 0 else "R"), None)
        _bpy.context.scene.collection.objects.link(piv)
        piv.parent = k.root
        piv.location = (sx * 3.9, 0, 12.9)
        piv["side"] = sx
        piv["axis"] = "x"
        piv["amp"] = 20.0
        piv["rate"] = 0.6
        for ob in set(_bpy.data.objects) - before - {piv}:
            ob.parent = piv
            ob.location = (ob.location[0] - sx * 3.9, ob.location[1], ob.location[2] - 12.9)
    k.box((1.6, 1.6, 1.0), (0, 0, 13.9), D2, rough=0.6)                                 # neck
    k.box((3.6, 3.2, 3.4), (0, 0.2, 15.8), D, rough=0.55, bevel=0.7)                     # head
    k.box((3.0, 0.3, 0.7), (0, 1.75, 16.3), "#050307", rough=0.9)                        # visor slit
    for sx in (-1, 1):
        k.sphere(0.36, (sx * 0.8, 1.85, 16.3), R, scale=(1.4, 0.6, 0.8), emit=16.0)      # burning eyes
        k.cyl(0.45, 3.0, (sx * 1.5, 0, 18.6), D, rot=(0, sx * 28, 0), r2=0.03)                   # big horns
        k.cyl(0.25, 1.6, (sx * 0.7, 0.4, 18.2), R, rot=(0, sx * 10, 0), r2=0.03, emit=5.0)       # crown spikes
    k.cone(0.3, 2.0, (0, 0.5, 18.5), R, emit=6.0)
    k.box((2.4, 0.25, 0.5), (0, 1.78, 14.9), R, emit=7.0, bevel=0.05)                    # glowing jaw line


def _pivot(k, name, loc, side, axis=None, amp=None, rate=None, out=None):
    import bpy as _bpy
    piv = _bpy.data.objects.new(name, None)
    _bpy.context.scene.collection.objects.link(piv)
    piv.parent = k.root
    piv.location = loc
    piv["side"] = side
    if axis:
        piv["axis"] = axis
    if amp is not None:
        piv["amp"] = amp
    if rate is not None:
        piv["rate"] = rate
    if out is not None:
        piv["out"] = out
    return piv


def _into(piv, before):
    import bpy as _bpy
    for ob in set(_bpy.data.objects) - before - {piv}:
        if ob.parent is None or ob.parent == piv.parent:
            ob.parent = piv
            ob.location = (ob.location[0] - piv.location[0], ob.location[1] - piv.location[1], ob.location[2] - piv.location[2])


def demon(k):
    """EGG DAY villain monster (2026-12-17): a winged demon ~13 tall at scale 1 (feet at z 0, +y front): coal-black
    muscled body with glowing orange cracks, curled horns, burning yellow eyes, a fanged grin, clawed hands, a spiked
    tail and two huge bat wings on flapping pivots (bugwing_L / bugwing_R). Flies: give it "z" and "hover"."""
    import bpy as _bpy
    B, B2, G, M = "#1c1216", "#33202a", "#ff7a1a", "#5a1020"
    for sx in (-1, 1):                                                      # legs (digitigrade)
        k.box((1.1, 1.2, 3.0), (sx * 1.0, -0.2, 4.6), B, rough=0.6, bevel=0.35)
        k.box((0.9, 1.0, 2.6), (sx * 1.0, 0.3, 1.9), B2, rot=(-14, 0, 0), rough=0.6, bevel=0.3)
        k.box((1.1, 1.6, 0.5), (sx * 1.0, 0.7, 0.25), B, rough=0.6, bevel=0.2)
        for f in range(3):
            k.cone(0.14, 0.5, (sx * 1.0 + (f - 1) * 0.32, 1.6, 0.25), "#e8dcc0", rot=(-90, 0, 0))
        k.box((0.08, 0.05, 2.0), (sx * 1.0, 0.42, 4.6), G, emit=7.0)
    k.box((3.2, 2.0, 1.3), (0, 0, 6.5), B2, rough=0.6, bevel=0.4)          # hips
    k.box((4.6, 2.8, 4.2), (0, 0, 9.0), B, rough=0.55, bevel=0.8)          # chest
    for (cx, cz, rz) in [(-0.9, 9.6, 30), (0.8, 8.6, -35), (0.1, 10.4, 80), (-0.4, 7.9, -60)]:
        k.box((0.12, 0.06, 1.5), (cx, 1.42, cz), G, rot=(0, rz, 0), emit=9.0)
    k.sphere(0.6, (0, 1.35, 9.2), G, scale=(1, 0.4, 1), emit=12.0)          # burning core
    for sx in (-1, 1):                                                      # arms + claws
        k.sphere(1.0, (sx * 2.7, 0, 10.6), B2, rough=0.6)
        k.cyl(0.6, 3.2, (sx * 3.2, 0.2, 8.6), B, r2=0.5, rot=(0, sx * 14, 0), rough=0.6)
        k.cyl(0.5, 2.8, (sx * 3.6, 0.9, 6.2), B2, r2=0.55, rot=(-20, sx * 6, 0), rough=0.6)
        k.box((1.1, 1.0, 0.9), (sx * 3.7, 1.5, 4.8), B, rough=0.6, bevel=0.25)
        for f in range(4):
            k.cone(0.13, 0.9, (sx * 3.7 + (f - 1.5) * 0.28, 2.1, 4.3), "#e8dcc0", rot=(-140, 0, 0))
    k.cyl(0.7, 0.8, (0, 0.1, 11.5), B2, rough=0.6)                          # neck
    k.box((2.4, 2.4, 2.4), (0, 0.3, 13.0), B, rough=0.5, bevel=0.6)        # head
    k.box((1.8, 1.0, 1.0), (0, 1.4, 12.4), B2, rough=0.5, bevel=0.3)       # jaw / snout
    for x in (-0.6, -0.2, 0.2, 0.6):
        k.cone(0.12, 0.42, (x, 1.92, 12.05), "#fff4dc", rot=(180, 0, 0))   # fangs
    k.box((1.5, 0.08, 0.14), (0, 1.92, 12.3), G, emit=8.0)                  # glowing mouth line
    for sx in (-1, 1):
        k.sphere(0.3, (sx * 0.6, 1.5, 13.35), "#ffe14a", scale=(1.4, 0.5, 0.7), emit=18.0)   # eyes
        k.box((0.9, 0.3, 0.25), (sx * 0.6, 1.5, 13.75), B, rot=(0, sx * 22, 0), bevel=0.06)  # brows
        k.cyl(0.38, 2.2, (sx * 1.2, 0.0, 14.8), "#2a1a12", rot=(-30, sx * 40, 0), r2=0.04, sides=10)   # horns
        k.cyl(0.22, 1.2, (sx * 2.1, -0.5, 15.9), "#2a1a12", rot=(-70, sx * 20, 0), r2=0.02, sides=8)
    for q in range(7):                                                      # spiked tail
        t = q / 6
        k.sphere(0.45 - 0.05 * q, (0, -1.4 - 1.1 * q, 6.4 - 1.2 * t + 0.9 * t * t), B2, rough=0.6)
    k.cone(0.5, 1.0, (0, -9.3, 6.6), G, rot=(-90, 0, 0), emit=6.0)
    for sx, nm in ((-1, "L"), (1, "R")):                                    # bat wings
        before = set(_bpy.data.objects)
        piv = _pivot(k, "bugwing_" + nm, (sx * 1.6, -1.2, 10.4), sx)
        for (x0, z0, x1, z1, r) in [(0, 0, 3.5, 2.5, 0.28), (3.5, 2.5, 7.5, 3.6, 0.22), (7.5, 3.6, 11.0, 2.4, 0.16)]:
            L = math.hypot(x1 - x0, z1 - z0)
            b = k.cyl(r, L, (sx * (x0 + x1) / 2, 0, (z0 + z1) / 2), B, r2=r * 0.8, sides=10, rough=0.6)
            b.rotation_euler = (0, math.radians(sx * (90 - math.degrees(math.atan2(z1 - z0, x1 - x0)))), 0)
        for (fx, fz, L, ang) in [(7.5, 3.6, 7.0, -70), (7.5, 3.6, 8.2, -95), (7.5, 3.6, 7.2, -120), (3.5, 2.5, 6.4, -110)]:
            f = k.cyl(0.11, L, (0, 0, 0), B, r2=0.04, sides=8, rough=0.6)
            ra = math.radians(ang)
            f.location = (sx * (fx + math.cos(ra) * L / 2 * 0.3), 0, fz + math.sin(ra) * L / 2)
            f.rotation_euler = (0, math.radians(sx * (90 - ang)), 0)
        for (cx, cz, sw, sh) in [(5.0, 1.0, 5.4, 4.6), (9.0, 0.6, 3.8, 5.4), (2.2, 0.4, 3.2, 3.6)]:
            k.sphere(1.0, (sx * cx, 0.05, cz), M, scale=(sw / 2, 0.06, sh / 2), rough=0.7, emit=0.5)   # membrane
            k.box((0.06, 0.08, sh * 0.8), (sx * cx, 0.1, cz), G, emit=2.5)                          # glowing veins
        _into(piv, before)
        piv.scale = (1, 1, 1)


def treegiant(k):
    """EGG DAY hero monster (2026-12-17): the stick grown into a forest giant ~22 tall at scale 1, rising out of the
    water (base at z 0 = the water line): a twisted bark trunk-body with a kind face carved in it (glowing green eyes),
    root legs, a huge leafy crown with glowing seed-lights, and SIX long branch arms with leafy hands on swinging
    pivots (bugwing_arm*, axis x, each its own speed) so the arms never stop moving. +y = front."""
    import bpy as _bpy
    BK, BK2, LF, LF2, GL = "#5a3a22", "#7a5232", "#2f8a3a", "#4fc25a", "#9dff7a"
    for q in range(7):                                                      # roots spreading on the water
        a = q * 2 * math.pi / 7 + 0.3
        k.cyl(0.9, 6.0, (math.cos(a) * 3.0, math.sin(a) * 3.0, 0.4), BK, r2=0.25, rot=(0, 80, math.degrees(a)), rough=0.9, sides=10)
    for i in range(10):                                                     # twisted trunk
        t = i / 9
        z = 1.0 + 13.0 * t
        r = 3.2 - 1.0 * t
        k.cyl(r, 1.7, (0.35 * math.sin(t * 5), 0.25 * math.cos(t * 4), z), BK if i % 2 else BK2, r2=r * 0.95, rough=0.95, sides=14)
    for q in range(10):                                                     # bark ridges
        a = q * 0.63
        k.box((0.35, 0.3, 11.0), (math.cos(a) * 2.75, math.sin(a) * 2.75, 7.5), BK2, rot=(0, 0, math.degrees(a)), rough=0.95, bevel=0.1)
    fy = 2.55                                                               # face on the front of the trunk
    for sx in (-1, 1):
        k.sphere(0.55, (sx * 0.95, fy, 11.6), "#1a0f08", scale=(1.2, 0.4, 0.9))
        k.sphere(0.36, (sx * 0.95, fy + 0.18, 11.6), GL, scale=(1.2, 0.4, 0.9), emit=14.0)
        k.box((1.2, 0.4, 0.3), (sx * 0.95, fy + 0.1, 12.35), BK2, rot=(0, sx * -10, 0), bevel=0.1)
    k.box((1.6, 0.35, 0.3), (0, fy + 0.1, 10.1), "#1a0f08", bevel=0.1)
    k.sphere(0.5, (0, fy + 0.2, 10.95), BK2, scale=(0.8, 0.8, 1.0))       # nose knot
    for (x, y, z, r) in [(0, 0, 17.5, 5.6), (-4.6, -0.5, 16.0, 3.8), (4.6, -0.5, 16.2, 3.9), (0, -3.0, 18.2, 4.2),
                         (-2.6, 2.4, 19.4, 3.3), (2.8, 2.0, 19.8, 3.2), (0, 0.5, 21.6, 3.0)]:
        k.sphere(r, (x, y, z), LF if (x + z) % 2 < 1 else LF2, scale=(1, 1, 0.8), rough=0.8, emit=0.15)
    for i in range(16):                                                     # glowing seed-lights in the crown
        a, zz = i * 2.4, 15.5 + (i * 0.9) % 6
        k.sphere(0.3, (math.cos(a) * 5.0, math.sin(a) * 4.0 + 1.0, zz), GL, emit=10.0)
    arms = [(-1, 12.5, 0.55, 0.5), (1, 12.5, 0.6, 0.45), (-1, 9.5, 0.75, 0.62), (1, 9.5, 0.7, 0.7), (-1, 6.8, 0.5, 0.85), (1, 6.8, 0.55, 0.8)]
    for n, (sx, z0, rate, ph) in enumerate(arms):
        before = set(_bpy.data.objects)
        piv = _pivot(k, "bugwing_arm%d" % n, (sx * 2.4, 0.6, z0), sx, axis="x", amp=22.0 + 4 * n, rate=rate, out=8.0)
        reach = 7.5 - 0.5 * (n // 2)
        lift = 2.5 - 1.6 * (n // 2)
        segs = [(0, 0, reach * 0.5, lift * 0.6), (reach * 0.5, lift * 0.6, reach, lift)]
        for (x0, z_0, x1, z1) in segs:
            L = math.hypot(x1 - x0, z1 - z_0)
            b = k.cyl(0.65 if x0 == 0 else 0.48, L, (sx * 2.4 + sx * (x0 + x1) / 2, 0.6 + 0.6 * (x1 / reach), z0 + (z_0 + z1) / 2), BK, r2=0.45 if x0 == 0 else 0.3, sides=10, rough=0.95)
            b.rotation_euler = (0, math.radians(sx * (90 - math.degrees(math.atan2(z1 - z_0, x1 - x0)))), 0)
        hx, hz = sx * (2.4 + reach), z0 + lift
        k.sphere(0.8, (hx, 1.4, hz), BK2, rough=0.9)                        # hand knot
        for f in range(4):                                                  # twig fingers
            ang = -40 + f * 27
            ra = math.radians(ang)
            fc = k.cyl(0.16, 1.8, (hx + sx * math.cos(ra) * 0.9, 1.8, hz + math.sin(ra) * 0.9), BK2, r2=0.05, sides=6, rough=0.9)
            fc.rotation_euler = (0, math.radians(sx * (90 - ang)), 0)
        k.sphere(1.1, (hx + sx * 0.6, 1.2, hz + 1.0), LF2, scale=(1, 0.8, 0.7), emit=0.2, rough=0.8)
        _into(piv, before)


def build(style_spec, loc=(0, 0, 0), yaw=0.0, scale=1.0):
    style, _, arg = str(style_spec).partition(":")
    k = proplib.Kit("bug_" + style)
    if style == "wings":
        wings(k)
    elif style == "shadowking":
        shadowking(k)
    elif style == "sandgolem":
        shadowking(k, sand=True)
    elif style == "boneguardian":
        boneguardian(k)
    elif style == "boneguardian_open":
        boneguardian(k, open_=True)
    elif style == "imp":
        imp(k)
    elif style == "slime":
        slime(k)
    elif style == "warden":
        warden(k)
    elif style == "beetle":
        beetle(k, cap=arg or None)
    elif style == "ladybug":
        ladybug(k, sash=(arg == "sash"))
    elif style == "firefly":
        firefly(k)
    elif style == "cootie":
        cootie(k)
    elif style == "queen":
        queen(k)
    elif style == "dog":
        dog(k)
    elif style == "gatekeeper":                      # "gatekeeper", "gatekeeper:reach", "gatekeeper:wide:red"
        opts = arg.split(":") if arg else []
        gatekeeper(k, pose=next((o for o in opts if o in ("down", "reach", "wide")), "down"), red="red" in opts)
    elif style == "dragon":
        dragon(k, mood=arg or "angry")
    elif style == "bigslime":
        bigslime(k, mood=arg or "sleep")
    elif style == "safemonster":
        safemonster(k, mood=arg or "angry")
    elif style == "golddragon":
        dragon(k, mood=arg or "angry", gold=True)
    elif style == "heli":
        heli(k, tank=(arg == "tank"))
    elif style == "bubbles":
        bubbles(k)
    elif style == "demon":
        demon(k)
    elif style == "treegiant":
        treegiant(k)
    else:
        raise ValueError("unknown creature style %r" % style_spec)
    k.root.location = loc
    k.root.rotation_euler = (0, 0, math.radians(yaw))
    k.root.scale = (scale, scale, scale)
    return k.root


def is_bug(style_spec):
    return str(style_spec).partition(":")[0] in STYLES
