"""Original 6-second animation test. Run inside Blender's Scripting workspace.

Creates a NEW scene without deleting existing scenes. Save the result as a .blend
file if you want to keep it. Press Spacebar over the timeline to preview.
Tested with Blender 4.3; Blender 4.x recommended.
"""
import bpy
import math
from mathutils import Vector

SCENE_NAME = "Brainrot Test - Trouble Cube"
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

# Small colorful set pieces and a raised stage.
block("Backdrop floor", (0, 0, -0.27), (200, 200, 0.35), floor, bevel=0.0)
block("Stage", (0, 0, -0.10), (5.7, 3.7, 0.2), blue, bevel=0.12)
for x in (-2.3, 2.3):
    block("Back column", (x, 1.45, 0.65), (0.42, 0.42, 1.3), pink)
block("Back bench", (0, 1.62, 0.15), (2.2, 0.33, 0.3), pink)

# Acting: approach, inspect, shock, bounce away, final reaction.
for f, loc, rot, s in [
    (1, (-1.65, 0, 0), (0, 0, 0), (1, 1, 1)),
    (28, (-0.75, 0, 0), (0, 0, 0), (1, 1, 1)),
    (48, (-0.65, 0, 0), (0, 13, 0), (1, 1, 1)),
    (56, (-0.68, 0, 0.0), (0, -10, 0), (1.08, 1.08, 0.82)),
    (70, (-1.55, 0, 0.89), (0, -25, 0), (0.90, 0.90, 1.12)),
    (83, (-1.8, 0, 0.0), (0, -10, 0), (1.1, 1.1, 0.78)),
    (95, (-1.7, 0, 0.0), (0, 0, 0), (1, 1, 1)),
    (144, (-1.7, 0, 0.0), (0, 0, 0), (1, 1, 1)),
]:
    key(hero, f, loc, rot, s)
for f in (1, 9, 17, 25, 34):
    a = 25 * math.sin((f-1) * math.pi / 8 + math.pi/2) if f < 34 else 0
    for i in range(2):
        key(arms[i], f, rot=(a * (-1)**i, 0, 0))
        key(legs[i], f, rot=(-a * (-1)**i, 0, 0))
for f, angle in [(48, 12), (56, 28), (70, 135), (83, 45), (95, 35), (144, 35)]:
    key(arms[0], f, rot=(0, -angle, 0))
    key(arms[1], f, rot=(0, angle, 0))
for f, pos, s in [
    (1, (0.65, 0, 0), (0.38,)*3),
    (48, (0.65, 0, 0), (0.38,)*3),
    (55, (0.65, 0, 0), (0.32,)*3),
    (68, (0.85, 0, 0), (1.65,)*3),
    (77, (0.85, 0, 0), (1.42,)*3),
    (96, (0.85, 0, 0), (1.55,)*3),
    (144, (0.85, 0, 0), (1.55,)*3),
]:
    key(trouble, f, pos, scale=s)

# Camera and studio lighting.
def aim(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()

cam_data = bpy.data.cameras.new("Vertical camera")
cam = bpy.data.objects.new("Vertical camera", cam_data)
scene.collection.objects.link(cam)
scene.camera = cam
cam_data.type = "ORTHO"
cam_data.ortho_scale = 8.1
cam.location = (1.5, -10.0, 4.0)
aim(cam, (-0.18, 0, 1.35))
for f, scale in [(1, 8.6), (48, 7.9), (70, 8.8), (110, 8.5), (144, 8.5)]:
    cam_data.ortho_scale = scale
    cam_data.keyframe_insert(data_path="ortho_scale", frame=f)

world = bpy.data.worlds.new("Studio world")
scene.world = world
world.use_nodes = True
world.node_tree.nodes.get("Background").inputs[0].default_value = (0.12, 0.17, 0.30, 1)
world.node_tree.nodes.get("Background").inputs[1].default_value = 0.35

def light(name, loc, power, size, color):
    data = bpy.data.lights.new(name, "AREA")
    data.energy = power
    data.shape = "DISK"
    data.size = size
    data.color = color
    obj = bpy.data.objects.new(name, data)
    scene.collection.objects.link(obj)
    obj.location = loc
    aim(obj, (0, 0, 1))

light("Warm key", (1, -5, 7), 900, 5, (1.0, 0.87, 0.76))
light("Cool fill", (-4, -2, 4), 700, 4, (0.57, 0.77, 1.0))
light("Pink rim", (2, 4, 5), 1100, 4, (1.0, 0.37, 0.53))
scene.frame_set(1)
# Switch available 3D viewports to camera view.
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type == "VIEW_3D":
            area.spaces.active.region_3d.view_perspective = "CAMERA"
print("Animation created:", scene.name, "| 144 frames | 24 fps")
