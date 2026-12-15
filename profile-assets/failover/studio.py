"""Isometric study of two paths to one lab destination."""
import sys
import json
import math
import random
from pathlib import Path

import bpy
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view


root = Path(__file__).resolve().parent
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = 24
scene.cycles.use_denoising = False
scene.cycles.sample_clamp_indirect = 3.0
scene.cycles.max_bounces = 4
scene.cycles.diffuse_bounces = 1
scene.cycles.glossy_bounces = 3
scene.cycles.caustics_reflective = False
scene.cycles.caustics_refractive = False
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGB"
scene.render.resolution_x = 1280
scene.render.resolution_y = 460
scene.view_settings.view_transform = "AgX"
scene.view_settings.look = "AgX - Medium High Contrast"
scene.world = bpy.data.worlds.new("Midnight")
scene.world.color = (.04,.06,.14)
scene.world.use_nodes = True
scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.025,.042,.092,1)
scene.world.node_tree.nodes['Background'].inputs[1].default_value=.50
random.seed(44)


def material(name, color, metal=0, rough=.35, glow=0):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True
    node = mat.node_tree.nodes.get("Principled BSDF")
    node.inputs["Base Color"].default_value = (*color, 1)
    node.inputs["Metallic"].default_value = metal
    node.inputs["Roughness"].default_value = rough
    node.inputs["Emission Color"].default_value = (*color,1)
    node.inputs["Emission Strength"].default_value = glow
    return mat


board = material("PCB", (.014,.020,.046), .46,.36)
graphite = material("Graphite", (.021,.036,.069), .72,.25)
die = material("Dielectric", (.052,.074,.129), .5,.28)
silver = material("Cut alloy",(.204,.252,.354), .84,.27)
bezel = material("Rack frame",(.098,.139,.218), .69,.21)
black = material("Ports",(.003,.006,.012), .19,.46)
steel = material("Steel",(.14,.186,.262),.76,.30)
glass = material("Polished glass",(.014,.033,.073),.41,.12)
rail = material("Traces",(.061,.093,.166),.72,.31)
gold = material("Gold",(.46,.254,.075),.68,.32)
white = material("White",(0.53,.84,1),.46,.21,1.55)
mint = material("Emerald",(.021,.86,.67),.27,.23,5)
indigo = material("Blue",(.093,.32,1),.35,.21,2.8)
lime = material("Lime",(.46,1,.33),.24,.23,3)
amber = material("Amber",(1,.23,.05),.09,.23,3.5)
switch_a = material("Edge A",(.005,.93,.68),.21,.21,4.6)
switch_b = material("Edge B",(.40,.11,1),.21,.21,.12)


def link(obj):
    scene.collection.objects.link(obj)
    return obj


cube_cache = {}
def box(center, dims, mat, bevel=0, angle=0):
    key = (dims, mat.name)
    if key not in cube_cache:
        mesh = bpy.data.meshes.new(mat.name)
        x,y,z = [i/2 for i in dims]
        vertices = [(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),
                    (-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)]
        mesh.from_pydata(vertices, [], [(3,2,1,0),(4,5,6,7),(0,1,5,4),
                                        (1,2,6,5),(2,3,7,6),(3,0,4,7)])
        mesh.materials.append(mat)
        mesh.update()
        cube_cache[key] = mesh
    obj = link(bpy.data.objects.new(mat.name, cube_cache[key]))
    obj.location = center
    obj.rotation_euler.z = angle
    if bevel:
        edge = obj.modifiers.new("Machined edge","BEVEL")
        edge.width = bevel
        edge.segments = 3
        edge.harden_normals = True
        normals = obj.modifiers.new("Face normals","WEIGHTED_NORMAL")
        normals.keep_sharp = True
    return obj


def wire(points, radius, mat):
    curve = bpy.data.curves.new("wire",type="CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 3
    curve.resolution_u = 3
    curve.use_fill_caps = True
    spline = curve.splines.new("POLY")
    spline.points.add(len(points)-1)
    for p,xyz in zip(spline.points,points):
        p.co=(*xyz,1)
    curve.materials.append(mat)
    return link(bpy.data.objects.new("Trace",curve))


def light(name, position, energy, color, size, target=None):
    data = bpy.data.lights.new(name, type="AREA" if target is not None else "POINT")
    data.energy = energy
    data.color = color
    obj = link(bpy.data.objects.new(name, data))
    obj.location = position
    if target is not None:
        data.shape = "DISK"
        data.size = size
        obj.rotation_euler = (Vector(target)-obj.location).to_track_quat("-Z","Y").to_euler()
    else:
        data.shadow_soft_size = size
    return obj


def local(x,y,z,base):
    return (base[0]+x,base[1]+y,z)


def chip(base, tone):
    x,y=base
    box((x,y,.057),(1.7,1.7,.114),graphite,.054)
    box((x,y,.116),(1.58,1.58,.034),tone,.014)
    box((x,y,.163),(1.61,1.61,.074),bezel,.028)
    box((x,y,.203),(1.43,1.43,.035),graphite,.016)
    for side in (-1,1):
        for i in range(12):
            part = -.55 + .10*i
            metal = gold if i in (0,1,10,11) else silver
            box((x + part,y+side*.863,.039),(.057,.112,.029),metal,.009)
            box((x + side*.863,y+part,.039),(.112,.057,.029),metal,.009)
    for dx in (-.731,.731):
        for dy in (-.731,.731):
            box((x+dx,y+dy,.205),(.046,.046,.011),silver,.004)


def rack(base, color):
    x,y=base
    chip(base,color)
    box((x,y,1.11),(1.17,1.11,1.79),graphite,.078)
    for dx in (-.561,.561):
        for dy in (-.520,.520):
            box((x+dx,y+dy,1.1),(.085,.09,1.695),steel,.025)
    for j in range(7):
        z=.375+j*.221
        box((x,y-.566,z),(1.022,.122,.181),bezel,.024)
        box((x-.04,y-.632,z),(.763,.025,.110),black,.011)
        for k in range(6):
            box((x-.38+k*.066,y-.651,z),(.032,.02,.083),graphite,.005)
        box((x+.165,y-.65,z),(.278,.014,.026),color if j%3!=1 else indigo,.004)
        box((x+.42,y-.649,z),(.057,.021,.057),mint if j!=2 else white,.011)
    box((x+.592,y,1.08),(.025,.854,1.56),die,.012)
    for j in range(10):
        box((x+.61,y-.327+.071*j,.964),(.021,.036,1.132),graphite,.009)
    box((x+.617,y,1.7),(.023,.7,.027),color,.008)
    box((x,y,1.983),(1.16,1.14,.043),color,.021)
    box((x,y,2.054),(1.22,1.19,.118),bezel,.046)
    box((x,y,2.122),(.98,.933,.035),graphite,.015)
    for j in range(8):
        box((x-.35+j*.10,y,2.146),(.048,.738,.012),black,.005)


def edge(base, label, tone):
    chip(base, tone)
    x,y=base
    box((x,y,.434),(1.22,1.22,.414),black,.065)
    for j in range(2):
        z=.326+j*.233
        box((x,y,z),(1.28,1.28,.19),die,.042)
        box((x,y-.643,z),(1.151,.035,.125),graphite,.014)
        for k in range(7):
            box((x-.484+.126*k,y-.666,z),(.093,.022,.077), black,.004)
            if (k+2*j)%3==0:
                box((x-.484+.126*k,y-.68,z+.016),(.055,.014,.022),tone,.004)
        box((x+.416,y-.666,z),(.157,.032,.039),tone,.006)
        box((x+.642,y,z),(.03,1.16,.061),tone,.014)
    box((x,y,.684),(1.23,1.23,.07),tone,.026)
    box((x,y,.765),(1.3,1.3,.113),steel,.034)
    box((x,y,.83),(1.18,1.18,.058),graphite,.017)
    box((x,y,.868),(1,1,.034),glass,.015)
    letters=bpy.data.curves.new("Edge label",type="FONT")
    letters.body=label
    letters.font=display_font
    letters.align_x='CENTER'
    letters.align_y='CENTER'
    letters.size=.93
    letters.extrude=.014
    letters.bevel_depth=.006
    letters.materials.append(tone)
    obj=link(bpy.data.objects.new(label,letters))
    obj.rotation_euler.z=math.pi/4
    obj.location=(x,y,.895)
    for i in (-1,1):
        for k in range(4):
            box((x+i*.548,y-.16+k*.104,.873),(.032,.071,.009),silver,.002)


def origin(base):
    x,y=base
    chip(base,mint)
    box((x,y,.362),(1.23,1.23,.296),bezel,.046)
    box((x,y,.54),(1.10,1.10,.106),mint,.04)
    box((x,y,.649),(1.23,1.23,.156),steel,.037)
    box((x,y,.744),(1.10,1.10,.058),graphite,.022)
    box((x,y,.779),(.99,.99,.03),glass,.013)
    for i in range(8):
        xx=-.465+.13*i
        box((x+xx,y-.621,.349),(.095,.036,.14),black,.009)
        box((x+xx,y-.645,.317),(.052,.015,.026),white if i%3 else mint,.004)
        box((x+.627,y+xx,.35),(.03,.063,.112),black,.009)
    for angle in [0,math.pi/2,math.pi,3*math.pi/2]:
        rot=Matrix.Rotation(angle,3,'Z')
        def point(u,v):
            return tuple(Vector((x,y,.811)) + rot@Vector((u,v,0)))
        wire([point(.10,0),point(.43,0)],.026,white)
        wire([point(.288,.126),point(.43,0),point(.288,-.126)],.028,white)


args=sys.argv[sys.argv.index("--")+1:]
display_font=bpy.data.fonts.load(str(Path(args[0]).resolve()/"space-grotesk/SpaceGrotesk_700Bold.ttf"))
angle=math.radians(28.5)
unit=90
right=Vector((1,1,0)).normalized()
up=Vector((-math.sin(angle)/math.sqrt(2),math.sin(angle)/math.sqrt(2),math.cos(angle)))
view=Vector((math.cos(angle)/math.sqrt(2),-math.cos(angle)/math.sqrt(2),math.sin(angle)))
focus=-right*((892-640)/unit)+up*((262-230)/unit)
camera=bpy.data.cameras.new("Orthographic camera")
camera.type='ORTHO'
camera.ortho_scale=1280/unit
scene.camera=link(bpy.data.objects.new("Camera",camera))
scene.camera.location=focus+view*24
scene.camera.rotation_euler=(-view).to_track_quat("-Z","Y").to_euler()

box((0,0,-.07),(60,60,.14),board)
d=1.82
source=(-d,-d)
primary=(-d,d)
backup=(d,-d)
dest=(d,d)
edge(primary,"A",switch_a)
edge(backup,"B",switch_b)
origin(source)
rack(dest,indigo)

paths = {}
for name,corner,mat in [('A',primary,switch_a),('B',backup,switch_b)]:
    for i,(a,b) in enumerate(((source,corner),(corner,dest))):
        direction = (Vector(b)-Vector(a)).normalized()
        offset = Vector((-direction.y,direction.x))
        start = Vector(a)+direction*.83
        end = Vector(b)-direction*.83
        p1=(*start,.047)
        p2=(*end,.047)
        paths[f"{name}{i}"]=[p1,p2]
        for n in (-1,0,1):
            strand=offset*n*.092
            line=[(*(start+strand),.031),(*(end+strand),.031)]
            wire(line,.027,graphite)
            wire([(x,y,.052) for x,y,z in line],.025 if not n else .011,mat)
        for n in (-1,1):
            line=[(*(start+offset*n*.175),.012),(*(end+offset*n*.175),.012)]
            wire(line,.011,rail)

for x,y in (source,primary,backup,dest):
    for angle_i in range(4):
        rot = Matrix.Rotation(angle_i*math.pi/2,3,'Z')
        offset=Vector((x,y,.008))
        for number in range(5):
            start = -.65 + number*.075
            length = random.uniform(.28,1.18)
            bend = random.uniform(.12,.47)
            pointlist = [(start,.85,0),(start,.85+length,0),
                         (start-bend,.85+length+bend,0),(start-bend,1.1+length+bend,0)]
            points=[tuple(offset + rot@Vector(p)) for p in pointlist]
            wire(points,.009,rail)
            box(points[-1],(.048,.048,.012),silver,.005)

for i in range(120):
    x,y=random.uniform(-6,6),random.uniform(-6,6)
    if max(abs(x),abs(y))<2.9:
        continue
    w=random.choice([.044,.065,.10,.105,.15])
    box((x,y,w*.27),(w,w*1.65,w*.52),graphite,.008)
    if random.random()<.29:
        box((x,y,w*.59),(w*.44,w*1.2,w*.15),random.choice((silver,gold,rail)),.003)

for i in range(-14,15):
    pos=i*.72
    wire([(-11,pos,.001),(11,pos,.001)],.004,graphite)
    wire([(pos,-11,.001),(pos,11,.001)],.004,graphite)
    for j in range(-7,8):
        if abs(i)>4 or abs(j)>4:
            box((pos,j*.72,.003),(.024,.024,.007),rail)

light("Key",(-2,-1,8),525,(.62,.75,1),5,(0,0,0))
light("Violet edge",(1,4,4),445,(.36,.2,1),3,(0,0,0))
light("Blue edge",(5,-1,3.2),225,(.14,.53,1),3,(0,0,.5))
light("Front",(-1,-5,4),144,(.18,.9,1),4,(0,0,1))
light("Core",(0,0,2),15,(.064,.15,1),1.44)
light("Rack",(1.6,2.2,2.68),7,(.38,.52,1),.43)
a_fill=light("Edge a fill",(-1.82,1.82,1.85),15,(.03,1,.71),.78)
b_fill=light("Edge b fill",(1.82,-1.82,1.85),0,(.46,.15,1),.78)

bpy.context.view_layer.update()
def project(xyz):
    projection=world_to_camera_view(scene,scene.camera,Vector(xyz))
    return [round(projection.x*1280,2),round((1-projection.y)*460,2)]

positions={name:[project(p) for p in line] for name,line in paths.items()}
for name,base in [('A',primary),('B',backup),('S',source),('D',dest)]:
    positions[name] = project((*base,.92))
(root/'paths.json').write_text(json.dumps(positions,indent=2))
print("Screen positions",positions,flush=True)

def set_light(mat, tint, strength):
    shader=mat.node_tree.nodes['Principled BSDF']
    shader.inputs['Emission Color'].default_value=(*tint,1)
    shader.inputs['Base Color'].default_value=(*tint,1)
    shader.inputs['Emission Strength'].default_value=strength

args=args[1:]
for mode in args[1:]:
    if mode=='primary':
        set_light(switch_a,(.008,.85,.68),4.5)
        set_light(switch_b,(.19,.19,.48),.31)
        a_fill.data.energy=11
        b_fill.data.energy=.6
    else:
        set_light(switch_a,(.14,.11,.18),.12)
        set_light(switch_b,(.47,.13,1),5.4)
        a_fill.data.energy=0
        b_fill.data.energy=15
    scene.render.resolution_percentage=int(args[0])
    scene.render.filepath=str(root/f"{mode}-{args[0]}.png")
    bpy.ops.render.render(write_still=True)
