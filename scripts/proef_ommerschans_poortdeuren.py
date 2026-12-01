import bpy, os, math
from mathutils import Vector
ROOT=os.getcwd()
MODEL=os.path.join(ROOT,"diversen","hoofdgebouw_ommerschans_1895.glb")
OUT=os.path.join(ROOT,"output","poort-proef")
os.makedirs(OUT,exist_ok=True)
bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.gltf(filepath=MODEL)
scene=bpy.context.scene
door_obj=bpy.data.objects.get("Hoofdgebouw_Deuren")
if door_obj is None: raise RuntimeError("Hoofdgebouw_Deuren mesh not found")
# These are the 80 inspected polygons forming only the arched main-gate leaf.
remove_ids=set([0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79])
mesh=door_obj.data
bm=None
import bmesh
bm=bmesh.new(); bm.from_mesh(mesh)
faces=[f for f in bm.faces if f.index in remove_ids]
if len(faces)!=80: raise RuntimeError("Expected 80 main-gate polygons, found %d"%len(faces))
bmesh.ops.delete(bm,geom=faces,context="FACES")
bm.to_mesh(mesh); bm.free(); mesh.update()
# Match the existing green-painted timber material.
mat=next((m for m in mesh.materials if m),None)
if mat is None:
    mat=bpy.data.materials.new("Donkergroen geschilderd hout"); mat.diffuse_color=(0.035,0.12,0.075,1)
left=-5.5688; seam=-4.1815; right=-2.7937
bottom=0.035; top=1.985
thick=0.075; y=54.47
def make_leaf(name,hinge_x,side):
    width=abs(seam-hinge_x)-0.025
    pivot=bpy.data.objects.new(name+"_scharnier",None); scene.collection.objects.link(pivot)
    pivot.location=(hinge_x,y,bottom)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0,0,0))
    leaf=bpy.context.object; leaf.name=name
    leaf.dimensions=(width,thick,top-bottom); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    leaf.data.materials.append(mat)
    leaf.parent=pivot
    leaf.location=(side*width/2,0,(top-bottom)/2)
    # Thin dark plank grooves on the outer face, as individual narrow strips.
    groove_mat=bpy.data.materials.new(name+"_naden"); groove_mat.diffuse_color=(0.012,0.045,0.028,1)
    for i in range(1,9):
        xlocal=side*(width/2-width*i/9)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(0,0,0))
        strip=bpy.context.object; strip.name=name+"_planknaad_%02d"%i
        strip.dimensions=(0.012,0.009,top-bottom-0.025); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
        strip.data.materials.append(groove_mat); strip.parent=pivot
        strip.location=(xlocal,thick/2+0.006,(top-bottom)/2)
    # Hinge-side post detail
    hinge_mat=bpy.data.materials.new(name+"_beslag"); hinge_mat.diffuse_color=(0.12,0.13,0.12,1)
    for z in (0.25,1.72):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(0,0,0))
        strap=bpy.context.object; strap.name=name+"_hengsel"
        strap.dimensions=(0.10,0.018,0.035); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
        strap.data.materials.append(hinge_mat); strap.parent=pivot
        strap.location=(0,thick/2+0.012,z)
    pivot.rotation_euler[2]=0
    pivot.keyframe_insert(data_path="rotation_euler",frame=1)
    pivot.rotation_euler[2]=math.radians(82*side)
    pivot.keyframe_insert(data_path="rotation_euler",frame=40)
    return pivot
make_leaf("Linker_houten_poortdeur",left,1)
make_leaf("Rechter_houten_poortdeur",right,-1)
scene.frame_start=1; scene.frame_end=40; scene.render.fps=25
scene.render.engine="BLENDER_EEVEE"
scene.render.resolution_x=1400; scene.render.resolution_y=900; scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"
scene.view_settings.view_transform="Standard"; scene.view_settings.look="Medium High Contrast"
world=scene.world or bpy.data.worlds.new("Poort proef wereld"); scene.world=world; world.use_nodes=True
world.node_tree.nodes["Background"].inputs["Color"].default_value=(0.48,0.52,0.60,1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value=.8
ld=bpy.data.lights.new("Poort proef licht","AREA"); lo=bpy.data.objects.new("Poort proef licht",ld); scene.collection.objects.link(lo)
lo.location=(-3.7,66,8); ld.energy=1800; ld.shape="DISK"; ld.size=12
cd=bpy.data.cameras.new("Poort proef camera"); co=bpy.data.objects.new("Poort proef camera",cd); scene.collection.objects.link(co); scene.camera=co
co.location=(-3.7,68,2.0); target=Vector((-3.7,54.4,1.7)); co.rotation_euler=(target-Vector(co.location)).to_track_quat("-Z","Y").to_euler(); cd.type="ORTHO"; cd.ortho_scale=8.5
for frame,label in ((1,"dicht"),(40,"open")):
    scene.frame_set(frame)
    scene.render.filepath=os.path.join(OUT,"poort-"+label+".png")
    bpy.ops.render.render(write_still=True)
print("GATE_DOOR_PROOF_READY",flush=True)
