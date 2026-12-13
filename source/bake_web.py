"""Blender 5.2: blender -b Shanghai_1935.blend -P source/bake_web.py
Render calibrated depth, skyline, shadow and supplementary colour passes for WebGL.
Leaves the original .blend and gallery untouched. RGB images use the project's AgX view.
"""
import bpy
import math
from mathutils import Vector
import numpy as np
from pathlib import Path
import struct
import sys
import tempfile
import zlib

out = Path(__file__).resolve().parents[1] / 'assets' / 'baked'
out.mkdir(exist_ok=True)
sc = bpy.context.scene
sc.frame_set(1)
sc.timeline_markers.clear()
sc.render.use_persistent_data = True
sc.render.resolution_percentage = 100
sc.render.image_settings.color_mode = 'RGB'
sc.render.use_file_extension = True
sc.render.use_border = False
sc.cycles.samples = 18
sc.cycles.adaptive_min_samples = 5
sc.cycles.max_bounces = 4
original_post = sc.compositing_node_group
cameras = sorted([o for o in sc.objects if o.type == 'CAMERA'], key=lambda o: o.name)

def camera(name, pos, target, width=None):
    lens = bpy.data.cameras.new(name)
    lens.clip_start = .1
    lens.clip_end = 2800
    obj = bpy.data.objects.new(name, lens)
    sc.collection.objects.link(obj)
    obj.location = pos
    obj.rotation_euler = (Vector(target) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
    if width:
        lens.type = 'ORTHO'
        lens.ortho_scale = width
    return obj

aerial = camera('06', (215, -185, 76), (15, 0, 16))
aerial.data.lens = 28
cameras.append(aerial)
# Sky faces +Y at the panorama centre. The facade is also used as a reflection probe.
sky = camera('Sky', (0,0,0), (0,1,0))
sky.data.type = 'PANO'
sky.data.panorama_type = 'EQUIRECTANGULAR'
sky.rotation_euler = (math.pi/2, 0, 0)
bank = camera('Embankment', (87, -9, 39), (87, 0, 39), 480)
roofs = camera('Overhead', (87, 12, 200), (87, 12, 0), 480)
roofs.rotation_euler = (0,0,0)
pivot = Vector((80, 0, 30))
sun = camera('Sun', pivot + Vector((.89, -.4, .247)).normalized()*640, pivot, 320)
size = [(2560,1152)] + [(2048,922)]*5

def render(cam, path, dims):
    sc.camera = cam
    sc.render.resolution_x, sc.render.resolution_y = dims
    sc.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)

def color(cam, name, dims):
    sc.render.image_settings.file_format = 'JPEG'
    sc.render.image_settings.quality = 93
    render(cam, out / (name + '.jpg'), dims)

def chunk(key, data):
    return struct.pack('>I', len(data)) + key + data + struct.pack('>I', zlib.crc32(key+data))

def pack_depth(filename, z, ortho):
    # PNG RG bytes, no colour profile. Logarithmic for perspective, linear for the sun.
    # Reserve all-ones for the sky. Sub-filter reduces the size of planar surfaces.
    h,w = z.shape
    if ortho:
        q = np.rint(z*48)
    else:
        q = np.rint(np.log2(np.maximum(z, .25))*2048 + 4096)
    q = np.where(z >= 2790, 65535, np.clip(q, 0, 65534)).astype(np.uint16)
    rows = np.zeros((h, w*3+1), np.uint8)
    rows[:,0] = 1
    rows[:,1::3] = q >> 8
    rows[:,2::3] = q & 255
    rows[:,4:] -= rows[:,1:-3]
    head = struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)
    filename.write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',head)+chunk(b'IDAT',zlib.compress(rows.tobytes(),8))+chunk(b'IEND',b''))

def bake_depth(cam, name, dims):
    with tempfile.TemporaryDirectory() as td:
        path = Path(td) / 'depth.exr'
        render(cam, path, dims)
        img = bpy.data.images.load(str(path))
        data = np.empty(dims[0]*dims[1]*4, dtype=np.float32)
        img.pixels.foreach_get(data)
        bpy.data.images.remove(img)
        z = data.reshape(dims[1],dims[0],4)[::-1,:,0]
        print(name, 'centre', z[dims[1]//2,dims[0]//2], 'nearest', z.min(), flush=True)
        if not (np.isfinite(z).all() and z.min() > 0 and z.min() < 900):
            raise ValueError('Unexpected depth range')
        pack_depth(out / (name+'.png'), z, cam.data.type=='ORTHO')

flags = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
if not flags or {'depth','facade','roofs'}.intersection(flags):
    sc.view_layers[0].use_pass_z = True
    sc.render.image_settings.file_format = 'OPEN_EXR'
    sc.render.image_settings.color_depth = '32'
    sc.cycles.use_denoising = False
    sc.cycles.use_pixel_jitter = False
    sc.cycles.samples = 1
    sc.cycles.max_bounces = 0
    sc.render.film_transparent = True
    tree = bpy.data.node_groups.new('Depth only', 'CompositorNodeTree')
    sc.compositing_node_group = tree
    tree.interface.new_socket(name='Image', in_out='OUTPUT', socket_type='NodeSocketColor')
    layers = tree.nodes.new('CompositorNodeRLayers')
    tree.links.new(layers.outputs['Depth'], tree.nodes.new('NodeGroupOutput').inputs[0])
    if not flags or 'roofs' in flags or 'depth' in flags:
        bake_depth(roofs, 'roof-depth', (4096,1280))
    if not flags or 'depth' in flags:
        for i,cam in enumerate(cameras):
            bake_depth(cam, f'depth-{i+1}', size[i])
        bake_depth(sun, 'sun', (4096,2560))
    hidden = []
    for o in sc.objects:
        if o.type=='MESH' and o.users_collection[0].name[:2] not in {'01','02','03','04','05','06'} and not o.hide_render:
            hidden.append(o)
            o.hide_render = True
    if 'roofs' not in flags:
        bake_depth(bank, 'bank-depth', (4096,768))
    for o in hidden:
        o.hide_render = False
    sc.cycles.use_pixel_jitter = True
    sc.cycles.samples = 18
    sc.cycles.max_bounces = 4
    sc.cycles.use_denoising = True
    sc.compositing_node_group = original_post
    sc.view_layers[0].use_pass_z = False
if not flags or 'roofs' in flags:
    sc.world.mist_settings.start = 600
    color(roofs, 'roof', (4096,1280))
    sc.world.mist_settings.start = 38
if not flags or 'color' in flags:
    color(aerial,'aerial',size[-1])
    # An orthographic view of the bank, without the street furniture in front.
    for o in sc.objects:
        if o.type=='MESH' and o.users_collection[0].name[:2] not in {'01','02','03','04','05','06'}:
            o.hide_render = True
    sc.world.mist_settings.start = 600
    color(bank, 'bank', (6144,1152))
if not flags or 'sky' in flags:
    for o in sc.objects:
        if o.type == 'MESH':
            o.hide_render = True
    sc.render.film_transparent = False
    sc.render.use_compositing = False
    sc.cycles.samples = 1
    sc.cycles.use_denoising = False
    color(sky, 'sky', (3072,1536))
