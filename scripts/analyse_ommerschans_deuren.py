import bpy, json, os, math
from mathutils import Vector

ROOT=os.getcwd()
MODEL=os.path.join(ROOT,"diversen","hoofdgebouw_ommerschans_1895.glb")
OUT=os.path.join(ROOT,"output","inspectie_deuren")
os.makedirs(OUT,exist_ok=True)

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.gltf(filepath=MODEL)

result=[]
print("MODEL_DOOR_OBJECT_INSPECTION_START", flush=True)
for obj in bpy.context.scene.objects:
    if obj.type != "MESH" or "deur" not in obj.name.lower():
        continue
    mesh=obj.data
    adjacency=[[] for _ in mesh.vertices]
    for e in mesh.edges:
        a,b=e.vertices
        adjacency[a].append(b)
        adjacency[b].append(a)
    seen=set()
    components=[]
    for start in range(len(mesh.vertices)):
        if start in seen:
            continue
        stack=[start]; seen.add(start); ids=[]
        while stack:
            v=stack.pop(); ids.append(v)
            for n in adjacency[v]:
                if n not in seen:
                    seen.add(n); stack.append(n)
        if len(ids)<4:
            continue
        pts=[obj.matrix_world @ mesh.vertices[i].co for i in ids]
        lo=[min(p[k] for p in pts) for k in range(3)]
        hi=[max(p[k] for p in pts) for k in range(3)]
        dims=[hi[k]-lo[k] for k in range(3)]
        components.append({"vertices":len(ids),
          "min":[round(x,3) for x in lo],
          "max":[round(x,3) for x in hi],
          "dims":[round(x,3) for x in dims],
          "center":[round((lo[k]+hi[k])/2,3) for k in range(3)]})
    components.sort(key=lambda c:(c["center"][0],c["center"][1],c["center"][2]))
    result.append({"object":obj.name,"components":len(components),"parts":components, "object_bounds": {"min":[round(x,3) for x in [min((obj.matrix_world @ v.co)[k] for v in mesh.vertices) for k in range(3)]], "max":[round(x,3) for x in [max((obj.matrix_world @ v.co)[k] for v in mesh.vertices) for k in range(3)]]}})

with open(os.path.join(OUT,"deur_componenten.json"),"w") as f:
    json.dump(result,f,indent=2,ensure_ascii=False)
print("DOOR_COMPONENTS",json.dumps([{ "object":r["object"],"components":r["components"]} for r in result]))


# Render a frontal inspection image of the main gate. Diagnostic only.
scene=bpy.context.scene
scene.render.engine="BLENDER_EEVEE"
scene.render.resolution_x=1400
scene.render.resolution_y=900
scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"
scene.render.film_transparent=False
scene.view_settings.view_transform="Standard"
scene.view_settings.look="Medium High Contrast"
world=scene.world or bpy.data.worlds.new("Inspection World")
scene.world=world
world.use_nodes=True
world.node_tree.nodes["Background"].inputs["Color"].default_value=(0.48,0.52,0.60,1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value=0.8
ld=bpy.data.lights.new("Inspection softbox","AREA")
lo=bpy.data.objects.new("Inspection softbox",ld)
scene.collection.objects.link(lo)
lo.location=(-3.7,66,8)
ld.energy=1800
ld.shape="DISK"
ld.size=12
cd=bpy.data.cameras.new("Gate inspection camera")
co=bpy.data.objects.new("Gate inspection camera",cd)
scene.collection.objects.link(co)
scene.camera=co
co.location=(-3.7,68,2.0)
target=Vector((-3.7,54.4,1.7))
direction=target-Vector(co.location)
co.rotation_euler=direction.to_track_quat("-Z","Y").to_euler()
cd.type="ORTHO"
cd.ortho_scale=8.5
scene.render.filepath=os.path.join(OUT,"hoofdpoort-controlebeeld.png")
bpy.ops.render.render(write_still=True)
print("GATE_INSPECTION_IMAGE_READY",scene.render.filepath,flush=True)
