"""운동 포스터 배경(덤벨, 바닥에 붙은 낮은 각도). 실행: blender -b --factory-startup -P render.py -- <시험 1|완성 0>   (앞에 close 를 붙이면 '타오르는 포스터'용 바짝 찍은 덤벨만 close.png)
→ full.png(전체) + mask.png(덤벨만 불투명). pack.py 가 앱에 넣을 작은 파일로 만듦."""
import bpy, math, random, sys
from pathlib import Path
from mathutils import Vector
OUT = Path(__file__).resolve().parent
test = sys.argv[-1] == "1"; CLOSE = "close" in sys.argv
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
random.seed(4)

def mat(name, col, metal, rough, bump=0, scale=60, emit=0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links; b = n["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Metallic"].default_value = metal; b.inputs["Roughness"].default_value = rough
    if emit:
        b.inputs["Emission Color"].default_value = (1, 1, 1, 1); b.inputs["Emission Strength"].default_value = emit
    if bump:
        co = n.new("ShaderNodeTexCoord"); t = n.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = scale; t.inputs["Detail"].default_value = 10
        u = n.new("ShaderNodeBump"); u.inputs["Strength"].default_value = bump; u.inputs["Distance"].default_value = .02
        r = n.new("ShaderNodeMapRange"); r.inputs["To Min"].default_value = max(.05, rough - .22); r.inputs["To Max"].default_value = min(1, rough + .22)
        l.new(co.outputs["Object"], t.inputs["Vector"]); l.new(t.outputs["Fac"], u.inputs["Height"]); l.new(u.outputs["Normal"], b.inputs["Normal"])
        l.new(t.outputs["Fac"], r.inputs["Value"]); l.new(r.outputs["Result"], b.inputs["Roughness"])
    return m
IRON = mat("iron", (.13, .13, .14), .8, .40, .22, 45)
STEEL = mat("steel", (.62, .62, .64), 1, .2, .06, 120)
FLOOR = mat("floor", (.03, .03, .033), 0, .6, .6, 7)

root = bpy.data.objects.new("root", None); sc.collection.objects.link(root); parts = []
def lathe(prof, m, seg=160):
    """옆모습(축 x, 반지름)을 돌려 만듦."""
    v, f = [], []
    for x, r in prof:
        for i in range(seg):
            a = 2 * math.pi * i / seg; v.append((x, r * math.cos(a), r * math.sin(a)))
    k = len(prof)
    for j in range(k - 1):
        for i in range(seg):
            q = (i + 1) % seg; f.append((j * seg + i, j * seg + q, (j + 1) * seg + q, (j + 1) * seg + i))
    me = bpy.data.meshes.new("p"); me.from_pydata(v, [], f); me.materials.append(m); me.update(); me.shade_smooth()
    me.set_sharp_from_angle(angle=math.radians(32))
    o = bpy.data.objects.new("p", me); sc.collection.objects.link(o); o.parent = root; parts.append(o); return o

def plate(x, R, t, s):
    """원판 하나: 테두리 턱 + 오목한 면."""
    e = .025; h = t / 2
    p = [(x - h, .14), (x - h, .30), (x - h + .035, .34), (x - h + .035, R - .17), (x - h, R - .12), (x - h, R - e), (x - h + e, R),
         (x + h - e, R), (x + h, R - e), (x + h, R - .12), (x + h - .035, R - .17), (x + h - .035, .34), (x + h, .30), (x + h, .14)]
    lathe(p, IRON)
for s in (-1, 1):
    x = .80
    for R, t in ((1.0, .20), (1.0, .20), (.80, .17), (.62, .14)):
        plate(s * (x + t / 2), R, t, s); x += t + .012
    # 조임쇠 + 봉 끝
    a, b = s * x, s * (x + .16)
    lathe([(a, .13), (a, .27), (a + s * .02, .29), (b - s * .02, .29), (b, .27), (b, .13)], STEEL, 8)
    lathe([(s * .60, .135), (s * (x + .34), .135), (s * (x + .37), .11), (s * (x + .37), .0001)], STEEL)
    lathe([(s * .66, .13), (s * .66, .25), (s * .68, .27), (s * .77, .27), (s * .79, .25), (s * .79, .13)], STEEL)
# 손잡이: 오돌토돌한 마름모 무늬
seg, L = 96, 150; v, f = [], []
for j in range(L + 1):
    x = -.66 + 1.32 * j / L
    for i in range(seg):
        a = 2 * math.pi * i / seg; k = max(0, math.sin(20 * a + x * 60)) * max(0, math.sin(20 * a - x * 60))
        r = .155 + .02 * math.cos(x * 2.2) + (.012 * k if abs(x) < .56 else 0); v.append((x, r * math.cos(a), r * math.sin(a)))
for j in range(L):
    for i in range(seg):
        q = (i + 1) % seg; f.append((j * seg + i, j * seg + q, (j + 1) * seg + q, (j + 1) * seg + i))
me = bpy.data.meshes.new("grip"); me.from_pydata(v, [], f); me.materials.append(STEEL); me.shade_smooth()
o = bpy.data.objects.new("grip", me); sc.collection.objects.link(o); o.parent = root; parts.append(o)
root.location = (0, 0, 1.0); root.rotation_euler = (0, 0, math.radians(57))

if CLOSE:      # 스타일 사전 17번(거친 흑백·화면 밖으로 잘림): 바닥·배경 없이 덤벨만, 옆에서 세게 치는 빛
    def area(loc, tgt, size, sy, power):
        d = bpy.data.lights.new("a", "AREA"); d.shape = "RECTANGLE"; d.size = size; d.size_y = sy; d.energy = power
        o = bpy.data.objects.new("a", d); sc.collection.objects.link(o); o.location = loc
        o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    root.rotation_euler = (math.radians(0), math.radians(-20), math.radians(50))
    area((3.6, -1.2, 4.2), (0, -.6, 1), .7, 3, 900)
    area((-4.2, -1.5, 3.0), (0, -.6, 1), .6, 3.5, 700)
    area((3.5, 3.0, 1.5), (0, 0, 1), .8, 4, 900)
    area((-1.0, -6, 1.2), (0, -1, 1), 1.4, 1.4, 130)
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.01, .01, .01, 1)
    cd = bpy.data.cameras.new("c"); cam = bpy.data.objects.new("c", cd); sc.collection.objects.link(cam); sc.camera = cam
    cam.location = (.15, -3.4, .45); cd.lens = 43; cd.sensor_fit = "HORIZONTAL"
    cam.rotation_euler = (Vector((.10, 0, 1.0)) - cam.location).to_track_quat("-Z", "Y").to_euler(); cd.shift_x = .045; cd.shift_y = .20
    sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.use_denoising = True; sc.cycles.samples = 24 if test else 128
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1350; sc.render.resolution_percentage = 40 if test else 100
    sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - High Contrast"; sc.view_settings.exposure = .4
    sc.render.film_transparent = True; sc.render.image_settings.color_mode = "RGBA"
    sc.render.filepath = str(OUT / ("t_close.png" if test else "close.png")); bpy.ops.render.render(write_still=True); sys.exit()

env = []
bpy.ops.mesh.primitive_plane_add(size=60); fl = bpy.context.object; fl.data.materials.append(FLOOR); env.append(fl)
# 뒤: 옆으로 흐른 불빛 줄 = 흔들린 배경
for i in range(34):
    z = .5 + random.random() ** 1.3 * 6; w = random.uniform(3, 12); h = random.choice((.04, .08, .16, .35))
    bpy.ops.mesh.primitive_plane_add(size=1, location=(random.uniform(-8, 8), 13, z), rotation=(math.pi / 2, 0, 0)); o = bpy.context.object
    o.scale = (w, h, 1); o.data.materials.append(mat("s%d" % i, (0, 0, 0), 0, 1, emit=random.uniform(.03, .5))); env.append(o)

def area(loc, tgt, size, sy, power):
    d = bpy.data.lights.new("a", "AREA"); d.shape = "RECTANGLE"; d.size = size; d.size_y = sy; d.energy = power
    o = bpy.data.objects.new("a", d); sc.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
area((-4.5, 3.2, 4.2), (0, 0, 1), 1.0, 4, 900)     # 뒤 왼쪽 테두리 빛
area((5, 2.0, 2.6), (0, 0, 1), .8, 4, 900)         # 뒤 오른쪽 좁은 빛
area((-2.2, -5.5, 3.4), (.4, -1, 1), 2.2, 2.6, 420)  # 앞 채움
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.012, .012, .014, 1)

cd = bpy.data.cameras.new("c"); cam = bpy.data.objects.new("c", cd); sc.collection.objects.link(cam); sc.camera = cam
cam.location = (.35, -3.75, .22); cd.lens = 25; cd.sensor_fit = "HORIZONTAL"
cam.rotation_euler = (Vector((.10, 0, 1.0)) - cam.location).to_track_quat("-Z", "Y").to_euler(); cd.shift_y = .20
cd.dof.use_dof = True; cd.dof.focus_distance = 2.7; cd.dof.aperture_fstop = .55

sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 1080, 1350; sc.render.resolution_percentage = 40 if test else 100
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - High Contrast"; sc.view_settings.exposure = .3
sc.cycles.samples = 24 if test else 96
sc.render.filepath = str(OUT / ("t_full.png" if test else "full.png")); bpy.ops.render.render(write_still=True)
for o in env: o.hide_render = True
sc.render.film_transparent = True; sc.cycles.samples = 16; sc.render.image_settings.color_mode = "RGBA"
sc.render.filepath = str(OUT / ("t_mask.png" if test else "mask.png")); bpy.ops.render.render(write_still=True)
