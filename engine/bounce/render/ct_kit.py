"""CRIMINAL TOWN world kit (2026-12-12): a supernatural, crowded, never-boring city.

Leaning towers with terracotta domes, houses stacked crookedly on houses, upside-down houses floating on rocks,
a giant floating clock, glowing mushrooms the size of trees, crystal clusters, spiral stairs to nowhere,
eye-lamps, balloon bunches, two moons. Every set fills its sides and the camera side, so no angle is empty.
Actors stand around the origin; the default camera comes from +y.
"""
import math

import sets as S
from sets import Batch, mat, emit_mat, _noise_mat, plane

try:
    import aqua_kit as A
except Exception:
    A = None


def tmat(name, kind, tile=8.0, tint="#ffffff", mix=0.0, rough=0.85, normal=0.7, emit=0.0):
    """Textured material from assets/textures/<kind>_col/_nrm.jpg (the owner's CC0 set: bricks, plaster, paving,
    woodfloor, wallpaper, fabric, concrete2, asphalt2), box-projected so walls and floors both tile, tinted."""
    import bpy
    import os
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = rough
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1.0 / tile,) * 3
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    col = nt.nodes.new("ShaderNodeTexImage")
    col.image = bpy.data.images.load(os.path.join(S.TEX, kind + "_col.jpg"), check_existing=True)
    col.projection = "BOX"
    col.projection_blend = 0.2
    nt.links.new(mp.outputs["Vector"], col.inputs["Vector"])
    out = col.outputs["Color"]
    if mix > 0:
        mx = nt.nodes.new("ShaderNodeMix")
        mx.data_type = "RGBA"
        mx.blend_type = "MULTIPLY"
        mx.inputs[0].default_value = mix
        nt.links.new(out, mx.inputs[6])
        mx.inputs[7].default_value = S.hexcol(tint)
        out = mx.outputs[2]
    nt.links.new(out, b.inputs["Base Color"])
    if normal > 0:
        nm = nt.nodes.new("ShaderNodeTexImage")
        nm.image = bpy.data.images.load(os.path.join(S.TEX, kind + "_nrm.jpg"), check_existing=True)
        nm.image.colorspace_settings.name = "Non-Color"
        nm.projection = "BOX"
        nm.projection_blend = 0.2
        nt.links.new(mp.outputs["Vector"], nm.inputs["Vector"])
        nmap = nt.nodes.new("ShaderNodeNormalMap")
        nmap.inputs["Strength"].default_value = normal
        nt.links.new(nm.outputs["Color"], nmap.inputs["Color"])
        nt.links.new(nmap.outputs["Normal"], b.inputs["Normal"])
    return m


MOODS = {   # wall colours per mood: "weird" (bright, happy endings), "mystery" (muted, dusty), "dark" (night, cold)
    "weird": ("#f29a5a", "#6fd0e8", "#f07c9c", "#9be07a", "#f5d46b", "#b98ef0", "#f7efe0", "#ff8a5c", "#5fc8a8", "#e86ad0"),
    "mystery": ("#b8826a", "#6f9aa8", "#a07888", "#88a070", "#c8b07a", "#8a78a8", "#d8cdb8", "#b0705a", "#5f8a80", "#9a6a90"),
    "dark": ("#5a5470", "#3f5a6a", "#6a4a5a", "#4a5a48", "#6a6248", "#4a4068", "#8a8478", "#6a4038", "#3a5a54", "#5a3a5a"),
}


def mood_of(lk):
    return lk.get("mood") or ("dark" if lk.get("night") else "weird")


def materials(lk):
    mood = mood_of(lk)
    pal = MOODS[mood]
    dim = {"weird": 1.0, "mystery": 0.75, "dark": 0.5}[mood]
    m = dict(
        terra=tmat("ct_terra_" + mood, "plaster", 6, "#c9653a", 0.85), terra2=mat("ct_terra2", "#e0844e", 0.55),
        cream=tmat("ct_cream_" + mood, "plaster", 6, "#f6ead2", 0.5), sand=tmat("ct_sand_" + mood, "concrete2", 10, "#e9c79a", 0.6),
        dark=mat("ct_dark", "#2c2235", 0.6), wood=tmat("ct_wood", "woodfloor", 4, "#9a6a4a", 0.3),
        gold=mat("ct_gold", "#f0c050", 0.3), rock=tmat("ct_rock", "concrete2", 8, "#8a7a9a", 0.6),
        grass=mat("ct_grass", "#5fd08a" if mood == "weird" else "#4a8a62", 0.8), stem=mat("ct_stem", "#f2e6d0", 0.7),
        water=mat("ct_water", "#5fe0e6", 0.1), win=emit_mat("ct_win", "#ffe6a0", 0.9 if mood == "weird" else 2.2),
        eye=emit_mat("ct_eye", "#fffbe6", 2.2), pupil=mat("ct_pupil", "#1a1020", 0.3),
        brick=tmat("ct_brick_" + mood, "bricks", 6, "#ffffff", 0.0), fabric=tmat("ct_fabric", "fabric", 3, "#c04a4a", 0.6),
        wallpaper=tmat("ct_wallpaper", "wallpaper", 5), paving=tmat("ct_paving_" + mood, "paving", 10),
        asphalt=tmat("ct_asphalt", "asphalt2", 12),
    )
    walls = []
    for i, c in enumerate(pal):
        kind = "bricks" if i % 3 == 2 else "plaster"
        walls.append(tmat("ct_w%d_%s" % (i, mood), kind, 6 if kind == "plaster" else 5, c, 0.85 if kind == "plaster" else 0.55))
    m["walls"] = walls
    capcols = ("#ff4f7a", "#ffb03a", "#a06aff", "#3ae0c0", "#ff6ad5")
    m["caps"] = [emit_mat("ct_cap%d" % i, c, 0.35 if mood == "weird" else 0.9) for i, c in enumerate(capcols)]
    m["dots"] = emit_mat("ct_dots", "#fff6c8", 1.2)
    m["crystal"] = [emit_mat("ct_cr%d" % i, c, 1.1 if mood == "weird" else 2.0) for i, c in enumerate(("#7af0ff", "#ff7ae0", "#b0ff6a", "#ffd36a"))]
    m["balloon"] = [mat("ct_bl%d" % i, c, 0.35) for i, c in enumerate(("#ff4f5a", "#ffd23a", "#4fc0ff", "#9a6aff", "#5fe07a"))]
    return m


def dome(B, x, y, z, r, mm, sides=12, steps=5):
    for k in range(steps):
        a0, a1 = math.pi / 2 * k / steps, math.pi / 2 * (k + 1) / steps
        B.cone((x, y, z + r * math.sin(a0)), r * math.cos(a0), r * math.cos(a1), r * (math.sin(a1) - math.sin(a0)), mm, sides=sides)


def windows(B, m, x, y, w, d, z0, z1, yaw=0.0):
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    z = z0 + 2.2
    while z < z1 - 1.2:
        for u in (-w / 4, w / 4):
            B.box((x + u * c - (d / 2 + 0.05) * s, y + u * s + (d / 2 + 0.05) * c, z), (1.3, 0.12, 1.5), m["win"], yaw=yaw)
        z += 3.3


def leaning_tower(B, m, rng, x, y, h=30.0, lean=0.35, w=6.0, z0=0.0):
    """A tower built of shrinking blocks that drift sideways as it rises; terracotta dome and gold ball on top."""
    n = int(h / 4.0); dx = 0.0; zz = z0; ww = w
    c = m["walls"][rng.randrange(len(m["walls"]))]
    for k in range(n):
        B.box((x + dx, y, zz + 2.0), (ww, ww, 4.0), c if k % 3 else m["cream"])
        B.box((x + dx, y + ww / 2 + 0.05, zz + 2.2), (1.2, 0.12, 1.5), m["win"])
        zz += 4.0; dx += lean * rng.uniform(0.6, 1.4); ww *= 0.97
    B.box((x + dx, y, zz + 0.4), (ww + 1.2, ww + 1.2, 0.8), m["cream"])
    dome(B, x + dx, y, zz + 0.8, ww * 0.55, m["terra"])
    B.box((x + dx, y, zz + 0.8 + ww * 0.55 + 0.4), (0.9, 0.9, 0.9), m["gold"])


def stack_house(B, m, rng, x, y, z0=0.0, levels=None, s=1.0):
    """Houses piled on houses, each one twisted and shifted; little roofs and chimneys."""
    levels = levels or rng.randint(2, 5)
    zz = z0; yaw = 0.0; ox = 0.0
    for k in range(levels):
        w, d, h = rng.uniform(6, 9) * s, rng.uniform(6, 8) * s, rng.uniform(4.5, 6.5) * s
        c = m["walls"][rng.randrange(len(m["walls"]))]
        B.box((x + ox, y, zz + h / 2), (w, d, h), c, yaw=yaw)
        windows(B, m, x + ox, y, w, d, zz, zz + h, yaw)
        B.box((x + ox, y, zz + h + 0.25), (w + 0.6, d + 0.6, 0.5), m["cream"], yaw=yaw)
        zz += h + 0.5; yaw += rng.uniform(-18, 18); ox += rng.uniform(-1.6, 1.6) * s
    if rng.random() < 0.5:
        dome(B, x + ox, y, zz, 2.6 * s, m["terra"], sides=10, steps=4)
    else:
        B.cone((x + ox, y, zz), 4.0 * s, 0.0, 3.5 * s, m["terra2"], sides=4, rot=math.radians(45 + yaw))
    B.box((x + ox + 1.5 * s, y, zz + 2.0 * s), (0.9 * s, 0.9 * s, 3.0 * s), m["dark"])


def rock(B, m, x, y, z, r):
    """Floating rock island: flat grassy top, jagged cone underneath."""
    B.cone((x, y, z - r * 1.6), 0.2, r, r * 1.6, m["rock"], sides=8)
    B.cone((x, y, z), r, r * 0.98, 0.6, m["grass"], sides=8)


def float_house(B, m, rng, x, y, z, upside=False, r=6.0):
    if upside:          # rock on top, house hanging under it
        B.cone((x, y, z), r, 0.2, r * 1.4, m["rock"], sides=8)
        B.cone((x, y, z - 0.5), r * 0.98, r, 0.5, m["grass"], sides=8)
        c = m["walls"][rng.randrange(len(m["walls"]))]
        B.box((x, y, z - 3.5), (7, 6, 5), c)
        B.box((x, y + 3.05, z - 3.5), (1.4, 0.12, 1.6), m["win"])
        B.cone((x, y, z - 6.0), 0.1, 4.6, 0.0001 + 3.0, m["terra"], sides=4, rot=math.radians(45))
    else:
        rock(B, m, x, y, z, r)
        stack_house(B, m, rng, x, y, z + 0.6, levels=rng.randint(1, 3), s=0.8)


def mushroom(B, m, rng, x, y, h=8.0, r=5.0):
    B.cone((x, y, 0), r * 0.32, r * 0.22, h, m["stem"], sides=10)
    cap = m["caps"][rng.randrange(len(m["caps"]))]
    B.cone((x, y, h - 0.2), r, r * 0.75, 1.2, cap, sides=14)
    B.cone((x, y, h + 1.0), r * 0.75, 0.0, r * 0.55, cap, sides=14)
    for k in range(6):
        a = rng.uniform(0, 2 * math.pi)
        B.box((x + math.cos(a) * r * 0.55, y + math.sin(a) * r * 0.55, h + 1.3), (0.7, 0.7, 0.5), m["dots"])


def crystals(B, m, rng, x, y, s=1.0):
    for k in range(rng.randint(3, 6)):
        a = rng.uniform(0, 2 * math.pi); d = rng.uniform(0, 1.6) * s
        h = rng.uniform(2.5, 6.0) * s
        B.cone((x + math.cos(a) * d, y + math.sin(a) * d, 0), 0.7 * s, 0.0, h, m["crystal"][rng.randrange(4)], sides=5)


def eye_lamp(B, m, x, y, h=7.0):
    B.cone((x, y, 0), 0.45, 0.3, h, m["dark"], sides=6)
    B.box((x, y, h + 0.8), (1.6, 1.6, 1.6), m["eye"])
    B.box((x, y + 0.82, h + 0.8), (0.7, 0.05, 0.7), m["pupil"])


def balloons(B, m, rng, x, y, z0=4.0):
    for k in range(rng.randint(3, 5)):
        bx, by, bz = x + rng.uniform(-1.2, 1.2), y + rng.uniform(-1.2, 1.2), z0 + rng.uniform(4, 7)
        B.box((bx, by, bz), (1.4, 1.4, 1.7), m["balloon"][rng.randrange(5)])
        B.box(((bx + x) / 2, (by + y) / 2, (bz + z0) / 2), (0.06, 0.06, bz - z0), m["dark"])


def spiral_stair(B, m, x, y, h=16.0, r=3.0):
    n = int(h / 0.7)
    for k in range(n):
        a = k * 0.45
        B.box((x + math.cos(a) * r, y + math.sin(a) * r, 0.35 + k * 0.7), (2.2, 1.2, 0.35), m["cream"], yaw=math.degrees(a))
    B.cone((x, y, 0), 0.5, 0.5, h, m["terra"], sides=8)


def giant_clock(B, m, x, y, z, r=7.0):
    """A clock face floating in the sky with no tower under it."""
    B.cone((x, y - 0.6, z - r), r, r, 0.0001, m["cream"], sides=24)
    for k in range(12):
        a = k * math.pi / 6
        B.box((x + math.cos(a) * r * 0.82, y, z + math.sin(a) * r * 0.82), (0.6, 0.4, 0.6), m["dark"])
    B.box((x, y + 0.3, z + r * 0.3), (0.5, 0.3, r * 0.6), m["dark"])
    B.box((x + r * 0.22, y + 0.3, z), (r * 0.45, 0.3, 0.5), m["dark"])


def clock_disc(x, y, z, r=7.0):
    """Upright disc for the giant clock (bmesh circle facing +y)."""
    try:
        import bpy, bmesh
    except Exception:
        return
    me = bpy.data.meshes.new("ct_clock")
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=r, radius2=r, depth=0.8)
    bm.to_mesh(me); bm.free()
    me.materials.append(mat("ct_clockface", "#fff6e0", 0.4))
    ob = bpy.data.objects.new("ct_clock", me)
    bpy.context.scene.collection.objects.link(ob)
    ob.location = (x, y, z); ob.rotation_euler = (math.radians(90), 0, 0)
    me2 = bpy.data.meshes.new("ct_clockrim")
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=r + 0.8, radius2=r + 0.8, depth=0.5)
    bm.to_mesh(me2); bm.free()
    me2.materials.append(mat("ct_gold2", "#f0c050", 0.3))
    ob2 = bpy.data.objects.new("ct_clockrim", me2)
    bpy.context.scene.collection.objects.link(ob2)
    ob2.location = (x, y - 0.3, z); ob2.rotation_euler = (math.radians(90), 0, 0)


def clutter(B, m, rng, x0, y0, x1, y1, n=30, keep=None):
    """Small street things: barrels, crates, flower pots, benches, signposts, glowing orbs on sticks."""
    for _ in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        if keep and keep[0] < x < keep[2] and keep[1] < y < keep[3]:
            continue
        if y > -9 and abs(x) < 30:          # never where the camera stands
            continue
        k = rng.randrange(6)
        if k == 0:
            B.cone((x, y, 0), 0.8, 0.8, 1.6, m["wood"], sides=8)
        elif k == 1:
            B.box((x, y, 0.6), (1.2, 1.2, 1.2), m["wood"], yaw=rng.uniform(0, 90))
        elif k == 2:
            B.cone((x, y, 0), 0.6, 0.8, 1.0, m["terra"], sides=8)
            B.box((x, y, 1.4), (1.2, 1.2, 0.9), m["grass"])
        elif k == 3:
            B.box((x, y, 0.9), (3.2, 1.0, 0.25), m["wood"]); B.box((x, y - 0.45, 1.5), (3.2, 0.2, 1.0), m["wood"])
        elif k == 4:
            B.box((x, y, 1.6), (0.25, 0.25, 3.2), m["dark"]); B.box((x + 0.8, y, 2.9), (1.8, 0.15, 0.7), m["walls"][rng.randrange(10)])
        else:
            B.box((x, y, 1.0), (0.15, 0.15, 2.0), m["dark"]); B.box((x, y, 2.3), (0.7, 0.7, 0.7), m["crystal"][rng.randrange(4)])


def surround(B, m, rng, r0=58.0, r1=80.0, n=46, a0=-25.0, a1=205.0):
    """Ring of stacked houses, leaning towers and giant mushrooms on the sides and the camera side."""
    for k in range(n):
        a = math.radians(a0 + (a1 - a0) * k / n)
        r = rng.uniform(r0, r1)
        x, y = r * math.cos(a), r * math.sin(a)
        t = rng.random()
        if t < 0.55:
            stack_house(B, m, rng, x, y)
        elif t < 0.75:
            leaning_tower(B, m, rng, x, y, h=rng.uniform(18, 30), lean=rng.uniform(-0.5, 0.5), w=5.0)
        else:
            mushroom(B, m, rng, x, y, h=rng.uniform(9, 16), r=rng.uniform(4, 7))


def skyline(B, m, rng, y0=-60.0, rows=4):
    """Rows of crooked towers and stacked houses climbing behind the set (-y)."""
    for row in range(rows):
        y, z0 = y0 - row * 20, row * 4.0
        x = -140.0 + rng.uniform(0, 8)
        while x < 140:
            t = rng.random()
            if t < 0.6:
                stack_house(B, m, rng, x, y, z0=z0, s=rng.uniform(0.9, 1.3))
            elif t < 0.85:
                leaning_tower(B, m, rng, x, y, h=rng.uniform(24, 46), lean=rng.uniform(-0.6, 0.6), w=6.5, z0=z0)
            else:
                mushroom(B, m, rng, x, y, h=rng.uniform(14, 24), r=rng.uniform(6, 10))
            x += rng.uniform(9, 15)
        B.box((0, y - 9, z0 + 1.0), (300, 10, 2.0 + row * 2.5), m["sand"])


def sky_stuff(B, m, rng):
    """Floating houses (some upside down), rocks, and the two moons."""
    for k in range(9):
        x, y, z = rng.uniform(-110, 110), rng.uniform(-150, -70), rng.uniform(40, 75)
        float_house(B, m, rng, x, y, z, upside=(k % 3 == 0), r=rng.uniform(5, 8))
    for k in range(10):
        rock(B, m, rng.uniform(-130, 130), rng.uniform(-160, 60), rng.uniform(30, 80), rng.uniform(2, 4))
    if A is not None:
        A.planet(-90, -260, 120, 26, color="#7ff0b0", ring="#ffe6a0")
        A.planet(120, -300, 70, 14, color="#ff8ab8", ring="#fff0d0")


def ground(m, tile_a, tile_b, scale=22.0):
    plane("ct_floor", -900, -900, 900, 900, 0.0, _noise_mat("ct_far", "#c99e86", "#d9b09a", scale=60.0))
    return _noise_mat("ct_tiles_" + tile_a, tile_a, tile_b, scale=scale, rough=0.8, bump=0.12)


# ------------------------------------------------------------------ sets

def plaza(rng, lk):
    m = materials(lk)
    ground(m, "#b9a08c", "#c3ab96")
    G = Batch("ct_g")
    G.box((0, -4, 0.04), (130, 70, 0.08), m["paving"])
    for k in range(-7, 8):
        G.box((k * 9.0, -4, 0.09), (0.4, 70, 0.02), m["terra"])
    G.cone((0, -4, 0.1), 7.0, 7.0, 0.03, m["terra2"], sides=24)
    G.build()
    B = Batch("ct_plaza")
    # crooked clock tower with the giant clock floating above it
    leaning_tower(B, m, rng, 0, -36, h=28, lean=0.25, w=7.5)
    giant_clock(B, m, 0, -37.0, 46.0, r=8.0)
    clock_disc(0, -37.6, 46.0, r=8.0)
    for sx in (-1, 1):
        stack_house(B, m, rng, sx * 16, -32, levels=4, s=1.2)
        leaning_tower(B, m, rng, sx * 30, -38, h=34, lean=-sx * 0.45, w=6)
        spiral_stair(B, m, sx * 40, -22, h=18)
        mushroom(B, m, rng, sx * 26, -14, h=11, r=5.5)
        mushroom(B, m, rng, sx * 34, 2, h=8, r=4.0)
        crystals(B, m, rng, sx * 20, -8, 1.2)
        crystals(B, m, rng, sx * 44, 8, 1.4)
        for k in range(3):
            stack_house(B, m, rng, sx * (52 + rng.uniform(0, 5)), -20 + k * 15, levels=rng.randint(2, 4))
        balloons(B, m, rng, sx * 13, -10)
    for x in (-18, -9, 9, 18):
        eye_lamp(B, m, x, -12)
    # fountain with a floating ball of water
    B.cone((-24, 0, 0), 4.0, 4.0, 1.0, m["cream"], sides=16)
    B.cone((-24, 0, 0.98), 3.4, 3.4, 0.05, m["water"], sides=16)
    B.box((-24, 0, 6.0), (2.6, 2.6, 2.6), m["water"])
    clutter(B, m, rng, -40, -20, 40, 20, n=40, keep=(-22, -9, 22, 12))
    skyline(B, m, rng)
    surround(B, m, rng)
    sky_stuff(B, m, rng)
    B.build()


def grove(rng, lk):
    """Glowing mushroom garden: hedges and round bushes (good hiding spots), a pond, a crooked tree house."""
    m = materials(lk)
    tiles = ground(m, "#6fd08a", "#86e0a0", scale=14.0)
    G = Batch("ct_g")
    G.box((0, -4, 0.04), (140, 80, 0.08), tiles)
    path = _noise_mat("ct_path", "#e9c79a", "#f3d7b0", scale=30.0)
    G.box((0, 1.5, 0.09), (140, 6.0, 0.03), path)
    G.cone((-26, -10, 0.1), 7, 7, 0.04, m["water"], sides=20)
    G.build()
    B = Batch("ct_grove")
    hedge = mat("ct_hedge", "#3a9a5a", 0.85)
    for x in range(-60, 61, 6):
        if abs(x) > 6:
            B.box((x, -14, 1.6), (5.6, 2.2, 3.2), hedge)
    for k in range(14):
        x, y = rng.uniform(-50, 50), rng.uniform(-30, -16)
        mushroom(B, m, rng, x, y, h=rng.uniform(6, 15), r=rng.uniform(3, 7))
    for k in range(10):
        crystals(B, m, rng, rng.uniform(-55, 55), rng.uniform(-28, 18), rng.uniform(0.8, 1.5))
    # crooked tree house
    B.cone((30, -24, 0), 2.0, 1.4, 16, m["wood"], sides=8)
    stack_house(B, m, rng, 31, -24, z0=14, levels=2, s=0.8)
    spiral_stair(B, m, -38, -20, h=14)
    for x in (-14, 14):
        eye_lamp(B, m, x, -6)
    balloons(B, m, rng, 20, -10)
    clutter(B, m, rng, -45, -12, 45, 20, n=26, keep=(-20, -6, 20, 12))
    skyline(B, m, rng, y0=-55, rows=3)
    surround(B, m, rng)
    sky_stuff(B, m, rng)
    B.build()


def lane(rng, lk):
    """Crooked street along x: piled-up houses on both far sides, a stone path, lanterns floating overhead,
    an upside-down house hanging above the street."""
    m = materials(lk)
    tiles = ground(m, "#b9a0c8", "#cdb6dc", scale=18.0)
    G = Batch("ct_g")
    G.box((0, 0, 0.04), (160, 70, 0.08), tiles)
    G.box((0, 2, 0.09), (160, 9.0, 0.03), m["asphalt"])
    G.box((0, -5.5, 0.12), (160, 4.0, 0.25), m["paving"])
    G.box((0, 9.5, 0.12), (160, 4.0, 0.25), m["paving"])
    G.build()
    B = Batch("ct_lane")
    x = -80.0
    while x < 80:
        if abs(x) > 4:
            stack_house(B, m, rng, x, -16 - rng.uniform(0, 3), levels=rng.randint(2, 4))
            B.box((x, -11.5, 1.0), (5.5, 1.0, 2.0), m["cream"])        # front garden wall
        x += rng.uniform(9, 12)
    float_house(B, m, rng, 6, -6, 26, upside=True, r=6)
    for k in range(14):
        z = rng.uniform(9, 16)
        B.box((rng.uniform(-40, 40), rng.uniform(-10, -3), z), (0.9, 0.9, 1.2), m["crystal"][rng.randrange(4)])
    for x in (-20, -10, 12, 22):
        eye_lamp(B, m, x, -9)
    for sx in (-1, 1):
        leaning_tower(B, m, rng, sx * 34, -30, h=32, lean=sx * 0.4)
        mushroom(B, m, rng, sx * 26, -8, h=9, r=4.5)
        crystals(B, m, rng, sx * 16, -9, 1.0)
    balloons(B, m, rng, -8, -10)
    clutter(B, m, rng, -45, -10, 45, 18, n=30, keep=(-14, -4, 14, 14))
    skyline(B, m, rng, y0=-50, rows=3)
    surround(B, m, rng)
    sky_stuff(B, m, rng)
    B.build()


def market(rng, lk):
    """Night-market street: striped stalls, a giant teapot house, strings of glowing orbs, crystals."""
    m = materials(lk)
    ground(m, "#a89080", "#b8a090")
    G = Batch("ct_g")
    G.box((0, -2, 0.04), (160, 70, 0.08), m["sand"])
    G.build()
    B = Batch("ct_market")
    for k, x in enumerate(range(-48, 49, 8)):
        if abs(x) < 5:
            continue
        c = m["walls"][k % 10]
        B.box((x, -12, 1.3), (6, 3, 2.6), m["wood"])
        B.box((x, -12, 5.0), (7, 4, 0.4), m["fabric"] if k % 2 else c, yaw=0)
        for j in (-3, 0, 3):
            B.box((x + j * 0.9, -12, 3.4), (0.15, 0.15, 3.0), m["dark"])
        B.box((x, -10.4, 2.8), (5.6, 0.3, 0.4), m["crystal"][k % 4])
    # giant teapot house
    B.cone((-30, -32, 0), 12, 13, 12, m["walls"][5], sides=16)
    dome(B, -30, -32, 12, 12, m["walls"][5], sides=16)
    B.box((-30, -32, 25), (2.5, 2.5, 2.5), m["gold"])
    B.box((-15, -32, 10), (10, 2.5, 2.5), m["walls"][5], yaw=-30)
    B.box((-30, -19.5, 4), (3, 0.3, 6), m["wood"])
    for x in range(-40, 41, 4):
        B.box((x, -6, 9 + 1.2 * math.sin(x * 0.4)), (0.8, 0.8, 0.8), m["crystal"][abs(x) % 4])
    for sx in (-1, 1):
        stack_house(B, m, rng, sx * 34, -28, levels=5, s=1.1)
        mushroom(B, m, rng, sx * 44, -10, h=12, r=6)
        crystals(B, m, rng, sx * 22, -18, 1.3)
    leaning_tower(B, m, rng, 26, -36, h=36, lean=-0.5)
    clutter(B, m, rng, -45, -9, 45, 18, n=34, keep=(-16, -6, 16, 14))
    skyline(B, m, rng, y0=-55, rows=3)
    surround(B, m, rng)
    sky_stuff(B, m, rng)
    B.build()


# ------------------------------------------------------------------ RIFTWALKER worlds (2026-12-12)

def gear(B, mm, x, y, z, r, teeth=10, thick=0.8, upright=True):
    """A brass gear standing upright (facing +y) or lying flat."""
    if upright:
        n = 16
        for k in range(n):
            a = 2 * math.pi * k / n
            B.box((x + math.cos(a) * r * 0.8, y, z + math.sin(a) * r * 0.8), (r * 0.42, thick, r * 0.42), mm, yaw=0)
        for k in range(teeth):
            a = 2 * math.pi * k / teeth
            B.box((x + math.cos(a) * r, y, z + math.sin(a) * r), (r * 0.25, thick, r * 0.25), mm)
        B.box((x, y, z), (r * 0.5, thick + 0.2, r * 0.5), mm)
    else:
        B.cone((x, y, z), r, r, thick, mm, sides=20)
        for k in range(teeth):
            a = 2 * math.pi * k / teeth
            B.box((x + math.cos(a) * r, y + math.sin(a) * r, z + thick / 2), (r * 0.25, r * 0.25, thick), mm, yaw=math.degrees(a))


def desert(rng, lk):
    """The Clockwork Desert town: sand, dunes, adobe houses with terracotta domes, brass gears half buried, a huge
    sun-dial clock tower with a countdown, Brann's workshop door near the actors."""
    m = materials(lk)
    sand = tmat("ct_dsand", "concrete2", 14, "#e8c48a", 0.8, normal=0.4)
    brass = mat("ct_brass", "#c9973a", 0.35)
    brass2 = mat("ct_brass2", "#8a6a2a", 0.45)
    plane("ct_dfloor", -900, -900, 900, 900, 0.0, sand)
    B = Batch("ct_desert")
    for k in range(40):                                   # dunes all around
        a = rng.uniform(0, 2 * math.pi); r = rng.uniform(60, 220)
        x, y = r * math.cos(a), r * math.sin(a)
        if y > 0 and abs(x) < 50:
            y += 40
        B.cone((x, y, 0), rng.uniform(18, 40), 0.0, rng.uniform(6, 18), sand, sides=10)
    # sun-dial clock tower behind the actors
    B.box((0, -48, 16), (12, 12, 32), m["walls"][0])
    B.box((0, -48, 32.5), (14, 14, 1.0), brass)
    dome(B, 0, -48, 33, 6.0, m["terra"])
    B.box((0, -48, 39.6), (1.0, 1.0, 1.0), brass)
    B.box((0, -41.9, 6), (4, 0.3, 12), m["wood"])
    clock_disc(0, -41.6, 22.0, r=5.0)
    B.box((0, -41.0, 23.2), (0.4, 0.3, 3.0), m["dark"]); B.box((1.2, -41.0, 22.0), (2.6, 0.3, 0.4), m["dark"])
    B.box((0, -30, 0.2), (18, 18, 0.4), brass2)          # the dial plate on the ground with its gnomon
    B.box((0, -30, 4.5), (0.8, 10, 0.8), brass, yaw=0)
    # adobe houses with domes left and right, Brann's workshop just behind the actors (-y)
    for sx in (-1, 1):
        for k in range(4):
            x = sx * (16 + k * 13 + rng.uniform(0, 3)); y = -18 - rng.uniform(0, 12)
            c = m["walls"][rng.randrange(len(m["walls"]))]
            h = rng.uniform(6, 10)
            B.box((x, y, h / 2), (10, 9, h), c)
            B.box((x, y + 4.55, 2.6), (2.0, 0.2, 5.2), m["wood"])
            if rng.random() < 0.6:
                dome(B, x, y, h, 3.6, m["terra"], sides=10, steps=4)
            windows(B, m, x, y, 10, 9, 0, h)
    B.box((6, -12, 4.5), (12, 8, 9), m["walls"][7])       # Brann's workshop
    B.box((6, -7.9, 3.0), (3.0, 0.3, 6.0), m["wood"])     # his door
    B.box((6, -7.7, 3.0), (0.4, 0.2, 0.4), brass)         # handle
    gear(B, brass, 12, -8, 6, 2.2)
    # half-buried gears and pipes in the sand
    for k in range(12):
        x, y = rng.uniform(-70, 70), rng.uniform(-60, -16)
        gear(B, brass if k % 2 else brass2, x, y, rng.uniform(1, 6), rng.uniform(2, 6))
    for k in range(10):
        x, y = rng.uniform(-60, 60), rng.uniform(15, 50)
        gear(B, brass2, x, y, 0.0, rng.uniform(2, 5), upright=False)
    for sx in (-1, 1):
        B.box((sx * 30, -10, 3.0), (40, 1.4, 1.4), brass2)
        crystals(B, m, rng, sx * 22, -6, 0.8)
    clutter(B, m, rng, -40, -16, 40, 16, n=24, keep=(-16, -6, 16, 12))
    sky_stuff(B, m, rng)
    B.build()


def throne(rng, lk):
    """The Unmaker's cold throne hall: black stone, a cracked glowing halo, long faceless fingers on the armrest."""
    m = materials(lk)
    stone = tmat("ct_tstone", "concrete2", 8, "#3a3550", 0.85)
    plane("ct_tfloor", -900, -900, 900, 900, 0.0, stone)
    B = Batch("ct_throne")
    halo = emit_mat("ct_halo", "#cfe6ff", 3.0)
    for x in range(-24, 25, 8):
        if x:
            B.box((x, -14, 14), (2.4, 2.4, 28), stone)
    B.box((0, -16, 2.0), (12, 6, 4.0), stone)             # dais
    B.box((0, -16, 7.5), (6, 3, 7.0), stone)              # throne back + seat
    B.box((0, -14.5, 5.0), (6, 3, 1.0), stone)
    for sx in (-1, 1):
        B.box((sx * 3.4, -14.5, 6.0), (1.0, 3.4, 1.0), stone)
        for f in range(4):                                # long faceless fingers on the armrest
            B.box((sx * 3.4 + (f - 1.5) * 0.25, -12.8, 6.6), (0.18, 2.6, 0.18), mat("ct_pale", "#e6e2f0", 0.4))
    for k in range(22):                                   # cracked halo ring behind the throne
        a = 2 * math.pi * k / 24
        B.box((math.cos(a) * 5, -17.6, 14 + math.sin(a) * 5), (1.4, 0.3, 0.5), halo, yaw=0)
    B.box((0, -17.5, 9.5), (3.0, 0.2, 0.2), halo)
    B.build()


# ------------------------------------------------------------------ SIDE CHARACTER worlds (2026-12-12)

def clouds(B, rng, x0, x1, y0, y1, z, n=60, m=None):
    """Banks of soft cloud blocks (the city floats on them)."""
    cl = mat("ct_cloud", "#f4f1ff", 0.95)
    cl2 = mat("ct_cloud2", "#d9d3f0", 0.95)
    for _ in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        for j in range(rng.randint(2, 4)):
            s = rng.uniform(4, 10)
            B.box((x + rng.uniform(-4, 4), y + rng.uniform(-3, 3), z + rng.uniform(-2, 1)), (s * 1.6, s, s * 0.6),
                  cl if j % 2 else cl2)


def spire(B, m, rng, x, y, h=40.0, col=None):
    """Arcane tower: stacked stone drums thinning upward, floating glowing rings, a crystal tip."""
    col = col or m["walls"][rng.randrange(len(m["walls"]))]
    r = 4.0; z = 0.0
    while z < h:
        B.cone((x, y, z), r, r * 0.92, 6.0, col if int(z / 6) % 2 else m["cream"], sides=10)
        z += 6.0; r *= 0.9
    cr = m["crystal"][rng.randrange(4)]
    B.cone((x, y, z), r * 1.1, 0.0, 9.0, cr, sides=6)
    for k in range(3):
        rz = h * (0.45 + 0.2 * k); rr = 5.0 - k
        for j in range(16):
            a = 2 * math.pi * j / 16
            B.box((x + math.cos(a) * rr, y + math.sin(a) * rr, rz), (1.1, 0.35, 0.35), cr, yaw=math.degrees(a) + 90)


def lanterns(B, m, rng, x0, x1, y0, y1, z0, z1, n=30):
    lan = emit_mat("ct_lantern", "#ffcf6a", 2.5)
    for _ in range(n):
        x, y, z = rng.uniform(x0, x1), rng.uniform(y0, y1), rng.uniform(z0, z1)
        B.box((x, y, z), (0.8, 0.8, 1.1), lan)
        B.box((x, y, z + 0.65), (0.95, 0.95, 0.2), m["dark"])


def rune_circle(B, m, x, y, r=7.0):
    rune = emit_mat("ct_rune", "#8af7ff", 2.0)
    for j in range(36):
        a = 2 * math.pi * j / 36
        B.box((x + math.cos(a) * r, y + math.sin(a) * r, 0.12), (1.2, 0.25, 0.04), rune, yaw=math.degrees(a) + 90)
    for j in range(6):
        a = 2 * math.pi * j / 6
        B.box((x + math.cos(a) * r * 0.5, y + math.sin(a) * r * 0.5, 0.12), (r, 0.18, 0.04), rune, yaw=math.degrees(a))


def statue(B, m, x, y, s=1.0, empty=False):
    """A huge stone statue of a hero with an arm raised (Soul, who shared his magic). empty=True: only the
    pedestal is left, with two cracked stone feet and glowing footprints leading away (Soul walked off)."""
    st = m["sand"]
    B.box((x, y, 1.5 * s), (6 * s, 6 * s, 3 * s), m["cream"])
    if empty:
        for sx in (-1, 1):
            B.box((x + sx * 0.9 * s, y, 3.4 * s), (1.5 * s, 1.5 * s, 0.8 * s), st)
        glow = emit_mat("ct_soulstep", "#ffe14a", 3.0)
        for k in range(6):
            B.box((x + (0.9 if k % 2 else -0.9) * s, y + 4 * s + k * 2.6, 0.04), (1.0, 1.6, 0.06), glow)
        return
    for sx in (-1, 1):
        B.box((x + sx * 0.9 * s, y, 5.5 * s), (1.5 * s, 1.5 * s, 5 * s), st)
    B.box((x, y, 10.5 * s), (4.2 * s, 2.2 * s, 5 * s), st)
    B.box((x, y, 14.6 * s), (2.6 * s, 2.6 * s, 2.6 * s), st)
    B.box((x - 2.8 * s, y, 11.5 * s), (1.3 * s, 1.3 * s, 4.5 * s), st)
    B.box((x + 2.8 * s, y, 14.8 * s), (1.3 * s, 1.3 * s, 5.5 * s), st)                   # raised arm
    B.box((x + 2.8 * s, y, 18.3 * s), (1.6 * s, 1.6 * s, 1.6 * s), m["crystal"][0])     # glowing orb in hand


def arcane(rng, lk, empty_statue=False):
    """AURELIS: a magic city floating on clouds. Rune plaza, arcane spires with floating rings, a statue of Soul,
    potion stalls, flying lanterns, a portal arch, stacked houses, cloud banks below the edge, islands in the sky."""
    m = materials(lk)
    plane("ct_floor", -900, -900, 900, 900, -14.0, mat("ct_sea", "#d9d3f0", 0.95))
    G = Batch("ct_g")
    G.box((0, -10, -0.5), (160, 110, 1.0), m["paving"])
    G.build()
    B = Batch("ct_arcane")
    rune_circle(B, m, 0, -2, 8)
    statue(B, m, 0, -34, 1.4, empty=empty_statue)
    for sx in (-1, 1):
        spire(B, m, rng, sx * 26, -40, h=rng.uniform(40, 60))
        spire(B, m, rng, sx * 50, -20, h=rng.uniform(30, 45))
        for k in range(4):
            x = sx * (16 + k * 9); y = -18 - rng.uniform(0, 4)
            B.box((x, y, 1.3), (6, 3, 2.6), m["wood"])
            B.box((x, y, 5.0), (7, 4, 0.4), m["fabric"] if k % 2 else m["walls"][k])
            for j in range(4):
                B.box((x - 2.2 + j * 1.4, y + 1.4, 2.95), (0.5, 0.5, 0.8), m["crystal"][j % 4])   # potions
        stack_house(B, m, rng, sx * 40, -45, levels=5, s=1.2)
        mushroom(B, m, rng, sx * 34, -2, h=10, r=5)
        crystals(B, m, rng, sx * 20, -6, 1.2)
    # portal arch
    for sx in (-1, 1):
        B.box((sx * 6, -50, 8), (2, 2, 16), m["cream"])
    B.box((0, -50, 16.5), (14, 2, 2), m["cream"])
    B.box((0, -50.1, 8), (10, 0.3, 15), emit_mat("ct_portal", "#9a5bff", 2.5))
    lanterns(B, m, rng, -50, 50, -40, 12, 9, 24, n=40)
    skyline(B, m, rng, y0=-62, rows=3)
    surround(B, m, rng, r0=62, r1=78)
    clouds(B, rng, -200, 200, 50, 160, -10, n=50)
    clouds(B, rng, -220, 220, -200, -80, -14, n=50)
    sky_stuff(B, m, rng)
    B.build()


def academy(rng, lk):
    """The magic academy courtyard: grand hall with banners and columns, training dummies, a duel ring of runes."""
    m = materials(lk)
    plane("ct_floor", -900, -900, 900, 900, -14.0, mat("ct_sea", "#d9d3f0", 0.95))
    G = Batch("ct_g")
    G.box((0, -10, -0.5), (150, 100, 1.0), m["paving"])
    G.build()
    B = Batch("ct_academy")
    hall = m["brick"]
    B.box((0, -38, 12), (60, 16, 24), hall)
    for x in range(-27, 28, 6):
        B.cone((x, -29.5, 0), 1.2, 1.1, 20, m["cream"], sides=10)
    B.box((0, -29.8, 21), (62, 2, 2.5), m["cream"])
    for x in (-20, -10, 10, 20):
        B.box((x, -29.4, 13), (4, 0.2, 9), m["fabric"])                       # banners
        B.box((x, -29.3, 14), (1.6, 0.1, 1.6), m["crystal"][abs(x) % 4])
    dome(B, 0, -38, 24, 10, m["terra"], sides=16)
    spire(B, m, rng, -34, -40, h=44)
    spire(B, m, rng, 34, -40, h=50)
    rune_circle(B, m, 0, -6, 9)
    dummy = m["wood"]
    for x in (-22, -16, 16, 22):
        B.box((x, -10, 2.2), (0.5, 0.5, 4.4), dummy)
        B.box((x, -10, 3.6), (2.4, 0.5, 0.5), dummy)
        B.box((x, -10, 4.9), (1.1, 1.1, 1.1), m["fabric"])
    for sx in (-1, 1):
        for k in range(3):
            stack_house(B, m, rng, sx * (48 + k * 4), -12 + k * 14, levels=3)
        crystals(B, m, rng, sx * 28, 0, 1.3)
    lanterns(B, m, rng, -40, 40, -30, 10, 8, 20, n=30)
    clouds(B, rng, -200, 200, 50, 160, -10, n=40)
    surround(B, m, rng, r0=64, r1=80)
    sky_stuff(B, m, rng)
    B.build()


def cloudpalace(rng, lk):
    """Flashback: the Queen of the Clouds' palace, white and gold columns standing on clouds, a high throne."""
    m = materials(lk)
    marble = tmat("ct_marble", "plaster", 8, "#f6f2ff", 0.4)
    plane("ct_floor", -900, -900, 900, 900, -2.0, mat("ct_cloud", "#f4f1ff", 0.95))
    B = Batch("ct_palace")
    B.box((0, -10, -0.5), (60, 50, 1.0), marble)
    gold = m["gold"]
    for x in range(-24, 25, 8):                 # back row only: the camera side (+y) stays open
        B.cone((x, -30, 0), 1.6, 1.4, 22, marble, sides=12)
        B.box((x, -30, 22.5), (4, 4, 1), gold)
    for y in range(-22, 1, 8):                  # side rows, far from the actors
        for x in (-26, 26):
            B.cone((x, y, 0), 1.6, 1.4, 22, marble, sides=12)
            B.box((x, y, 22.5), (4, 4, 1), gold)
    B.box((0, -24, 2.5), (14, 8, 5), marble)
    B.box((0, -25, 9.5), (6, 2, 9), gold)
    B.box((0, -23.5, 6.5), (6, 3, 1), marble)
    for k in range(20):
        a = 2 * math.pi * k / 20
        B.box((math.cos(a) * 6, -26.2, 16 + math.sin(a) * 6), (1.2, 0.3, 0.4), emit_mat("ct_halo2", "#fff1b8", 3.0))
    clouds(B, rng, -150, 150, -150, 150, -4, n=70)
    B.build()


# ------------------------------------------------------------------ SIDE CHARACTER ep2 sets (2026-12-13)

def lantern_string(B, m, x0, x1, y, z, sag=1.2, step=1.1, col=None):
    """A string of small glowing paper lanterns hanging in a curve across a street."""
    lan = col or emit_mat("ct_lantern_red", "#ff5a3a", 3.0)
    dark = m["dark"]
    n = max(2, int(abs(x1 - x0) / step))
    for i in range(n + 1):
        t = i / n
        x = x0 + (x1 - x0) * t
        zz = z - sag * 4 * t * (1 - t)
        B.box((x, y, zz + 0.25), (0.08, 0.08, 0.5), dark)
        if i % 2 == 0:
            B.box((x, y, zz - 0.25), (0.55, 0.55, 0.7), lan)


def stall(B, m, x, y, k, depth=3.0):
    """A night-market stall: counter, posts, striped awning, hanging lanterns, glowing goods, a sign board."""
    c = m["walls"][k % len(m["walls"])]
    B.box((x, y, 0.6), (6, depth, 1.2), m["wood"])
    B.box((x, y + depth / 2 - 0.15, 1.25), (6.2, 0.4, 0.15), m["dark"])
    for sx in (-1, 1):
        for sy in (-1, 1):
            B.box((x + sx * 2.9, y + sy * (depth / 2 - 0.2), 2.4), (0.18, 0.18, 4.8), m["dark"])
    for j in range(6):                                                    # striped awning
        B.box((x - 2.5 + j, y + 0.4, 4.9 - 0.15 * (j % 2)), (1.0, depth + 1.2, 0.18), c if j % 2 else m["cream"])
    for j in range(4):
        B.box((x - 2.2 + j * 1.45, y + 0.3, 1.55), (0.6, 0.6, 0.6), m["crystal"][(j + k) % 4])
    for sx in (-1, 1):
        B.box((x + sx * 2.6, y + depth / 2 + 0.6, 4.1), (0.5, 0.5, 0.7), emit_mat("ct_lantern_y", "#ffcf6a", 3.0))
    B.box((x, y - depth / 2, 6.0), (4.0, 0.2, 1.4), c)
    B.box((x, y - depth / 2 + 0.12, 6.0), (3.2, 0.06, 0.6), m["crystal"][k % 4])


def nightmarket(rng, lk):
    """The night market of Aurelis: a long street along x with two rows of stalls behind, strings of red and gold
    lanterns crossing over the road, hanging banners, glowing shop signs, stacked houses and spires behind,
    a floating upside-down house above. The road (y -2..8) stays clear for the motorbike chase."""
    m = materials(lk)
    plane("ct_floor", -900, -900, 900, 900, -14.0, mat("ct_sea", "#d9d3f0", 0.95))
    G = Batch("ct_g")
    G.box((0, -10, -0.5), (200, 110, 1.0), m["paving"])
    G.box((0, 3, 0.03), (200, 10, 0.06), m["asphalt"])
    G.build()
    B = Batch("ct_nightmarket")
    k = 0
    for x in range(-90, 91, 7):
        stall(B, m, x, -9.5, k)
        if k % 3 == 0:
            stall(B, m, x + 3.5, -15, k + 5)
        k += 1
    for x in range(-96, 97, 11):
        stack_house(B, m, rng, x + rng.uniform(-2, 2), -24 - rng.uniform(0, 4), levels=rng.randint(3, 5))
    red = emit_mat("ct_lantern_red", "#ff5a3a", 3.0)
    gold = emit_mat("ct_lantern_y", "#ffcf6a", 3.0)
    for i, y in enumerate((-6, -2, 2.5, 7, 11)):
        lantern_string(B, m, -90, 90, y, 10.5 + (i % 2), sag=1.6, step=1.2, col=red if i % 2 else gold)
    for x in range(-80, 81, 16):                                       # tall poles holding the strings
        B.box((x, -7.0, 6), (0.4, 0.4, 12), m["dark"])
        B.box((x, -7.0, 12.3), (0.9, 0.9, 0.9), m["crystal"][abs(x) % 4])
        B.box((x + 1.2, -7.0, 8.5), (2.0, 0.12, 4.5), m["fabric"])    # hanging banner
    float_house(B, m, rng, -10, -14, 28, upside=True, r=6)
    float_house(B, m, rng, 30, -20, 32, upside=True, r=5)
    for sx in (-1, 1):
        spire(B, m, rng, sx * 40, -46, h=rng.uniform(40, 55))
        leaning_tower(B, m, rng, sx * 70, -40, h=36, lean=sx * 0.4)
    lanterns(B, m, rng, -80, 80, -30, 10, 13, 24, n=40)
    clutter(B, m, rng, -80, 10, 80, 18, n=20, keep=(-90, -4, 90, 13))
    skyline(B, m, rng, y0=-60, rows=3)
    clouds(B, rng, -220, 220, 60, 160, -10, n=40)
    sky_stuff(B, m, rng)
    B.build()


def skybridge(rng, lk):
    """The Sky Bridge: a long stone bridge along x high above the clouds. Low front railing (camera side),
    a tall back railing with lantern posts and arches, glowing runes on the deck, floating islands and
    the floating city far behind, clouds far below."""
    m = materials(lk)
    plane("ct_floor", -900, -900, 900, 900, -60.0, mat("ct_cloud", "#e9e4ff", 0.95))
    stone = m["cream"]
    B = Batch("ct_skybridge")
    B.box((0, 2, -1.0), (240, 12, 2.0), m["paving"])                    # deck
    B.box((0, 2, -3.2), (240, 9, 2.4), stone)
    for x in range(-110, 111, 22):                                      # arches underneath
        B.cone((x, 2, -40), 3.0, 2.2, 36, stone, sides=10)
    B.box((0, 7.7, 0.15), (240, 0.5, 0.3), stone)                       # front edge: only a low curb (camera side)
    for x in range(-118, 119, 2):                                       # back railing
        B.box((x, -3.6, 0.6), (0.4, 0.4, 1.2), stone)
    B.box((0, -3.6, 1.25), (240, 0.6, 0.25), stone)
    gold = emit_mat("ct_lantern_y", "#ffcf6a", 3.0)
    for x in range(-110, 111, 12):
        B.box((x, -3.6, 3.5), (0.6, 0.6, 7), m["dark"])
        B.box((x, -3.6, 7.4), (1.1, 1.1, 1.4), gold)
        if x % 24 == 0:                                                 # gate arches over the deck
            for sy in (-3.6,):
                pass
            B.box((x, -3.6, 9.5), (0.8, 0.8, 4), stone)
    rune = emit_mat("ct_rune", "#8af7ff", 2.0)
    for x in range(-110, 111, 6):
        B.box((x, 2, 0.02), (2.2, 0.25, 0.04), rune)
    for k in range(12):
        x = rng.uniform(-150, 150); y = rng.uniform(-140, -50); z = rng.uniform(-10, 30)
        rock(B, m, x, y, z, rng.uniform(4, 9))
        if k % 2 == 0:
            float_house(B, m, rng, x, y, z + 4, upside=False, r=5)
    for sx in (-1, 1):
        spire(B, m, rng, sx * 60, -160, h=70)
    skyline(B, m, rng, y0=-200, rows=2)
    clouds(B, rng, -260, 260, -260, 260, -50, n=90)
    clouds(B, rng, -200, 200, 30, 120, -25, n=30)
    lanterns(B, m, rng, -80, 80, -40, 30, 6, 26, n=30)
    sky_stuff(B, m, rng)
    B.build()


# ------------------------------------------------------------------ PHONE BATTERY sets (2026-12-13)

def cobweb(B, m, x, y, z, s=1.5, yaw=0.0):
    web = mat("ct_web", "#e8e8f0", 0.9)
    for k in range(5):
        B.box((x, y, z), (s * 2, 0.03, 0.04), web, yaw=yaw + k * 36)
    B.box((x, y, z - s * 0.3), (s * 1.2, 0.03, 0.03), web, yaw=yaw + 15)


def towerstairs(rng, lk):
    """Inside the old clock tower: a round stone room (back half walled, the camera side open), a spiral stair
    winding up around a central post, huge rusty gears turning on the walls, cobwebs, dusty light beams from
    slit windows, chains hanging from the dark above."""
    m = materials(lk)
    stone = tmat("ct_towerstone", "bricks", 6, "#8a8296", 0.3)
    G = Batch("ct_g")
    G.box((0, 0, -0.5), (60, 60, 1.0), m["paving"])
    G.build()
    B = Batch("ct_towerstairs")
    R = 14.0
    for k in range(28):                                   # back half of the round wall
        a = math.pi * (1.0 + k / 27.0)
        B.box((math.cos(a) * R, math.sin(a) * R, 20), (3.4, 1.4, 40), stone, yaw=math.degrees(a) + 90)
    n = 64                                                # spiral stair around the room's centre-back
    for k in range(n):
        a = math.pi * 1.05 + k * 0.32
        r = 9.0
        z = 0.3 + k * 0.62
        B.box((math.cos(a) * r, -3 + math.sin(a) * r * 0.55, z), (3.6, 1.6, 0.4), m["wood"], yaw=math.degrees(a))
    B.cone((0, -3, 0), 1.2, 1.0, 42, stone, sides=10)
    for (x, z, r) in ((-9, 10, 4.5), (8, 16, 5.5), (-6, 26, 3.5), (5, 30, 4.0)):
        gear(B, m["dark"], x, -12.5, z, r, teeth=12, thick=0.8)
    for (x, z) in ((-11, 8), (10, 20), (-7, 30)):         # slit windows with light
        B.box((x, -13.2, z), (0.7, 0.4, 3.0), emit_mat("ct_slit", "#bcd4ff", 2.0))
    for _ in range(14):
        cobweb(B, m, rng.uniform(-12, 12), rng.uniform(-12, -9), rng.uniform(3, 34), s=rng.uniform(1.0, 2.2),
               yaw=rng.uniform(-30, 30))
    for x in (-4, 3, 7):                                  # chains
        for j in range(16):
            B.box((x, -8, 40 - j * 1.1), (0.25, 0.25, 0.9), m["dark"], yaw=45 * (j % 2))
    for _ in range(10):
        B.box((rng.uniform(-10, 10), rng.uniform(-9, 4), 0.3), (rng.uniform(0.6, 1.4),) * 2 + (0.6,), m["wood"])
    lanterns(B, m, rng, -8, 8, -10, -2, 6, 30, n=6)
    B.build()


def towertop(rng, lk):
    """The top of the old clock tower in a storm: a stone platform with low battlements (camera side open),
    the huge clock face behind, a lightning rod spire, the dark town far below with a thousand dim screens."""
    m = materials(lk)
    stone = tmat("ct_towerstone", "bricks", 6, "#8a8296", 0.3)
    plane("ct_floor", -900, -900, 900, 900, -60.0, mat("ct_townfar", "#1c1830", 0.95))
    B = Batch("ct_towertop")
    B.box((0, -2, -0.5), (28, 22, 1.0), m["paving"])
    B.box((0, -2, -30), (24, 18, 58), stone)               # the tower body going down
    for x in range(-13, 14, 3):                            # back battlements only
        B.box((x, -12.6, 1.0), (1.6, 1.0, 2.0), stone)
    for y in range(-11, 6, 3):
        for x in (-13.6, 13.6):
            B.box((x, y, 0.6), (1.0, 1.6, 1.2), stone)
    giant_clock(B, m, 0, -14.5, 14.0, r=9.0)
    clock_disc(0, -15.2, 14.0, r=9.0)
    B.cone((0, -14, 24), 1.2, 0.2, 18, m["dark"], sides=8)  # lightning rod
    B.box((0, -14, 42.5), (0.8, 0.8, 0.8), emit_mat("ct_rodtip", "#bfe3ff", 4.0))
    for _ in range(260):                                    # dim phone screens in the town far below
        x, y = rng.uniform(-220, 220), rng.uniform(-260, -40)
        B.box((x, y, -58), (0.9, 0.9, 0.2), emit_mat("ct_screen", "#7dd3fc", 1.5))
    for _ in range(40):
        x, y = rng.uniform(-200, 200), rng.uniform(-260, -60)
        h = rng.uniform(8, 30)
        B.box((x, y, -60 + h / 2), (rng.uniform(6, 12), rng.uniform(6, 12), h), m["dark"])
    clouds(B, rng, -260, 260, -300, 300, 60, n=50, m=m)
    B.build()


# ------------------------------------------------------------------ BONE TOWN (owner scenario 2026-12-13)

def bone(B, mb, x, y, z, L=2.0, yaw=0.0, w=None):
    """A cartoon bone lying flat: a shaft and two double knobs at each end."""
    w = w or L * 0.16
    B.box((x, y, z + w / 2), (L, w, w), mb, yaw=yaw)
    c, s_ = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    for e in (-1, 1):
        for k in (-1, 1):
            ex = x + c * e * L / 2 - s_ * k * w * 0.55
            ey = y + s_ * e * L / 2 + c * k * w * 0.55
            B.box((ex, ey, z + w * 0.6), (w * 1.35, w * 1.35, w * 1.2), mb, yaw=yaw + 45)


def bone_up(B, mb, x, y, z, L=3.0, w=None):
    """A bone standing upright (posts, fences)."""
    w = w or L * 0.15
    B.cone((x, y, z), w / 2, w / 2, L, mb, sides=8)
    for e in (0, 1):
        for k in (-1, 1):
            B.box((x + k * w * 0.55, y, z + e * L), (w * 1.3, w * 1.3, w * 1.3), mb, yaw=45)


def bone_pile(B, mb, rng, x, y, r=4.0, h=3.0, n=60):
    """A heap of bones: a hidden bone-coloured mound covered with criss-crossed bones."""
    B.cone((x, y, 0), r, r * 0.25, h, mb, sides=12)
    for _ in range(n):
        a = rng.uniform(0, 2 * math.pi)
        d = math.sqrt(rng.uniform(0, 1)) * r
        z = h * (1 - d / r) * 0.95
        bone(B, mb, x + math.cos(a) * d, y + math.sin(a) * d, z, L=rng.uniform(1.0, 2.4), yaw=rng.uniform(0, 180))


def pumpkin(B, m, x, y, z=0.0, s=1.0):
    org = mat("ct_pumpkin", "#e8701a", 0.6)
    glow = emit_mat("ct_pumpkin_glow", "#ffb030", 4.0)
    for k in range(6):
        B.box((x, y, z + 0.6 * s), (1.5 * s, 1.0 * s, 1.15 * s), org, yaw=k * 30)
    B.box((x, y, z + 1.3 * s), (0.22 * s, 0.22 * s, 0.45 * s), mat("ct_stem2", "#3a6a2a", 0.7))
    for ex in (-0.32, 0.32):
        B.box((x + ex * s, y + 0.55 * s, z + 0.75 * s), (0.28 * s, 0.05, 0.22 * s), glow, yaw=0)
    B.box((x, y + 0.55 * s, z + 0.38 * s), (0.7 * s, 0.05, 0.14 * s), glow)


def dead_tree(B, m, rng, x, y, h=10.0):
    d = m["dark"]
    B.cone((x, y, 0), 0.7, 0.35, h, d, sides=7)
    for k in range(6):
        z = h * rng.uniform(0.45, 0.95)
        L = rng.uniform(2.0, 4.5)
        yw = rng.uniform(0, 360)
        c, s_ = math.cos(math.radians(yw)), math.sin(math.radians(yw))
        B.box((x + c * L / 2, y + s_ * L / 2, z + L * 0.25), (L, 0.25, 0.25), d, yaw=yw)


def bone_house(B, m, rng, x, y, s=1.0):
    """A crooked house with walls of plaster, a roof shingled with bones, glowing windows."""
    mb = m["bone"]
    w, d, h = 8 * s, 7 * s, rng.uniform(6, 9) * s
    col = m["walls"][rng.randrange(len(m["walls"]))]
    B.box((x, y, h / 2), (w, d, h), col)
    windows(B, m, x, y, w, d, 1.5, h - 1.0)
    for k in range(int(w / 1.0) + 1):                       # bone shingles in two slopes
        for j, sy in enumerate((-1, 1)):
            bone(B, mb, x - w / 2 + k * 1.0, y + sy * d * 0.25, h + 0.6 + (1 - j) * 0.0, L=d * 0.6, yaw=90 + sy * 8)
    B.box((x, y, h + 1.3), (w + 0.4, 0.6, 0.6), mb)
    bone_up(B, mb, x + w / 2 - 1.2, y - d / 4, h, L=3.0 * s)     # chimney bone


def bonetown(rng, lk, empty=False):
    """BONE TOWN: a dark Halloween city where everything is bones - bone-roof houses, bone fences, bone arches
    over the street, heaps of bones, the giant bone mountain at the back (glued together from tiny bones),
    pumpkin lanterns, dead trees, bats, a huge moon."""
    m = materials(lk)
    m["bone"] = tmat("ct_bone", "plaster", 4, "#efe4c8", 0.35, rough=0.6)
    mb = m["bone"]
    plane("ct_floor", -900, -900, 900, 900, -0.05, mat("ct_bonefield", "#2a2230", 0.95))
    G = Batch("ct_g")
    G.box((0, -10, -0.4), (200, 120, 0.8), m["paving"])
    G.build()
    B = Batch("ct_bonetown")
    if not empty:
        # the giant bone mountain (back centre), glued from small bones
        B.cone((0, -46, 0), 22, 4, 34, mb, sides=16)
        for _ in range(420):
            a = rng.uniform(0, 2 * math.pi)
            zf = rng.uniform(0, 0.97)
            r = 22 - (22 - 4) * zf
            bone(B, mb, math.cos(a) * r, -46 + math.sin(a) * r, zf * 34, L=rng.uniform(1.4, 3.2), yaw=math.degrees(a) + rng.uniform(-40, 40))
        B.box((0, -46, 35), (3, 3, 3), emit_mat("ct_bonetop", "#ffd36a", 3.0))
    else:
        # the mountain is EATEN: only a cracked low ring of bone dust is left, a dark crater, a few stray bones
        dust = tmat("ct_bonedust", "concrete2", 6, "#cfc3a4", 0.5)
        B.cone((0, -40, 0), 24, 21, 1.6, dust, sides=24)
        B.cone((0, -40, 1.55), 20, 20, 0.1, mat("ct_crater", "#15101c", 0.9), sides=24)
        for k in range(10):                                   # cracks glowing from below
            a = 2 * math.pi * k / 10 + rng.uniform(-0.2, 0.2)
            B.box((math.cos(a) * 10, -40 + math.sin(a) * 10, 1.7), (16, 0.35, 0.05), emit_mat("ct_crack", "#ffb030", 2.5), yaw=math.degrees(a))
        for _ in range(26):
            a = rng.uniform(0, 2 * math.pi); d = rng.uniform(18, 26)
            bone(B, mb, math.cos(a) * d, -40 + math.sin(a) * d, 0.1, L=rng.uniform(1.0, 2.2), yaw=rng.uniform(0, 180))
        for x in range(-30, 31, 6):                           # signs of the long eating: empty plates and forks
            B.box((x, -12, 0.06), (1.4, 1.4, 0.06), mat("ct_plate", "#f8fafc", 0.3))
    # houses on both sides, set back from the street
    for x in range(-70, 71, 11):
        if abs(x) < 8:
            continue
        bone_house(B, m, rng, x + rng.uniform(-1, 1), -20 - rng.uniform(0, 3), s=rng.uniform(0.9, 1.15))
    for x in range(-64, 65, 13):
        if abs(x) > 10:
            bone_house(B, m, rng, x, 22 + rng.uniform(0, 3), s=0.9)
    # bone fences along the back of the street
    for x in range(-60, 61, 2):
        if abs(x) > 5:
            bone_up(B, mb, x, -13, 0, L=2.2)
    B.box((0, -13, 1.6), (120, 0.3, 0.3), mb)
    # bone arches over the street
    for x in (-36, -12, 12, 36):
        for sy in (-11, 10):
            bone_up(B, mb, x, sy, 0, L=9.0, w=1.0)
        bone(B, mb, x, -0.5, 9.5, L=22, yaw=90, w=1.0)
    # bone heaps, pumpkins, dead trees
    for (x, y, r) in ((-24, -8, 4.5), (22, -9, 5.0), (-46, 6, 4.0), (44, 8, 4.0), (-8, -30, 6), (14, -32, 5)):
        if empty:
            B.cone((x, y, 0), r, r * 0.9, 0.3, tmat("ct_bonedust", "concrete2", 6, "#cfc3a4", 0.5), sides=12)
            bone(B, mb, x + 0.5, y, 0.3, L=1.4, yaw=rng.uniform(0, 180))
        else:
            bone_pile(B, mb, rng, x, y, r=r, h=r * 0.7, n=int(r * 14))
    # extra Halloween detail: orange/purple lantern strings, gravestones, candles, cobwebs, crows on the fences
    orange = emit_mat("ct_lantern_o", "#ff8a1e", 3.0)
    purple = emit_mat("ct_lantern_p", "#b06aff", 3.0)
    for i, y in enumerate((-8, 3, 12)):
        lantern_string(B, m, -60, 60, y, 11.5 + (i % 2), sag=1.8, step=1.4, col=orange if i % 2 == 0 else purple)
    grave = tmat("ct_grave", "concrete2", 4, "#7a7488", 0.4)
    for _ in range(14):
        x, y = rng.uniform(-60, 60), rng.uniform(-19, -15)
        if abs(x) < 8:
            continue
        B.box((x, y, 1.0), (1.4, 0.4, 2.0), grave, yaw=rng.uniform(-12, 12))
        B.box((x, y + 0.1, 2.05), (1.4, 0.4, 0.4), grave)
    for _ in range(30):
        x = rng.uniform(-60, 60); y = rng.choice((rng.uniform(-12.5, -11), rng.uniform(11, 13)))
        B.box((x, y, 0.35), (0.25, 0.25, 0.7), mat("ct_candle", "#f3ead8", 0.6))
        B.box((x, y, 0.8), (0.12, 0.12, 0.2), emit_mat("ct_flame", "#ffc040", 6.0))
    for _ in range(10):
        cobweb(B, m, rng.uniform(-60, 60), -15.5, rng.uniform(4, 8), s=rng.uniform(1.2, 2.0))
    for _ in range(12):                                       # crows on the bone fence
        x = rng.uniform(-58, 58)
        if abs(x) < 6:
            continue
        B.box((x, -13, 2.4), (0.5, 0.9, 0.5), m["dark"])
        B.box((x, -12.6, 2.75), (0.35, 0.35, 0.35), m["dark"])
        B.box((x, -12.35, 2.75), (0.12, 0.25, 0.1), mat("ct_beak", "#e8a020", 0.5))
    for _ in range(28):
        pumpkin(B, m, rng.uniform(-60, 60), rng.choice((rng.uniform(-12, -9), rng.uniform(11, 16))), 0, rng.uniform(0.7, 1.3))
    for x in (-52, -30, 30, 52):
        dead_tree(B, m, rng, x, -16, h=rng.uniform(9, 13))
    for _ in range(40):                                      # loose bones on the street edges
        bone(B, mb, rng.uniform(-60, 60), rng.choice((rng.uniform(-12, -8), rng.uniform(10, 14))), 0, L=rng.uniform(0.8, 1.6),
             yaw=rng.uniform(0, 180))
    for _ in range(18):                                      # bats
        x, y, z = rng.uniform(-60, 60), rng.uniform(-70, -20), rng.uniform(20, 40)
        for sx in (-1, 1):
            B.box((x + sx * 0.6, y, z), (1.1, 0.1, 0.35), m["dark"], yaw=sx * 15)
        B.box((x, y, z), (0.35, 0.3, 0.35), m["dark"])
    lanterns(B, m, rng, -60, 60, -30, 12, 9, 22, n=24)
    skyline(B, m, rng, y0=-80, rows=2)
    B.build()
    clock_disc(40, -250, 95, r=26)                           # the huge moon (an upright disc)
    try:
        import bpy
        ob = bpy.data.objects.get("ct_clock")
        if ob:
            ob.data.materials.clear()
            ob.data.materials.append(emit_mat("ct_moon", "#ffe2a0", 2.2))
        rim = bpy.data.objects.get("ct_clockrim")
        if rim:
            bpy.data.objects.remove(rim, do_unlink=True)
    except Exception:
        pass


# ------------------------------------------------------------------ RIFTWALKER ep4: the Hourglass Market (2026-12-13)

def hourglass(B, m, x, y, z, h=6.0, sand=0.6):
    """A giant hourglass: brass caps and posts, two glass bulbs (cones), glowing sand in both halves."""
    glass = mat("ct_glass", "#cfe8ff", 0.05)
    sandm = emit_mat("ct_sand_glow", "#ffcf6a", 1.6)
    brass = m["gold"]
    r = h * 0.28
    B.cone((x, y, z), r * 1.3, r * 1.3, h * 0.06, brass, sides=16)
    B.cone((x, y, z + h * 0.94), r * 1.3, r * 1.3, h * 0.06, brass, sides=16)
    B.cone((x, y, z + h * 0.06), r, r * 0.08, h * 0.44, glass, sides=16)
    B.cone((x, y, z + h * 0.5), r * 0.08, r, h * 0.44, glass, sides=16)
    B.cone((x, y, z + h * 0.06), r * 0.85, r * 0.85 * (1 - sand), h * 0.44 * sand, sandm, sides=16)
    B.cone((x, y, z + h * 0.5 + h * 0.44 * (1 - sand * 0.5)), r * 0.08 + r * 0.5 * (1 - sand), r * 0.9, h * 0.2 * (1 - sand), sandm, sides=16)
    for k in range(4):
        a = k * math.pi / 2 + math.pi / 4
        B.box((x + math.cos(a) * r * 1.15, y + math.sin(a) * r * 1.15, z + h / 2), (h * 0.05, h * 0.05, h), brass)


def hourglassmarket(rng, lk):
    """THE HOURGLASS MARKET: a market where time is money - stalls selling minutes, giant hourglass towers,
    a raised gear throne at the back (the Ticking King's) with huge turning gears and clock faces, sand streams
    flowing up into the throne from the town, brass lamps."""
    m = materials(lk)
    G = Batch("ct_g")
    G.box((0, -10, -0.4), (200, 120, 0.8), m["paving"])
    G.build()
    B = Batch("ct_hourglass")
    brass = m["gold"]
    # the gear throne at the back: a wide low dais (people can walk on it) and a TALL throne the King sits high on
    stone = tmat("ct_tstone2", "concrete2", 8, "#6a5a7a", 0.6)
    B.box((0, -28, 0.12), (18, 12, 0.24), stone)
    B.box((0, -31, 5.5), (6, 3, 11), stone)                 # throne column
    B.box((0, -31.5, 13), (6.5, 2, 6), brass)               # throne back
    B.box((0, -29.8, 10.6), (6.5, 3.5, 0.8), brass)         # seat (King sits at z ~11)
    for sx in (-1, 1):
        B.box((sx * 3.4, -29.8, 11.6), (0.8, 3.6, 1.2), brass)
        for k in range(6):                                  # brass pipes up the column
            B.box((sx * (3.3 + 0.4 * (k % 2)), -29.4, 1 + k * 1.7), (0.5, 0.5, 1.6), brass)
    B.box((0, -28.8, 6.0), (2.4, 0.3, 2.4), emit_mat("ct_keyhole", "#ffd36a", 2.0))   # the keyhole in the column
    for (gx, gz, r) in ((-8, 14, 5), (8, 15, 6), (0, 22, 4), (-13, 8, 3.5), (13, 9, 3.5)):
        gear(B, brass, gx, -34, gz, r, teeth=12, thick=0.8)
    giant_clock(B, m, 0, -35.5, 26, r=5.0)
    clock_disc(0, -36.0, 26, r=5.0)
    # hourglass towers and stalls
    for (x, y, h, s_) in ((-22, -16, 14, 0.7), (22, -16, 14, 0.3), (-34, -6, 10, 0.5), (34, -6, 10, 0.9), (-14, -36, 18, 0.2), (14, -36, 18, 0.8)):
        B.box((x, y, 0.6), (h * 0.5, h * 0.5, 1.2), stone)
        hourglass(B, m, x, y, 1.2, h=h, sand=s_)
    for k, x in enumerate(range(-44, 45, 8)):
        if abs(x) < 10:
            continue
        stall(B, m, x, -11, k)
        hourglass(B, m, x - 1.5, -10.6, 1.25, h=1.2, sand=0.5)     # little hourglasses for sale
        hourglass(B, m, x + 1.5, -10.6, 1.25, h=1.0, sand=0.2)
    for x in (-18, -8, 8, 18):
        eye_lamp(B, m, x, -6)
    lanterns(B, m, rng, -40, 40, -30, 8, 10, 22, n=30)
    for sx in (-1, 1):
        stack_house(B, m, rng, sx * 50, -22, levels=4, s=1.2)
        spire(B, m, rng, sx * 40, -44, h=46)
    clutter(B, m, rng, -45, -9, 45, 18, n=26, keep=(-18, -8, 18, 14))
    skyline(B, m, rng, y0=-60, rows=3)
    surround(B, m, rng)
    sky_stuff(B, m, rng)
    B.build()


# ------------------------------------------------------------------ MAGIC CITY (owner scenario 2026-12-14)
# A believable modern downtown (textured facades, framed windows, balconies, cornices, shop fronts with awnings,
# sidewalks with curbs, lamps, trees, parked cars, traffic lights) with a magic layer on top: floating lanterns,
# rune billboards, a floating crystal spire on the skyline. Owner: "real city, not boxes and triangles".

def _cyl(B, x, y, z, r, h, mm, sides=12):
    B.cone((x, y, z), r, r, h, mm, sides=sides)


def _ball(B, x, y, z, r, mm, sides=10):
    for k in range(4):
        a0, a1 = -math.pi / 2 + math.pi * k / 4, -math.pi / 2 + math.pi * (k + 1) / 4
        B.cone((x, y, z + r * math.sin(a0)), r * math.cos(a0) + 0.02, r * math.cos(a1) + 0.02, r * (math.sin(a1) - math.sin(a0)), mm, sides=sides)


def city_mats(lk):
    m = materials(lk)
    night = mood_of(lk) == "dark"
    m["glass_lit"] = emit_mat("mc_glass_lit", "#ffd9a0", 2.4 if night else 0.9)
    m["glass_blue"] = emit_mat("mc_glass_blue", "#9fd0ff", 1.6 if night else 0.6)
    m["glass_dark"] = mat("mc_glass_dark", "#1f2a38", 0.08)
    m["frame"] = mat("mc_frame", "#e8e2d6", 0.5)
    m["frame_dark"] = mat("mc_frame_dark", "#2a2a30", 0.4)
    m["metal"] = mat("mc_metal", "#6a6e78", 0.35)
    m["steel"] = mat("mc_steel", "#9aa0aa", 0.25)
    m["curb"] = tmat("mc_curb", "concrete2", 3, "#bdb8b0", 0.4)
    m["walk"] = tmat("mc_walk", "paving", 6, "#c8c0b8", 0.3)
    m["road"] = tmat("mc_road", "asphalt2", 10, "#5a5a60", 0.5)
    m["stripe"] = mat("mc_stripe", "#f2f0e6", 0.6)
    m["yellow"] = mat("mc_yellow", "#f2c230", 0.5)
    m["lamp"] = emit_mat("mc_lamp", "#fff0c8", 6.0 if night else 2.0)
    m["leaf"] = mat("mc_leaf", "#3f7a4a", 0.8)
    m["leaf2"] = mat("mc_leaf2", "#5a9a52", 0.8)
    m["bark"] = mat("mc_bark", "#5a4030", 0.9)
    m["red"] = mat("mc_red", "#c8282e", 0.4)
    m["tl_r"] = emit_mat("mc_tl_r", "#ff3030", 4.0)
    m["tl_g"] = emit_mat("mc_tl_g", "#30ff70", 4.0)
    m["siren_r"] = emit_mat("mc_siren_r", "#ff2030", 6.0)
    m["siren_b"] = emit_mat("mc_siren_b", "#2060ff", 6.0)
    m["rune"] = emit_mat("mc_rune", "#7af0ff", 3.0)
    m["rune2"] = emit_mat("mc_rune2", "#c07aff", 3.0)
    m["awn"] = [tmat("mc_awn%d" % i, "fabric", 2.5, c, 0.7) for i, c in enumerate(("#b8323a", "#2e6a5a", "#2a4a8a", "#c8902a", "#6a3a7a"))]
    m["sign"] = [emit_mat("mc_sign%d" % i, c, 2.5) for i, c in enumerate(("#ff5a7a", "#5ad0ff", "#ffd25a", "#7aff9a", "#c07aff"))]
    fac = []
    for i, (kind, c, mix) in enumerate((("bricks", "#ffffff", 0.0), ("plaster", "#e8dcc4", 0.6), ("bricks", "#c8a090", 0.4),
                                         ("plaster", "#b8c8d0", 0.6), ("concrete2", "#d8d0c0", 0.5), ("plaster", "#d8b890", 0.6),
                                         ("bricks", "#9a8a80", 0.5), ("plaster", "#a8b8a0", 0.6))):
        fac.append(tmat("mc_fac%d_%s" % (i, mood_of(lk)), kind, 4 if kind == "bricks" else 6, c, mix))
    m["fac"] = fac
    return m


def facade_building(B, m, rng, x, y_front, w, floors, depth=14.0, kind=None, shop=True, yaw_front=0):
    """A real-looking city building whose front faces +y at y_front: storefront (glass, door, awning, sign),
    upper floors with framed windows (some lit), sills, floor ledges, optional balconies and a fire escape,
    a cornice, and rooftop clutter (AC boxes, water tank, antenna)."""
    fac = kind if kind is not None else m["fac"][rng.randrange(len(m["fac"]))]
    gh, fh = 5.0, 3.4
    H = gh + floors * fh
    cy = y_front - depth / 2
    B.box((x, cy, H / 2), (w, depth, H), fac)
    yf = y_front + 0.06
    # ground floor
    if shop:
        B.box((x, yf + 0.05, 0.25), (w, 0.3, 0.5), m["curb"])                    # base plinth
        ng = max(1, int((w - 3) / 3.2))
        gw = (w - 2.4) / ng
        for i in range(ng):
            gx = x - w / 2 + 1.2 + gw * (i + 0.5)
            if i == ng // 2:
                B.box((gx, yf, 1.6), (1.6, 0.15, 3.2), m["glass_dark"])              # door
                B.box((gx, yf + 0.05, 3.3), (1.9, 0.2, 0.2), m["frame_dark"])
                B.box((gx + 0.55, yf + 0.12, 1.6), (0.08, 0.1, 0.5), m["steel"])     # handle
            else:
                B.box((gx, yf, 2.0), (gw - 0.4, 0.12, 2.8), (m["glass_lit"] if rng.random() < 0.7 else m["glass_blue"]) if rng.random() < m.get("L", 1.0) else m["glass_dark"])
                B.box((gx, yf + 0.05, 0.6), (gw - 0.2, 0.2, 0.2), m["frame_dark"])
                B.box((gx, yf + 0.05, 3.45), (gw - 0.2, 0.2, 0.2), m["frame_dark"])
            B.box((gx - gw / 2, yf + 0.05, 1.9), (0.2, 0.22, 3.8), m["frame_dark"])
        B.box((x + w / 2 - 1.1, yf + 0.05, 1.9), (0.2, 0.22, 3.8), m["frame_dark"])
        aw = m["awn"][rng.randrange(len(m["awn"]))]
        B.box((x, yf + 1.0, 3.95), (w - 1.0, 2.0, 0.12), aw)                        # awning (sloped look via 2 slabs)
        B.box((x, yf + 1.95, 3.7), (w - 1.0, 0.1, 0.5), aw)
        sg = m["sign"][rng.randrange(len(m["sign"]))]
        if m.get("L", 1.0) < 0.5:
            sg = m["frame_dark"]
        B.box((x, yf + 0.12, 4.55), (min(w - 2, 7.0), 0.18, 0.8), sg)               # glowing shop sign
        B.box((x, yf + 0.05, 4.55), (min(w - 2, 7.0) + 0.3, 0.12, 1.0), m["frame_dark"])
    B.box((x, yf + 0.15, gh), (w + 0.2, 0.5, 0.35), m["frame"])                     # ground-floor ledge
    # upper floors
    nwin = max(2, int(w / 2.8))
    pitch = w / nwin
    balc = rng.random() < 0.45
    for f in range(floors):
        z0 = gh + f * fh
        for i in range(nwin):
            wx = x - w / 2 + pitch * (i + 0.5)
            lit = rng.random() < 0.55 * m.get("L", 1.0)
            g = m["glass_lit"] if lit else (m["glass_dark"] if (rng.random() < 0.6 or m.get("L", 1.0) < 0.5) else m["glass_blue"])
            B.box((wx, yf, z0 + 1.75), (1.2, 0.1, 1.7), g)
            B.box((wx, yf + 0.08, z0 + 2.68), (1.5, 0.18, 0.16), m["frame"])         # lintel
            B.box((wx, yf + 0.14, z0 + 0.85), (1.55, 0.3, 0.14), m["frame"])         # sill
            B.box((wx - 0.68, yf + 0.06, z0 + 1.75), (0.12, 0.14, 1.8), m["frame"])
            B.box((wx + 0.68, yf + 0.06, z0 + 1.75), (0.12, 0.14, 1.8), m["frame"])
            B.box((wx, yf + 0.06, z0 + 1.75), (0.06, 0.12, 1.7), m["frame"])         # mullion
            if rng.random() < 0.12:                                                 # AC unit under a window
                B.box((wx + 0.3, yf + 0.35, z0 + 0.45), (0.9, 0.6, 0.55), m["steel"])
            if rng.random() < 0.15 and lit:                                         # flower box
                B.box((wx, yf + 0.3, z0 + 0.98), (1.3, 0.35, 0.25), m["wood"])
                B.box((wx, yf + 0.3, z0 + 1.18), (1.2, 0.3, 0.2), m["leaf2"])
        if balc and f % 2 == 1:                                                     # balcony with railing
            bw = min(w - 2, 6.0)
            B.box((x, yf + 0.7, z0 + 0.15), (bw, 1.4, 0.2), m["frame"])
            B.box((x, yf + 1.35, z0 + 0.75), (bw, 0.06, 0.06), m["metal"])
            B.box((x, yf + 1.35, z0 + 1.15), (bw, 0.08, 0.08), m["metal"])
            for k in range(int(bw / 0.5) + 1):
                B.box((x - bw / 2 + k * 0.5, yf + 1.35, z0 + 0.7), (0.05, 0.05, 0.9), m["metal"])
        B.box((x, yf + 0.1, z0 + fh), (w + 0.1, 0.3, 0.18), m["frame"])             # floor ledge
    if fac in m["fac"][::2] and floors >= 3 and rng.random() < 0.6:                 # fire escape zigzag
        fx = x + w / 2 - 2.0
        for f in range(floors):
            z0 = gh + f * fh
            B.box((fx, yf + 0.8, z0 + 0.1), (2.6, 1.4, 0.1), m["frame_dark"])
            B.box((fx, yf + 1.5, z0 + 0.55), (2.6, 0.05, 0.05), m["frame_dark"])
            B.box((fx, yf + 1.5, z0 + 0.9), (2.6, 0.05, 0.05), m["frame_dark"])
            s = 1 if f % 2 else -1
            B.box((fx + s * 0.3, yf + 0.8, z0 + 1.8), (0.5, 1.0, 3.4), m["frame_dark"], yaw=0)
    B.box((x, yf + 0.25, H + 0.35), (w + 0.6, 0.8, 0.7), m["frame"])               # cornice
    B.box((x, cy, H + 0.15), (w, depth, 0.3), m["dark"])
    for k in range(rng.randint(1, 3)):                                              # rooftop clutter
        ax = x + rng.uniform(-w / 2 + 1.5, w / 2 - 1.5)
        B.box((ax, cy + rng.uniform(-3, 2), H + 0.9), (1.6, 1.2, 1.2), m["steel"])
    if rng.random() < 0.5:
        tx = x + rng.uniform(-w / 3, w / 3)
        for lx in (-0.9, 0.9):
            for ly in (-0.9, 0.9):
                B.box((tx + lx, cy + ly, H + 1.2), (0.15, 0.15, 2.4), m["wood"])
        _cyl(B, tx, cy, H + 2.4, 1.3, 2.6, m["wood"], 12)
        B.cone((tx, cy, H + 5.0), 1.35, 0.1, 0.9, m["dark"], sides=12)
    if rng.random() < 0.4:
        B.box((x - w / 3, cy, H + 3.0), (0.1, 0.1, 6.0), m["metal"])
    return H


def street_lamp(B, m, x, y, face=1):
    on = ((int(x * 7 + y * 13) % 100) / 100.0) < m.get("L", 1.0)
    _cyl(B, x, y, 0, 0.18, 6.5, m["frame_dark"], 8)
    _cyl(B, x, y, 0, 0.3, 0.6, m["frame_dark"], 8)
    B.box((x, y + face * 0.8, 6.4), (0.12, 1.7, 0.12), m["frame_dark"])
    B.box((x, y + face * 1.6, 6.15), (0.6, 0.9, 0.35), m["frame_dark"])
    B.box((x, y + face * 1.6, 5.92), (0.5, 0.75, 0.1), m["lamp"] if on else m["glass_dark"])


def street_tree(B, m, rng, x, y):
    B.box((x, y, 0.2), (1.6, 1.6, 0.4), m["curb"])
    _cyl(B, x, y, 0.2, 0.2, 3.2, m["bark"], 8)
    for k in range(5):
        _ball(B, x + rng.uniform(-0.9, 0.9), y + rng.uniform(-0.9, 0.9), 3.4 + rng.uniform(0, 1.6), rng.uniform(1.0, 1.5),
              m["leaf"] if k % 2 else m["leaf2"], 8)


def car(B, m, x, y, yaw=0.0, color="#2a5aa8", police=False):
    """A parked city car along x (yaw 0 = nose to +x): body, cabin with glass, wheels, lights; police = white/blue
    livery, a red/blue light bar and a gold door badge."""
    body = mat("mc_car_" + color.strip("#"), color, 0.25)
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    def P(u, v): return (x + u * c - v * s, y + u * s + v * c)
    B.box((*P(0, 0), 0.95), (4.6, 2.0, 0.9), body, yaw=yaw)
    B.box((*P(-0.2, 0), 1.75), (2.6, 1.8, 0.75), body, yaw=yaw)
    B.box((*P(-0.2, 0), 1.75), (2.4, 1.86, 0.6), m["glass_dark"], yaw=yaw)
    B.box((*P(1.05, 0), 1.75), (0.12, 1.7, 0.6), m["glass_dark"], yaw=yaw)
    for u in (-1.45, 1.45):
        for v in (-1.0, 1.0):
            q = P(u, v)
            B.box((q[0], q[1], 0.45), (0.9, 0.32, 0.9), m["frame_dark"], yaw=yaw)
            B.box((q[0], q[1], 0.45), (0.64, 0.36, 0.64), m["metal"], yaw=yaw + 45 if False else yaw)
    for v in (-0.65, 0.65):
        B.box((*P(2.31, v), 1.0), (0.06, 0.45, 0.22), m["lamp"], yaw=yaw)
        B.box((*P(-2.31, v), 1.0), (0.06, 0.45, 0.22), m["tl_r"], yaw=yaw)
    B.box((*P(0, 0), 0.55), (4.7, 2.05, 0.15), m["frame_dark"], yaw=yaw)
    if police:
        B.box((*P(0.2, 0), 0.95), (2.0, 2.04, 0.35), mat("mc_police_band", "#1a3a8a", 0.3), yaw=yaw)
        B.box((*P(0.2, 1.03), 1.15), (0.5, 0.05, 0.5), m["gold"], yaw=yaw)
        B.box((*P(0.2, -1.03), 1.15), (0.5, 0.05, 0.5), m["gold"], yaw=yaw)
        B.box((*P(-0.2, -0.45), 2.22), (0.5, 0.7, 0.22), m["siren_r"], yaw=yaw)
        B.box((*P(-0.2, 0.45), 2.22), (0.5, 0.7, 0.22), m["siren_b"], yaw=yaw)
        B.box((*P(-0.2, 0), 2.14), (0.6, 1.6, 0.08), m["frame_dark"], yaw=yaw)


def traffic_light(B, m, x, y):
    _cyl(B, x, y, 0, 0.16, 4.6, m["frame_dark"], 8)
    B.box((x, y, 5.2), (0.6, 0.5, 1.6), m["frame_dark"])
    B.box((x, y + 0.27, 5.65), (0.38, 0.05, 0.38), m["tl_r"])
    B.box((x, y + 0.27, 4.75), (0.38, 0.05, 0.38), m["tl_g"])


def magiccity(rng, lk, hq=False, lights=1.0, tower=False):
    """MAGIC CITY downtown street (owner 2026-12-14): actors on the near sidewalk/road around the origin, camera
    from +y. Road along x (y -12..-2) with lane lines, crosswalk, curbs; sidewalks both sides with lamps, trees,
    benches, hydrants, bins, a bus stop; a continuous row of detailed buildings behind (fronts at y -17) and side
    blocks; parked cars (and Magic Police cars if hq); floating lanterns and a floating crystal spire overhead.
    hq=True puts the MAGIC POLICE headquarters in the middle of the row (columns, blue sign, flags, police cars)."""
    m = city_mats(lk)
    m["L"] = lights
    plane("ct_floor", -900, -900, 900, 900, -0.05, m["walk"])
    G = Batch("mc_ground")
    G.box((0, -7, 0.02), (240, 10, 0.04), m["road"])
    for x in range(-118, 119, 6):
        G.box((x, -7, 0.05), (3.0, 0.18, 0.02), m["stripe"])
    G.box((0, -2.0, 0.12), (240, 0.3, 0.24), m["curb"])
    G.box((0, -12.0, 0.12), (240, 0.3, 0.24), m["curb"])
    G.box((0, -14.5, 0.1), (240, 5, 0.2), m["walk"])
    G.box((0, 4, 0.1), (240, 12, 0.2), m["walk"])
    for k in range(7):                                                        # crosswalk at x 22
        G.box((22, -2.6 - k * 1.3, 0.05), (4.0, 0.7, 0.02), m["stripe"])
    for x in (-40, 10, 55):
        _cyl(G, x, -7, 0.03, 0.5, 0.04, m["metal"], 12)                        # manholes
    G.build()
    B = Batch("mc_city")
    x = -110.0
    k = 0
    while x < 110:
        w = rng.choice((9.0, 10.0, 12.0, 14.0))
        cx = x + w / 2
        if (hq or tower) and abs(cx) < 9:
            x = 9.0
            continue
        facade_building(B, m, rng, cx, -17.0, w, rng.randint(3, 7))
        x += w
        k += 1
    if tower:
        money_tower(B, m, rng)
    if hq:
        stone = tmat("mc_hq_stone", "concrete2", 6, "#e4e0d8", 0.3)
        B.box((0, -24, 9), (18, 14, 18), stone)
        B.box((0, -16.6, 0.3), (19, 1.4, 0.6), m["curb"])
        B.box((0, -15.8, 0.15), (16, 1.0, 0.3), m["curb"])
        for cxx in (-6, -2, 2, 6):
            _cyl(B, cxx, -16.4, 0.6, 0.55, 8.4, stone, 16)
            B.box((cxx, -16.4, 9.2), (1.4, 1.4, 0.4), stone)
        B.box((0, -16.5, 10.0), (19, 1.8, 1.4), stone)
        B.box((0, -15.55, 10.0), (12, 0.2, 1.1), emit_mat("mc_hq_sign", "#3a7aff", 3.5))     # MAGIC POLICE sign panel
        B.box((0, -17.0, 3.0), (4.0, 0.2, 6.0), m["glass_blue"])                            # big doors
        for gx in (-4.5, 4.5):
            for gz in (3.5, 7.0):
                B.box((gx * 1.6, -16.95, gz + 8), (2.0, 0.12, 2.4), m["glass_lit"])
        B.box((0, -16.9, 13.5), (3.0, 0.2, 3.0), m["gold"])                                 # badge emblem
        B.box((0, -16.8, 13.5), (1.6, 0.2, 1.6), emit_mat("mc_hq_star", "#ffe27a", 3.0))
        for fx_ in (-8.5, 8.5):
            _cyl(B, fx_, -13.5, 0, 0.1, 9.0, m["steel"], 8)
            B.box((fx_ + 1.0, -13.5, 8.2), (2.0, 0.05, 1.2), mat("mc_flag", "#2a4aa8", 0.6))
        for i, cx_ in enumerate((-30, -18, 16, 30)):
            car(B, m, cx_, -10.3, 0, "#f2f2f2", police=True)
    # side blocks (frame the street; camera side open)
    for sx in (-1, 1):
        facade_building(B, m, rng, sx * 34, 30.0, 12, 5, depth=10, shop=True)
    # sidewalk furniture
    for x_ in range(-96, 97, 12):
        street_lamp(B, m, x_, -2.9, -1)
        street_lamp(B, m, x_ + 6, -13.0, 1)
    for x_ in range(-90, 91, 18):
        if not (hq and abs(x_) < 12):
            street_tree(B, m, rng, x_ + 3, -14.2)
    for x_ in (-46, -16, 40, 64):
        B.box((x_, 7.5, 0.55), (3.2, 0.9, 0.12), m["wood"])                    # benches near side
        B.box((x_, 7.9, 0.95), (3.2, 0.12, 0.7), m["wood"])
        for lx in (-1.4, 1.4):
            B.box((x_ + lx, 7.6, 0.27), (0.12, 0.8, 0.55), m["frame_dark"])
    for x_ in (-58, -28, 34, 70):
        _cyl(B, x_, -1.2, 0.2, 0.22, 0.7, m["red"], 10)                        # hydrants
        _ball(B, x_, -1.2, 0.95, 0.24, m["red"], 8)
    for x_ in (-36, 28, 52):
        _cyl(B, x_, -14.0, 0.2, 0.4, 1.1, m["frame_dark"], 10)                 # bins
    traffic_light(B, m, 19.5, -2.6)
    traffic_light(B, m, 24.5, -12.6)
    # bus stop
    B.box((-70, -14.8, 2.4), (5, 0.1, 2.6), m["glass_blue"])
    B.box((-70, -14.0, 3.8), (5.4, 2.0, 0.15), m["frame_dark"])
    for lx in (-2.5, 2.5):
        B.box((-70 + lx, -14.0, 1.9), (0.12, 0.12, 3.8), m["frame_dark"])
    # parked cars on the far side of the road
    cols = ("#c8323a", "#2a5aa8", "#e8e8e8", "#2a2a30", "#3a8a5a", "#e8c040")
    for i, cx_ in enumerate((-80, -62, -45, 42, 60, 78)):
        if hq and abs(cx_) < 34:
            continue
        car(B, m, cx_, -10.3, 0, cols[i % len(cols)])
    # magic layer: floating lanterns, rune billboards, floating crystal spire on the skyline
    lan = emit_mat("mc_float_lan", "#ffb060", 3.5)
    for i in range(int(36 * lights)):
        lx, ly, lz = rng.uniform(-80, 80), rng.uniform(-30, 10), rng.uniform(10, 26)
        B.box((lx, ly, lz), (0.6, 0.6, 0.8), lan)
    for bx in (-52, 48):
        B.box((bx, -17.3, 22.0), (8.0, 0.3, 4.0), m["frame_dark"])
        for r in range(5):
            B.box((bx - 3 + r * 1.5, -17.1, 22.0 + (r % 2) * 0.6), (0.8, 0.1, 0.8), m["rune"] if r % 2 else m["rune2"])
    sp = tmat("mc_spire", "concrete2", 8, "#a8a0c8", 0.5)
    for (sx_, sy_, h_) in ((-60, -120, 70), (40, -140, 95), (95, -110, 55), (-110, -130, 80)):
        B.box((sx_, sy_, h_ / 2), (10, 10, h_), sp)
        B.cone((sx_, sy_, h_), 6, 0.3, 14, sp, sides=8)
        for z in range(10, int(h_), 6):
            B.box((sx_, sy_ + 5.05, z), (7, 0.1, 1.2), m["glass_lit"])
    B.cone((0, -180, 60), 14, 0.5, 24, mat("mc_island", "#6a5a50", 0.8), sides=10, rot=0)            # floating island
    B.box((0, -180, 60.5), (26, 26, 1.0), mat("mc_isl_top", "#4a8a52", 0.8))
    for cr in range(6):
        B.cone((rng.uniform(-6, 6), -180 + rng.uniform(-6, 6), 61), 1.0, 0.1, rng.uniform(4, 9), m["crystal"][cr % 4], sides=6)
    if lights <= 0.01:                                                      # the one window still lit: Mia's
        B.box((5.0, -16.88, 11.0), (2.6, 0.15, 2.4), emit_mat("mc_last_window", "#ffd9a0", 2.2))
        B.box((5.0, -16.8, 11.0), (0.12, 0.2, 2.4), m["frame"])
    clouds(B, rng, -260, 260, -320, -120, 85, n=30, m=m)
    B.build()


# ------------------------------------------------------------------ THE GOLD VAULT (RIFTWALKER ep5, 2026-12-14)
# A huge treasure cave: a mountain of gold coins, crowns, goblets, chests and gems in the middle, the dragon
# lies on top of it; glowing crystal clusters, jagged rock walls, stalactites, braziers with fire, golden
# statues of people who answered the riddle wrong (statues=False = they woke up and left).

def coin_heap(B, m, rng, x, y, r, h, n=300, gems=True):
    """A mound of gold: a smooth emissive gold cone covered with tilted coins, goblets, crowns and gems."""
    B.cone((x, y, 0), r, r * 0.12, h, m["gold_e"], sides=18)
    for _ in range(int(r * 1.5)):                         # lumps so the heap is not a smooth cone
        a = rng.uniform(0, 2 * math.pi); d = rng.uniform(0.25, 0.85) * r
        rr = rng.uniform(0.18, 0.32) * r
        z0 = max(0.0, h * (1 - d / r) - rr * 0.5)
        B.cone((x + math.cos(a) * d, y + math.sin(a) * d, z0), rr, rr * 0.2, rr * 0.9, m["gold_e"], sides=10)
    for _ in range(n):
        a = rng.uniform(0, 2 * math.pi)
        d = math.sqrt(rng.uniform(0, 1)) * r
        z = h * (1 - d / r) * 0.97 + 0.05
        cx, cy = x + math.cos(a) * d, y + math.sin(a) * d
        B.cone((cx, cy, z), 0.3, 0.3, 0.08, m["coin"], sides=10, rot=rng.uniform(-0.5, 0.5))
    for _ in range(n // 25):
        a = rng.uniform(0, 2 * math.pi); d = math.sqrt(rng.uniform(0.05, 0.9)) * r
        z = h * (1 - d / r) * 0.95
        cx, cy = x + math.cos(a) * d, y + math.sin(a) * d
        kind = rng.randrange(4)
        if kind == 0:                                     # goblet
            B.cone((cx, cy, z), 0.35, 0.08, 0.5, m["coin"], sides=10)
            B.cone((cx, cy, z + 0.5), 0.08, 0.4, 0.6, m["coin"], sides=10)
        elif kind == 1:                                   # crown with gem points
            B.cone((cx, cy, z), 0.55, 0.6, 0.45, m["coin"], sides=12)
            for j in range(5):
                aa = j * 2 * math.pi / 5
                B.cone((cx + math.cos(aa) * 0.55, cy + math.sin(aa) * 0.55, z + 0.45), 0.12, 0.0, 0.35, m["coin"], sides=4)
            B.box((cx, cy + 0.58, z + 0.25), (0.22, 0.1, 0.22), m["crystal"][1])
        elif kind == 2 and gems:                          # big gem
            B.cone((cx, cy, z), 0.45, 0.0, 0.9, m["crystal"][rng.randrange(4)], sides=5)
        else:                                             # treasure chest
            yaw = rng.uniform(0, 180)
            B.box((cx, cy, z + 0.45), (1.6, 1.0, 0.9), m["wood"], yaw=yaw)
            B.box((cx, cy, z + 0.95), (1.7, 1.05, 0.12), m["coin"], yaw=yaw)
            B.box((cx, cy, z + 1.05), (1.4, 0.8, 0.2), m["gold_e"], yaw=yaw)


def gold_statue(B, m, x, y, yaw=0.0, s=1.0, pose=0):
    """A person turned to gold: legs, body, head, arms (pose 0 arms up in fear, 1 arm reaching, 2 covering face)."""
    g = m["statue"]
    B.box((x, y, 0.3 * s), (2.0 * s, 2.0 * s, 0.6 * s), m["rock"], yaw=yaw)            # plinth of rock
    for sx in (-1, 1):
        B.box((x + sx * 0.32 * s, y, 1.45 * s), (0.42 * s, 0.45 * s, 1.7 * s), g, yaw=yaw)
    B.box((x, y, 3.0 * s), (1.25 * s, 0.7 * s, 1.5 * s), g, yaw=yaw)
    _ball(B, x, y, 4.25 * s, 0.6 * s, g)
    c, sn = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    for sx in (-1, 1):
        ax, ay = x + sx * 0.85 * s * c, y + sx * 0.85 * s * sn
        if pose == 0:
            B.box((ax, ay, 4.2 * s), (0.32 * s, 0.32 * s, 1.5 * s), g, yaw=yaw)
        elif pose == 1 and sx > 0:
            B.box((ax - 0.9 * s * sn, ay + 0.9 * s * c, 3.5 * s), (0.32 * s, 1.6 * s, 0.32 * s), g, yaw=yaw)
        else:
            B.box((ax, ay, 2.8 * s), (0.32 * s, 0.32 * s, 1.3 * s), g, yaw=yaw)


def goldvault(rng, lk, statues=True, hourglasses=False, crystal=False):
    m = materials(lk)
    m["gold_e"] = emit_mat("ct_gold_e", "#e6a62a", 0.42)
    m["coin"] = emit_mat("ct_coin", "#ffd257", 0.9)
    m["statue"] = emit_mat("ct_statue_gold", "#d9a12a", 0.35)
    cave = tmat("ct_cave", "concrete2", 9, "#5a4636", 0.8)
    m["rock"] = cave
    plane("ct_vfloor", -900, -900, 900, 900, 0.0, tmat("ct_vfl", "concrete2", 10, "#4a3a2c", 0.8))
    B = Batch("ct_goldvault")
    # the gold mountain at the back (dragon lies on top: ~ (0, -24, 12)) + small heaps all around the floor
    if crystal:       # SIDE CHARACTER ep5: Soul's tomb - a mountain of glowing memory crystals, Soul's giant statue behind it
        B.cone((0, -26, 0), 17, 2.0, 12, emit_mat("ct_tcbase", "#3a4a8a", 0.45), sides=18)
        for _ in range(260):
            a = rng.uniform(0, 2 * math.pi); d = math.sqrt(rng.uniform(0, 1)) * 16.5
            z = 12 * (1 - d / 17) * 0.95
            h = rng.uniform(1.0, 3.6) * (1.6 - d / 17)
            B.cone((math.cos(a) * d, -26 + math.sin(a) * d, z - 0.3), rng.uniform(0.4, 0.9), 0.0, h, m["crystal"][rng.randrange(4)], sides=5)
        statue(B, m, 0, -42, s=2.0)
    elif hourglasses:   # RIFTWALKER ep6: the vault of stolen years - a mountain of hourglasses instead of coins
        B.cone((0, -26, 0), 17, 2.0, 12, tmat("ct_vsand", "concrete2", 6, "#d9b56a", 0.7), sides=18)
        for _ in range(140):
            a = rng.uniform(0, 2 * math.pi); d = math.sqrt(rng.uniform(0, 1)) * 16
            z = 12 * (1 - d / 17) * 0.95
            hourglass(B, m, math.cos(a) * d, -26 + math.sin(a) * d, z, h=rng.uniform(1.2, 2.6), sand=rng.uniform(0.05, 0.95))
    else:
        coin_heap(B, m, rng, 0, -26, 17, 12, n=900)
    for (x, y, r, h) in ((-17, -12, 5, 3), (16, -13, 6, 3.5), (-26, -2, 4, 2.2), (25, -3, 4.5, 2.5), (-12, 9, 2.6, 1.2),
                         (13, 10, 3, 1.4), (-30, 12, 4, 2), (30, 13, 4, 2), (8, -8, 2.4, 1.0), (-8, -9, 2.2, 1.0)):
        coin_heap(B, m, rng, x, y, r, h, n=int(r * r * 9))
    for _ in range(160):                                  # loose coins on the floor where the actors walk
        x, y = rng.uniform(-24, 24), rng.uniform(-10, 14)
        B.cone((x, y, 0.02), 0.26, 0.26, 0.06, m["coin"], sides=10, rot=rng.uniform(-0.2, 0.2))
    # jagged rock walls in a horseshoe round the back and sides, stalactites hanging from rock arches
    for k in range(64):                                   # full ring: the camera side is cave too
        a = math.radians(k * 360 / 64)
        R = rng.uniform(44, 52) if math.sin(a) > -0.2 else rng.uniform(56, 62)
        x, y = math.cos(a) * R, -10 - math.sin(a) * R
        h = rng.uniform(26, 48)
        B.cone((x, y, 0), rng.uniform(7, 11), rng.uniform(0.5, 2.5), h, cave, sides=7)
    for k in range(13):                                   # arches: thick rock beams high above with stalactites
        y = -46 + k * 7.5
        B.box((0, y, 46 + rng.uniform(-2, 2)), (100, 5, 6), cave)
        for j in range(10):
            x = rng.uniform(-44, 44)
            L = rng.uniform(4, 11)
            B.cone((x, y + rng.uniform(-2, 2), 43 - L), 0.05, rng.uniform(1.0, 2.2), L, cave, sides=6)
    # glowing crystal clusters against the walls, braziers with fire, a stone path to the mountain
    for (x, y, s_) in ((-34, -18, 1.8), (34, -20, 2.0), (-38, 2, 1.4), (38, 4, 1.5), (-22, -34, 2.2), (22, -36, 2.0),
                       (-30, 16, 1.2), (30, 18, 1.3), (-6, -42, 2.4), (8, -40, 1.8), (-14, 26, 1.6), (12, 27, 1.8), (0, 29, 1.4)):
        crystals(B, m, rng, x, y, s_)
    fire = emit_mat("ct_fire", "#ff7a1a", 6.0)
    fire2 = emit_mat("ct_fire2", "#ffd36a", 8.0)
    for (x, y) in ((-20, 4), (20, 4), (-22, -10), (22, -10), (-14, 16), (14, 16), (-6, 23), (7, 23)):
        B.cone((x, y, 0), 0.9, 0.5, 3.6, cave, sides=8)
        B.cone((x, y, 3.6), 1.4, 1.6, 0.6, m["gold_e"], sides=10)
        B.cone((x, y, 4.2), 1.1, 0.0, 2.0, fire, sides=7)
        B.cone((x, y, 4.2), 0.6, 0.0, 2.8, fire2, sides=6)
    for k in range(9):
        B.box((rng.uniform(-1.5, 1.5), 4 - k * 2.4, 0.06), (rng.uniform(2.4, 3.4), 2.0, 0.12), tmat("ct_vpath", "paving", 6, "#8a7a62", 0.6), yaw=rng.uniform(-10, 10))
    if statues:
        for (x, y, yaw, p) in ((-11, -4, 30, 0), (11, -5, -30, 1), (-18, 6, 60, 2), (18, 7, -60, 0), (-6, -14, 10, 1), (6, -15, -10, 2)):
            gold_statue(B, m, x, y, yaw, 1.05, p)
    B.build()


# ------------------------------------------------------------------ THE MONEY TOWER (new serial, 2026-12-14)
# A black-and-gold skyscraper in the middle of the city that pays real money: every floor is a quest with a
# monster guarding a pile of gold. Exterior = magiccity(tower=True); interior floors = tower_floor().

def money_tower(B, m, rng):
    dark = tmat("mt_dark", "concrete2", 6, "#24202c", 0.9)
    gold = emit_mat("mt_gold", "#f2b632", 1.4)
    win = emit_mat("mt_win", "#ffcf5a", 2.4)
    B.box((0, -26, 2.0), (20, 18, 4.0), dark)                      # plinth with steps
    for k in range(4):
        B.box((0, -16.4 + k * 0.5, 0.25 + k * 0.5 - 0.25), (12 - k, 1.0, 0.5 + k * 0.5), dark)
    for (w, z0, z1) in ((16, 4, 60), (13, 60, 100), (10, 100, 130)):
        B.box((0, -26, (z0 + z1) / 2), (w, w, z1 - z0), dark)
        B.box((0, -26, z1), (w + 0.6, w + 0.6, 0.6), gold)          # gold ledge
        for z in range(int(z0) + 3, int(z1) - 1, 4):               # gold window grid on the front and sides
            for i in range(-(int(w) // 2) + 1, int(w) // 2, 2):
                if rng.random() < 0.85:
                    B.box((i, -26 + w / 2 + 0.05, z), (1.0, 0.1, 1.8), win)
                    B.box((-w / 2 - 0.05, -26 + i, z), (0.1, 1.0, 1.8), win)
                    B.box((w / 2 + 0.05, -26 + i, z), (0.1, 1.0, 1.8), win)
    for sx in (-1, 1):                                            # gold corner fins
        B.box((sx * 8.1, -17.9, 32), (0.5, 0.5, 56), gold)
    B.cone((0, -26, 130.6), 5.0, 0.2, 18, gold, sides=8)           # golden spire
    B.box((0, -26, 150), (2.4, 2.4, 2.4), emit_mat("mt_eye", "#ff3344", 5.0))   # red light on top: nobody comes back
    B.box((0, -16.95, 3.5), (5.0, 0.2, 7.0), emit_mat("mt_door", "#ffe08a", 2.2))  # glowing entrance
    for sx in (-1, 1):
        _cyl(B, sx * 3.4, -16.6, 0, 0.5, 7.5, gold, 12)
    B.box((0, -16.9, 10.5), (12, 0.3, 2.2), dark)                  # sign board (text from the plan sign)
    for k in range(40):                                           # gold coins blowing round the entrance
        B.cone((rng.uniform(-9, 9), rng.uniform(-15, -8), 0.03), 0.26, 0.26, 0.06, gold, sides=10)


def tower_floor(rng, lk, door_open=False, guard_pile=True, floor=1):
    """Floor 1 of the Money Tower: a square marble-and-brick hall, gold pillars, a mountain of coins in the middle
    (the slime guardian sleeps on it at (0,-12)), a reward printer in the right wall, the stairs door at the back
    (dark, or glowing open with stairs up)."""
    m = materials(lk)
    m["gold_e"] = emit_mat("ct_gold_e", "#e6a62a", 0.42)
    m["coin"] = emit_mat("ct_coin", "#ffd257", 0.9)
    marble = tmat("mt_marble", "paving", 6, "#d8d2c8", 0.4)
    wall = tmat("mt_wall", "bricks", 5, "#5a4a5a", 0.6)
    gold = emit_mat("mt_gold2", "#f2b632", 0.9)
    plane("mt_floor", -900, -900, 900, 900, 0.0, marble)
    B = Batch("mt_floor1")
    for (cx, cy, w, d) in ((0, -30, 64, 1.2), (-32, -4, 1.2, 54), (32, -4, 1.2, 54), (0, 23, 64, 1.2)):
        B.box((cx, cy, 11), (w, d, 22), wall)
    B.box((0, -4, 22.5), (66, 56, 1.0), tmat("mt_ceil", "concrete2", 8, "#3a3040", 0.7))
    for x in (-24, -12, 12, 24):                                  # gold pillars + hanging lamps
        for y in (-20, 10):
            _cyl(B, x, y, 0, 1.0, 22, gold, 14)
            B.box((x, y + 3, 18), (1.2, 1.2, 1.6), emit_mat("mt_lamp", "#fff0c0", 4.0))
    if floor == 3:                                        # FLOOR 3: a living bank vault - cash stacks, steel walls
        steel = tmat("mt_steel", "concrete2", 4, "#7a828c", 0.5)
        cash = mat("mt_cash", "#5fb36a", 0.7)
        band = emit_mat("mt_band", "#ffd257", 0.6)
        for x in (-31.0, 31.0):
            B.box((x, -4, 11), (0.4, 54, 22), steel)
        B.box((0, -29.6, 11), (64, 0.4, 22), steel)
        for (cx, cy, w, d, h) in ((-22, -20, 6, 5, 9), (22, -20, 6, 5, 11), (-24, -4, 5, 6, 7), (24, -4, 5, 6, 8),
                                  (-20, 10, 4, 5, 5), (20, 10, 4, 5, 6), (-12, -24, 5, 4, 13), (12, -24, 5, 4, 12)):
            for z in range(int(h)):                                       # stacks of cash bricks
                for i in range(int(w // 1.2)):
                    for j in range(int(d // 1.6)):
                        if rng.random() < 0.92:
                            x0 = cx - w / 2 + 0.6 + i * 1.2
                            y0 = cy - d / 2 + 0.8 + j * 1.6
                            B.box((x0, y0, z * 0.62 + 0.31), (1.1, 1.5, 0.58), cash)
                            B.box((x0, y0, z * 0.62 + 0.31), (0.25, 1.52, 0.6), band)
        coin_heap(B, m, rng, 0, -12, 7, 2.5, n=200)                      # the vault sits on a heap of coins
        for _ in range(80):
            B.box((rng.uniform(-16, 16), rng.uniform(-6, 14), 0.05), (1.1, 1.5, 0.08), cash, yaw=rng.uniform(0, 180))
    elif floor == 2:                                        # FLOOR 2: hall of mirrors + a mountain of crystals
        mirror = emit_mat("mt_mirror", "#bfe6ff", 0.6)
        frame = emit_mat("mt_mframe", "#c0c8ff", 1.2)
        for x in (-28, -20, 20, 28):
            B.box((x, -29.2, 8), (5, 0.2, 12), mirror)
            B.box((x, -29.1, 14.3), (5.6, 0.2, 0.6), frame)
        for y in (-22, -12, -2, 8, 16):
            for sx in (-1, 1):
                B.box((sx * 31.2, y, 8), (0.2, 6, 12), mirror)
                B.box((sx * 31.1, y, 14.3), (0.2, 6.6, 0.6), frame)
        crys = m["crystal"]
        B.cone((0, -12, 0), 9, 1.0, 6, emit_mat("mt_cbase", "#3a4a8a", 0.5), sides=16)
        for _ in range(170):
            a = rng.uniform(0, 2 * math.pi); d = math.sqrt(rng.uniform(0, 1)) * 9
            z = 6 * (1 - d / 9) * 0.95
            h = rng.uniform(0.8, 2.6) * (1.6 - d / 9)
            B.cone((math.cos(a) * d, -12 + math.sin(a) * d, z - 0.2), rng.uniform(0.3, 0.7), 0.0, h, crys[rng.randrange(4)], sides=5)
        for (x, y) in ((-18, -18), (17, -17), (-20, 6), (20, 7)):
            crystals(B, m, rng, x, y, 1.1)
        for _ in range(60):
            B.cone((rng.uniform(-16, 16), rng.uniform(-4, 14), 0.02), 0.25, 0.0, 0.6, crys[rng.randrange(4)], sides=5)
    elif guard_pile:
        coin_heap(B, m, rng, 0, -12, 9, 5.5, n=420)
    else:
        coin_heap(B, m, rng, 0, -12, 9, 5.0, n=380)
    for (x, y, r, h) in (() if floor in (2, 3) else ((-18, -18, 3, 1.4), (17, -17, 3.4, 1.6), (-20, 6, 2.2, 1.0), (20, 7, 2.4, 1.1))):
        coin_heap(B, m, rng, x, y, r, h, n=int(r * r * 8))
    for _ in range(0 if floor in (2, 3) else 90):
        B.cone((rng.uniform(-16, 16), rng.uniform(-4, 14), 0.02), 0.26, 0.26, 0.06, m["coin"], sides=10)
    # red carpet from the entrance to the pile
    B.box((0, 8, 0.03), (4, 26, 0.06), mat("mt_carpet", "#8a1a24", 0.8))
    # reward printer in the right wall: a gold machine with a glowing slot
    B.box((31, 2, 3), (1.6, 4, 6), gold)
    B.box((30.1, 2, 3.6), (0.2, 2.2, 0.5), emit_mat("mt_slot", "#7cf0a0", 4.0))
    B.box((30.1, 2, 5.2), (0.2, 3.0, 1.2), emit_mat("mt_screen", "#1a3a2a", 1.0))
    # the stairs door at the back wall
    B.box((0, -29.3, 6), (8, 0.4, 12), gold)
    if door_open:
        B.box((0, -29.0, 5.5), (6, 0.2, 11), emit_mat("mt_dopen", "#ffeeb0", 5.0))
        for k in range(8):
            B.box((0, -31 - k * 1.2, 0.5 + k * 1.1), (5, 1.2, 0.4), marble)
    else:
        B.box((0, -29.0, 5.5), (6, 0.2, 11), mat("mt_dshut", "#1a1418", 0.5))
        B.box((0, -28.8, 6), (1.4, 0.1, 1.4), emit_mat("mt_lock", "#ff3344", 3.0))
    B.box((0, -28.8, 13.0), (5, 0.1, 1.2), emit_mat("mt_two", "#ffd257", 2.5))   # plaque light
    crystals(B, m, rng, -28, -26, 1.2)
    crystals(B, m, rng, 28, -26, 1.2)
    B.build()
