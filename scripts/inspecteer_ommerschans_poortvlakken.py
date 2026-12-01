import bpy, os, json
from mathutils import Vector

ROOT=os.getcwd()
MODEL=os.path.join(ROOT,"diversen","hoofdgebouw_ommerschans_1895.glb")
OUT=os.path.join(ROOT,"output","poort-proef")
os.makedirs(OUT,exist_ok=True)
bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.gltf(filepath=MODEL)
scene=bpy.context.scene
report=[]
for obj in scene.objects:
    if obj.type!="MESH" or "Hoofdgebouw_Deuren" not in obj.name:
        continue
    for poly in obj.data.polygons:
        pts=[obj.matrix_world @ obj.data.vertices[i].co for i in poly.vertices]
        center=sum(pts,Vector())/len(pts)
        if -5.7<center.x<-2.6 and 54.2<center.y<54.9 and 0<center.z<3.5:
            report.append({"poly":poly.index,"mat":poly.material_index,"center":[round(v,4) for v in center],"verts":[[round(v,4) for v in p] for p in pts]})
with open(os.path.join(OUT,"poort-vlakken.json"),"w") as f: json.dump(report,f,indent=2)
print("GATE_FACE_REPORT",len(report),flush=True)
# Frontal render matching the previous inspection framing
scene.render.engine="BLENDER_EEVEE"
scene.render.resolution_x=1400; scene.render.resolution_y=900; scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"
scene.view_settings.view_transform="Standard"; scene.view_settings.look="Medium High Contrast"
world=scene.world or bpy.data.worlds.new("Inspection World"); scene.world=world; world.use_nodes=True
world.node_tree.nodes["Background"].inputs["Color"].default_value=(0.48,0.52,0.60,1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value=.8
ld=bpy.data.lights.new("Inspection softbox","AREA"); lo=bpy.data.objects.new("Inspection softbox",ld); scene.collection.objects.link(lo)
lo.location=(-3.7,66,8); ld.energy=1800; ld.shape="DISK"; ld.size=12
cd=bpy.data.cameras.new("Gate inspection camera"); co=bpy.data.objects.new("Gate inspection camera",cd); scene.collection.objects.link(co); scene.camera=co
co.location=(-3.7,68,2.0); target=Vector((-3.7,54.4,1.7)); co.rotation_euler=(target-Vector(co.location)).to_track_quat("-Z","Y").to_euler(); cd.type="ORTHO"; cd.ortho_scale=8.5
scene.render.filepath=os.path.join(OUT,"poort-vlakken-controle.png")
bpy.ops.render.render(write_still=True)
