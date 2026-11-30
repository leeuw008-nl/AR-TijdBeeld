"""Render a 30-second continuation from the exact last frame of the original Ommerschans film."""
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
scene.frame_start = 2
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
scene.cycles.samples = 4
scene.cycles.use_denoising = True
scene.render.threads_mode = "FIXED"
scene.render.threads = 2
scene.view_settings.view_transform = "Standard"
scene.view_settings.look = "Medium High Contrast"
scene.view_settings.exposure = 0.0
scene.view_settings.gamma = 1.0

# Keep courtyard daylight restrained and add low, warm practical light inside.
# The previous render had almost-black interior frames because enclosed rooms
# received no direct light. These soft pools reveal brickwork without washing
# out the historic atmosphere.
world = scene.world or bpy.data.worlds.new("Ommerschans World")
scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes.get("Background")
bg.inputs["Color"].default_value = (0.48, 0.52, 0.60, 1)
bg.inputs["Strength"].default_value = 0.65
sun_data = bpy.data.lights.new("Daylight", type="SUN")
sun = bpy.data.objects.new("Daylight", sun_data)
scene.collection.objects.link(sun)
sun.rotation_euler = (math.radians(25), math.radians(-18), math.radians(-25))
sun_data.energy = 2.0
sun_data.angle = math.radians(12)

# Soft, warm interior pools along the camera route, just above eye level.
# They are local: the courtyard keeps its original daylight.
for index, y in enumerate((14.0, 4.0, -6.0, -16.0, -26.0), start=1):
    light_data = bpy.data.lights.new(f"Interior warm light {index}", type="AREA")
    light = bpy.data.objects.new(f"Interior warm light {index}", light_data)
    scene.collection.objects.link(light)
    light.location = (25.8, y, 2.9)
    light.rotation_euler = (0.0, 0.0, 0.0)
    light_data.energy = 120.0
    light_data.shape = "DISK"
    light_data.size = 2.2
    light_data.color = (1.0, 0.82, 0.66)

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

# The elevation drawing and the door-mesh components identify the second
# ordinary courtyard door from the passage as the opening at approximately
# (x=21.92, y=19.44). The wall runs along Y; enter from the courtyard (x<21.92)
# and continue inside, about 2 m from the wall, parallel to it.
# Frame 2 repeats the original camera pose; frame 1 is supplied separately
# from the exact final decoded frame of original video #13.
waypoints = [
    (2,   (5.0, -9.0, 5.2),   (0.0, 0.0, 2.5)),
    (75,  (9.0,  1.0, 4.5),   (15.0, 12.0, 2.0)),
    (130, (16.0, 14.0, 2.8),  (21.92, 19.44, 1.5)),
    (165, (19.8, 19.44, 2.0), (23.5, 19.44, 2.0)),
    (195, (23.8, 19.44, 2.0),(27.5, 19.44, 2.0)),
    (235, (24.2, 15.0, 2.0), (27.5, 14.0, 2.0)),
    (310, (24.2,  8.0, 2.0), (27.5,  7.0, 2.0)),
    (405, (24.2,  0.0, 2.0), (27.5, -1.0, 2.0)),
    (500, (24.2, -8.0, 2.0), (27.5, -9.0, 2.0)),
    (600, (24.2,-16.0, 2.0), (27.5,-17.0, 2.0)),
    (690, (24.2,-23.0, 2.0), (27.5,-24.0, 2.0)),
    (750, (24.2,-28.0, 2.0), (27.5,-29.0, 2.0)),
]

def sample_path(frame, column):
    if frame <= waypoints[0][0]:
        return Vector(waypoints[0][column])
    for i in range(len(waypoints)-1):
        f0, p0, a0 = waypoints[i]
        f1, p1, a1 = waypoints[i+1]
        if f0 <= frame <= f1:
            t = (frame-f0)/(f1-f0)
            v0 = p0 if column == 1 else a0
            v1 = p1 if column == 1 else a1
            return Vector(v0).lerp(Vector(v1), t)
    return Vector(waypoints[-1][column])

def update_camera(scene):
    frame = scene.frame_current
    cam.location = sample_path(frame, 1)
    aim.location = sample_path(frame, 2)

scene.frame_set(2)
update_camera(scene)
if update_camera not in bpy.app.handlers.frame_change_pre:
    bpy.app.handlers.frame_change_pre.append(update_camera)

frames_dir = os.path.join(OUT, "frames", "vervolg-binnen")
os.makedirs(frames_dir, exist_ok=True)
scene.render.filepath = os.path.join(frames_dir, "frame_")
print("STARTING OMMERSCHANS INTERIOR CONTINUATION: frames 2-750, 960x540 working frames, 4 Cycles samples, 25 fps", flush=True)
bpy.ops.render.render(animation=True)

scene.frame_set(195)
update_camera(scene)
scene.render.filepath = os.path.join(OUT, "controlebeeld-bij-deur.png")
bpy.ops.render.render(write_still=True)
print("OMMERSCHANS_INTERIOR_CONTINUATION_READY", OUT, flush=True)
