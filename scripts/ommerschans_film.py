"""Render a cinematic Full-HD fly-through of the Ommerschans model."""
import bpy, os, math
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
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "FFMPEG"
scene.render.ffmpeg.format = "MPEG4"
scene.render.ffmpeg.codec = "H264"
scene.render.ffmpeg.constant_rate_factor = "HIGH"
scene.render.ffmpeg.ffmpeg_preset = "GOOD"
scene.render.filepath = os.path.join(OUT, "Ommerschans-Full-HD.mp4")
scene.render.image_settings.color_mode = "RGB"
scene.render.film_transparent = False
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = 12
scene.cycles.use_denoising = True
scene.render.threads_mode = "FIXED"
scene.render.threads = max(1, os.cpu_count() or 2)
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

# Broad daylight illumination; a sun light avoids dependence on a GPU/display.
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
aim.empty_display_type = "SPHERE"
aim.empty_display_size = 0.25
track = cam.constraints.new(type="TRACK_TO")
track.target = aim
track.track_axis = "TRACK_NEGATIVE_Z"
track.up_axis = "UP_Y"

# Imported glTF is Z-up in Blender. The main gate/entrance room is centred
# near x=-3.74, y=49.34; the courtyard is around the origin.
camera_keys = [
    (1,   (0.0, 82.0, 2.7), (-2.0, 53.0, 2.4)),       # approach main gate
    (125, (-3.7, 64.0, 2.5), (-3.7, 51.0, 2.4)),     # line up with gate
    (250, (-3.7, 46.0, 2.4), (-3.7, 31.0, 2.4)),     # pass through entrance
    (390, (-3.0, 25.0, 2.4), (-1.0, 7.0, 2.4)),      # interior passage
    (525, (0.0, 8.0, 2.7), (12.0, 0.0, 2.4)),        # emerge in courtyard
    (650, (12.0, 1.0, 3.2), (34.0, 7.0, 2.4)),       # move across courtyard
    (750, (5.0, -9.0, 5.2), (0.0, 0.0, 2.5)),         # final courtyard overview
]
for frame, pos, target in camera_keys:
    cam.location = Vector(pos)
    cam.keyframe_insert(data_path="location", frame=frame, group="Camera path")
    aim.location = Vector(target)
    aim.keyframe_insert(data_path="location", frame=frame, group="Camera aim")
for obj in (cam, aim):
    if obj.animation_data and obj.animation_data.action:
        for fc in obj.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "BEZIER"
                kp.handle_left_type = "AUTO_CLAMPED"
                kp.handle_right_type = "AUTO_CLAMPED"

# Render on CPU; save a compact diagnostic frame before the complete movie.
scene.frame_set(1)
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = os.path.join(OUT, "controlebeeld.png")
bpy.ops.render.render(write_still=True)

scene.render.image_settings.file_format = "FFMPEG"
scene.render.filepath = os.path.join(OUT, "Ommerschans-Full-HD.mp4")
print("STARTING_FULL_HD_RENDER", scene.frame_end, "frames at", scene.render.fps, "fps")
bpy.ops.render.render(animation=True)
movie = scene.render.filepath
if not os.path.isfile(movie) or os.path.getsize(movie) < 100000:
    raise RuntimeError("MP4 ontbreekt of is onverwacht klein")
print("OMMERSCHANS_MP4_READY", movie, os.path.getsize(movie))
