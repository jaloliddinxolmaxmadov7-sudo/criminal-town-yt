"""Aqua kit (2026-12-12, "the lake dragon"): a big city on another world, built around a giant glowing lake.

    m = A.materials(lk)
    A.tower(B, m, rng, x, y, s, kind, z0)      one other-world building: "mush" (mushroom tower), "spire" (stacked
                                               crystal-topped tower with a floating ring), "pod" (round pod on a
                                               stalk), "block" (stepped block with glowing windows)
    A.district(B, m, rng, x0, y0, x1, y1, ...) fills a rectangle with towers
    A.island(B, m, rng, x, y, z, r)            a floating rock island with a crystal on top
    A.planet(x, y, z, r)                       a ringed planet in the sky
    A.pipe_x / A.pipe_y(B, m, ...)             big copper water pipes on supports
    A.lamp(B, m, x, y)                         crystal street lamp
    A.shore(rng, lk, level)                    the whole lake-shore plaza set (level 0 = full lake, 1 = almost dry)
    A.street(rng, lk)                          a city street
    A.aerial(rng, lk, level)                   the whole city around the round lake, from above
    A.terrace(rng, lk)                         the mayor's golden terrace high above the city

Sets: render/setlib/aqua_shore(.py/.json), aqua_shore_low, aqua_street, aqua_aerial, aqua_aerial_low, aqua_terrace.
Looks: "alien" (day) and "alien_night" in sets.LOOKS.
"""
import math
import random

import sets as S
from sets import Batch, mat, emit_mat, plane, _noise_mat

BODY = ("#f4f1ff", "#ffd6ec", "#c9f3ee", "#e3d5ff", "#fff3c9", "#d7e8ff")
CAP = ("#ff5fa2", "#22c7d6", "#8b5cf6", "#ff9d2e", "#3ddc97", "#f43f5e")
GLOW = ("#5ef2ff", "#ffe066", "#ff8ad8", "#9dff8a")


def is_night(lk):
    return str(lk.get("name", "")).endswith("night") or bool(lk.get("night"))


def materials(lk):
    night = is_night(lk)
    g = 4.0 if night else 1.3
    m = dict(night=night)
    try:
        m["ground"] = _noise_mat("aq_ground", "#6f55c7", "#8a70e0", scale=16.0, rough=0.9, bump=0.15)
        m["mud"] = _noise_mat("aq_mud", "#5a4a6e", "#6e5c84", scale=10.0, rough=0.95, bump=0.25)
    except Exception:
        m["ground"], m["mud"] = mat("aq_ground", "#7a60d0", 0.9), mat("aq_mud", "#5f4f74", 0.95)
    m["pave"] = S.concrete_mat("aq_pave", "#7f76ad" if night else "#e6dcf7")
    m["pave2"] = mat("aq_pave2", "#bfa8ea", 0.8)
    m["quay"] = mat("aq_quay", "#b9aee0", 0.85)
    m["quay_dark"] = mat("aq_quay_dark", "#6f6496", 0.9)
    m["water"] = mat("aq_water", "#16c5d8", 0.08, emit=0.55 if night else 0.3)
    m["wave"] = emit_mat("aq_wave", "#b6fbff", 1.6 if night else 1.1)
    m["copper"] = mat("aq_copper", "#d08a45", 0.35)
    m["copper2"] = mat("aq_copper2", "#8f5a2a", 0.45)
    m["dark"] = mat("aq_dark", "#3a3560", 0.6)
    m["gold"] = mat("aq_gold", "#facc15", 0.25, emit=0.2)
    m["leaf"] = mat("aq_leaf", "#ff7ac8", 0.85)
    m["leaf2"] = mat("aq_leaf2", "#39d9c2", 0.85)
    m["trunk"] = mat("aq_trunk", "#5b3f8a", 0.8)
    m["rock"] = mat("aq_rock", "#7d6aa8", 0.9)
    m["rock2"] = mat("aq_rock2", "#5e4f88", 0.9)
    m["body"] = [mat("aq_body%d" % i, c, 0.7) for i, c in enumerate(BODY)]
    m["cap"] = [mat("aq_cap%d" % i, c, 0.55) for i, c in enumerate(CAP)]
    m["glow"] = [emit_mat("aq_glow%d" % i, c, g) for i, c in enumerate(GLOW)]
    m["crystal"] = [emit_mat("aq_cry%d" % i, c, g * 1.2) for i, c in enumerate(("#6ff7ff", "#ff7ad9", "#c4a0ff"))]
    return m


# ------------------------------------------------------------------ buildings

def _windows(B, m, rng, x, y, w, d, z0, z1, step=5.0):
    gl = rng.choice(m["glow"])
    z = z0 + step * 0.6
    while z < z1 - 1.5:
        B.box((x, y, z), (w + 0.25, d * 0.55, 1.0), gl)
        B.box((x, y, z), (w * 0.55, d + 0.25, 1.0), gl)
        z += step


def tower(B, m, rng, x, y, s=1.0, kind=None, z0=0.0, h=None):
    kind = kind or rng.choice(("mush", "spire", "pod", "block", "spire", "mush"))
    body, cap = rng.choice(m["body"]), rng.choice(m["cap"])
    rot = rng.uniform(0, 1.0)
    if kind == "mush":
        h = h or rng.uniform(18, 46) * s
        r = rng.uniform(3.0, 4.6) * s
        B.cone((x, y, z0), r * 1.25, r, h, body, 10, rot)
        gl = rng.choice(m["glow"])
        z = z0 + 5.0
        while z < z0 + h - 3:
            B.cone((x, y, z), r * 1.27 - (z - z0) / h * r * 0.25, r * 1.27 - (z - z0 + 1) / h * r * 0.25, 1.0, gl, 10, rot)
            z += 6.0 * max(1.0, s * 0.8)
        R = r * rng.uniform(2.1, 2.7)
        B.cone((x, y, z0 + h), r, R, 1.6 * s, cap, 12, rot)
        B.cone((x, y, z0 + h + 1.6 * s), R, R * 0.8, 2.2 * s, cap, 12, rot)
        B.cone((x, y, z0 + h + 3.8 * s), R * 0.8, R * 0.3, 2.4 * s, cap, 12, rot)
        B.cone((x, y, z0 + h + 6.2 * s), R * 0.3, 0.0, 1.6 * s, cap, 12, rot)
        B.cone((x, y, z0 + h + 1.2 * s), R * 0.55, R * 0.55, 0.3, gl, 12, rot)           # glowing gills
        return h + 8 * s
    if kind == "spire":
        h = h or rng.uniform(30, 80) * s
        w = rng.uniform(7, 11) * s
        n = 4
        z = z0
        for i in range(n):
            hh = h / n
            ww = w * (1.0 - 0.17 * i)
            B.box((x, y, z + hh / 2), (ww, ww, hh), body, yaw=rot * 90)
            _windows(B, m, rng, x, y, ww * 0.99, ww * 0.99, z, z + hh) if rot < 0.02 else None
            B.box((x, y, z + hh - 0.5), (ww + 0.8, ww + 0.8, 1.0), cap, yaw=rot * 90)
            gl = rng.choice(m["glow"])
            for k in range(1, 3):
                B.box((x, y, z + hh * k / 3), (ww + 0.2, ww * 0.5, 1.1), gl, yaw=rot * 90)
                B.box((x, y, z + hh * k / 3), (ww * 0.5, ww + 0.2, 1.1), gl, yaw=rot * 90)
            z += hh
        cr = rng.choice(m["crystal"])
        B.cone((x, y, z), w * 0.28, 0.0, h * 0.22, cr, 6, rot)
        B.cone((x, y, z0 + h * 0.72), w * 0.95, w * 0.95, 0.5 * s, cr, 16, rot)          # floating ring disc
        B.cone((x, y, z0 + h * 0.72 - 0.3 * s), w * 0.8, w * 0.8, 1.1 * s, body, 16, rot)
        return h * 1.22
    if kind == "pod":
        h = h or rng.uniform(14, 34) * s
        r = rng.uniform(4.5, 7.0) * s
        B.cone((x, y, z0), 1.6 * s, 1.2 * s, h, m["dark"], 8, rot)
        B.cone((x, y, z0 + h), 1.2 * s, r, r * 0.6, cap, 12, rot)
        B.cone((x, y, z0 + h + r * 0.6), r, r, r * 0.7, body, 12, rot)
        B.cone((x, y, z0 + h + r * 0.85), r * 1.02, r * 1.02, r * 0.22, rng.choice(m["glow"]), 12, rot)
        B.cone((x, y, z0 + h + r * 1.3), r, r * 0.45, r * 0.6, cap, 12, rot)
        B.cone((x, y, z0 + h + r * 1.9), r * 0.2, 0.0, r * 0.9, rng.choice(m["crystal"]), 6, rot)
        return h + r * 2.8
    h = h or rng.uniform(16, 40) * s                                                      # block
    w, d = rng.uniform(9, 14) * s, rng.uniform(8, 12) * s
    B.box((x, y, z0 + h / 2), (w, d, h), body)
    _windows(B, m, rng, x, y, w, d, z0, z0 + h, step=4.5)
    B.box((x, y, z0 + h + 0.6), (w + 1.2, d + 1.2, 1.2), cap)
    B.box((x, y, z0 + h + 3.0), (w * 0.55, d * 0.55, 4.0), body)
    B.cone((x, y, z0 + h + 5.0), w * 0.3, 0.0, 5.0 * s, rng.choice(m["crystal"]), 6, rot)
    return h + 10 * s


def district(B, m, rng, x0, y0, x1, y1, step=22.0, s=(0.8, 1.4), z0=0.0, skip=None, jitter=5.0, kinds=None):
    y = y0 + step / 2
    while y < y1:
        x = x0 + step / 2
        while x < x1:
            px, py = x + rng.uniform(-jitter, jitter), y + rng.uniform(-jitter, jitter)
            if not (skip and skip(px, py)):
                tower(B, m, rng, px, py, rng.uniform(*s), kind=rng.choice(kinds) if kinds else None, z0=z0)
            x += step
        y += step


def tree(B, m, rng, x, y, s=1.0, z0=0.0):
    """Other-world tree: purple trunk, pink or teal puffball crown."""
    leaf = m["leaf"] if rng.random() < 0.6 else m["leaf2"]
    h = rng.uniform(4, 7) * s
    B.cone((x, y, z0), 0.6 * s, 0.4 * s, h, m["trunk"], 6)
    r = rng.uniform(2.2, 3.2) * s
    B.cone((x, y, z0 + h - 0.5), r * 0.6, r, r * 0.6, leaf, 8)
    B.cone((x, y, z0 + h - 0.5 + r * 0.6), r, r * 0.9, r * 0.5, leaf, 8)
    B.cone((x, y, z0 + h - 0.5 + r * 1.1), r * 0.9, r * 0.3, r * 0.6, leaf, 8)


def island(B, m, rng, x, y, z, r):
    B.cone((x, y, z - r * 1.3), r * 0.1, r, r * 1.3, m["rock"], 9, rng.uniform(0, 1))
    B.cone((x, y, z - r * 0.5), r * 0.75, r * 1.02, r * 0.5, m["rock2"], 9, rng.uniform(0, 1))
    B.cone((x, y, z), r * 1.02, r * 0.95, r * 0.12, m["ground"], 9)
    B.cone((x, y, z + r * 0.12), r * 0.22, 0.0, r * 0.9, rng.choice(m["crystal"]), 6)
    if r > 12:
        tree(B, m, rng, x + r * 0.45, y, r / 14.0, z + r * 0.12)
        tower(B, m, rng, x - r * 0.4, y + r * 0.1, r / 26.0, "mush", z + r * 0.12)
    B.cone((x, y - r * 0.2, z - r * 2.6), r * 0.05, r * 0.05, r * 1.4, m["wave"], 5)      # thin waterfall


def planet(x, y, z, r, color="#ff9fd0", ring="#ffe9a8"):
    try:
        import bpy
        import bmesh
    except Exception:
        return
    me = bpy.data.meshes.new("aq_planet")
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=r)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    pm = mat("aq_planet", color, 0.9, emit=0.32)
    pm["no_haze"] = True
    me.materials.append(pm)
    ob = bpy.data.objects.new("aq_planet", me)
    bpy.context.scene.collection.objects.link(ob)
    ob.location = (x, y, z)
    ob.visible_shadow = False
    me2 = bpy.data.meshes.new("aq_ring")
    bm = bmesh.new()
    n = 48
    vi = [bm.verts.new((math.cos(a * 2 * math.pi / n) * r * 1.35, math.sin(a * 2 * math.pi / n) * r * 1.35, 0)) for a in range(n)]
    vo = [bm.verts.new((math.cos(a * 2 * math.pi / n) * r * 2.0, math.sin(a * 2 * math.pi / n) * r * 2.0, 0)) for a in range(n)]
    for a in range(n):
        bm.faces.new((vi[a], vi[(a + 1) % n], vo[(a + 1) % n], vo[a]))
    bm.to_mesh(me2)
    bm.free()
    me2.materials.append(emit_mat("aq_ringm", ring, 0.6))
    ob2 = bpy.data.objects.new("aq_ring", me2)
    bpy.context.scene.collection.objects.link(ob2)
    ob2.location = (x, y, z)
    ob2.rotation_euler = (math.radians(68), math.radians(18), 0)
    ob2.visible_shadow = False


def pipe_x(B, m, x0, x1, y, z, r=1.2, legs=True):
    B.box(((x0 + x1) / 2, y, z), (abs(x1 - x0), 2 * r, 2 * r), m["copper"])
    x = min(x0, x1) + 4
    while x < max(x0, x1):
        B.box((x, y, z), (0.8, 2 * r + 0.5, 2 * r + 0.5), m["copper2"])
        if legs and z - r > 0.5:
            B.box((x, y, (z - r) / 2), (0.7, 0.7, z - r), m["dark"])
        x += 12


def pipe_y(B, m, y0, y1, x, z, r=1.2, legs=True, floor=0.0):
    B.box((x, (y0 + y1) / 2, z), (2 * r, abs(y1 - y0), 2 * r), m["copper"])
    y = min(y0, y1) + 4
    while y < max(y0, y1):
        B.box((x, y, z), (2 * r + 0.5, 0.8, 2 * r + 0.5), m["copper2"])
        if legs and z - r > floor + 0.5:
            B.box((x, y, (z - r + floor) / 2), (0.7, 0.7, z - r - floor), m["dark"])
        y += 12


def lamp(B, m, x, y, z0=0.0, h=8.0):
    B.cone((x, y, z0), 0.4, 0.25, h, m["dark"], 6)
    B.cone((x, y, z0 + h), 0.25, 0.9, 0.9, m["crystal"][0], 6)
    B.cone((x, y, z0 + h + 0.9), 0.9, 0.0, 1.6, m["crystal"][0], 6)


def _lights(points, energy=500.0, color=(0.55, 0.9, 1.0)):
    try:
        import bpy
        for (x, y, z) in points:
            L = bpy.data.lights.new("aq_l", "POINT")
            L.energy = energy
            L.color = color
            L.shadow_soft_size = 1.0
            ob = bpy.data.objects.new("aq_l", L)
            bpy.context.scene.collection.objects.link(ob)
            ob.location = (x, y, z)
    except Exception:
        pass


def _fills(points, color=(0.75, 0.8, 1.0)):
    try:
        import maze_kit
        maze_kit.fill_lights(points, color)
    except Exception:
        pass


def _waves(B, m, rng, x0, y0, x1, y1, z, n=120):
    for _ in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        d = 1.0 + abs(y) / 60.0
        B.box((x, y, z + 0.04), (rng.uniform(3, 9) * d, 0.35 * d, 0.05), m["wave"])


def _far_ring(B, m, rng, r0, r1, n, s=(2.2, 4.0), a0=0.0, a1=2 * math.pi, z0=0.0):
    """Far skyline: huge towers and crystal mountains around the horizon."""
    for i in range(n):
        a = a0 + (a1 - a0) * (i + rng.uniform(-0.3, 0.3)) / n
        r = rng.uniform(r0, r1)
        x, y = math.cos(a) * r, math.sin(a) * r
        if rng.random() < 0.25:
            B.cone((x, y, z0), rng.uniform(60, 120), 0.0, rng.uniform(120, 260), m["rock"] if rng.random() < 0.6 else m["crystal"][2], 6,
                   rng.uniform(0, 1))
        else:
            tower(B, m, rng, x, y, rng.uniform(*s), z0=z0)


# ------------------------------------------------------------------ sets

SHORE_Y = -15.0


def shore(rng, lk, level=0, gold=False):
    """The plaza on the lake shore. Actors around the origin; the lake behind them (-y, from y -15), the city on
    both sides and behind the camera. level 0: the lake is full; 1: almost empty (water far down, dry bed)."""
    m = materials(lk)
    night = m["night"]
    if gold:   # 2026-12-14 "the river of gold at midnight": molten-gold water, warm sparkling waves
        m["water"] = mat("aq_water_gold", "#f2b632", 0.12, emit=1.1 if night else 0.5)
        m["wave"] = emit_mat("aq_wave_gold", "#fff0a0", 2.2 if night else 1.4)
    wl = -0.9 if level == 0 else -9.5
    plane("aq_land", -1400, SHORE_Y, 1400, 1400, 0.0, m["ground"])
    plane("aq_land_w", -1400, -1400, -430, SHORE_Y, 0.0, m["ground"])
    plane("aq_land_e", 430, -1400, 1400, SHORE_Y, 0.0, m["ground"])
    plane("aq_land_s", -430, -1400, 430, -760, 0.0, m["ground"])
    plane("aq_bed", -430, -760, 430, SHORE_Y, -11.0, m["mud"])
    plane("aq_water", -430, -760, 430, SHORE_Y, wl, m["water"])
    G = Batch("aq_shore_ground")
    G.box((0, 14.0, 0.04), (150, 58, 0.08), m["pave"])
    for x in range(-70, 71, 14):
        G.box((x, 14.0, 0.06), (0.5, 58, 0.06), m["pave2"])
    G.box((0, 95.0, 0.04), (16, 110, 0.08), m["pave"])
    G.build(shadows=False)
    B = Batch("aq_shore")
    # quay wall (down to the lake bed) with a low parapet; steps to the water in the middle
    B.box((0, SHORE_Y - 1.0, -5.5), (860, 2.0, 11.4), m["quay"])
    for z in (-2.5, -5.0, -7.5):
        B.box((0, SHORE_Y - 2.05, z), (860, 0.1, 0.5), m["quay_dark"])                    # old water lines
    for sx in (-1, 1):
        B.box((sx * 219, SHORE_Y + 0.6, 0.9), (422, 1.2, 1.8), m["quay"])
        B.box((sx * 219, SHORE_Y + 0.6, 1.95), (422, 1.7, 0.3), m["pave2"])
        B.box((sx * 8.6, SHORE_Y + 0.6, 2.2), (1.6, 1.6, 4.4), m["quay"])
        B.cone((sx * 8.6, SHORE_Y + 0.6, 4.4), 0.7, 0.0, 2.2, m["crystal"][0], 6)
        for x in range(30, 420, 28):
            B.cone((sx * x, SHORE_Y + 0.6, 2.1), 0.5, 0.0, 1.6, m["crystal"][1 if (x // 28) % 2 else 0], 6)
    for k in range(10):                                                                    # steps down
        B.box((0, SHORE_Y - 2.0 - k * 1.2, -0.55 - k * 1.05), (15.6, 1.25, 1.1), m["pave2"])
    for sx in (-1, 1):                                                                     # the two great intake pipes
        x = sx * 26.0
        pipe_y(B, m, -70.0, SHORE_Y + 1.0, x, 4.2, 1.6, floor=-11.0)
        pipe_y(B, m, SHORE_Y + 1.0, 150.0, x, 4.2, 1.6)
        B.box((x, -71.0, -3.5), (3.4, 3.4, 15.5), m["copper"])
        B.box((x, -71.0, 4.6), (4.6, 4.6, 1.2), m["copper2"])
        pipe_x(B, m, x, sx * 140.0, 40.0, 7.5, 1.0)
        B.box((x, 40.0, 5.9), (2.0, 2.0, 3.4), m["copper2"])
        B.box((sx * 30.5, 4.0, 2.6), (6.0, 5.0, 5.2), m["dark"])                           # pump house
        B.box((sx * 30.5, 4.0, 5.5), (6.8, 5.8, 0.7), m["cap"][1])
        B.box((sx * 27.3, 4.0, 3.0), (0.3, 2.4, 2.4), m["glow"][0])
    _waves(B, m, rng, -420, -740, 420, SHORE_Y - (4 if level == 0 else 18), wl, n=170)
    if level:                                                                              # dry bed: rocks, a stranded boat
        for _ in range(50):
            x, y = rng.uniform(-200, 200), rng.uniform(-200, SHORE_Y - 4)
            B.cone((x, y, -11.0), rng.uniform(1, 4), 0.2, rng.uniform(1, 4), m["rock2"], 6, rng.uniform(0, 1))
        B.box((-16, -27, -10.3), (4.2, 9.0, 1.4), m["cap"][3], yaw=25)
        B.box((-16, -27, -9.3), (0.3, 0.3, 5.0), m["trunk"], yaw=25)
    # the city: both sides of the plaza, behind the camera, along the lake's side shores and the far shore
    T = Batch("aq_shore_city")
    side = lambda x, y: abs(x) < 46 or (abs(x) < 16 and y > 40)
    district(T, m, rng, -230, -6, 230, 44, step=24, skip=side)
    district(T, m, rng, -260, 52, 260, 330, step=27, s=(0.9, 1.9), skip=lambda x, y: abs(x) < 15 or (abs(x) < 36 and y < 130))
    for sx in (-1, 1):
        district(T, m, rng, sx * 520 - 70, -720, sx * 520 + 70, -20, step=46, s=(1.4, 2.6), jitter=10)
    district(T, m, rng, -500, -900, 500, -790, step=44, s=(1.8, 3.2), jitter=12)
    _far_ring(T, m, rng, 1000, 1250, 60, s=(3.0, 5.5))
    for (x, y, s_) in ((-40, 22, 1.0), (40, 24, 1.1), (-44, -4, 1.2), (45, -5, 1.0), (-14, 44, 1.0), (14, 46, 1.1),
                       (-60, 40, 1.2), (62, 44, 1.2)):
        tree(T, m, rng, x, y, s_)
    for (x, y) in ((-13, 20), (13, 20), (-36, 10), (36, 10), (-13, -9), (13, -9)):
        lamp(T, m, x, y)
    isl = [(-150, -330, 95, 26), (170, -420, 120, 32), (-20, -600, 150, 40), (260, -230, 80, 20), (-300, -520, 130, 30),
           (90, -170, 70, 13), (-90, 150, 100, 22), (120, 210, 120, 26)]
    for (x, y, z, r) in isl:
        island(T, m, rng, x, y, z, r)
    T.build()
    B.build()
    planet(-330, -1500, 500, 170)
    planet(520, -1300, 300, 70, "#b8f1ff", "#e0d4ff")
    if night:
        _lights([(-13, 20, 9), (13, 20, 9), (-36, 10, 9), (36, 10, 9), (-13, -9, 9), (13, -9, 9)], 900.0)
        _lights([(0, -60, 6), (-60, -90, 6), (60, -90, 6)], 6000.0, (0.3, 0.9, 1.0))
        _fills([(-8, 12, 9, 420), (8, 12, 9, 420), (0, 2, 10, 260), (0, -8, 8, 240)])


def street(rng, lk):
    """A city street running along x. Actors on the street around the origin; shops and towers on the -y side, a
    canal on the +y side with more city beyond; a big copper pipe runs along the shop side."""
    m = materials(lk)
    night = m["night"]
    plane("aq_st_land", -1400, -1400, 1400, 1400, 0.0, m["ground"])
    G = Batch("aq_st_ground")
    G.box((0, 2.0, 0.04), (760, 28, 0.08), m["pave"])
    for x in range(-372, 373, 12):
        G.box((x, 2.0, 0.06), (0.4, 28, 0.06), m["pave2"])
    G.box((0, 26.0, -0.4), (760, 14, 0.2), m["water"])
    G.build(shadows=False)
    B = Batch("aq_street")
    for y in (18.6, 33.4):                                                                 # canal walls
        B.box((0, y, 0.5), (760, 0.8, 1.0), m["quay"])
    _waves(B, m, rng, -200, 21, 200, 31, -0.3, n=40)
    for x in (-120, -40, 40, 120):                                                         # little bridges
        B.box((x, 26.0, 1.3), (7, 16, 0.6), m["pave2"])
        for sx in (-1, 1):
            B.box((x + sx * 3.3, 26.0, 2.1), (0.4, 16, 1.2), m["quay"])
    # shop row on the -y side: tall mixed towers with shopfronts and glowing signs
    x = -372.0
    k = 0
    while x < 372:
        w = rng.uniform(15, 24)
        cx = x + w / 2
        kind = ("block", "spire", "mush", "block", "pod", "spire")[k % 6]
        sc = rng.uniform(1.0, 1.7)
        tower(B, m, rng, cx, -22.0 - rng.uniform(0, 4), sc, kind)
        if abs(cx) < 150:                                                                  # shopfront + awning + door
            body = rng.choice(m["body"])
            B.box((cx, -13.0, 3.6), (w - 2.0, 5.0, 7.2), body)
            B.box((cx, -10.2, 6.6), (w - 2.6, 2.6, 0.45), rng.choice(m["cap"]))
            B.box((cx - w * 0.2, -10.45, 2.4), (3.0, 0.2, 4.6), m["dark"])
            B.box((cx + w * 0.2, -10.45, 3.4), (w * 0.3, 0.2, 2.4), rng.choice(m["glow"]))
            B.box((cx, -10.4, 8.3), (w * 0.5, 0.3, 1.3), rng.choice(m["glow"]))
        x += w + rng.uniform(1.0, 4.0)
        k += 1
    pipe_x(B, m, -372, 372, -8.6, 10.6, 1.3)
    for x in (-66, -22, 22, 66):
        lamp(B, m, x, -6.4)
    for x in (-99, -55, -33, 33, 55, 99):                                                  # canal side: hidden when they block
        Lb = Batch("aq_street_lamp")
        lamp(Lb, m, x, 16.6)
        S.occluder(Lb.build())
    for x in (-88, -44, 44, 88):
        Tb = Batch("aq_street_tree")
        tree(Tb, m, rng, x, 15.5, 1.0)
        S.occluder(Tb.build())
    for (x, c) in ((-34, 0), (10, 3), (52, 1)):                                            # water barrels by the shops
        for dx in (0, 1.9, 0.9):
            B.cone((x + dx, -9.0 + (0.9 if dx == 0.9 else 0), 0.0 if dx != 0.9 else 0.0), 0.85, 0.85, 2.2, m["copper2"], 10)
            B.cone((x + dx, -9.0 + (0.9 if dx == 0.9 else 0), 2.2), 0.75, 0.75, 0.12, m["water"], 10)
    T = Batch("aq_street_city")
    district(T, m, rng, -420, 40, 420, 300, step=27, s=(0.9, 1.9))
    district(T, m, rng, -420, -320, 420, -46, step=27, s=(1.1, 2.2))
    for sx in (-1, 1):                                                                     # mega towers closing the street's ends
        tower(T, m, rng, sx * 420, 2, 4.5, "spire")
        tower(T, m, rng, sx * 470, -60, 3.5, "mush")
        tower(T, m, rng, sx * 470, 70, 3.5, "pod")
    _far_ring(T, m, rng, 900, 1150, 50, s=(3.0, 5.0))
    for (x, y, z, r) in ((-110, -120, 110, 26), (130, -160, 140, 32), (20, -220, 170, 36), (-200, 140, 120, 24), (220, 120, 100, 22),
                         (-320, -30, 150, 30), (330, 10, 130, 28)):
        island(T, m, rng, x, y, z, r)
    T.build()
    B.build()
    planet(-420, -1500, 560, 240)
    if night:
        _lights([(x, -6.4, 9) for x in (-66, -22, 22, 66)], 900.0)
        _fills([(-8, 12, 9, 420), (8, 12, 9, 420), (0, 2, 10, 260)])


def aerial(rng, lk, level=0):
    """The whole city around the round lake, for aerial shots: a beat "frames": [{"name": "city", "pos": [0, 0, 0],
    "size": [620, 620, 60]}] and a shot {"on": "prop:city", "size": "wide", "height": "top"|"high"}."""
    m = materials(lk)
    R = 170.0
    rw = R - 3 if level == 0 else 62.0
    plane("aq_ae_land", -2600, -2600, 2600, 2600, 0.0, m["ground"])
    B = Batch("aq_aerial")
    B.cone((0, 0, 0.05), R + 14, R + 14, 1.5, m["quay"], 48)
    B.cone((0, 0, 0.3), R, R, 2.7, m["mud"], 48)
    B.cone((0, 0, 0.6), rw, rw, 3.9, m["water"], 48)
    for _ in range(90):
        a, r = rng.uniform(0, 6.283), rng.uniform(0, rw - 8)
        B.box((math.cos(a) * r, math.sin(a) * r, 4.6), (rng.uniform(5, 12), 0.8, 0.1), m["wave"])
    for k in range(12):                                                                    # radial avenues + pipes
        a = k * math.pi / 6
        c, s = math.cos(a), math.sin(a)
        B.box((c * (R + 180), s * (R + 180), 0.1), (340, 9, 0.2), m["pave"], yaw=math.degrees(a))
        B.box((c * (R + 150), s * (R + 150), 5.0), (330, 2.6, 2.6), m["copper"], yaw=math.degrees(a + 0.07))
    for rr in (R + 70, R + 170, R + 280):
        for k in range(72):
            a = k * math.pi / 36
            B.box((math.cos(a) * rr, math.sin(a) * rr, 0.1), (rr * 0.09, 7, 0.2), m["pave"], yaw=math.degrees(a) + 90)
    T = Batch("aq_aerial_city")
    n = 0
    for ring_r in range(int(R) + 32, int(R) + 360, 26):
        cnt = int(2 * math.pi * ring_r / 30)
        for k in range(cnt):
            a = (k + rng.uniform(-0.25, 0.25)) * 2 * math.pi / cnt
            if abs(((a + math.pi / 12) % (math.pi / 6)) - math.pi / 12) < 9.0 / ring_r:
                continue
            tower(T, m, rng, math.cos(a) * ring_r, math.sin(a) * ring_r, rng.uniform(0.8, 1.6) * (1.0 + (ring_r - R) / 500.0))
            n += 1
    _far_ring(T, m, rng, 760, 1100, 70, s=(2.0, 4.5))
    for (x, y, z, r) in ((-120, 60, 120, 26), (150, -90, 150, 30), (40, 220, 130, 28), (-260, -200, 160, 34), (300, 180, 140, 30)):
        island(T, m, rng, x, y, z, r)
    T.build()
    B.build()


def terrace(rng, lk):
    """The mayor's golden terrace, high above the city: actors on a marble platform (z 0); the city, the lake
    and the planet far below and behind (-y). Helipad mark at (14, -5)."""
    m = materials(lk)
    Z = -85.0
    plane("aq_te_land", -1800, -1800, 1800, 1800, Z, m["ground"])
    plane("aq_te_lake", -330, -900, 330, -330, Z + 0.4, m["water"])
    G = Batch("aq_te_floor")
    G.box((0, 6.0, -1.0), (74, 56, 2.0), m["pave"])
    for x in range(-33, 34, 11):
        G.box((x, 6.0, 0.03), (0.5, 56, 0.06), m["gold"])
    G.build()
    B = Batch("aq_terrace")
    B.box((0, 6.0, Z / 2 - 2.0), (60, 44, -Z - 4.0), m["body"][0])                          # the mayor's tower under us
    for z in range(int(Z) + 8, -6, 9):
        B.box((0, 6.0, z), (60.4, 44.4, 1.6), m["glow"][1])
    for x in range(-36, 37, 6):                                                            # golden balustrade at the back edge
        B.box((x, -21.4, 1.1), (0.7, 0.7, 2.2), m["gold"])
    B.box((0, -21.4, 2.3), (74, 1.0, 0.4), m["gold"])
    for sx in (-1, 1):
        B.box((sx * 36.6, 6.0, 2.3), (1.0, 56, 0.4), m["gold"])
        for y in range(-18, 34, 6):
            B.box((sx * 36.6, y, 1.1), (0.7, 0.7, 2.2), m["gold"])
        B.box((sx * 30, -16, 5.0), (3.0, 3.0, 10.0), m["body"][4])                          # golden columns with crystals
        B.box((sx * 30, -16, 10.3), (4.0, 4.0, 0.6), m["gold"])
        B.cone((sx * 30, -16, 10.6), 1.4, 0.0, 4.5, m["crystal"][1], 6)
    _waves(B, m, rng, -320, -880, 320, -340, Z + 0.4, n=60)
    T = Batch("aq_terrace_city")
    district(T, m, rng, -520, -320, 520, -50, step=30, s=(1.0, 2.6), z0=Z, skip=lambda x, y: abs(x) < 50 and y > -80)
    district(T, m, rng, -520, 60, 520, 360, step=32, s=(1.0, 2.6), z0=Z, skip=lambda x, y: abs(x) < 50 and y < 90)
    for sx in (-1, 1):
        district(T, m, rng, sx * 300 - 220, -50, sx * 300 + 220, 60, step=30, s=(1.0, 2.4), z0=Z)
        district(T, m, rng, sx * 440 - 90, -900, sx * 440 + 90, -330, step=44, s=(1.6, 3.0), z0=Z)
    district(T, m, rng, -400, -1060, 400, -920, step=44, s=(2.0, 3.4), z0=Z)
    _far_ring(T, m, rng, 1200, 1500, 70, s=(3.5, 6.0), z0=Z)
    for (x, y, z, r) in ((-120, -160, 40, 22), (150, -260, 70, 30), (-30, -480, 60, 34), (-240, -360, 90, 28), (260, -420, 30, 24),
                         (110, 180, 80, 24)):
        island(T, m, rng, x, y, z, r)
    T.build()
    B.build()
    planet(-380, -1700, 380, 260)
