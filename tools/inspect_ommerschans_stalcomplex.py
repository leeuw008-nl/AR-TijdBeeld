from pathlib import Path
import json
import trimesh

src = Path("historische-bronnen/ommerschans/ommerschans_stalcomplex_vormstudie.glb")
out = Path("proefinspectie")
out.mkdir(exist_ok=True)
scene = trimesh.load(src, force="scene")
rows = []
for name, geom in scene.geometry.items():
    if not hasattr(geom, "vertices") or not len(geom.vertices):
        continue
    b = geom.bounds
    rows.append({
        "name": name,
        "vertices": int(len(geom.vertices)),
        "faces": int(len(geom.faces)),
        "bounds": [[round(float(v), 4) for v in axis] for axis in b],
        "extents": [round(float(v), 4) for v in geom.extents],
        "center": [round(float(v), 4) for v in geom.centroid],
    })
report = {
    "source": str(src),
    "scene_bounds": scene.bounds.tolist(),
    "geometry_count": len(rows),
    "geometries": rows,
}
(out / "geometrie-inventaris.json").write_text(
    json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
)
print(json.dumps({
    "geometry_count": len(rows),
    "scene_bounds": report["scene_bounds"],
}, indent=2))
