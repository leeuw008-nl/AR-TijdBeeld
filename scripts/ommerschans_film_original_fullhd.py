"""Render a cinematic Full-HD fly-through of the Ommerschans model."""
import sys, os
sys.path.insert(0, "/tmp/blender-site-packages")
import bpy, math
from mathutils import Vector

ROOT = os.getcwd()
MODEL = os.path.join(ROOT, "diversen", "hoofdgebouw_ommerschans_1895.glb")
OUT = os.path.join(ROOT, "output", "ommerschans-film", "original-fullhd")
os.makedirs(OUT, exist_ok=True)

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
if not os.path.isfile(MODEL):
    raise FileNotFoundError(MODEL)
bpy.ops.import_scene.gltf(filepath=MODEL)
scene = bpy.context.scene

# Main gate: preserve the original fixed arched timber and add two outward-opening
# green plank leaves. Geometry/materials and hinge directions match approved proof #9.
import bmesh
from mathutils import Vector
door_obj = bpy.data.objects.get("Hoofdgebouw_Deuren")
if door_obj is None:
    raise RuntimeError("Hoofdgebouw_Deuren mesh not found")
remove_ids = set(range(80))
bm = bmesh.new()
bm.from_mesh(door_obj.data)
selected = [face for face in bm.faces if face.index in remove_ids]
if len(selected) != 80:
    bm.free()
    raise RuntimeError("Expected 80 inspected main-gate polygons, found %d" % len(selected))
cut_geom = set(selected)
for face in selected:
    cut_geom.update(face.edges)
    cut_geom.update(face.verts)
bmesh.ops.bisect_plane(
    bm, geom=list(cut_geom), dist=0.0001,
    plane_co=Vector((0.0, 0.0, 1.985)),
    plane_no=Vector((0.0, 0.0, 1.0)),
    clear_inner=True, clear_outer=False)
bm.to_mesh(door_obj.data)
bm.free()
door_obj.data.update()

green_mat = next((material for material in door_obj.data.materials if material), None)
if green_mat is None:
    raise RuntimeError("Original green gate material not found")
dark_mat = bpy.data.materials.get("Donkere ijzeren deurbanden")
if dark_mat is None:
    dark_mat = bpy.data.materials.new("Donkere ijzeren deurbanden")
    dark_mat.diffuse_color = (0.012, 0.014, 0.012, 1)

gate_left, gate_seam, gate_right = -5.5688, -4.1815, -2.7937
gate_bottom, gate_springline = 0.035, 1.985
gate_thickness, gate_y = 0.075, 54.47

def make_gate_leaf(name, hinge_x, side):
    width = abs(gate_seam - hinge_x) - 0.025
    pivot = bpy.data.objects.new(name + "_scharnier", None)
    scene.collection.objects.link(pivot)
    pivot.location = (hinge_x, gate_y, gate_bottom)
    board_count, gap = 7, 0.008
    board_width = (width - gap * (board_count - 1)) / board_count
    for index in range(board_count):
        x0 = -width / 2 + index * (board_width + gap)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0))
        board = bpy.context.object
        board.name = name + "_verticale_plank_%02d" % (index + 1)
        board.dimensions = (board_width, gate_thickness, gate_springline - gate_bottom)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        board.data.materials.append(green_mat)
        board.parent = pivot
        board.location = (side * width / 2 + x0 + board_width / 2, 0,
                          (gate_springline - gate_bottom) / 2)
    # Black cross-braces are only on the courtyard/interior face.
    for z in (0.48, 1.42):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0))
        brace = bpy.context.object
        brace.name = name + "_binnenzijde_dwarsband"
        brace.dimensions = (width, 0.025, 0.075)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        brace.data.materials.append(dark_mat)
        brace.parent = pivot
        brace.location = (side * width / 2, -gate_thickness / 2 - 0.014, z)
    # Stay shut while the camera approaches; swing outward before it reaches the gate.
    pivot.rotation_euler[2] = 0
    pivot.keyframe_insert(data_path="rotation_euler", frame=120)
    pivot.rotation_euler[2] = math.radians(82 * side)
    pivot.keyframe_insert(data_path="rotation_euler", frame=180)
    return pivot

make_gate_leaf("Linker_houten_poortdeur", gate_left, 1)
make_gate_leaf("Rechter_houten_poortdeur", gate_right, -1)
scene.frame_start = 1
scene.frame_end = 750
scene.render.fps = 25
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGB"
scene.render.film_transparent = False
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = 8
scene.cycles.use_denoising = True
scene.render.threads_mode = "FIXED"
scene.render.threads = 2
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
bg.inputs["Color"].default_value = (0.48, 0.52, 0.60, 1)  # Match video #21 daylight/world color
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
    (125, (-3.7, 64.0, 1.5), (-3.7, 51.0, 1.5)),     # lower to 1.5 m before entering gate
    (250, (-3.7, 46.0, 1.5), (-3.7, 31.0, 1.5)),     # remain at 1.5 m until fully past doors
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
# Render on CPU; save a compact diagnostic frame before the complete movie.
scene.frame_set(1)
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = os.path.join(OUT, "controlebeeld.png")
bpy.ops.render.render(write_still=True)

frames_dir = os.path.join(OUT, "frames")
os.makedirs(frames_dir, exist_ok=True)
scene.render.filepath = os.path.join(frames_dir, "frame_")
print("STARTING_ORIGINAL_FILM_NATIVE_FULL_HD_RENDER", scene.frame_end, "frames at", scene.render.fps, "fps; 1920x1080; Cycles 8 samples; CPU 2 threads", flush=True)
bpy.ops.render.render(animation=True)
print("OMMERSCHANS_ORIGINAL_FULL_HD_FRAMES_READY", frames_dir, flush=True)
