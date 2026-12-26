"""The $1 Pet - original 12-second story prototype. Run in Blender 4.3+.
Creates a new scene without deleting any existing scenes.
Save the scene as a .blend file before rendering; output is relative to that file.
This is the source used to render the visual prototype, with portable paths.
The subtitle file is separate; voice and SFX will be added in V2.
"""
import bpy
import math
from mathutils import Vector

SCENE_NAME = "The $1 Pet - Story Prototype"
scene = bpy.data.scenes.new(SCENE_NAME)
bpy.context.window.scene = scene
scene.frame_start = 1
scene.frame_end = 144
scene.render.fps = 24
scene.render.resolution_x = 540
scene.render.resolution_y = 960
scene.render.resolution_percentage = 100
scene.render.engine = "BLENDER_EEVEE_NEXT"
scene.render.image_settings.file_format = "PNG"

def material(name, color, roughness=0.45, emission=0):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    m.use_nodes = True
    p = m.node_tree.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value = (*color, 1)
    p.inputs["Roughness"].default_value = roughness
    if emission:
        p.inputs["Emission Color"].default_value = (*color, 1)
        p.inputs["Emission Strength"].default_value = emission
    return m

def empty(name, location=(0, 0, 0)):
    obj = bpy.data.objects.new(name, None)
    scene.collection.objects.link(obj)
    obj.location = location
    return obj

def block(name, loc, dims, mat, parent=None, bevel=0.07):
    bpy.ops.mesh.primitive_cube_add(size=1)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = dims
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if parent:
        obj.parent = parent
    obj.location = loc
    obj.data.materials.append(mat)
    if bevel:
        mod = obj.modifiers.new("Soft edges", "BEVEL")
        mod.width = bevel
        mod.segments = 3
        obj.modifiers.new("Weighted normals", "WEIGHTED_NORMAL")
    return obj

def key(obj, frame, loc=None, rot=None, scale=None):
    if loc is not None:
        obj.location = loc
        obj.keyframe_insert(data_path="location", frame=frame)
    if rot is not None:
        obj.rotation_euler = tuple(math.radians(a) for a in rot)
        obj.keyframe_insert(data_path="rotation_euler", frame=frame)
    if scale is not None:
        obj.scale = scale
        obj.keyframe_insert(data_path="scale", frame=frame)

mint = material("Mint", (0.16, 0.72, 0.51))
jacket = material("Coral", (0.98, 0.24, 0.19))
pants = material("Ink purple", (0.12, 0.08, 0.22))
shoe = material("Cream sneakers", (0.94, 0.89, 0.72))
white = material("Eyes", (0.98, 0.97, 0.95))
black = material("Pupils", (0.025, 0.018, 0.035))
gold = material("Trouble cube", (1.0, 0.55, 0.045), 0.33, 0.18)
blue = material("Set blue", (0.095, 0.43, 0.56))
floor = material("Stage violet", (0.15, 0.12, 0.32))
pink = material("Set pink", (0.91, 0.24, 0.48))

# Original character: Milo, a mint-green block person in a coral jacket.
hero = empty("Milo - animated root")
block("Torso", (0, 0, 1.02), (0.66, 0.43, 0.73), jacket, hero)
block("Head", (0, 0, 1.75), (0.88, 0.73, 0.72), mint, hero)
for x in (-0.20, 0.20):
    block("Eye white", (x, -0.37, 1.82), (0.21, 0.075, 0.24), white, hero, 0.045)
    block("Pupil", (x + 0.025, -0.42, 1.81), (0.095, 0.035, 0.13), black, hero, 0.02)
block("Mouth", (0, -0.383, 1.58), (0.19, 0.035, 0.052), black, hero, 0.015)
arms = []
legs = []
for sign in (-1, 1):
    arm = empty("Arm pivot")
    arm.parent = hero
    arm.location = (sign * 0.43, 0, 1.31)
    block("Sleeve", (0, 0, -0.24), (0.22, 0.24, 0.52), jacket, arm)
    block("Hand", (0, 0, -0.56), (0.23, 0.25, 0.19), mint, arm)
    arms.append(arm)
    leg = empty("Leg pivot")
    leg.parent = hero
    leg.location = (sign * 0.19, 0, 0.69)
    block("Trouser leg", (0, 0, -0.245), (0.28, 0.32, 0.48), pants, leg)
    block("Sneaker", (0, -0.07, -0.60), (0.33, 0.49, 0.18), shoe, leg)
    legs.append(leg)

# The cube starts harmless, then grows into a grumpy monster.
trouble = empty("Trouble cube - animated root")
block("Cube body", (0, 0, 0.50), (1, 0.83, 1), gold, trouble, 0.1)
for x in (-0.22, 0.22):
    block("Cube eye", (x, -0.425, 0.62), (0.22, 0.05, 0.20), white, trouble, 0.04)
    block("Cube pupil", (x - 0.035, -0.46, 0.62), (0.09, 0.035, 0.13), black, trouble, 0.018)
    brow = block("Cube eyebrow", (x, -0.46, 0.78), (0.28, 0.055, 0.065), black, trouble, 0.012)
    brow.rotation_euler.y = math.radians(-18 if x < 0 else 18)
block("Cube frown", (0, -0.43, 0.32), (0.25, 0.06, 0.07), black, trouble, 0.02)


# Set: a warm little living room.
cream = material("Wall vanilla", (0.88,0.80,0.65))
lilac = material("Lavender wall", (0.53,0.44,0.72))
wood = material("Wood", (0.68,0.40,0.20))
carpet = material("Rug aqua", (0.32,0.74,0.70))
velvet = material("Couch blue", (0.26,0.43,0.86))
steel = material("Cage steel", (0.47,0.52,0.66))
brown = material("Cookie", (0.85,0.48,0.13))
block("Floor",(0,0,-0.13),(18,14,.26),wood,bevel=0.03)
block("Back wall",(0,2.55,2.6),(18,.3,5.2),lilac)
block("Baseboard",(0,2.35,.15),(18,.1,.22),cream,bevel=.02)
block("Rug",(0,0,.025),(7.5,3.3,.05),carpet,bevel=.025)
# Wide window plus inset blue panes.
block("Window frame", (0.95,2.34,2.8),(2.55,.18,1.75),cream,bevel=.05)
block("Sky", (0.95,2.23,2.8),(2.28,.05,1.48),blue,bevel=.02)
for x in (0.95,):
    block("Mullion",(x,2.19,2.8),(.075,.07,1.48),cream,bevel=.01)
block("Mullion cross",(0.95,2.19,2.8),(2.28,.07,.08),cream,bevel=.01)
block("Shelf",(-2.7,2.2,2.6),(1.4,.35,.12),wood,bevel=.03)
for i,m in enumerate((pink,gold,mint)):
    block("Book",(-3.15+i*.3,2.16,2.86),(.2,.22,.4+m.diffuse_color[0]*.07),m,bevel=.02)
# Sofa composed as a reusable group.
sofa=empty("Couch")
block("Seat",(0,0,.37),(2.1,.85,.43),velvet,sofa,.12)
block("Back",(0,.36,.79),(2.1,.28,.72),velvet,sofa,.10)
for x in (-1,1):
    block("Couch arm",(x,0,.64),(.29,.86,.56),velvet,sofa,.10)
    block("Foot",(x*.75,-.27,.11),(.17,.17,.20),wood,sofa,.03)
block("Pillow",(.57,.05,.85),(.5,.22,.48),pink,sofa,.10)

# Cookie, pet tag, and cage. The cage comes in at the final reveal.
cookie = empty("Cookie")
bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=.25,depth=.09)
c=bpy.context.object; c.name="Cookie biscuit"; c.parent=cookie;c.location=(0,0,0); c.rotation_euler.x=math.radians(90); c.data.materials.append(brown)
for x,z in ((-.1,.09),(.09,.04),(-.04,-.1)):
    block("Chocolate chip",(x,-.06,z),(.065,.035,.065),pants,cookie,.02)
cage=empty("Pet playpen")
for x in (-.72,.72):
    for y in (-.59,.59):
        block("Corner",(x,y,.72),(.09,.09,1.42),steel,cage,.025)
for x in (-.48,-.24,0,.24,.48):
    block("Front bar",(x,-.59,.72),(.055,.055,1.42),steel,cage,.015)
    block("Rear bar",(x,.59,.72),(.055,.055,1.42),steel,cage,.015)
for y in (-.36,-.12,.12,.36):
    for x in (-.72,.72):
        block("Side bar",(x,y,.72),(.055,.055,1.42),steel,cage,.015)
for z in (.06,1.4):
    for y in (-.59,.59):
        block("Horizontal bar",(0,y,z),(1.5,.08,.08),steel,cage,.02)
    for x in (-.72,.72):
        block("Horizontal bar",(x,0,z),(.08,1.25,.08),steel,cage,.02)
block("Cage tray",(0,0,.03),(1.55,1.31,.06),shoe,cage,.035)

# Timeline: 12 seconds, 12 FPS. Stage 1 introduces a tiny pet; stage 2
# shows feeding and growth; stage 3 the couch is swallowed; stage 4 reversal.
scene.frame_end=144
scene.render.fps=12
for f,loc,rot,s in [
(1,(-1.25,-.30,0),(0,0,0),(1,1,1)),
(24,(-1.12,-.3,0),(0,9,0),(1,1,1)),
(36,(-.95,-.30,0),(0,12,0),(1,1,1)),
(48,(-1.17,-.3,0),(0,-8,0),(1,1,1)),
(57,(-1.7,-.3,.45),(0,-16,0),(.95,.95,1.1)),
(65,(-1.8,-.3,0),(0,0,0),(1,1,1)),
(90,(-1.75,-.3,0),(0,-7,0),(1,1,1)),
(100,(-1.55,-.3,0),(0,0,0),(1,1,1)),
(108,(-1.55,-.3,0),(0,0,0),(.58,.58,.58)),
(144,(-1.55,-.3,0),(0,0,0),(.58,.58,.58))]:
    key(hero,f,loc,rot,s)
for i,sign in enumerate((-1,1)):
    for f,a in [(1,10),(25,12),(36,24),(48,15),(57,148),(66,32),(90,65),(108,30),(144,30)]:
        key(arms[i],f,rot=(0,sign*a,0))
for f,pos,s in [
(1,(.55,-.3,0),(.36,)*3),(32,(.55,-.3,0),(.36,)*3),
(48,(.55,-.3,0),(.32,)*3),(55,(.65,-.3,0),(1.35,)*3),
(61,(.65,-.3,0),(1.16,)*3),(75,(.65,-.3,0),(1.18,)*3),
(91,(.82,-.3,0),(1.68,)*3),(96,(.82,-.3,0),(1.55,)*3),
(112,(1.05,-.3,0),(2.05,)*3),(144,(1.05,-.3,0),(2.05,)*3)]:
    key(trouble,f,pos,scale=s)
for f,pos,s in [
(1,(-.78,-.78,1.03),(.001,)*3),(24,(-.78,-.78,1.03),(.001,)*3),
(27,(-.78,-.78,1.03),(1,)*3),(39,(.1,-.78,.62),(1,)*3),
(47,(.61,-.76,.46),(.35,)*3),(50,(.61,-.76,.46),(.001,)*3)]:
    key(cookie,f,pos,scale=s)
for f,pos,s in [
(1,(2.48,1.05,0),(.85,)*3),(70,(2.48,1.05,0),(.85,)*3),
(80,(1.5,.55,.25),(.75,)*3),(90,(.9,.05,.75),(.001,)*3),
(144,(.9,.05,.75),(.001,)*3)]:
    key(sofa,f,pos,scale=s)
for f,pos,s in [
(1,(-1.55,-.3,5),(.001,)*3),(99,(-1.55,-.3,5),(.001,)*3),
(100,(-1.55,-.3,3),(1,)*3),(107,(-1.55,-.3,0),(1,)*3),
(144,(-1.55,-.3,0),(1,)*3)]:
    key(cage,f,pos,scale=s)

def aim(obj,target):
    obj.rotation_euler=(Vector(target)-obj.location).to_track_quat("-Z","Y").to_euler()
cd=bpy.data.cameras.new("Story camera"); cam=bpy.data.objects.new("Story camera",cd)
scene.collection.objects.link(cam);scene.camera=cam;cd.type="ORTHO"
for f,loc,target,z in [
(1,(1.0,-10,3.75),(-.3,0,1.25),7.0),
(24,(.5,-10,3.4),(-.3,0,1.24),6.7),
(25,(.35,-10,3.3),(-.2,-.1,1.2),6.5),
(56,(1.2,-10,3.8),(-.3,0,1.15),7.6),
(57,(1.7,-10,4.0),(.3,0,1.45),8.3),
(95,(1.35,-10,3.7),(.20,0,1.45),8.2),
(96,(.55,-10,3.8),(.10,0,1.4),8.55),
(144,(-.15,-10,3.4),(.10,0,1.4),8.55)]:
    cam.location=loc;aim(cam,target);cam.keyframe_insert(data_path="location",frame=f);cam.keyframe_insert(data_path="rotation_euler",frame=f)
    cd.ortho_scale=z;cd.keyframe_insert(data_path="ortho_scale",frame=f)

scene.render.engine="BLENDER_WORKBENCH"
scene.display.shading.light="STUDIO"
scene.display.shading.color_type="MATERIAL"
scene.view_settings.view_transform="Standard"
scene.display.shading.show_shadows=True
scene.display.shading.show_cavity=True
scene.display.shading.cavity_type="BOTH"
scene.display.shading.curvature_ridge_factor=1.4
scene.display.shading.curvature_valley_factor=.7
scene.display.shading.show_specular_highlight=True
scene.display.shading.background_type="WORLD"
scene.world=bpy.data.worlds.new("Room world")
scene.world.color=(.32,.29,.43)

scene.render.resolution_x=540
scene.render.resolution_y=960
scene.display.render_aa="8"
scene.render.resolution_percentage=100
scene.render.filepath="//renders/pet_cube/frame"
scene.render.image_settings.file_format="PNG"
scene.frame_set(1)
