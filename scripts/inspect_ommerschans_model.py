import bpy, json, os, math
from mathutils import Vector

ROOT=os.getcwd()
MODEL=os.path.join(ROOT,"diversen","hoofdgebouw_ommerschans_1895.glb")
OUT=os.path.join(ROOT,"output","inspectie")
os.makedirs(OUT,exist_ok=True)
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.gltf(filepath=MODEL)
scene=bpy.context.scene
rows=[]
mins=Vector((1e9,1e9,1e9)); maxs=Vector((-1e9,-1e9,-1e9))
for obj in scene.objects:
    if obj.type!="MESH": continue
    corners=[obj.matrix_world @ Vector(c) for c in obj.bound_box]
    lo=Vector((min(v[i] for v in corners) for i in range(3)))
    hi=Vector((max(v[i] for v in corners) for i in range(3)))
    for i in range(3):
        mins[i]=min(mins[i],lo[i]); maxs[i]=max(maxs[i],hi[i])
    rows.append({"name":obj.name,"min":[round(v,3) for v in lo],"max":[round(v,3) for v in hi],
                 "dims":[round(hi[i]-lo[i],3) for i in range(3)],
                 "materials":[m.name for m in obj.data.materials if m]})
rows.sort(key=lambda r:r["name"].lower())
global_dims=[round(maxs[i]-mins[i],3) for i in range(3)]
with open(os.path.join(OUT,"mesh_bounds.json"),"w") as f:
    json.dump({"source_model":"diversen/hoofdgebouw_ommerschans_1895.glb",
               "units":"GLB scene units; verify against source scale",
               "global_min":[round(v,3) for v in mins],
               "global_max":[round(v,3) for v in maxs],
               "global_dimensions_xyz":global_dims,
               "objects":rows},f,indent=2,ensure_ascii=False)

scene.render.engine="BLENDER_EEVEE_NEXT" if hasattr(bpy.types,"BLENDER_EEVEE_NEXT") else "BLENDER_EEVEE"
scene.render.resolution_x=800; scene.render.resolution_y=450; scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"
scene.render.film_transparent=False
scene.view_settings.view_transform="Standard"
scene.view_settings.look="Medium High Contrast"
world=scene.world or bpy.data.worlds.new("Inspect world")
scene.world=world; world.use_nodes=True
world.node_tree.nodes["Background"].inputs["Color"].default_value=(0.45,0.45,0.45,1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value=0.8
sun_data=bpy.data.lights.new("Inspection sun","SUN")
sun=bpy.data.objects.new("Inspection sun",sun_data); scene.collection.objects.link(sun)
sun.rotation_euler=(math.radians(25),math.radians(-18),math.radians(-25)); sun_data.energy=2

# Fit each corner camera to the measured model bounds. The source GLB is
# inspected only; no mesh geometry or source asset is modified.
name=os.environ.get("INSPECT_VIEW","")
directions={
 "hoek_noordwest":(-1,1,0.72),
 "hoek_noordoost":(1,1,0.72),
 "hoek_zuidoost":(1,-1,0.72),
 "hoek_zuidwest":(-1,-1,0.72),
}
if name not in directions:
    raise RuntimeError("INSPECT_VIEW must be one of: "+", ".join(directions))
center=(mins+maxs)*0.5
half_diagonal=((maxs-mins).length)*0.5
direction=Vector(directions[name]).normalized()
data=bpy.data.cameras.new(name); camera=bpy.data.objects.new(name,data)
scene.collection.objects.link(camera)
camera.location=center+direction*max(half_diagonal*4.0,100.0)
camera.rotation_euler=(center-Vector(camera.location)).to_track_quat("-Z","Y").to_euler()
data.type="ORTHO"
data.ortho_scale=max(half_diagonal*2.9,100.0)
scene.camera=camera
scene.render.filepath=os.path.join(OUT,name+".png")
bpy.ops.render.render(write_still=True)
print("MODEL_CORNER_READY",name,len(rows),global_dims)
