import bpy, os
from mathutils import Vector
ROOT=os.getcwd()
MODEL=os.path.join(ROOT,"diversen","hoofdgebouw_ommerschans_1895.glb")
OUT=os.path.join(ROOT,"output","poort-proef")
os.makedirs(OUT,exist_ok=True)
bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.gltf(filepath=MODEL)
lines=[]
def log(s): lines.append(str(s))
log("MATERIALS")
for m in bpy.data.materials:
    if not m: continue
    col=tuple(round(float(v),4) for v in m.diffuse_color)
    base=""
    if m.use_nodes and m.node_tree:
        for n in m.node_tree.nodes:
            if n.type=="BSDF_PRINCIPLED":
                base=tuple(round(float(v),4) for v in n.inputs["Base Color"].default_value)
                break
    imgs=[n.image.name for n in m.node_tree.nodes if n.type=="TEX_IMAGE" and n.image] if m.use_nodes and m.node_tree else []
    log(f"MAT {m.name!r} diffuse={col} principled={base} images={imgs}")
log("\nGATE OBJECT")
o=bpy.data.objects.get("Hoofdgebouw_Deuren")
if o:
    log(f"object={o.name} type={o.type} bounds={[(round(v,3)) for v in [o.dimensions.x,o.dimensions.y,o.dimensions.z]]}")
    for i,m in enumerate(o.data.materials): log(f" SLOT {i}: {m.name if m else None}")
    if o.type=="MESH":
        counts={}
        for p in o.data.polygons: counts[p.material_index]=counts.get(p.material_index,0)+1
        log(f" polygon material counts={counts}")
log("\nNEAR GATE OBJECTS (x -6.2..-2.2, y 53.0..55.5, z 1.7..4.5)")
for ob in bpy.data.objects:
    if ob.type!="MESH": continue
    vs=[ob.matrix_world @ Vector(c) for c in ob.bound_box]
    mn=[min(v[k] for v in vs) for k in range(3)]; mx=[max(v[k] for v in vs) for k in range(3)]
    if mx[0]<-6.2 or mn[0]>-2.2 or mx[1]<53.0 or mn[1]>55.5 or mx[2]<1.7 or mn[2]>4.5: continue
    mats=[m.name if m else None for m in ob.data.materials]
    log(f"OBJ {ob.name!r} bounds={tuple(round(x,3) for x in mn)}..{tuple(round(x,3) for x in mx)} mats={mats} faces={len(ob.data.polygons)}")
    if ob.name!="Hoofdgebouw_Deuren":
        selected=[]
        for p in ob.data.polygons:
            c=ob.matrix_world @ p.center
            if -5.8<c.x<-2.5 and 53.5<c.y<55.0 and 1.8<c.z<4.2:
                selected.append((p.index,round(c.x,2),round(c.y,2),round(c.z,2),p.material_index))
        if selected: log("  portal faces="+repr(selected[:120]))
path=os.path.join(OUT,"poort-diagnose.txt")
open(path,"w",encoding="utf-8").write("\n".join(lines))
print("\n".join(lines),flush=True)
