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
with open(os.path.join(OUT,"mesh_bounds.json"),"w") as f:
    json.dump({"global_min":list(mins),"global_max":list(maxs),"objects":rows},f,indent=2,ensure_ascii=False)
# Top-down overview of the courtyard building, Blender Z-up.
center=(mins+maxs)/2
cam_data=bpy.data.cameras.new("Inspection top camera")
cam=bpy.data.objects.new("Inspection top camera",cam_data)
scene.collection.objects.link(cam)
cam.location=(center.x,center.y,maxs.z+100)
cam.rotation_euler=(0,0,0)
# camera local -Z points down, local Y points up
cam.rotation_euler=(0,0,0)
cam_data.type="ORTHO"
cam_data.ortho_scale=max(maxs.x-mins.x,maxs.y-mins.y)*1.12
scene.camera=cam
scene.render.engine="BLENDER_EEVEE_NEXT" if hasattr(bpy.types,"BLENDER_EEVEE_NEXT") else "BLENDER_EEVEE"
scene.render.resolution_x=1800; scene.render.resolution_y=1800; scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"
scene.render.filepath=os.path.join(OUT,"bovenaanzicht.png")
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
bpy.ops.render.render(write_still=True)
print("MODEL_INSPECTION_READY",len(rows),list(mins),list(maxs))

# Trigger inspection after installing Blender's NumPy dependency.
