"""Run against a fresh, saved project. Changes are confined to the export process."""
import bpy as b
from pathlib import Path
import numpy as np
dst=Path(__file__).resolve().parent.parent/'Shanghai_1935.glb'
s=b.context.scene;s.frame_set(1)
# Use one procedural stone tone on each face, with metre-scale box UVs ready for tiling.
for m in b.data.materials:
    if not m.users:continue
    nt=m.node_tree
    bs=nt.nodes.get('Principled BSDF')
    if bs is None:continue
    for n in list(nt.nodes):
        if n.type not in ('BSDF_PRINCIPLED','OUTPUT_MATERIAL'):nt.nodes.remove(n)
    nt.links.new(bs.outputs[0],nt.nodes.get('Material Output').inputs[0])
    bs.inputs[0].default_value=m.diffuse_color
    if 'Motorman' in m.name:
        bs.inputs['Alpha'].default_value=.26
        m.surface_render_method='BLENDED'
for mesh in b.data.meshes:
    if not mesh.users:continue
    v=np.empty((len(mesh.vertices),3),np.float32)
    mesh.vertices.foreach_get('co',v.ravel())
    norm=np.empty((len(mesh.polygons),3),np.float32)
    mesh.polygons.foreach_get('normal',norm.ravel())
    count=np.empty(len(mesh.polygons),np.int32)
    mesh.polygons.foreach_get('loop_total',count)
    axis=np.repeat(np.argmax(abs(norm),axis=1),count)
    idx=np.empty(len(mesh.loops),np.int32)
    mesh.loops.foreach_get('vertex_index',idx)
    p=v[idx]
    uv=np.stack([np.where(axis==0,p[:,1],p[:,0]),np.where(axis==2,p[:,1],p[:,2])],axis=-1)
    tex=mesh.uv_layers.new(name='Metre projection')
    tex.uv.foreach_set('vector',uv.astype('f').ravel())
    mesh.update()
print('UV projection complete',flush=True)
result=b.ops.export_scene.gltf(filepath=str(dst),export_format='GLB',export_apply=False,export_normals=True,export_animations=False,export_texcoords=True,export_yup=True,export_cameras=False,export_lights=False,export_skins=False,export_morph=False,export_materials='EXPORT')
print(result,dst,dst.stat().st_size,flush=True)
