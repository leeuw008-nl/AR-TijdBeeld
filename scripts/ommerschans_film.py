"""Render two cinematic Full-HD Ommerschans fly-through films."""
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
scene.cycles.samples = 4
scene.cycles.use_denoising = True
scene.render.threads_mode = "FIXED"
scene.render.threads = 2
scene.view_settings.view_transform = "Standard"
scene.view_settings.look = "Medium High Contrast"
scene.view_settings.exposure = 0
scene.view_settings.gamma = 1

world = scene.world or bpy.data.worlds.new("Ommerschans World")
scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes.get("Background")
bg.inputs["Color"].default_value = (0.32, 0.38, 0.48, 1)
bg.inputs["Strength"].default_value = 0.65

sun_data = bpy.data.lights.new("Daylight", type="SUN")
sun = bpy.data.objects.new("Daylight", sun_data)
scene.collection.objects.link(sun)
sun.rotation_euler = (math.radians(25), math.radians(-18), math.radians(-25))
sun_data.energy = 2.0
sun_data.angle = math.radians(12)

cam_data = bpy.data.cameras.new("Ommerschans camera")
cam = bpy.data.objects.new("Ommerschans camera", cam_data)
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

def render_part(name, keys):
    # Independent camera animation for each film part.
    cam.animation_data_clear()
    aim.animation_data_clear()
    for frame, pos, target in keys:
        cam.location = Vector(pos)
        cam.keyframe_insert(data_path="location", frame=frame, group="Camera path")
        aim.location = Vector(target)
        aim.keyframe_insert(data_path="location", frame=frame, group="Camera aim")
    frames_dir = os.path.join(OUT, "frames", name)
    os.makedirs(frames_dir, exist_ok=True)
    scene.frame_start = 1
    scene.frame_end = 750
    scene.frame_set(1)
    scene.render.filepath = os.path.join(frames_dir, "frame_")
    print("STARTING", name, "750 frames at 25 fps")
    bpy.ops.render.render(animation=True)
    print("FRAMES_READY", name, frames_dir)

# Part 1: enter through the main gate, turn right (west) and follow the
# mapped stable wing: stable rooms 4-7 and then the large stable rooms 12-21.
part1 = [
    (1,   (-3.7, 62.0, 2.6), (-3.7, 51.0, 2.2)),
    (110, (-3.7, 49.0, 2.2), (-5.5, 47.0, 2.2)),
    (210, (-10.0, 47.0, 2.2), (-23.0, 47.0, 2.2)),
    (330, (-27.0, 47.0, 2.2), (-34.0, 47.0, 2.2)),
    (460, (-40.0, 34.0, 2.2), (-48.0, 18.0, 2.2)),
    (590, (-48.0, 12.0, 2.2), (-49.0, -2.0, 2.2)),
    (750, (-48.0, -7.0, 2.2), (-39.0, -8.0, 2.2)),
]
render_part("deel1-stallen", part1)

# Part 2: start inside the stables, move out to the open courtyard and make
# a complete, smooth circuit around the central courtyard space.
part2 = [
    (1,   (-48.0, -7.0, 2.2), (-39.0, -8.0, 2.2)),
    (120, (-40.0, -7.0, 2.2), (-27.0, -7.0, 2.2)),
    (230, (-23.0, -5.0, 2.4), (-12.0, 0.0, 2.4)),
    (340, (-16.0, 15.0, 2.4), (-3.0, 22.0, 2.4)),
    (450, (4.0, 23.0, 2.4), (19.0, 15.0, 2.4)),
    (560, (21.0, 5.0, 2.4), (15.0, -12.0, 2.4)),
    (660, (3.0, -20.0, 2.4), (-13.0, -15.0, 2.4)),
    (750, (-20.0, -8.0, 3.2), (0.0, 0.0, 2.5)),
]
render_part("deel2-binnenplein", part2)

# A representative still from the first film is retained for inspection.
scene.frame_set(1)
scene.render.filepath = os.path.join(OUT, "controlebeeld.png")
bpy.ops.render.render(write_still=True)
print("OMMERSCHANS_TWO_PARTS_READY", OUT)
