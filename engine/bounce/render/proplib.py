"""Prop library (Blender side): chunky, bevelled, Roblox-style props built from code. Sizes and hand grips:
core/propinfo.py. Every builder makes its parts around a root empty: base at z = 0, front facing +y, 1 unit = 1 stud.

    root = build("cookie_jar")            # -> empty with the parts parented to it
"""
import math
import random

import bmesh
import bpy

import sets as S

_MATS = {}


def _m(color, rough=0.5, emit=0.0, spec=0.35):
    key = (color, rough, emit)
    if key not in _MATS:
        _MATS[key] = S.mat("prop_%s" % color.strip("#"), color, rough, emit, spec)
    return _MATS[key]


class Kit:
    def __init__(self, name):
        self.root = bpy.data.objects.new(name, None)
        bpy.context.scene.collection.objects.link(self.root)
        self.name = name

    def _ob(self, bm, color, loc, rot, rough, emit, bevel, smooth):
        me = bpy.data.meshes.new(self.name)
        bm.to_mesh(me)
        bm.free()
        if smooth:
            for p in me.polygons:
                p.use_smooth = True
        me.materials.append(_m(color, rough, emit))
        ob = bpy.data.objects.new(self.name + "_part", me)
        bpy.context.scene.collection.objects.link(ob)
        ob.parent = self.root
        ob.location = loc
        ob.rotation_euler = tuple(math.radians(a) for a in rot)
        if bevel:
            md = ob.modifiers.new("bevel", "BEVEL")
            md.width = bevel
            md.segments = 2
            md.limit_method = "ANGLE"
        return ob

    def box(self, size, loc, color, rot=(0, 0, 0), rough=0.5, emit=0.0, bevel=0.05):
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1.0)
        bmesh.ops.scale(bm, vec=size, verts=bm.verts)
        return self._ob(bm, color, loc, rot, rough, emit, min(bevel, min(size) * 0.3), False)

    def cyl(self, r, h, loc, color, rot=(0, 0, 0), r2=None, sides=24, rough=0.5, emit=0.0, bevel=0.03):
        """Cylinder / frustum centred on loc (axis = local z before rot)."""
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=sides, radius1=r,
                              radius2=r if r2 is None else r2, depth=h)
        return self._ob(bm, color, loc, rot, rough, emit, min(bevel, h * 0.3, r * 0.3), True)

    def cone(self, r, h, loc, color, rot=(0, 0, 0), rough=0.5, emit=0.0, sides=16):
        """Pointed cone (spike/horn/claw) centred on loc, tip toward local +z."""
        return self.cyl(r, h, loc, color, rot=rot, r2=0.02, sides=sides, rough=rough, emit=emit, bevel=0.0)

    def torus(self, R, r, loc, color, rot=(0, 0, 0), seg=28, ring=10, rough=0.6, emit=0.0):
        bm = bmesh.new()
        rows = []
        for i in range(seg):
            a = 2 * math.pi * i / seg
            row = []
            for j in range(ring):
                b = 2 * math.pi * j / ring
                x = (R + r * math.cos(b)) * math.cos(a)
                y = (R + r * math.cos(b)) * math.sin(a)
                z = r * math.sin(b)
                row.append(bm.verts.new((x, y, z)))
            rows.append(row)
        for i in range(seg):
            for j in range(ring):
                a, b = rows[i][j], rows[(i + 1) % seg][j]
                c, d = rows[(i + 1) % seg][(j + 1) % ring], rows[i][(j + 1) % ring]
                bm.faces.new((a, b, c, d))
        return self._ob(bm, color, loc, rot, rough, emit, 0.0, True)

    def sphere(self, r, loc, color, scale=(1, 1, 1), rough=0.5, emit=0.0):
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=r)
        bmesh.ops.scale(bm, vec=scale, verts=bm.verts)
        return self._ob(bm, color, loc, (0, 0, 0), rough, emit, 0.0, True)


# ------------------------------------------------------------------ hand props

def controller(k):
    k.box((1.1, 0.55, 0.32), (0, 0, 0.16), "#2b2f3a", bevel=0.12)
    for sx in (-1, 1):
        k.box((0.36, 0.5, 0.36), (sx * 0.52, -0.15, 0.16), "#2b2f3a", rot=(0, 0, sx * 18), bevel=0.14)
    k.cyl(0.11, 0.12, (-0.28, 0.08, 0.36), "#111318")                           # sticks
    k.cyl(0.11, 0.12, (0.12, -0.1, 0.36), "#111318")
    for (x, y, c) in ((0.38, 0.14, "#ef4444"), (0.48, 0.04, "#3b82f6"), (0.28, 0.04, "#22c55e"), (0.38, -0.06, "#facc15")):
        k.cyl(0.05, 0.06, (x, y, 0.34), c, bevel=0.01)
    k.box((0.3, 0.12, 0.04), (0, 0.12, 0.33), "#60a5fa", emit=0.8, bevel=0.01)  # light bar


def mug(k):
    k.cyl(0.32, 0.8, (0, 0, 0.4), "#f8fafc", sides=24)
    k.cyl(0.27, 0.05, (0, 0, 0.78), "#5b3a1e", bevel=0.0)                       # coffee
    k.torus(0.2, 0.06, (0.36, 0, 0.42), "#f8fafc", rot=(90, 0, 0))
    k.cyl(0.325, 0.12, (0, 0, 0.5), "#ef4444", bevel=0.01)                      # stripe


def knife(k):
    k.box((0.16, 0.8, 0.12), (0, -0.55, 0.06), "#3a2416", bevel=0.05)            # handle
    k.box((0.2, 0.08, 0.16), (0, -0.13, 0.06), "#9ca3af", bevel=0.02)            # bolster
    k.box((0.22, 1.05, 0.03), (0, 0.45, 0.06), "#e5e7eb", rough=0.2, bevel=0.01)  # blade
    k.box((0.12, 0.25, 0.03), (0.04, 0.95, 0.06), "#e5e7eb", rot=(0, 0, 20), rough=0.2, bevel=0.01)


def soda(k):
    k.cyl(0.26, 0.95, (0, 0, 0.475), "#dc2626", sides=24, rough=0.3)
    k.cyl(0.2, 0.05, (0, 0, 0.97), "#d1d5db", rough=0.25)
    k.cyl(0.265, 0.25, (0, 0, 0.55), "#f8fafc", bevel=0.0)                       # label band


def toothbrush(k):
    k.box((0.12, 1.2, 0.1), (0, 0, 0.05), "#38bdf8", bevel=0.04)
    k.box((0.16, 0.32, 0.12), (0, 0.55, 0.15), "#f8fafc", bevel=0.03)            # bristles
    k.box((0.14, 0.2, 0.05), (0, 0.6, 0.24), "#7dd3fc", bevel=0.02)             # toothpaste


def ticket(k):
    k.box((1.0, 0.03, 0.5), (0, 0, 0.25), "#fbbf24", bevel=0.01)
    k.box((0.04, 0.035, 0.5), (0.3, 0, 0.25), "#b45309", bevel=0.0)
    k.box((0.5, 0.035, 0.12), (-0.15, 0, 0.32), "#7c2d12", bevel=0.0)


def remote(k):
    k.box((0.36, 1.2, 0.16), (0, 0, 0.08), "#1f2937", bevel=0.08)
    k.cyl(0.07, 0.04, (0, 0.42, 0.17), "#ef4444", bevel=0.01)
    for i in range(3):
        for j in range(2):
            k.box((0.08, 0.08, 0.03), (-0.07 + j * 0.14, 0.1 - i * 0.16, 0.17), "#9ca3af", bevel=0.01)


def remote_floor(k):
    remote(k)


def cookie(k):
    k.cyl(0.28, 0.12, (0, 0, 0.06), "#c98a4b", sides=20, bevel=0.04)
    rng = random.Random(3)
    for _ in range(5):
        k.box((0.06, 0.06, 0.04), (rng.uniform(-0.15, 0.15), rng.uniform(-0.15, 0.15), 0.13), "#3b2314", bevel=0.01)


def pizza_slice(k):
    me = bmesh.new()
    v = [me.verts.new(p) for p in ((-0.5, 0.7, 0), (0.5, 0.7, 0), (0, -0.7, 0))]
    me.faces.new(v)
    ret = bmesh.ops.extrude_face_region(me, geom=me.faces[:])
    for vv in [g for g in ret["geom"] if isinstance(g, bmesh.types.BMVert)]:
        vv.co.z = 0.08
    k._ob(me, "#f59e0b", (0, 0, 0), (0, 0, 0), 0.6, 0.0, 0.02, False)
    k.box((1.0, 0.18, 0.14), (0, 0.66, 0.07), "#d97706", bevel=0.06)             # crust
    for (x, y) in ((-0.15, 0.3), (0.15, 0.25), (0.0, -0.05), (0.05, 0.45)):
        k.cyl(0.09, 0.03, (x, y, 0.1), "#b91c1c", bevel=0.0)                     # pepperoni


def homework(k):
    k.box((1.3, 1.7, 0.08), (0, 0, 0.04), "#2563eb", bevel=0.03)                 # notebook cover
    k.box((1.2, 1.6, 0.04), (0.02, 0, 0.09), "#f8fafc", bevel=0.01)
    for i in range(6):
        k.box((1.0, 0.025, 0.005), (0.05, 0.6 - i * 0.22, 0.112), "#93c5fd", bevel=0.0)
    k.box((0.08, 0.9, 0.08), (0.3, -0.1, 0.16), "#facc15", rot=(0, 0, 30), bevel=0.02)  # pencil


def homework_desk(k):
    for i, (dx, dy, r) in enumerate(((0, 0, 0), (0.25, 0.1, 12), (-0.3, -0.05, -9))):
        k.box((1.2, 1.55, 0.02), (dx, dy, 0.012 + i * 0.022), "#f8fafc", rot=(0, 0, r), bevel=0.0)
    k.box((0.08, 0.9, 0.08), (0.5, 0.2, 0.1), "#facc15", rot=(0, 0, 30), bevel=0.02)


# ------------------------------------------------------------------ table / floor props

def lamp(k):
    k.cyl(0.55, 0.15, (0, 0, 0.075), "#374151", bevel=0.05)
    k.cyl(0.08, 2.2, (0, 0, 1.25), "#9ca3af")
    k.cyl(0.65, 0.8, (0, 0, 2.7), "#fde68a", r2=0.38, rough=0.8, emit=0.6)
    k.sphere(0.2, (0, 0, 2.45), "#fff7d6", emit=2.0)


def lamp_broken(k):
    k.cyl(0.55, 0.15, (-0.6, 0.2, 0.075), "#374151", bevel=0.05)                  # base on its side
    k.cyl(0.08, 2.0, (0.2, -0.1, 0.12), "#9ca3af", rot=(0, 90, 25))               # pole lying down
    k.cyl(0.65, 0.8, (1.2, -0.4, 0.45), "#fde68a", r2=0.38, rot=(80, 0, 40), rough=0.8)   # shade tipped over
    rng = random.Random(7)
    for _ in range(6):                                                             # bulb glass shards
        s = rng.uniform(0.1, 0.22)
        k.box((s, s * 0.7, 0.03), (rng.uniform(-1.2, 1.4), rng.uniform(-1.0, 1.0), 0.02), "#e0f2fe",
              rot=(0, 0, rng.uniform(0, 90)), rough=0.15, bevel=0.0)


def mud(k):
    k.cyl(1.4, 0.04, (0, 0, 0.02), "#5b3a1e", sides=14, rough=0.9, bevel=0.0)
    k.cyl(0.8, 0.045, (1.2, 0.6, 0.022), "#4a2e17", sides=11, rough=0.9, bevel=0.0)
    for i in range(4):                                                              # muddy footprints leading off
        side = 0.35 if i % 2 else -0.35
        k.box((0.45, 0.75, 0.02), (1.6 + i * 0.75, -0.6 + side * 0.3, 0.012), "#5b3a1e", rot=(0, 0, -70), rough=0.9,
              bevel=0.0)


def cookie_jar(k):
    k.cyl(0.6, 1.2, (0, 0, 0.6), "#bfe3f5", rough=0.15, sides=28)                  # glass
    k.cyl(0.66, 0.2, (0, 0, 1.3), "#b45309", sides=28)                             # lid
    k.sphere(0.16, (0, 0, 1.48), "#92400e")
    k.box((0.7, 0.04, 0.35), (0, 0.6, 0.65), "#fef3c7", bevel=0.02)                # label
    k.box((0.5, 0.045, 0.08), (0, 0.61, 0.7), "#b45309", bevel=0.0)


def plates_broken(k):
    rng = random.Random(11)
    for _ in range(9):
        s = rng.uniform(0.3, 0.7)
        x, y = rng.uniform(-1.4, 1.4), rng.uniform(-1.1, 1.1)
        k.box((s, s * 0.6, 0.05), (x, y, 0.03), "#f8fafc", rot=(rng.uniform(-8, 8), 0, rng.uniform(0, 180)), rough=0.7,
              bevel=0.01)
        k.box((s * 0.9, 0.04, 0.055), (x, y + s * 0.25, 0.035), "#2563eb", rot=(0, 0, rng.uniform(0, 180)), bevel=0.0)
    k.cyl(0.5, 0.06, (1.0, -0.8, 0.03), "#f8fafc", r2=0.4, rough=0.7)               # one plate still whole


def tray(k):
    k.box((1.8, 1.3, 0.1), (0, 0, 0.05), "#ff7a59", bevel=0.05)
    for sx in (-1, 1):
        k.box((0.08, 1.3, 0.16), (sx * 0.86, 0, 0.12), "#e8663f", bevel=0.03)
    k.cyl(0.35, 0.08, (-0.45, 0.15, 0.14), "#f8fafc", rough=0.6)                     # plate
    k.sphere(0.24, (-0.45, 0.15, 0.24), "#fbbf24", scale=(1, 1, 0.5))               # mac and cheese
    k.box((0.55, 0.4, 0.22), (0.35, 0.25, 0.21), "#7cb342", bevel=0.06)              # salad cup
    k.box((0.3, 0.3, 0.45), (0.45, -0.35, 0.32), "#f8fafc", bevel=0.05)              # milk carton
    k.box((0.31, 0.31, 0.12), (0.45, -0.35, 0.4), "#3b82f6", bevel=0.02)
    k.box((0.5, 0.35, 0.1), (-0.3, -0.35, 0.15), "#c98a4b", bevel=0.04)              # cookie


def plate_stack(k):
    for i in range(5):
        k.cyl(0.75, 0.08, (0, 0, 0.05 + i * 0.1), "#f8fafc", r2=0.65, rough=0.7)
        k.cyl(0.76, 0.02, (0, 0, 0.08 + i * 0.1), "#60a5fa", bevel=0.0)


def pizza_box(k):
    k.box((2.4, 2.4, 0.3), (0, 0, 0.15), "#d4a373", rough=0.8)
    k.box((2.4, 0.06, 2.4), (0, -1.2, 1.3), "#d4a373", rot=(-15, 0, 0), rough=0.8)  # open lid
    k.box((1.2, 0.07, 0.5), (0, -1.22, 1.6), "#dc2626", rot=(-15, 0, 0), rough=0.8)
    k.cyl(1.05, 0.08, (0, 0, 0.34), "#d97706")
    k.cyl(0.95, 0.06, (0, 0, 0.39), "#f59e0b")
    for a in range(8):
        r = 0.55 if a % 2 else 0.3
        k.cyl(0.13, 0.04, (r * math.cos(a), r * math.sin(a), 0.43), "#b91c1c", bevel=0.0)


def nest(k):
    for i in range(3):
        k.torus(0.7 - i * 0.05, 0.16, (0, 0, 0.18 + i * 0.13), ("#7a5230", "#8b6238", "#6b4423")[i])
    k.cyl(0.62, 0.12, (0, 0, 0.12), "#6b4423")
    for (x, y) in ((-0.18, 0.1), (0.15, 0.12), (0.0, -0.18)):
        k.sphere(0.17, (x, y, 0.32), "#bfdbfe", scale=(1, 1, 1.3))                   # eggs


def night_light(k):
    k.box((0.5, 0.15, 0.5), (0, 0, 0.25), "#f8fafc", bevel=0.06)
    k.sphere(0.2, (0, 0.1, 0.3), "#fff3a0", scale=(1, 0.6, 1), emit=4.0)


def console(k):
    k.box((3.0, 1.4, 1.2), (0, 0, 0.6), "#8b5a2b", rough=0.7)                    # TV stand
    k.box((2.8, 0.25, 1.6), (0, -0.2, 2.0), "#111318", rough=0.3, bevel=0.06)     # TV
    k.box((2.5, 0.05, 1.35), (0, -0.06, 2.0), "#38bdf8", emit=1.2, bevel=0.0)     # game on screen
    k.box((1.6, 0.06, 0.35), (0, -0.04, 2.25), "#22c55e", emit=1.4, bevel=0.0)
    k.box((0.9, 0.8, 0.25), (0.6, 0.1, 1.33), "#f8fafc", bevel=0.06)              # console


def skateboard(k):
    k.box((0.8, 2.6, 0.08), (0, 0, 0.36), "#7c3aed", bevel=0.04)
    k.box((0.78, 2.4, 0.01), (0, 0, 0.405), "#1f2937", bevel=0.0)                 # grip tape
    for y in (-0.85, 0.85):
        k.box((0.6, 0.12, 0.12), (0, y, 0.26), "#9ca3af", bevel=0.02)
        for x in (-0.33, 0.33):
            k.cyl(0.12, 0.12, (x, y, 0.13), "#facc15", rot=(0, 90, 0))


def bike(k):
    for y in (-1.6, 1.6):
        k.torus(0.8, 0.12, (0, y, 0.92), "#111318", rot=(0, 90, 0))
        k.cyl(0.08, 0.2, (0, y, 0.92), "#9ca3af", rot=(0, 90, 0))
        for a in range(0, 180, 45):                                                   # spokes
            k.box((0.03, 1.5, 0.03), (0, y, 0.92), "#d1d5db", rot=(a, 0, 0), bevel=0.0)
    col = "#ef4444"
    k.box((0.14, 2.1, 0.14), (0, 0.1, 1.75), col, rot=(-8, 0, 0), bevel=0.05)        # top tube
    k.box((0.14, 1.8, 0.14), (0, -0.6, 1.25), col, rot=(38, 0, 0), bevel=0.05)        # down tube
    k.box((0.14, 0.14, 1.3), (0, -0.55, 1.55), col, rot=(-15, 0, 0), bevel=0.05)      # seat tube
    k.box((0.14, 0.14, 1.2), (0, 1.35, 1.45), col, rot=(18, 0, 0), bevel=0.05)        # fork
    k.box((0.4, 0.8, 0.14), (0, -0.75, 2.27), "#1f2937", bevel=0.06)                   # seat
    k.box((1.4, 0.12, 0.12), (0, 1.15, 2.2), "#1f2937", bevel=0.04)                    # handlebar
    k.cyl(0.18, 0.2, (0, -0.1, 0.92), "#9ca3af", rot=(0, 90, 0))                        # pedals hub


def motorbike(k):
    """Detailed street/sport motorcycle (v2, 2026-12-13): spoked rims with discs, fork tubes, red fairing with a
    windscreen, fuel tank with stripe, two-tone seat, engine block with cylinders, chain, twin exhausts, headlight,
    tail light, mirrors, foot pegs. Faces +y; wheel contact at z 0."""
    blk, red, chrome, rub, dark = "#15151a", "#d62828", "#c9ced6", "#0e0e10", "#2a2a33"
    for y in (-1.75, 1.75):
        k.torus(0.82, 0.24, (0, y, 1.0), rub, rot=(0, 90, 0), seg=32, ring=12, rough=0.85)      # tyre
        k.torus(0.6, 0.06, (0, y, 1.0), chrome, rot=(0, 90, 0), seg=28, ring=8, rough=0.25)     # rim lip
        for a in range(0, 180, 30):                                                          # spokes
            k.box((0.05, 1.15, 0.06), (0, y, 1.0), chrome, rot=(a, 0, 0), bevel=0.0, rough=0.3)
        k.cyl(0.16, 0.3, (0, y, 1.0), chrome, rot=(0, 90, 0), rough=0.25)                     # hub
        k.cyl(0.42, 0.04, (0.2, y, 1.0), "#8a8f98", rot=(0, 90, 0), rough=0.3)                # brake disc
    for sx in (-0.28, 0.28):                                                                 # front fork tubes
        k.cyl(0.08, 1.6, (sx, 1.45, 1.75), chrome, rot=(-22, 0, 0), rough=0.2)
    k.box((0.7, 0.3, 0.2), (0, 1.55, 2.5), dark, rot=(-22, 0, 0), bevel=0.06)                # triple clamp
    k.box((0.85, 1.0, 0.75), (0, 1.25, 2.6), red, rot=(-25, 0, 0), bevel=0.25, rough=0.35)   # front fairing
    k.box((0.6, 0.06, 0.45), (0, 1.55, 3.1), "#a8d8ff", rot=(-35, 0, 0), bevel=0.05, rough=0.05)  # windscreen
    k.box((0.42, 0.12, 0.26), (0, 1.75, 2.45), "#fff4cf", emit=6.0, bevel=0.06)               # headlight
    for sx in (-0.42, 0.42):
        k.box((0.12, 0.08, 0.12), (sx * 1.6, 1.32, 2.95), dark, bevel=0.03)                   # mirror stalks
        k.box((0.22, 0.05, 0.14), (sx * 1.75, 1.33, 3.05), chrome, bevel=0.03, rough=0.1)     # mirrors
    k.box((1.5, 0.12, 0.12), (0, 1.2, 2.85), dark, bevel=0.04)                                 # handlebar
    for sx in (-0.75, 0.75):
        k.box((0.2, 0.16, 0.16), (sx, 1.2, 2.85), rub, bevel=0.05)                            # grips
    k.box((0.85, 1.25, 0.6), (0, 0.45, 2.25), red, bevel=0.28, rough=0.3)                     # fuel tank
    k.box((0.12, 1.2, 0.05), (0, 0.45, 2.56), "#f5f5f5", bevel=0.0)                            # tank stripe
    k.box((0.7, 1.05, 0.22), (0, -0.55, 2.2), blk, bevel=0.1, rough=0.8)                       # rider seat
    k.box((0.55, 0.7, 0.2), (0, -1.25, 2.35), dark, bevel=0.1, rough=0.8)                      # pillion
    k.box((0.75, 1.0, 0.45), (0, -1.35, 2.0), red, rot=(12, 0, 0), bevel=0.2)                 # tail cowl
    k.box((0.4, 0.06, 0.12), (0, -1.88, 2.1), "#ff2a2a", emit=5.0, bevel=0.03)                 # tail light
    k.box((0.75, 1.2, 0.8), (0, 0.15, 1.35), dark, bevel=0.12, rough=0.5)                      # engine block
    for yy in (0.35, -0.05):
        k.cyl(0.2, 0.55, (0, yy, 1.85), "#9aa0a8", rough=0.35)                                 # cylinders
        for f in range(3):
            k.cyl(0.26, 0.04, (0, yy, 1.7 + f * 0.12), "#7d838c", rough=0.4)                   # cooling fins
    k.box((0.08, 1.9, 0.1), (0.42, -0.8, 1.0), "#3a3a42", bevel=0.02)                          # chain
    k.box((0.12, 1.7, 0.12), (0.3, -0.85, 0.95), dark, rot=(-6, 0, 0), bevel=0.04)             # swingarm
    for sx, z in ((0.5, 0.95), (0.55, 1.2)):                                                  # twin exhausts
        k.cyl(0.11, 1.5, (sx, -0.9, z), chrome, rot=(80, 0, 0), rough=0.15)
        k.cyl(0.13, 0.12, (sx, -1.65, z + 0.13), "#3a3a42", rot=(80, 0, 0), rough=0.4)
    for sx in (-0.5, 0.5):
        k.box((0.3, 0.1, 0.08), (sx, -0.2, 1.05), chrome, bevel=0.02)                          # foot pegs


def swing_set(k):
    wood, rope = "#8b5a2b", "#d6c4a8"
    for x in (-4.8, 4.8):
        for dy in (-1.6, 1.6):
            k.box((0.35, 0.35, 7.3), (x, dy * 0.5, 3.4), wood, rot=(math.degrees(math.atan2(dy, 7.0)) * -1, 0, 0),
                  bevel=0.06)
    k.box((10.0, 0.4, 0.4), (0, 0, 6.9), wood, bevel=0.06)
    for x in (-2.2, 2.2):
        for dx in (-0.55, 0.55):
            k.cyl(0.05, 5.2, (x + dx, 0, 4.25), rope, sides=8)
        k.box((1.4, 0.6, 0.12), (x, 0, 1.6), "#ef4444" if x < 0 else "#3b82f6", bevel=0.04)   # seats


def bleachers(k):
    for i in range(4):
        z = 0.9 + i * 1.0
        y = 2.0 - i * 1.3
        k.box((12.0, 1.0, 0.18), (0, y, z), "#cbd5e1", rough=0.3, bevel=0.03)              # bench plank
        k.box((12.0, 0.12, z - 0.1), (0, y + 0.55, (z - 0.1) / 2), "#64748b", bevel=0.0)      # riser
    for x in (-5.8, -2, 2, 5.8):
        k.box((0.2, 5.4, 0.2), (x, 0.0, 2.2), "#475569", rot=(-37, 0, 0), bevel=0.03)


def stairs(k):
    for i in range(6):
        k.box((5.0, 1.0, 0.5 * (i + 1)), (0, 2.5 - i * 1.0, 0.25 * (i + 1)), "#d6d3d1", rough=0.8, bevel=0.04)
    for x in (-2.6, 2.6):
        k.box((0.15, 6.4, 0.15), (x, 0, 3.4), "#9ca3af", rot=(-26, 0, 0), bevel=0.04)       # rails
        for i in range(4):
            k.box((0.12, 0.12, 1.2), (x, 2.2 - i * 1.6, 0.5 * (2 + i * 1.6) + 0.6), "#9ca3af", bevel=0.03)


# ------------------------------------------------------------------ cooties props (2026-11-19)

def marker(k):
    # chunky cartoon marker (about 1.7x real size, so it reads in a medium shot)
    k.cyl(0.24, 1.9, (0, 0, 0.95), "#f8fafc", sides=16, bevel=0.05)                    # barrel
    k.cyl(0.26, 0.7, (0, 0, 2.15), "#16a34a", sides=16, bevel=0.05)                     # cap
    k.cyl(0.25, 0.3, (0, 0, 0.6), "#16a34a", sides=16, bevel=0.03)                      # colour band
    k.cyl(0.11, 0.24, (0, 0, 2.62), "#16a34a", r2=0.04, sides=12, bevel=0.0)            # nib


def pool_noodle(k):
    k.cyl(0.32, 5.0, (0, 1.9, 0.32), "#f472b6", rot=(90, 0, 0), sides=10, rough=0.7, bevel=0.06)
    k.cyl(0.12, 5.02, (0, 1.9, 0.32), "#be185d", rot=(90, 0, 0), sides=10, bevel=0.0)   # hollow core


def oven_mitt(k):
    k.box((0.75, 0.6, 1.0), (0, 0, 0.5), "#ef4444", rough=0.9, bevel=0.22)
    k.box((0.3, 0.45, 0.55), (0.42, 0.05, 0.62), "#ef4444", rot=(0, 25, 0), rough=0.9, bevel=0.12)  # thumb
    k.box((0.8, 0.65, 0.25), (0, 0, 0.05), "#fde68a", rough=0.9, bevel=0.08)            # cuff


def mailbag(k):
    k.box((1.5, 0.6, 1.2), (0, 0, 0.6), "#1e3a8a", rough=0.8, bevel=0.15)
    k.box((1.52, 0.62, 0.45), (0, 0.02, 1.0), "#1e40af", rough=0.8, bevel=0.1)          # flap
    for i, c in enumerate(("#f8fafc", "#fde68a", "#f8fafc")):                            # letters poking out
        k.box((0.5, 0.06, 0.4), (-0.4 + i * 0.4, -0.1, 1.3), c, rot=(0, 0, 6 - i * 6), bevel=0.01)


def microphone(k):
    k.cyl(0.6, 0.12, (0, 0, 0.06), "#1f2937", sides=20)
    k.cyl(0.07, 4.2, (0, 0, 2.15), "#4b5563", sides=10, bevel=0.0)
    k.cyl(0.12, 0.6, (0, 0.1, 4.35), "#111827", rot=(-25, 0, 0), sides=12)
    k.sphere(0.2, (0, 0.25, 4.65), "#9ca3af", rough=0.3)


def soccer_ball(k):
    k.sphere(0.65, (0, 0, 0.65), "#f8fafc", rough=0.4)
    for i in range(12):                                   # small dark patches spread over the whole ball
        th = math.acos(1 - 2 * (i + 0.5) / 12)
        ph = math.pi * (1 + 5 ** 0.5) * i
        x, y, z = math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th)
        k.sphere(0.13, (0.6 * x, 0.6 * y, 0.65 + 0.6 * z), "#111827", rough=0.4)


def cereal_bowl(k):
    k.cyl(0.65, 0.5, (0, 0, 0.25), "#60a5fa", r2=0.8, sides=24, bevel=0.04)
    k.cyl(0.72, 0.06, (0, 0, 0.47), "#fef3c7", sides=24, bevel=0.0)                     # milk
    for i in range(9):
        a = i * 0.7
        k.torus(0.1, 0.04, (math.cos(a) * 0.4 * (i % 3) / 2, math.sin(a) * 0.4 * (i % 3) / 2, 0.52),
                ("#f59e0b", "#ef4444", "#22c55e")[i % 3], seg=10, ring=6)
    k.box((0.12, 1.1, 0.06), (0.35, 0.2, 0.62), "#d1d5db", rot=(20, 0, 30), rough=0.25, bevel=0.02)  # spoon


def wedding_arch(k):
    for x in (-3.4, 3.4):
        k.box((0.4, 0.4, 6.0), (x, 0, 3.0), "#f8fafc", bevel=0.08)
    for i in range(9):                                                                   # arched top
        a = math.radians(180 * i / 8)
        k.box((0.5, 0.5, 0.9), (-3.4 * math.cos(a), 0, 6.0 + 1.6 * math.sin(a)), "#f8fafc", rot=(0, -90 + 180 * i / 8, 0), bevel=0.08)
    for i in range(14):                                                                  # flowers
        a = math.radians(180 * i / 13)
        k.sphere(0.32, (-3.4 * math.cos(a), 0.25, 6.0 + 1.6 * math.sin(a)), ("#f9a8d4", "#fde68a", "#f8fafc")[i % 3])
    for x in (-3.4, 3.4):
        for j in range(4):
            k.sphere(0.28, (x, 0.25, 1.2 + j * 1.3), ("#f9a8d4", "#86efac")[j % 2])


def rocking_chair(k):
    wood = "#92400e"
    for x in (-0.9, 0.9):
        k.box((0.2, 2.6, 0.2), (x, 0, 0.15), wood, rot=(0, 0, 0), bevel=0.06)           # rockers
        k.box((0.2, 0.2, 1.4), (x, 0.8, 0.85), wood, bevel=0.05)
        k.box((0.2, 0.2, 3.4), (x, -0.8, 1.9), wood, rot=(-8, 0, 0), bevel=0.05)
        k.box((0.18, 1.6, 0.18), (x, 0.05, 2.3), wood, bevel=0.05)                     # arms
    k.box((2.0, 1.8, 0.25), (0, 0, 1.55), wood, bevel=0.06)                             # seat
    k.box((1.6, 0.18, 2.0), (0, -0.85, 2.9), wood, rot=(-8, 0, 0), bevel=0.06)          # back
    k.box((1.7, 1.5, 0.2), (0, 0.05, 1.75), "#dc2626", rough=0.9, bevel=0.08)           # cushion


def shelf_photo(k):
    k.box((3.0, 0.9, 0.18), (0, 0, 0), "#a16207", bevel=0.04)
    k.box((1.0, 0.12, 1.2), (-0.6, 0.0, 0.7), "#78350f", rot=(-8, 0, 0), bevel=0.04)    # frame
    k.box((0.8, 0.04, 1.0), (-0.6, 0.07, 0.7), "#93c5fd", rot=(-8, 0, 0), bevel=0.0)    # photo
    k.box((0.3, 0.05, 0.45), (-0.6, 0.1, 0.6), "#ef4444", rot=(-8, 0, 0), bevel=0.0)    # kid in the photo
    k.box((0.22, 0.05, 0.22), (-0.6, 0.1, 0.92), "#facc15", rot=(-8, 0, 0), bevel=0.0)


def sandbox(k):
    for (sx, sy, x, y) in ((9.0, 0.6, 0, 3.9), (9.0, 0.6, 0, -3.9), (0.6, 8.4, 4.2, 0), (0.6, 8.4, -4.2, 0)):
        k.box((sx, sy, 0.9), (x, y, 0.45), "#a16207", rough=0.8, bevel=0.08)
    k.box((7.8, 7.2, 0.5), (0, 0, 0.3), "#f2d48a", rough=1.0, bevel=0.0)                # sand
    k.box((1.0, 1.0, 0.8), (-2.5, 1.5, 0.75), "#ef4444", rot=(0, 0, 20), bevel=0.12)    # toy bucket
    k.box((0.4, 1.2, 0.15), (2.0, -1.8, 0.6), "#3b82f6", rot=(10, 0, -30), bevel=0.05)  # spade
    for i in range(5):                                                                   # mounds
        k.sphere(0.9, (-2.6 + i * 1.3, -0.6 + (i % 2) * 1.4, 0.45), "#ebc877", scale=(1, 1, 0.45), rough=1.0)


def slide(k):
    k.box((3.0, 3.0, 0.3), (0, -3.0, 5.0), "#f59e0b", bevel=0.08)                       # deck
    for (x, y) in ((-1.4, -4.4), (1.4, -4.4), (-1.4, -1.6), (1.4, -1.6)):
        k.cyl(0.18, 5.0, (x, y, 2.5), "#2563eb", sides=12)
    for i in range(6):                                                                   # ladder
        k.box((2.0, 0.2, 0.2), (0, -4.6, 0.8 * (i + 1)), "#2563eb", bevel=0.05)
    k.box((2.4, 8.0, 0.25), (0, 2.4, 2.6), "#ef4444", rot=(-35, 0, 0), bevel=0.06)       # chute
    for x in (-1.25, 1.25):
        k.box((0.18, 8.0, 0.6), (x, 2.4, 2.9), "#dc2626", rot=(-35, 0, 0), bevel=0.05)
    for x in (-1.4, 1.4):
        k.box((0.15, 3.0, 0.15), (x, -3.0, 6.2), "#2563eb", bevel=0.04)                 # rails


def jungle_gym(k):
    blue, yel = "#2563eb", "#facc15"
    for x in (-3.0, 0.0, 3.0):
        for y in (-1.5, 1.5):
            k.cyl(0.14, 5.0, (x, y, 2.5), blue, sides=10)
    for z in (1.6, 3.2, 4.8):
        for y in (-1.5, 1.5):
            k.cyl(0.11, 6.0, (0, y, z), yel, rot=(0, 90, 0), sides=10)
        for x in (-3.0, 0.0, 3.0):
            k.cyl(0.11, 3.0, (x, 0, z), yel, rot=(90, 0, 0), sides=10)


def exam_bed(k):
    k.box((2.6, 6.0, 0.5), (0, 0, 2.6), "#93c5fd", rough=0.7, bevel=0.12)                # padded top
    k.box((2.7, 6.1, 0.2), (0, 0, 2.3), "#e5e7eb", bevel=0.05)
    for (x, y) in ((-1.1, -2.6), (1.1, -2.6), (-1.1, 2.6), (1.1, 2.6)):
        k.box((0.25, 0.25, 2.2), (x, y, 1.1), "#9ca3af", bevel=0.04)
    k.box((2.4, 1.6, 0.2), (0, -2.3, 3.1), "#bfdbfe", rot=(-20, 0, 0), bevel=0.08)       # pillow end
    k.box((2.5, 5.8, 0.04), (0, 0.3, 2.87), "#f8fafc", rough=0.9, bevel=0.0)           # paper sheet


def medical_cabinet(k):
    k.box((4.0, 1.6, 3.2), (0, 0, 1.6), "#f8fafc", bevel=0.06)
    k.box((4.1, 1.7, 0.15), (0, 0, 3.25), "#cbd5e1", bevel=0.04)
    for x in (-1.0, 1.0):
        k.box((1.85, 0.06, 2.8), (x, 0.82, 1.6), "#e2e8f0", bevel=0.02)
        k.box((0.12, 0.1, 0.6), (x * 0.2, 0.88, 1.8), "#94a3b8", bevel=0.02)
    k.box((1.2, 0.1, 1.2), (0, 0.85, 4.6), "#f8fafc", bevel=0.04)                       # red cross sign
    k.box((0.8, 0.12, 0.25), (0, 0.9, 4.6), "#ef4444", bevel=0.0)
    k.box((0.25, 0.12, 0.8), (0, 0.9, 4.6), "#ef4444", bevel=0.0)
    k.cyl(0.3, 0.7, (1.3, 0, 3.7), "#fbbf24", sides=12)                                  # jar of lollipops
    for i in range(4):
        k.sphere(0.13, (1.15 + i * 0.1, 0.1 * (i % 2), 4.25), ("#ef4444", "#22c55e", "#3b82f6", "#f472b6")[i])



# ------------------------------------------------------------------ the maze (2026-11-20)

STONE, STONE2, GROOVE, IVY = "#8a8e93", "#9da0a3", "#55595e", "#2f8f3a"


def maze_door(k):
    """One leaf of the great gate: a 36-stud stone slab with iron bands (slides sideways to shut)."""
    k.box((7.4, 2.0, 36.0), (0, 0, 18.0), STONE, rough=0.9, bevel=0.1)
    for z in range(3, 36, 3):
        k.box((7.5, 2.06, 0.18), (0, 0, z), GROOVE, rough=0.9, bevel=0.0)
    for z in (6.0, 18.0, 30.0):
        k.box((7.6, 2.3, 0.8), (0, 0, z), "#3a3f47", rough=0.45, bevel=0.06)
        for x in (-2.8, 0.0, 2.8):
            k.sphere(0.28, (x, 1.18, z), "#2b2f36", rough=0.4)
    k.box((1.2, 0.3, 14.0), (2.4, 1.05, 22.0), IVY, rough=0.9, bevel=0.05)


def maze_slab(k):
    """A moving maze wall segment, 16 long x 3 thick x 36 tall (slides across a hall at night)."""
    k.box((16.0, 3.0, 36.0), (0, 0, 18.0), STONE, rough=0.9, bevel=0.1)
    for z in range(3, 36, 3):
        k.box((16.1, 3.06, 0.18), (0, 0, z), GROOVE, rough=0.9, bevel=0.0)
    k.box((16.6, 3.6, 0.8), (0, 0, 36.4), "#b9bcbf", rough=0.85, bevel=0.05)
    k.box((16.5, 3.5, 1.2), (0, 0, 0.6), "#3f7d36", rough=0.95, bevel=0.05)
    for (x, L) in ((-5.0, 16.0), (3.5, 11.0)):
        k.box((2.2, 3.4, L), (x, 0, 36 - L / 2), IVY, rough=0.9, bevel=0.05)


def door_leaf(k):
    """The tiny door's wooden leaf, hinged at x = 0 and extending to +x (swing it with path yaw)."""
    k.box((3.5, 0.3, 5.5), (1.8, 0, 2.75), "#7c4a24", rough=0.7, bevel=0.06)
    for z in (1.0, 4.4):
        k.box((3.6, 0.42, 0.35), (1.8, 0, z), "#3a3f47", rough=0.45, bevel=0.04)
    k.sphere(0.2, (3.1, 0.28, 2.7), "#facc15", rough=0.3)


def statue_broken(k):
    """A broken stone statue on a pedestal: legs and half a torso standing, the head on the ground."""
    k.box((4.0, 4.0, 2.4), (0, 0, 1.2), STONE2, rough=0.9, bevel=0.15)
    k.box((4.4, 4.4, 0.4), (0, 0, 2.5), STONE, rough=0.9, bevel=0.1)
    for x in (-0.6, 0.6):
        k.box((1.0, 1.0, 3.0), (x, 0, 4.2), STONE2, rough=0.9, bevel=0.1)
    k.box((2.4, 1.2, 2.0), (0, 0, 6.6), STONE2, rough=0.9, bevel=0.1)
    k.box((1.2, 1.1, 0.8), (-0.4, 0.1, 7.9), STONE2, rot=(0, 25, 10), rough=0.9, bevel=0.1)
    k.box((1.0, 1.0, 1.0), (1.5, 0.2, 3.2), STONE2, rot=(30, 10, 0), rough=0.9, bevel=0.1)
    k.box((1.6, 1.6, 1.6), (2.6, 2.0, 0.8), STONE2, rot=(15, 0, 35), rough=0.9, bevel=0.2)
    for x in (2.3, 2.9):
        k.box((0.3, 0.1, 0.3), (x, 2.75, 1.05), "#3b3f45", rot=(15, 0, 35), rough=0.9, bevel=0.0)
    k.box((1.5, 0.35, 6.0), (-1.4, 2.0, 4.0), IVY, rough=0.9, bevel=0.05)


def puddle(k):
    """A dark, shiny puddle with two ripple rings (the stomps make it ripple)."""
    k.cyl(2.2, 0.05, (0, 0, 0.04), "#1e3a5f", rough=0.05, bevel=0.0, sides=28)
    k.cyl(1.4, 0.06, (0.4, -0.5, 0.045), "#27507d", rough=0.04, bevel=0.0, sides=24)
    k.torus(1.0, 0.05, (0.3, 0.2, 0.08), "#9cc3e6", rough=0.1)
    k.torus(1.6, 0.04, (0.3, 0.2, 0.08), "#7ea7cf", rough=0.1)


def fallen_slab(k):
    """A big wall slab fallen against the wall behind it (-y), leaving a low gap underneath to hide in."""
    k.box((9.0, 1.6, 9.5), (0, -1.8, 3.6), STONE, rot=(-48, 0, 0), rough=0.9, bevel=0.12)
    for (x, y, sz) in ((-4.0, 1.2, 1.2), (4.2, 0.8, 1.0), (3.4, 2.0, 0.7), (-3.0, 2.1, 0.6)):
        k.box((sz, sz, sz), (x, y, sz / 2), STONE2, rot=(0, 0, 25), rough=0.9, bevel=0.1)
    k.box((2.0, 0.4, 5.0), (-2.5, -0.2, 6.0), IVY, rot=(-48, 0, 0), rough=0.9, bevel=0.05)


def _maze_lines(k, w, h, y, z0, color="#3b2f2f", seed=3):
    r = random.Random(seed)
    for i in range(7):
        horiz = r.random() < 0.5
        L = r.uniform(0.25, 0.7) * (w if horiz else h)
        x, z = r.uniform(-w / 2 + 0.1, w / 2 - 0.1), r.uniform(z0 - h / 2 + 0.1, z0 + h / 2 - 0.1)
        sx, sz = (L, 0.05) if horiz else (0.05, L)
        x = max(-w / 2 + sx / 2, min(w / 2 - sx / 2, x))
        z = max(z0 - h / 2 + sz / 2, min(z0 + h / 2 - sz / 2, z))
        k.box((sx, 0.02, sz), (x, y, z), color, rough=0.8, bevel=0.0)


def map_paper(k):
    """A hand-drawn paper map of the maze (held up in the fist, face toward +y)."""
    k.box((1.5, 0.04, 1.15), (0, 0, 0.58), "#f3e3bf", rough=0.85, bevel=0.0)
    _maze_lines(k, 1.4, 1.05, 0.03, 0.58)


def map_stack(k):
    """A tall wobbly stack of paper maps (stack several to reach a ceiling)."""
    r = random.Random(9)
    z = 0.0
    while z < 9.6:
        t = r.uniform(0.25, 0.6)
        k.box((2.4, 1.8, t), (r.uniform(-0.15, 0.15), r.uniform(-0.12, 0.12), z + t / 2),
              r.choice(("#f3e3bf", "#efe0bb", "#f8ecd0", "#e9d6aa")), rot=(0, 0, r.uniform(-6, 6)), rough=0.9, bevel=0.0)
        z += t
    k.box((2.0, 0.02, 1.4), (0.1, 0.92, 9.0), "#f3e3bf", rot=(70, 0, 8), rough=0.9, bevel=0.0)


def map_pile(k):
    """Maps spread on a desk, the same corner circled in red on every one (top at z ~0.3)."""
    r = random.Random(4)
    for i in range(6):
        x, y = r.uniform(-1.1, 1.1), r.uniform(-0.6, 0.6)
        k.box((1.5, 1.15, 0.04), (x, y, 0.05 + i * 0.045), "#f3e3bf", rot=(0, 0, r.uniform(-20, 20)), rough=0.9, bevel=0.0)
        k.torus(0.18, 0.025, (x + 0.45, y - 0.3, 0.09 + i * 0.045), "#dc2626", rough=0.6)


def pizza_box_open(k):
    """An open pizza box, lid up, completely empty except crumbs."""
    k.box((2.4, 2.4, 0.3), (0, 0, 0.15), "#d4a373", rough=0.8)
    k.box((2.2, 2.2, 0.04), (0, 0, 0.31), "#c08a5a", rough=0.85, bevel=0.0)
    k.box((2.4, 0.06, 2.4), (0, -1.2, 1.3), "#d4a373", rot=(-15, 0, 0), rough=0.8)
    k.box((1.2, 0.07, 0.5), (0, -1.22, 1.6), "#dc2626", rot=(-15, 0, 0), rough=0.8)
    for (x, y) in ((0.3, 0.2), (-0.5, -0.1), (0.1, -0.6)):
        k.box((0.12, 0.12, 0.06), (x, y, 0.35), "#b45309", rough=0.9, bevel=0.0)


def finish_ribbon(k):
    """Two posts with a finish banner on top and a ribbon across (race finish line)."""
    for x in (-4.0, 4.0):
        k.box((0.35, 0.35, 4.6), (x, 0, 2.3), "#f8fafc", rough=0.5, bevel=0.05)
    k.box((8.4, 0.2, 1.0), (0, 0, 4.3), "#16a34a", rough=0.6, bevel=0.05)
    k.box((8.0, 0.06, 0.14), (0, 0, 2.7), "#ef4444", rough=0.6, bevel=0.0)
    for x in range(-3, 4):
        k.box((0.45, 0.22, 0.45), (x * 1.1, 0.02, 4.3), "#111827" if x % 2 else "#ffffff", rough=0.6, bevel=0.0)


# ------------------------------------------------------------------ the water world (2026-12-12)

def _bucket(k, x=0.0, y=0.0, z=0.0, color="#9aa3ad", handle=True):
    k.cyl(0.5, 1.1, (x, y, z + 0.55), color, r2=0.65, sides=14, rough=0.4, bevel=0.03)
    k.cyl(0.6, 0.08, (x, y, z + 1.08), "#38d6f2", sides=14, rough=0.1, emit=0.5, bevel=0.0)      # water
    k.cyl(0.67, 0.12, (x, y, z + 1.12), "#6b7280", r2=0.67, sides=14, rough=0.4, bevel=0.0)
    k.cyl(0.6, 0.14, (x, y, z + 1.13), "#38d6f2", sides=14, rough=0.1, emit=0.5, bevel=0.0)
    if handle:
        for sx in (-1, 1):
            k.box((0.07, 0.07, 0.75), (x + sx * 0.62, y, z + 1.45), "#4b5563", bevel=0.02)
        k.box((1.3, 0.1, 0.1), (x, y, z + 1.85), "#4b5563", bevel=0.03)


def bucket(k):
    """A metal bucket full of glowing water, hanging from the fist by its handle (grip at the handle bar)."""
    _bucket(k, z=-1.85)


def pipe_seg(k):
    k.cyl(0.4, 7.0, (0, 0.0, 0.4), "#c98a4b", rot=(90, 0, 0), sides=12, rough=0.4, bevel=0.03)
    for y in (-3.3, 0.0, 3.3):
        k.cyl(0.52, 0.35, (0, y, 0.4), "#8a5a2b", rot=(90, 0, 0), sides=12, rough=0.4, bevel=0.03)


def bucket_row(k):
    for i, x in enumerate((-2.3, -0.75, 0.8, 2.3)):
        _bucket(k, x=x, y=0.12 * (i % 2), color=("#9aa3ad", "#c98a4b", "#9aa3ad", "#7dd3fc")[i])


def gold_pile(k):
    gold, gold2 = "#facc15", "#f59e0b"
    k.cyl(3.4, 1.6, (0, 0, 0.8), gold, r2=2.4, sides=16, rough=0.25, emit=0.25, bevel=0.1)
    k.cyl(2.4, 1.5, (0, 0, 2.3), gold2, r2=1.3, sides=16, rough=0.25, emit=0.25, bevel=0.1)
    k.cyl(1.3, 1.3, (0, 0, 3.7), gold, r2=0.2, sides=16, rough=0.25, emit=0.25, bevel=0.05)
    rng = random.Random(4)
    for i in range(26):
        a, r = rng.uniform(0, 6.283), rng.uniform(1.0, 3.5)
        z = max(0.1, 3.9 - r * 1.15) + 0.15
        k.cyl(0.34, 0.1, (math.cos(a) * r, math.sin(a) * r, z), "#fde047", rot=(rng.uniform(-30, 30), rng.uniform(-30, 30), 0),
              sides=10, rough=0.2, emit=0.4, bevel=0.0)
    for (x, y) in ((2.9, 1.9), (-3.0, 1.4), (1.2, 3.1)):
        k.box((1.1, 0.7, 0.8), (x, y, 0.4), "#16a34a", bevel=0.08)                   # stacks of bills
        k.box((1.14, 0.2, 0.84), (x, y, 0.4), "#f8fafc", bevel=0.0)


def water_stall(k):
    wood, red = "#8a5a35", "#ef4444"
    k.box((7.0, 2.4, 0.3), (0, 0, 2.8), wood, bevel=0.06)                              # counter
    k.box((6.8, 2.2, 2.7), (0, 0, 1.35), "#a8703f", bevel=0.06)
    for sx in (-1, 1):
        k.box((0.3, 0.3, 6.0), (sx * 3.3, -1.0, 3.0), wood, bevel=0.05)
    for i in range(7):                                                                 # striped awning
        k.box((1.0, 3.2, 0.25), (-3.0 + i, 0.2, 5.9), red if i % 2 else "#f8fafc", rot=(14, 0, 0), bevel=0.04)
    for x in (-2.2, 0.0, 2.2):                                                         # big bottles of glowing water
        k.cyl(0.55, 1.5, (x, 0.2, 3.7), "#38d6f2", sides=12, rough=0.1, emit=0.8, bevel=0.08)
        k.cyl(0.22, 0.4, (x, 0.2, 4.6), "#0ea5e9", sides=10, bevel=0.03)
    k.box((3.4, 0.2, 1.3), (0, 1.35, 1.5), "#facc15", emit=0.3, bevel=0.05)             # price board
    k.box((2.2, 0.06, 0.25), (0, 1.47, 1.75), "#111827", bevel=0.0)
    k.box((1.4, 0.06, 0.25), (0, 1.47, 1.3), "#111827", bevel=0.0)


def helipad(k):
    k.cyl(7.0, 0.3, (0, 0, 0.15), "#3f3f5a", sides=28, rough=0.7, bevel=0.03)
    k.torus(6.2, 0.22, (0, 0, 0.32), "#facc15", seg=40, ring=6, emit=0.6)
    for sx in (-1, 1):
        k.box((0.8, 4.6, 0.06), (sx * 1.6, 0, 0.33), "#f8fafc", emit=0.3, bevel=0.0)
    k.box((3.2, 0.8, 0.06), (0, 0, 0.33), "#f8fafc", emit=0.3, bevel=0.0)


def shoes_pair(k):
    """An empty pair of sneakers left standing where someone faded away (toes toward +y)."""
    for sx in (-1, 1):
        x = sx * 0.32
        k.box((0.42, 0.95, 0.28), (x, 0.05, 0.14), "#f5f5f5", rough=0.6, bevel=0.08)       # sole + body
        k.box((0.44, 0.97, 0.07), (x, 0.05, 0.035), "#dc2626", rough=0.5, bevel=0.02)      # red sole stripe
        k.box((0.38, 0.45, 0.22), (x, -0.22, 0.36), "#f5f5f5", rough=0.6, bevel=0.08)      # heel collar
        k.box((0.30, 0.30, 0.04), (x, -0.2, 0.47), "#262626", rough=0.8, bevel=0.0)        # opening
        for j in range(3):
            k.box((0.32, 0.05, 0.03), (x, 0.08 + j * 0.13, 0.29), "#9ca3af", rough=0.7, bevel=0.0)  # laces


def lever_base(k):
    """A giant rusty lever housing bolted to the floor, with sparking cables and a warning lamp."""
    rust, iron = "#8a4b2a", "#3f3f46"
    k.box((2.6, 2.0, 1.2), (0, 0, 0.6), iron, rough=0.6, bevel=0.1)
    k.box((2.8, 2.2, 0.2), (0, 0, 0.1), rust, rough=0.9, bevel=0.05)
    for sx in (-1, 1):
        k.box((0.3, 0.9, 2.4), (sx * 0.75, 0, 2.2), rust, rough=0.85, bevel=0.05)          # side plates
        k.cyl(0.32, 0.25, (sx * 0.95, 0, 2.6), "#a16207", rot=(0, 90, 0), rough=0.4)       # pivot caps
        for sy in (-1, 1):
            k.cyl(0.1, 0.12, (sx * 1.15, sy * 0.85, 1.25), "#d4d4d8", rough=0.4)          # bolts
    for j in range(3):
        k.cyl(0.12, 3.0, (-1.6 - j * 0.3, 0.8, 0.3), "#111111", rot=(0, 90, 30 * j), rough=0.7)   # cables
    k.sphere(0.28, (1.1, 0.9, 1.45), "#ef4444", emit=6.0)                                   # warning lamp


def lever_handle(k):
    """The lever arm itself, pivoting at its base (z 0): a long rusty bar with a red grip."""
    k.box((0.35, 0.35, 4.2), (0, 0, 2.1), "#7c3f22", rough=0.85, bevel=0.06)
    k.box((1.6, 0.6, 0.6), (0, 0, 4.4), "#b91c1c", rough=0.5, bevel=0.15)
    k.cyl(0.3, 1.2, (0, 0, 0), "#a16207", rot=(0, 90, 0), rough=0.4)


def bone_small(k):
    """A cartoon bone held in the fist (long axis along y)."""
    c = "#efe4c8"
    k.box((0.22, 1.0, 0.22), (0, 0, 0.2), c, rough=0.5, bevel=0.08)
    for e in (-1, 1):
        for s_ in (-1, 1):
            k.sphere(0.17, (s_ * 0.13, e * 0.55, 0.2), c, rough=0.5)


def bone_big(k):
    """A big cartoon bone lying on the ground (long axis along x)."""
    c = "#efe4c8"
    k.cyl(0.32, 2.4, (0, 0, 0.42), c, rot=(0, 90, 0), rough=0.5)
    for e in (-1, 1):
        for s_ in (-1, 1):
            k.sphere(0.42, (e * 1.3, s_ * 0.3, 0.42), c, rough=0.5)


def money_bag(k):
    """A fat sack of money with a $ sign, tied at the top."""
    k.sphere(0.6, (0, 0, 0.6), "#a0763a", scale=(1.0, 1.0, 1.05), rough=0.8)
    k.cyl(0.18, 0.35, (0, 0, 1.25), "#7a5a2a", rough=0.8)
    k.sphere(0.25, (0, 0, 1.48), "#a0763a", rough=0.8)
    k.box((0.35, 0.05, 0.5), (0, 0.6, 0.65), "#f0c050", emit=0.6, bevel=0.0)


def hourglass(k):
    """A small hourglass held in the hand: brass caps, glass bulbs, glowing sand."""
    k.cyl(0.32, 0.08, (0, 0, 0.04), "#f0c050", rough=0.3)
    k.cyl(0.32, 0.08, (0, 0, 1.16), "#f0c050", rough=0.3)
    k.cyl(0.26, 0.54, (0, 0, 0.35), "#cfe8ff", r2=0.03, rough=0.05)
    k.cyl(0.03, 0.54, (0, 0, 0.85), "#cfe8ff", r2=0.26, rough=0.05)
    k.cyl(0.2, 0.18, (0, 0, 0.17), "#ffcf6a", r2=0.12, emit=1.5)
    for a in (0.785, 2.356, 3.927, 5.498):
        import math
        k.box((0.05, 0.05, 1.2), (math.cos(a) * 0.3, math.sin(a) * 0.3, 0.6), "#f0c050", bevel=0.0)


def fork(k):
    """A silver fork held in the fist (long axis y)."""
    k.box((0.1, 0.8, 0.06), (0, -0.2, 0.0), "#d4d4d8", rough=0.25, bevel=0.02)
    k.box((0.28, 0.12, 0.05), (0, 0.25, 0.0), "#d4d4d8", rough=0.25, bevel=0.0)
    for f in range(4):
        k.box((0.04, 0.35, 0.04), (-0.12 + f * 0.08, 0.48, 0.0), "#d4d4d8", rough=0.25, bevel=0.0)


def spoon(k):
    """A silver spoon held in the fist (long axis y)."""
    k.box((0.1, 0.85, 0.06), (0, -0.2, 0.0), "#d4d4d8", rough=0.25, bevel=0.02)
    k.sphere(0.17, (0, 0.38, 0.02), "#d4d4d8", scale=(1.0, 1.4, 0.35), rough=0.2)


def plate_bone(k):
    """A white plate on the table with a cartoon bone on it."""
    k.cyl(0.85, 0.08, (0, 0, 0.04), "#f8fafc", r2=0.75, rough=0.3)
    k.cyl(0.6, 0.02, (0, 0, 0.09), "#e5e7eb", rough=0.3)
    c = "#efe4c8"
    k.cyl(0.11, 0.9, (0, 0, 0.2), c, rot=(0, 90, 20), rough=0.5)
    for e in (-1, 1):
        for s_ in (-1, 1):
            k.sphere(0.13, (e * 0.45 * 0.94 - s_ * 0.06, e * 0.45 * 0.34 + s_ * 0.1, 0.2), c, rough=0.5)


def clock_key(k):
    """The brass clock key from the desert: a ring handle and a long notched shaft (long axis y)."""
    k.torus(0.22, 0.06, (0, -0.45, 0), "#f0c050", rot=(90, 0, 0), rough=0.3)
    k.box((0.1, 0.9, 0.1), (0, 0.1, 0), "#f0c050", rough=0.3, bevel=0.02)
    k.box((0.25, 0.12, 0.08), (0.08, 0.5, 0), "#f0c050", rough=0.3, bevel=0.0)


def tiny_clock(k):
    """A tiny old brass pocket-clock standing on its rim, still ticking; a name carved on its back."""
    k.cyl(0.55, 0.3, (0, 0, 0.6), "#c9a046", rot=(90, 0, 0), rough=0.35)
    k.cyl(0.47, 0.05, (0, 0.17, 0.6), "#fff6e0", rot=(90, 0, 0), rough=0.4)
    k.box((0.04, 0.02, 0.36), (0, 0.2, 0.72), "#222222", bevel=0.0)
    k.box((0.26, 0.02, 0.04), (0.11, 0.2, 0.6), "#222222", bevel=0.0)
    k.sphere(0.1, (0, 0, 1.2), "#c9a046", rough=0.35)


def gas_truck(k):
    """A fuel tanker truck (nose to +x): red cab with windows and lights, a long silver tank with hazard stripes
    and a FLAMMABLE diamond, dark wheels."""
    k.box((2.4, 2.4, 2.2), (4.2, 0, 1.7), "#c8282e", rough=0.35)
    k.box((0.1, 2.0, 0.9), (5.42, 0, 2.2), "#1f2a38", rough=0.1)
    k.box((1.6, 0.1, 0.8), (4.2, 1.22, 2.2), "#1f2a38", rough=0.1)
    k.box((1.6, 0.1, 0.8), (4.2, -1.22, 2.2), "#1f2a38", rough=0.1)
    for v in (-0.8, 0.8):
        k.box((0.1, 0.4, 0.25), (5.45, v, 1.0), "#fff0c8", emit=4.0)
    k.box((8.6, 2.2, 0.3), (-0.6, 0, 0.75), "#2a2a30", rough=0.5)
    k.cyl(1.25, 7.6, (-0.9, 0, 2.15), "#c8ccd4", rot=(0, 90, 0), rough=0.25)
    for e in (-4.7, 2.9):
        k.sphere(1.25, (e, 0, 2.15), "#c8ccd4", scale=(0.25, 1, 1), rough=0.25)
    k.box((7.6, 2.56, 0.25), (-0.9, 0, 2.15), "#f2c230", rough=0.5)
    k.box((0.9, 0.1, 0.9), (-0.9, 1.3, 2.4), "#d83a20", rot=(0, 45, 0), emit=0.6)
    k.box((0.9, 0.1, 0.9), (-0.9, -1.3, 2.4), "#d83a20", rot=(0, 45, 0), emit=0.6)
    for u in (-4.0, -2.6, 2.6, 4.4):
        for v in (-1.1, 1.1):
            k.cyl(0.55, 0.4, (u, v, 0.55), "#1a1a1e", rot=(90, 0, 0), rough=0.8)
            k.cyl(0.3, 0.42, (u, v, 0.55), "#9aa0aa", rot=(90, 0, 0), rough=0.3)


def birthday_cake(k):
    """A round two-tier birthday cake with icing drips and 18 glowing candles."""
    k.cyl(0.9, 0.6, (0, 0, 0.3), "#f4e4f0", rough=0.6)
    k.cyl(0.65, 0.5, (0, 0, 0.85), "#ff9ac8", rough=0.6)
    k.cyl(1.0, 0.06, (0, 0, 0.02), "#e8e8f0", rough=0.3)
    import math as _m
    for i in range(18):
        a = 2 * _m.pi * i / 18
        r = 0.5 if i % 2 else 0.75
        z = 1.1 if i % 2 else 0.6
        if i % 2 == 0:
            r, z = 0.78, 0.6
        else:
            r, z = 0.5, 1.1
        k.cyl(0.03, 0.28, (r * _m.cos(a), r * _m.sin(a), z + 0.14), "#7ad0ff", rough=0.5)
        k.sphere(0.05, (r * _m.cos(a), r * _m.sin(a), z + 0.33), "#ffd36a", emit=8.0)


def cuffs(k):
    """Magic Police light-cuffs: two glowing blue rings joined by a short beam (held in the hands)."""
    for x in (-0.35, 0.35):
        k.torus(0.28, 0.06, (x, 0, 0), "#5ab0ff", rot=(90, 0, 0), emit=6.0)
    k.box((0.5, 0.05, 0.05), (0, 0, 0), "#9ad0ff", emit=6.0)


def badge(k):
    """A gold Magic Police star badge with a blue gem (held up in the hand)."""
    import math as _m
    k.cyl(0.32, 0.06, (0, 0, 0), "#f0c050", rot=(90, 0, 0), rough=0.25)
    for i in range(6):
        a = 2 * _m.pi * i / 6
        k.box((0.16, 0.06, 0.2), (0.36 * _m.cos(a), 0, 0.36 * _m.sin(a)), "#f0c050", rot=(0, -_m.degrees(a), 0), rough=0.25)
    k.sphere(0.1, (0, -0.05, 0), "#4a8aff", emit=3.0)


def gold_coin(k):
    """RIFTWALKER ep5: the dragon's glowing gold coin with an old man's face (Aren, old) on it (held up in the hand)."""
    k.cyl(0.42, 0.08, (0, 0, 0), "#ffd257", rot=(90, 0, 0), rough=0.2, emit=1.2)
    k.torus(0.4, 0.04, (0, -0.05, 0), "#c88a10", rot=(90, 0, 0), emit=0.6)
    k.sphere(0.17, (0, -0.06, 0.05), "#e0a92a", scale=(1, 0.3, 1.15), emit=0.8)   # embossed head
    k.box((0.26, 0.04, 0.08), (0, -0.07, -0.18), "#e0a92a", emit=0.8)              # beard


def city_car(k):
    """A compact city car (nose to +x): rounded body, cabin with dark glass, round wheels with silver hubs,
    head and tail lights (the one Kai lifts with one finger)."""
    k.box((4.4, 2.0, 0.9), (0, 0, 0.95), "#2a5aa8", rough=0.25, bevel=0.25)
    k.box((2.5, 1.8, 0.8), (-0.2, 0, 1.75), "#2a5aa8", rough=0.25, bevel=0.25)
    k.box((2.3, 1.86, 0.6), (-0.2, 0, 1.78), "#1f2a38", rough=0.1, bevel=0.15)
    k.box((0.12, 1.7, 0.6), (1.02, 0, 1.75), "#1f2a38", rough=0.1)
    for u in (-1.4, 1.4):
        for v in (-1.0, 1.0):
            k.cyl(0.45, 0.32, (u, v, 0.45), "#1a1a1e", rot=(90, 0, 0), rough=0.8)
            k.cyl(0.24, 0.34, (u, v, 0.45), "#c8ccd4", rot=(90, 0, 0), rough=0.3)
    for v in (-0.65, 0.65):
        k.box((0.06, 0.45, 0.22), (2.22, v, 1.0), "#fff0c8", emit=4.0)
        k.box((0.06, 0.45, 0.22), (-2.22, v, 1.0), "#ff3030", emit=3.0)


def _lamp_post(k, on):
    k.cyl(0.18, 6.5, (0, 0, 3.25), "#2a2a30", rough=0.4)
    k.cyl(0.32, 0.6, (0, 0, 0.3), "#2a2a30", rough=0.4)
    k.box((0.12, 1.7, 0.12), (0, 0.8, 6.4), "#2a2a30", rough=0.4)
    k.box((0.6, 0.9, 0.35), (0, 1.6, 6.15), "#2a2a30", rough=0.4)
    k.box((0.5, 0.75, 0.1), (0, 1.6, 5.92), "#fff0c8" if on else "#202430", emit=8.0 if on else 0.0)
    if on:
        k.sphere(0.35, (0, 1.6, 5.75), "#fff0c8", scale=(1, 1, 0.4), emit=6.0)


def lamp_post(k):
    """A street lamp that is ON (glowing head, arm toward +y)."""
    _lamp_post(k, True)


def lamp_post_off(k):
    """The same street lamp, dead (dark head)."""
    _lamp_post(k, False)


def cake_one(k):
    """A small round birthday cake with ONE tall candle."""
    k.cyl(0.75, 0.55, (0, 0, 0.28), "#f4e4f0", rough=0.6)
    k.cyl(0.8, 0.05, (0, 0, 0.02), "#e8e8f0", rough=0.3)
    k.cyl(0.78, 0.08, (0, 0, 0.58), "#ff9ac8", rough=0.6)
    k.cyl(0.05, 0.45, (0, 0, 0.85), "#7ad0ff", rough=0.5)
    k.sphere(0.08, (0, 0, 1.12), "#ffd36a", scale=(1, 1, 1.6), emit=10.0)


def red_crown(k):
    """MONEY TOWER ep4: the little red crown (a band with five spikes and gems), glowing faintly red."""
    k.cyl(0.42, 0.28, (0, 0, 0.14), "#c41a24", rough=0.3, emit=0.6)
    for i in range(5):
        a = 2 * math.pi * i / 5
        k.box((0.16, 0.16, 0.34), (math.cos(a) * 0.36, math.sin(a) * 0.36, 0.42), "#d8222c", rough=0.3, emit=0.6)
        k.sphere(0.07, (math.cos(a) * 0.36, math.sin(a) * 0.36, 0.62), "#ffd257", emit=2.0)


def sun_orb(k):
    """THE SUN DIDN'T RISE: the caged sun, a big glowing ball with a soft outer glow shell."""
    k.sphere(1.6, (0, 0, 1.6), "#ffcf3a", emit=6.0)
    k.sphere(1.95, (0, 0, 1.6), "#ff9a1f", emit=1.5)


def moon_orb(k):
    """WHO TOOK THE MOON: a big pale glowing moon ball with a soft blue-white glow shell."""
    k.sphere(1.6, (0, 0, 1.6), "#eef3ff", emit=5.0)
    k.sphere(1.95, (0, 0, 1.6), "#9ad8ff", emit=1.2)


def _magic_egg(k, shell, spot, rune, r=1.0, emit=0.5):
    """EGG CHOOSING DAY (2026-12-17): a big glossy monster egg on its own base (height ~2.9 at r 1.0), speckled,
    with a glowing rune band around the middle."""
    import math as _m
    k.cyl(1.05 * r, 0.35 * r, (0, 0, 0.17 * r), "#3a3348", rough=0.7, r2=0.9 * r)                  # stone base
    k.torus(0.95 * r, 0.07 * r, (0, 0, 0.36 * r), rune, emit=3.0)
    k.sphere(1.0 * r, (0, 0, 1.55 * r), shell, scale=(1, 1, 1.3), rough=0.25, emit=emit)          # the egg
    for i in range(14):
        a, zz = i * 2.4, 0.9 + (i * 0.37) % 1.4
        rr = _m.sqrt(max(0.05, 1 - ((zz - 1.55) / 1.3) ** 2)) * 0.98
        k.sphere(0.12 * r, (_m.cos(a) * rr * r, _m.sin(a) * rr * r, zz * r), spot, scale=(1, 1, 0.6), emit=emit * 0.6)
    k.torus(1.0 * r, 0.05 * r, (0, 0, 1.45 * r), rune, emit=5.0)                                     # rune band
    for i in range(6):
        a = i * _m.pi / 3
        k.box((0.12 * r, 0.05 * r, 0.32 * r), (_m.cos(a) * 1.0 * r, _m.sin(a) * 1.0 * r, 1.45 * r), rune, rot=(0, 0, _m.degrees(a) + 90), emit=6.0)


def egg_red(k):    _magic_egg(k, "#c8202c", "#ffb020", "#ff5a3a")
def egg_blue(k):   _magic_egg(k, "#1c6fd6", "#9ae6ff", "#5ad0ff")
def egg_gold(k):   _magic_egg(k, "#e3a820", "#fff0a8", "#ffd23a", emit=0.8)
def egg_green(k):  _magic_egg(k, "#2c9a4a", "#c9ff7a", "#7dffa0")
def egg_purple(k): _magic_egg(k, "#6a2cc8", "#e2b8ff", "#c084fc")
def egg_small(k):  _magic_egg(k, "#cfc8bb", "#8a8072", "#9a9488", r=0.62, emit=0.05)


def egg_shell(k):
    """A cracked-open monster egg: the bottom half with a jagged rim, light pouring out."""
    import math as _m
    k.cyl(0.65, 0.22, (0, 0, 0.11), "#3a3348", rough=0.7, r2=0.55)
    k.sphere(0.62, (0, 0, 0.75), "#cfc8bb", scale=(1, 1, 0.75), rough=0.3)
    for i in range(9):
        a = i * 2 * _m.pi / 9
        k.cone(0.16, 0.42, (_m.cos(a) * 0.55, _m.sin(a) * 0.55, 1.2), "#cfc8bb", rot=(0, 0, 0))
    k.sphere(0.45, (0, 0, 1.05), "#fff6c8", scale=(1, 1, 0.35), emit=6.0)


def plain_stick(k):
    """The hero's 'monster': one plain, thin wooden stick with a single tiny leaf (long axis y)."""
    k.cyl(0.11, 2.1, (0, 0, 0), "#8a5a32", rot=(90, 0, 0), rough=0.9, r2=0.08, sides=8)
    k.cyl(0.035, 0.35, (0.1, 0.25, 0.08), "#7a5232", rot=(70, 0, -40), rough=0.9, sides=6)
    k.sphere(0.16, (0.22, 0.4, 0.18), "#5ed46a", scale=(1, 0.3, 0.6), emit=0.8)


BUILDERS = {name: fn for name, fn in globals().items() if callable(fn) and name in (
    "lamp_post lamp_post_off cake_one city_car gas_truck birthday_cake cuffs badge gold_coin bucket pipe_seg bucket_row gold_pile water_stall helipad "
    "controller mug knife soda toothbrush ticket remote remote_floor cookie pizza_slice homework homework_desk lamp "
    "lamp_broken mud cookie_jar plates_broken plate_stack tray pizza_box nest night_light console skateboard bike "
    "swing_set bleachers stairs marker pool_noodle oven_mitt mailbag microphone soccer_ball cereal_bowl wedding_arch "
    "rocking_chair shelf_photo sandbox slide jungle_gym exam_bed medical_cabinet maze_door maze_slab door_leaf "
    "statue_broken puddle fallen_slab map_paper map_stack map_pile pizza_box_open finish_ribbon motorbike shoes_pair lever_base lever_handle bone_small bone_big money_bag hourglass fork spoon plate_bone clock_key tiny_clock red_crown sun_orb moon_orb egg_red egg_blue egg_gold egg_green egg_purple egg_small egg_shell plain_stick").split()}


def build(name, parent=None):
    k = Kit("prop_" + name)
    BUILDERS[name](k)
    if parent is not None:
        k.root.parent = parent
    return k.root
