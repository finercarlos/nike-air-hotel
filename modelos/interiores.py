"""Muebles del hotel. Uso: blender -b --python modelos/interiores.py   →  modelos/interiores.glb"""
import sys, os, math
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from b3d import *
reset(); pi = math.pi
dark = mat('oscuro', 0x23262b, .4, .3); steel = mat('acero', 0xb9bec4, .25, .9); rubber = mat('goma', 0x15171a, .85)
wood = mat('madera', 0xb98a55, .55); wood2 = mat('madera_osc', 0x6b4a2f, .5); white = mat('blanco', 0xf4f1ea, .4); orange = mat('naranja', 0xf26b21, .45)
fab = mat('tela', 0x3a3f48, .95); fab2 = mat('tela_clara', 0xd9d2c5, .95); volt = mat('volt', 0xb7e637, .5); felt = mat('tapete', 0x1f7a3c, .95)
blue = mat('azul_mesa', 0x2458a8, .45); leaf = mat('hoja', 0x3f7d3a, .7); clay = mat('barro', 0xcfc4b2, .8); red = mat('rojo', 0xd7372a, .6)
screen = mat('pantalla', 0x9be84a, .3, 0, 1.2); warm = mat('luz_calida', 0xffc98a, .4, 0, 2.0); glass = mat('vidrio', 0xdfeef0, .08, 0, 0, .35)

# cinta de correr
box(.86, 2.0, .16, 0, 0, .06, dark, .05); box(.6, 1.86, .03, 0, 0, .215, rubber, .01)
for s in (-1, 1):
    box(.1, 1.9, .05, s*.37, 0, .21, steel, .02)
    tube([(s*.38, .82, .2), (s*.38, .9, .8), (s*.36, .98, 1.28)], .035, steel); tube([(s*.38, .94, 1.0), (s*.38, .6, 1.02), (s*.38, .3, .98)], .028, rubber)
box(.84, .1, .4, 0, 1.0, 1.24, dark, .04, rot=(-.35, 0, 0)); box(.56, .02, .26, 0, .945, 1.32, screen, .01, rot=(-.35, 0, 0)); box(.7, .4, .2, 0, .82, .2, orange, .08)
join('cinta')

# mancuernero
for z in (.35, .8, 1.25):
    box(3.2, .42, .05, 0, 0, z, dark, .015, rot=(.18, 0, 0))
    for i in range(7):
        x = -1.32+i*.44; r = .075+.012*(i % 4)
        cyl(.02, .3, x, 0, z+.0, steel, rot=(pi/2, 0, 0), seg=10)
        for s in (-1, 1): cyl(r, .1, x, s*.13, z+.09, rubber if i % 3 else orange, rot=(pi/2, 0, 0), seg=16, bevel=.012)
for s in (-1, 1): box(.08, .6, 1.5, s*1.62, 0, 0, dark, .02)
join('mancuernas')

# banco de press con barra
soft(.42, 1.5, .14, 0, 0, .42, rubber, .3); box(.08, 1.2, .08, 0, 0, .34, steel); box(.7, .08, .06, 0, .6, 0, steel); box(.7, .08, .06, 0, -.6, 0, steel)
for y in (.55, -.55): box(.07, .07, .36, 0, y, .03, steel)
for s in (-1, 1): box(.07, .07, 1.15, s*.55, .62, 0, dark)
cyl(.018, 2.1, 0, .62, .1, steel, rot=(0, pi/2, 0), seg=12); PARTS[-1].location = (0, .62, 1.16)
for s in (-1, 1):
    for k, (r, m) in enumerate(((.225, rubber), (.19, orange), (.13, rubber))): cyl(r, .05, 0, 0, 0, m, rot=(0, pi/2, 0), bevel=.01); PARTS[-1].location = (s*(.8+k*.06), .62, 1.16)
join('banco')

# barra de cafetería
box(6, .9, 1.02, 0, 0, 0, wood, .05)
for i in range(29): box(.07, .04, .9, -2.8+i*.2, -.47, .06, wood2, .01)
box(6.3, 1.15, .07, 0, 0, 1.04, white, .03); box(6.0, .05, .05, 0, -.46, .02, warm, .01)
box(1.05, .55, .5, -1.7, .1, 1.13, steel, .07); box(.95, .3, .06, -1.7, -.28, 1.13, dark, .02); box(.95, .2, .12, -1.7, -.2, 1.5, orange, .04)
for s in (-.25, .25): cyl(.035, .1, -1.7+s, -.26, 1.38, dark, seg=12); lathe([(.03, 0), (.045, .02), (.05, .08)], -1.7+s, -.26, 1.19, white, 14)
for i in range(8): lathe([(.028, 0), (.042, .02), (.048, .075)], -2.05+(i % 4)*.2, .05+.16*(i//4), 1.63, white, 12)
box(1.5, .55, .42, 1.4, 0, 1.11, glass, .04)
for i in range(6): ball(.09, .85+i*.22, 0, 1.2, wood2 if i % 2 else wood, (1.1, .8, .6), 12)
join('barra')

# taburete
lathe([(.2, 0), (.21, .015), (.05, .035), (.03, .06), (.03, .66)], 0, 0, 0, steel); soft(.38, .38, .11, 0, 0, .66, orange, .42)
tube([(.17*math.cos(a), .17*math.sin(a), .26) for a in [i*pi/4 for i in range(8)]], .013, steel, cyclic=True); join('taburete')

# mesa con tres sillas
lathe([(.33, 0), (.34, .015), (.06, .04), (.04, .1), (.04, .7), (.1, .73)], 0, 0, 0, dark); cyl(.62, .045, 0, 0, .73, white, seg=36, bevel=.015)
lathe([(.03, 0), (.045, .02), (.05, .08)], .2, .1, .775, orange, 14)
for a in (0, 2.1, 4.2):
    c, s = math.cos(a), math.sin(a); n = len(PARTS)
    soft(.46, .46, .08, 1.02*c, 1.02*s, .42, fab2, .35, rot=(0, 0, a)); soft(.08, .46, .42, 1.25*c, 1.25*s, .5, fab2, .4, rot=(0, .12, a))
    for u, v in ((-.17, -.17), (.17, -.17), (-.17, .17), (.17, .17)):
        x = 1.02*c+u*c-v*s; y = 1.02*s+u*s+v*c; cyl(.016, .43, x, y, 0, wood, seg=8)
join('mesa')

# billar
box(3.3, 1.8, .24, 0, 0, .58, wood2, .05); box(2.9, 1.4, .03, 0, 0, .82, felt, 0)
for s in (-1, 1): box(3.3, .19, .1, 0, s*.8, .8, wood2, .04); box(2.8, .05, .06, 0, s*.69, .81, felt, .02); box(.19, 1.8, .1, s*1.56, 0, .8, wood2, .04); box(.05, 1.3, .06, s*1.45, 0, .81, felt, .02)
for x in (-1.43, 0, 1.43):
    for y in (-.69, .69): cyl(.075, .012, x, y, .9, rubber, seg=18)
for x in (-1.3, 1.3):
    for y in (-.6, .6): lathe([(.06, 0), (.1, .08), (.07, .3), (.12, .58)], x, y, 0, wood2, 16)
cols = [white, mat('b1', 0xf2c200, .15), mat('b2', 0x2050c0, .15), red, rubber, orange, felt]
k = 0
for i in range(4):
    for j in range(i+1): ball(.042, .5+i*.075, (j-i/2)*.088, .892, cols[1+k % 6], seg=14); k += 1
ball(.042, -.8, .05, .892, white, seg=14); tube([(-2.2, -.05, 1.12), (-.88, .045, .9)], .013, wood, smooth=False)
box(2.4, .3, .1, 0, 0, 2.6, dark, .04); box(2.2, .22, .02, 0, 0, 2.585, warm, 0)
for s in (-1, 1): cyl(.012, 1.9, s*1.0, 0, 2.7, dark, seg=6)
join('billar')

# ping-pong
box(2.74, 1.52, .035, 0, 0, .73, blue, .008)
for y in (-.755, 0, .755): box(2.74, .02, .004, 0, y, .765, white, 0)
for x in (-1.36, 1.36): box(.02, 1.52, .004, x, 0, .765, white, 0)
box(.012, 1.7, .15, 0, 0, .77, mat('red_pp', 0xf4f1ea, .8, 0, 0, .55), 0); box(.02, 1.7, .015, 0, 0, .91, white, 0)
for x in (-.9, .9):
    for y in (-.55, .55): box(.05, .05, .73, x, y, 0, steel, .01)
    box(.05, 1.1, .05, x, 0, .1, steel, .01)
for x, y, m in ((-.9, .35, red), (.8, -.3, rubber)): cyl(.085, .014, x, y, .77, m, seg=22); box(.11, .03, .02, x-.12, y, .768, wood, .008)
ball(.02, .15, .2, 1.05, orange, seg=12); join('pingpong')

# sofá y puf
box(3.0, 1.0, .16, 0, 0, .12, dark, .05)
for i in (-1, 0, 1): soft(.86, .82, .26, i*.88, -.06, .28, fab, .4); soft(.86, .26, .56, i*.88, .4, .46, fab, .42, rot=(-.14, 0, 0))
for s in (-1, 1): soft(.26, 1.0, .5, s*1.44, 0, .18, fab, .42)
soft(.46, .18, .42, -1.0, .16, .56, orange, .45, rot=(-.3, .2, .1)); soft(.44, .18, .4, .95, .16, .56, volt, .45, rot=(-.3, -.2, 0)); join('sofa')
lathe([(0, 0), (.4, 0), (.5, .08), (.54, .22), (.48, .36), (.3, .43), (0, .45)], 0, 0, 0, orange, 32); join('puf')

# mesa baja, planta, recepción
cyl(.55, .05, 0, 0, .34, wood, seg=36, bevel=.015); lathe([(.3, 0), (.28, .02), (.12, .2), (.2, .34)], 0, 0, 0, dark); box(.3, .22, .03, .1, .05, .39, white, .004, rot=(0, 0, .3)); join('mesita')
lathe([(0, 0), (.24, 0), (.32, .12), (.34, .5), (.3, .52), (.29, .46), (0, .44)], 0, 0, 0, clay)
for i in range(13):
    a = i*2.4; r = .25+.06*(i % 4); h = 1.0+.13*(i % 5); c, s = math.cos(a), math.sin(a)
    tube([(0, 0, .44), (r*.3*c, r*.3*s, h*.75), (r*c, r*s, h)], .009, leaf, 4)
    ball(.2, r*1.35*c, r*1.35*s, h+.03, leaf, (1.25, .62, .07), 12); PARTS[-1].rotation_euler = (0, .5, a)
join('planta')
pts = [(1.9*math.cos(t)*1.0-1.2, 2.3*math.sin(t)) for t in [(-1.15+2.3*i/24) for i in range(25)]]
inner = [(x-.55, y*.86) for x, y in reversed(pts)]
extrude([(-x, y) for x, y in pts+inner][::-1], 1.05, 0, 0, 0, white, .04); extrude([(-x*1.04, y*1.03) for x, y in pts+inner][::-1], .06, 0, 0, 1.06, wood, .02)
tube([(-x-.03, y*1.0, .1) for x, y in pts], .03, warm); box(.04, .5, .34, .3, .5, 1.16, dark, .02, rot=(0, -.15, 0)); join('recepcion')

# habitación: abierta hacia -y (la fachada). Ancho 2,7, fondo 2,5, alto 2,5
box(2.7, 2.5, .08, 0, 0, 0, wood, .01); box(2.7, .08, 2.5, 0, 1.21, 0, white, .01); box(2.7, 2.5, .08, 0, 0, 2.45, white, .02)
for s in (-1, 1): box(.08, 2.5, 2.5, s*1.31, 0, 0, white, .01)
box(1.75, .1, 1.05, .1, 1.12, .1, fab, .04)
for i in range(5): soft(.33, .1, 1.0, -.57+i*.335, 1.05, .14, red, .4)
box(1.6, 1.95, .2, .1, .08, .1, wood2, .04); soft(1.56, 1.9, .26, .1, .08, .28, white, .4); soft(1.6, 1.15, .14, .1, -.3, .44, orange, .42)
for s in (-.38, .38): soft(.64, .38, .17, .1+s, .78, .52, white, .45)
box(.36, .36, .4, -1.05, .85, .08, wood, .02); lathe([(.07, 0), (.075, .01), (.012, .03), (.012, .22)], -1.05, .85, .48, dark, 14); lathe([(.13, .18), (.08, .36)], -1.05, .85, .48, warm, 18)
box(1.2, .03, .03, .1, 1.05, 2.2, warm, .005); box(2.54, 2.0, .02, 0, 0, .082, fab2, .005); join('habitacion')
export(os.path.join(D, 'interiores.glb'))

if 'foto' in sys.argv:   # hoja de control
    import bpy
    from mathutils import Vector
    sc = bpy.context.scene; obs = [o for o in sc.objects if o.type == 'MESH']
    pos = [(-7, 3), (-3.5, 3), (0, 3), (5, 3.6), (9, 3), (-7, -1), (-3.4, -1), (.6, -1), (4.4, -1), (7, -1), (8.8, -1), (-6.5, -4.5), (-3, -4.5), (1, -4.5)]
    for o, p in zip(obs, pos): o.location = (*p, 0)
    bpy.ops.mesh.primitive_plane_add(size=60); bpy.context.object.data.materials.append(mat('suelo', 0xe5e0d8, .8))
    l = bpy.data.lights.new('s', 'SUN'); l.energy = 3; l.angle = .2; lo = bpy.data.objects.new('s', l); lo.rotation_euler = (.6, .3, .5); sc.collection.objects.link(lo)
    w = bpy.data.worlds.new('w'); w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.8, .85, .95, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .6; sc.world = w
    c = bpy.data.cameras.new('c'); c.lens = 38; co = bpy.data.objects.new('c', c); co.location = (1, -17, 11); co.rotation_euler = (Vector((1, 0, .3))-co.location).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(co); sc.camera = co
    sc.render.engine = 'BLENDER_EEVEE'; sc.render.resolution_x = 1600; sc.render.resolution_y = 900; sc.render.filepath = '/private/tmp/claude-502/s/997569160576/scratchpad/muebles.png'; bpy.ops.render.render(write_still=True)
