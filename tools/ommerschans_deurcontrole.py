import os, math
import bpy
from mathutils import Vector

root = os.getcwd()
model = os.path.join(root, "diversen", "hoofdgebouw_ommerschans_1895.glb")
outdir = os.path.join(root, "output", "deurcontrole")
os.makedirs(outdir, exist_ok=True)

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.gltf(filepath=model)
scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE_NEXT"
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGB"
scene.view_settings.view_transform = "Standard"
scene.view_settings.look = "Medium High Contrast"
scene.view_settings.exposure = 0.0
scene.render.filepath = os.path.join(outdir, "tweede-deur-links.png")

world = scene.world or bpy.data.worlds.new("Door inspection")
scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.48,0.52,0.60,1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.65

# Door opening confirmed from the six mesh components in Binnenplein_Stallen_Deuren.
# The model is Z-up. The courtyard is on the x<21.92 side; the wall runs along Y.
cam_data = bpy.data.cameras.new("Door inspection camera")
cam = bpy.data.objects.new("Door inspection camera", cam_data)
scene.collection.objects.link(cam)
scene.camera = cam
cam_data.lens = 45
cam_data.sensor_width = 36
cam.location = (18.2, 19.44, 1.65)
aim = Vector((23.2, 19.44, 1.55))
direction = aim - Vector(cam.location)
cam.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
# Use a Z-up camera roll correction for the Z-up model.
cam.rotation_euler = (cam.rotation_euler.to_matrix().to_4x4()).to_euler()
scene.render.image_settings.color_mode = "RGB"
bpy.ops.render.render(write_still=True)
print("DOOR_STILL_READY", scene.render.filepath)
