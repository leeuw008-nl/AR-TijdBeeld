"""Render a 30-second continuation from the original Ommerschans film into the building."""
import sys, os, math
sys.path.insert(0, "/tmp/blender-site-packages")
import bpy
from mathutils import Vector

ROOT = os.getcwd()
MODEL = os.path.join(ROOT, "diversen", "hoofdgebouw_ommerschans_1895.glb")
OUT = os.path.join(ROOT, "output", "ommerschans-film")
os.makedirs(OUT, exist_ok=True)

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
if not os.path.isfile(MODEL):
    raise FileNotFoundError(MODEL)
bpy.ops.import_scene.gltf(filepath=MODEL)
scene = bpy.context.scene
scene.frame_start = 1
scene.frame_end = 750
scene.render.fps = 25
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 50
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGB"
scene.render.film_transparent = False
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = 8
scene.cycles.use_denoising = True
scene.render.threads_mode = "FIXED"
scene.render.threads = 2
scene.view_settings.view_transform = "Standard"
scene.view_settings.look = "Medium High Contrast"
scene.view_settings.exposure = 1.25
scene.view_settings.gamma = 1.0

world = scene.world or bpy.data.worlds.new("Ommerschans World")
scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes.get("Background")
bg.inputs["Color"].default_value = (0.48, 0.52, 0.60, 1)
bg.inputs["Strength"].default_value = 0.9

sun_data = bpy.data.lights.new("Daylight", type="SUN")
sun = bpy.data.objects.new("Daylight", sun_data)
scene.collection.objects.link(sun)
sun.rotation_euler = (math.radians(25), math.radians(-18), math.radians(-25))
sun_data.energy = 2.0
sun_data.angle = math.radians(12)

cam_data = bpy.data.cameras.new("Ommerschans continuation camera")
cam = bpy.data.objects.new("Ommerschans continuation camera", cam_data)
scene.collection.objects.link(cam)
scene.camera = cam
cam_data.lens = 32
cam_data.sensor_width = 36
cam_data.dof.use_dof = False

aim = bpy.data.objects.new("Camera aim", None)
scene.collection.objects.link(aim)
track = cam.constraints.new(type="TRACK_TO")
track.target = aim
track.track_axis = "TRACK_NEGATIVE_Z"
track.up_axis = "UP_Y"

# Soft forward fill light follows the camera into the dark interior.
fill_data = bpy.data.lights.new("Camera interior fill", type="AREA")
fill_data.energy = 1800
fill_data.shape = "DISK"
fill_data.size = 9.0
fill = bpy.data.objects.new("Camera interior fill", fill_data)
scene.collection.objects.link(fill)
fill.parent = cam
fill.location = (0.0, 0.0, -1.0)
fill.rotation_euler = (0.0, 0.0, 0.0)

# Additional broad, soft fill lights in the rooms along the route.
# Their positions follow the documented room centres in diversen/ruimtes.json.
for idx, (x, y) in enumerate([
    (4.0, -49.0), (8.0, -47.0), (14.0, -46.0),
    (17.0, -48.0), (24.0, -48.0), (29.3, -47.2),
    (40.5, -46.5), (48.0, -46.0)
]):
    data = bpy.data.lights.new("Interior fill %02d" % idx, type="AREA")
    data.energy = 900
    data.shape = "DISK"
    data.size = 6.0
    obj = bpy.data.objects.new("Interior fill %02d" % idx, data)
    scene.collection.objects.link(obj)
    obj.location = (x, y, 2.8)
    obj.rotation_euler = (0.0, 0.0, 0.0)

# The first keyframe is exactly the final camera position and view direction
# of the original 30-second film (frame 750 of commit 6cf5b1a).
# From the courtyard, approach the courtyard-side rear doorway (Achteruitgang),
# then proceed through the south/east interior rooms towards the stables.
# Waypoints are based on room centres in diversen/ruimtes.json; short,
# straight segments avoid the previous diagonal camera cuts through walls.
keys = [
    (1,   (5.0, -9.0, 5.2),   (0.0, 0.0, 2.5)),
    (65,  (4.5, -17.0, 2.2), (4.0, -24.0, 2.1)),
    (130, (4.0, -31.0, 2.1), (4.0, -38.0, 2.1)),
    (190, (4.0, -42.0, 2.1), (4.0, -47.0, 2.1)),
    (235, (4.0, -47.0, 2.0), (4.0, -51.0, 2.0)),  # courtyard-side doorway
    (285, (8.0, -47.0, 2.0), (12.0, -46.0, 2.0)),
    (350, (14.0, -46.0, 2.0), (18.0, -46.0, 2.0)),
    (415, (18.0, -49.0, 2.0), (23.0, -48.0, 2.0)),
    (480, (24.0, -48.0, 2.0), (29.0, -47.2, 2.0)),
    (565, (29.3, -47.2, 2.0), (35.0, -46.8, 2.0)),
    (660, (40.5, -46.5, 2.0), (46.0, -46.0, 2.0)),
    (750, (48.0, -46.0, 2.0), (54.0, -46.0, 2.0)),
]
for frame, pos, target in keys:
    cam.location = Vector(pos)
    cam.keyframe_insert(data_path="location", frame=frame, group="Camera path")
    aim.location = Vector(target)
    aim.keyframe_insert(data_path="location", frame=frame, group="Camera aim")

# Linear interpolation prevents spline overshoot through walls at doorways.
for obj in (cam, aim):
    if obj.animation_data and obj.animation_data.action:
        for fc in obj.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"

frames_dir = os.path.join(OUT, "frames", "vervolg-binnen")
os.makedirs(frames_dir, exist_ok=True)
scene.frame_set(1)
scene.render.filepath = os.path.join(frames_dir, "frame_")
print("STARTING OMMERSCHANS INTERIOR CONTINUATION: 750 frames at 25 fps")
bpy.ops.render.render(animation=True)
print("FRAMES_READY vervolg-binnen", frames_dir)

scene.frame_set(1)
scene.render.filepath = os.path.join(OUT, "controlebeeld-vervolg.png")
bpy.ops.render.render(write_still=True)
print("OMMERSCHANS_INTERIOR_CONTINUATION_READY", OUT)
