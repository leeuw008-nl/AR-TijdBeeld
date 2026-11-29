"""Ommerschans GLB inspection and (later) cinematic camera path renderer.

Run in Blender:
  blender --background --python scripts/ommerschans_film.py -- --inspect

The inspection deliberately precedes animation: the gate and traversable interior
must be located from the actual mesh before a camera path is committed.
"""
import bpy
import json
import math
import os
import sys
from mathutils import Vector

ROOT = os.getcwd()
MODEL = os.path.join(ROOT, "diversen", "hoofdgebouw_ommerschans_1895.glb")
OUT = os.path.join(ROOT, "output", "ommerschans-film")
os.makedirs(OUT, exist_ok=True)

def args_after_double_dash():
    if "--" not in sys.argv:
        return []
    return sys.argv[sys.argv.index("--") + 1:]

def clear_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)

def world_bounds(obj):
    pts = [obj.matrix_world @ Vector(corner) for corner in obj.bound_box]
    return {
        "min": [min(p[i] for p in pts) for i in range(3)],
        "max": [max(p[i] for p in pts) for i in range(3)],
        "center": [sum(p[i] for p in pts) / 8.0 for i in range(3)]
    }

def inspect():
    clear_scene()
    if not os.path.isfile(MODEL):
        raise FileNotFoundError("Expected repository GLB not found: " + MODEL)
    bpy.ops.import_scene.gltf(filepath=MODEL)
    meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    if not meshes:
        raise RuntimeError("GLB imported but no mesh objects were found")

    rows = []
    all_points = []
    for obj in meshes:
        b = world_bounds(obj)
        rows.append({
            "name": obj.name,
            "vertices": len(obj.data.vertices),
            "polygons": len(obj.data.polygons),
            "bounds": b
        })
        all_points.extend([Vector(b["min"]), Vector(b["max"])])

    minimum = [min(p[i] for p in all_points) for i in range(3)]
    maximum = [max(p[i] for p in all_points) for i in range(3)]
    center = [(minimum[i] + maximum[i]) / 2.0 for i in range(3)]
    report = {
        "model": os.path.basename(MODEL),
        "mesh_count": len(meshes),
        "total_vertices": sum(r["vertices"] for r in rows),
        "total_polygons": sum(r["polygons"] for r in rows),
        "bounds": {"min": minimum, "max": maximum, "center": center},
        "objects": rows
    }
    with open(os.path.join(OUT, "modelinspectie.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    # Render a true top-down overview with the complete model in frame.
    bpy.ops.object.camera_add(location=(center[0], maximum[1] + max(maximum[0]-minimum[0], maximum[2]-minimum[2]) * 1.8, center[2]))
    camera = bpy.context.object
    camera.name = "Inspectiecamera_bovenaanzicht"
    camera.rotation_euler = (math.radians(90), 0, 0)
    # Blender camera looks along local -Z; use a top view looking down -Y.
    camera.rotation_euler = (math.radians(90), 0, 0)
    scene = bpy.context.scene
    scene.camera = camera
    scene.render.engine = "BLENDER_EEVEE_NEXT" if hasattr(bpy.types, "BLENDER_EEVEE_NEXT") else "BLENDER_EEVEE"
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.resolution_percentage = 60
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = os.path.join(OUT, "bovenaanzicht.png")
    scene.render.film_transparent = False
    scene.world.color = (0.12, 0.12, 0.12)
    # Aim camera at the geometric center.
    direction = Vector(center) - camera.location
    camera.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = max(maximum[0]-minimum[0], maximum[2]-minimum[2]) * 1.18
    scene.render.image_settings.color_mode = "RGBA"
    bpy.ops.render.render(write_still=True)
    print("MODEL_INSPECTION_REPORT=" + json.dumps({
        "mesh_count": report["mesh_count"],
        "bounds": report["bounds"],
        "report": os.path.join(OUT, "modelinspectie.json"),
        "overview": scene.render.filepath
    }))
    
if __name__ == "__main__":
    args = args_after_double_dash()
    if "--inspect" in args:
        inspect()
    else:
        raise SystemExit("Specify -- --inspect. Camera path rendering is added after mesh inspection.")
