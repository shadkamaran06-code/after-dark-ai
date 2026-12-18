import bpy
import math
import os

# Reset the default scene.
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items.keys() else "BLENDER_EEVEE"

# Materials.
def material(name, color, metallic=0.0, roughness=0.8):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1.0)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    return mat

concrete = material("Cold grey concrete", (0.12, 0.14, 0.16))
floor_mat = material("Damp dark floor", (0.035, 0.045, 0.05), roughness=0.32)
door_mat = material("Old stained wood", (0.12, 0.055, 0.025))
black = material("Shadow figure", (0.003, 0.004, 0.006))
red = material("Distant warning light", (0.65, 0.015, 0.008))

def cube(name, location, scale, mat):
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(mat)
    return obj

# Long, narrow corridor.
cube("Floor", (0, 3, -0.15), (4.4, 28, 0.3), floor_mat)
cube("Ceiling", (0, 3, 3.5), (4.4, 28, 0.25), concrete)
cube("Left wall", (-2.15, 3, 1.65), (0.25, 28, 3.3), concrete)
cube("Right wall", (2.15, 3, 1.65), (0.25, 28, 3.3), concrete)
cube("End wall", (0, 16.9, 1.65), (4.4, 0.3, 3.3), concrete)

# Door and a dark, deliberately simple humanoid silhouette.
cube("Door frame", (0, 16.68, 1.25), (1.45, 0.16, 2.5), door_mat)
cube("Door shadow", (0, 16.57, 1.2), (1.15, 0.08, 2.3), black)
bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=6, radius=0.28, location=(0.45, 15.95, 2.35))
head = bpy.context.object
head.name = "Watcher head"
head.data.materials.append(black)
cube("Watcher body", (0.45, 15.95, 1.45), (0.55, 0.35, 1.45), black)
cube("Watcher left arm", (0.08, 15.95, 1.55), (0.18, 0.32, 1.05), black)
cube("Watcher right arm", (0.82, 15.95, 1.55), (0.18, 0.32, 1.05), black)
cube("Watcher left leg", (0.28, 15.95, 0.55), (0.18, 0.3, 0.85), black)
cube("Watcher right leg", (0.62, 15.95, 0.55), (0.18, 0.3, 0.85), black)

# Ceiling lights and a red warning lamp.
for y in (-5, 1, 7, 13):
    bpy.ops.object.light_add(type="AREA", location=(0, y, 3.15))
    lamp = bpy.context.object
    lamp.data.energy = 85 if y != 13 else 25
    lamp.data.shape = "DISK"
    lamp.data.size = 2.0
    lamp.data.color = (0.55, 0.68, 1.0) if y != 13 else (1.0, 0.03, 0.01)
    lamp.rotation_euler = (0, 0, 0)

bpy.ops.object.light_add(type="POINT", location=(0, 15.5, 2.6))
bpy.context.object.data.energy = 35
bpy.context.object.data.color = (1.0, 0.015, 0.005)

# Camera moves slowly toward the door.
bpy.ops.object.camera_add(location=(0, -8, 1.65))
camera = bpy.context.object
camera.rotation_euler = (math.radians(90), 0, 0)
scene.camera = camera
camera.data.lens = 30
camera.location.y = -8
camera.keyframe_insert(data_path="location", frame=1)
camera.location.y = -5.3
camera.keyframe_insert(data_path="location", frame=96)

# Render settings: deliberately modest for the first cloud test.
scene.frame_start = 1
scene.frame_end = 96
scene.render.fps = 12
scene.render.resolution_x = 360
scene.render.resolution_y = 640
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "FFMPEG"
scene.render.ffmpeg.format = "MPEG4"
scene.render.ffmpeg.codec = "H264"
scene.render.ffmpeg.constant_rate_factor = "MEDIUM"
scene.render.filepath = os.path.abspath("output/after_dark_episode.mp4")
scene.render.image_settings.color_mode = "RGB"
scene.render.film_transparent = False
scene.world.color = (0.008, 0.008, 0.012)
scene.view_settings.view_transform = "Standard"

# Keep the animation smooth and the scene dark.
for obj in scene.objects:
    if obj.type == "LIGHT":
        obj.data.use_shadow = True

scene.frame_set(1)
bpy.ops.render.render(animation=True)
