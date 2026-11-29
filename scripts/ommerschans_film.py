"""Headless geometry inspection of the Ommerschans GLB.

The inspection is intentionally CPU-only: it records mesh bounds and names
without invoking Blender's OpenGL renderer. Camera-path rendering is a later step.
"""
import bpy
import json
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
    bpy.context.view_layer.update()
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
    target = os.path.join(OUT, "modelinspectie.json")
    with open(target, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print("MODEL_INSPECTION_REPORT=" + json.dumps({
        "mesh_count": report["mesh_count"],
        "total_vertices": report["total_vertices"],
        "total_polygons": report["total_polygons"],
        "bounds": report["bounds"],
        "report": target
    }))

if __name__ == "__main__":
    if "--inspect" in args_after_double_dash():
        inspect()
    else:
        raise SystemExit("Specify -- --inspect.")
