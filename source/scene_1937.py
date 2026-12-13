"""Blender 5.2 | load Shanghai_1935.blend and run this script, saving a new film."""
from pathlib import Path
import json, math, sys
import bpy as b
from mathutils import Vector
from math import exp, sin, cos, pi
ROOT=Path(__file__).resolve().parents[1]
if Path(b.data.filepath).name!='Shanghai_1935.blend':
    raise RuntimeError('Use the original Shanghai_1935.blend as the input')
exec(compile((ROOT/'source'/'air_1937.py').read_text('utf8'),'air_1937.py','exec'))
seq=json.loads((ASSETS/'sequence.json').read_text('utf8'))
fps=24
sc.frame_start=1;sc.frame_end=fps*seq['duration']
sc.render.fps=fps
sc.render.resolution_x=2560;sc.render.resolution_y=1440
sc.render.resolution_percentage=100
sc.name='淞沪会战 · 1937 | Historical impression'
sc.render.filepath='//previews/Shanghai_1937_'
sc.render.image_settings.file_format='PNG'
sc.cycles.samples=32
sc.cycles.max_bounces=4
sc.cycles.volume_bounces=0
sc.cycles.volume_step_rate=1.3
sc.cycles.use_denoising=True
sc.view_settings.exposure=-.50
# Volumes must attenuate the sky too. The clear-weather composite treats
# transparent pixels as unobstructed environment, so keep the sky in Combined.
sc.render.film_transparent=False
tree=sc.compositing_node_group
layers=next(n for n in tree.nodes if n.bl_idname=='CompositorNodeRLayers')
bloom=next(n for n in tree.nodes if n.bl_idname=='CompositorNodeGlare')
tree.links.new(layers.outputs['Image'],bloom.inputs[0])
bloom.inputs['Strength'].default_value=.32
next(n for n in sc.world.node_tree.nodes if n.type=='BACKGROUND').inputs[1].default_value=.27
for lamp in sc.objects:
    if lamp.type=='LIGHT' and lamp.data.type=='SUN':
        lamp.data.energy=3.35;lamp.data.color=(1,.72,.54)
sc.timeline_markers.clear()
cams=collection('37   /   镜头  ·  Sequence')
for name,number,lift,frame in [('江上机群',1,.103,1),('沿江烽烟',3,.09,217),('钟楼上空',4,.044,433),('俯瞰外滩',3,.06,649)]:
    old=next(o for o in sc.objects if o.type=='CAMERA' and o.name.startswith('%02d'%number))
    cam=old.copy();cam.data=old.data.copy();cams.objects.link(cam)
    cam.name='1937   /   '+name
    cam.data.shift_y=lift
    if frame==649:
        cam.location=(215,-185,76);cam.data.lens=28
        cam.rotation_euler=(Vector((15,0,16))-cam.location).to_track_quat('-Z','Y').to_euler()
    marker=sc.timeline_markers.new(name,frame=frame);marker.camera=cam
    if frame==1:sc.camera=cam

def insert(obj,key,f):
    obj.keyframe_insert(data_path=key,frame=f)

def smooth(x):return x*x*(3.-2.*x)

# Separate linked instances outside the editing range allow continuous crossings.
for j,(x,y,z,s,phase,tilt,bank) in enumerate(seq['air']):
    for side in [-36,0,36]:
        if side-phase>=23 or side+36-phase<=-23:continue
        o=prop.copy();air.objects.link(o)
        o.name='飞越   /   %02d  ·  %+d'%(j+1,side)
        for f in range(1,sc.frame_end+2,12):
            t=(f-1)/fps-phase+side
            o.location=(x-16*t*cos(tilt),-z-16*t*sin(tilt),y+1.6*sin(.72*t+x))
            o.rotation_euler=(bank+.075*sin(.63*t+y),-.016*sin(t+x),pi+tilt)
            fade=smooth(min(1.,max(0.,(23-abs(t))/6)))
            o.scale=(s*max(fade,.00001),)*3
            for key in ['location','rotation_euler','scale']:insert(o,key,f)
b.data.objects.remove(prop,do_unlink=True)

# The offline project uses shaded procedural volumes. The lightweight web
# version shares the sequence but integrates its own precalculated cloud atlas.
fx=collection('37   /   江岸烟云  ·  Animated volumes')
def plume(j,x,y,z,s,delay):
    mat=b.data.materials.new('烟云  ·  %02d'%j)
    tree=mat.node_tree;tree.nodes.clear()
    def node(name,dx,dy):
        n=tree.nodes.new('ShaderNode'+name);n.location=(dx*190,dy*205)
        return n
    def put(n,i,value):
        if isinstance(value,b.types.NodeSocket):
            tree.links.new(value,n.inputs[i])
        else:n.inputs[i].default_value=value
    def arithmetic(kind,a,c,col,row):
        n=node('Math',col,row);n.operation=kind
        put(n,0,a);put(n,1,c)
        return n.outputs[0]
    def vector(kind,a,c,col,row):
        n=node('VectorMath',col,row);n.operation=kind
        put(n,0,a);put(n,1,c)
        return n.outputs[0]
    uv=node('TexCoord',-14,0).outputs['Generated']
    sep=node('SeparateXYZ',-13,2);put(sep,0,uv)
    h=sep.outputs[2]
    h2=arithmetic('MULTIPLY',h,h,-12,3)
    drift=arithmetic('MULTIPLY_ADD',h2,.38,-11,3)
    ctr=node('CombineXYZ',-9,3)
    put(ctr,0,arithmetic('ADD',drift,.235,-10,3));put(ctr,1,.5);put(ctr,2,h)
    rel=vector('SUBTRACT',uv,ctr.outputs[0],-8,3)
    radial=node('VectorMath',-7,3);radial.operation='LENGTH';put(radial,0,rel)
    width=arithmetic('ADD',arithmetic('MULTIPLY',h,.21,-8,2),.096,-7,2)
    radius=arithmetic('SUBTRACT',width,radial.outputs[1],-6,3)
    tc=vector('MULTIPLY',uv,(2.1,2.1,3.7),-12,-1)
    offset=node('CombineXYZ',-12,-3)
    put(offset,0,j*.42)
    # Exact loop at the first frame, with a slow rolling, rising texture.
    for f in range(1,866,24):
        a=(f-1)*2*pi/864
        for i,val in [(1,.53*cos(a)),(2,-.53*sin(a))]:
            offset.inputs[i].default_value=val
            insert(offset.inputs[i],'default_value',f)
    pos=vector('ADD',tc,offset.outputs[0],-11,-1)
    noise=node('TexNoise',-10,-1);put(noise,0,pos)
    for k,v in [('Scale',2.1),('Detail',6.),('Roughness',.67),('Distortion',.45)]:put(noise,k,v)
    grain=arithmetic('SUBTRACT',noise.outputs[0],.50,-9,-1)
    grain=arithmetic('MULTIPLY',grain,.63,-8,-1)
    core=arithmetic('ADD',radius,grain,-5,2)
    core=arithmetic('MAXIMUM',core,0.,-4,2)
    taper=arithmetic('SUBTRACT',1.,h,-6,0)
    taper=arithmetic('MULTIPLY',taper,taper,-5,0)
    rho=arithmetic('MULTIPLY',core,taper,-3,2)
    density=arithmetic('MULTIPLY',rho,1.72/s,-2,2)
    hot=arithmetic('SUBTRACT',.16,h,-5,-2)
    hot=arithmetic('ADD',hot,arithmetic('MULTIPLY',grain,.77,-6,-3),-4,-2)
    hot=arithmetic('MAXIMUM',hot,0.,-3,-2)
    emiss=arithmetic('MULTIPLY',hot,rho,-2,-2)
    energy=node('Math',-1,-1);energy.operation='MULTIPLY';put(energy,0,emiss)
    vol=node('VolumePrincipled',1,1)
    put(vol,'Density',density);put(vol,'Color',(.165,.159,.153,1))
    put(vol,'Anisotropy',.11)
    put(vol,'Emission Color',(1,.19,.018,1))
    put(vol,'Emission Strength',energy.outputs[0])
    out=node('OutputMaterial',3,1);put(out,'Volume',vol.outputs[0])
    b.ops.mesh.primitive_cube_add(size=1,location=(x+34*s,-z,y+72*s))
    cloud=b.context.object
    for c in list(cloud.users_collection):c.objects.unlink(cloud)
    fx.objects.link(cloud)
    cloud.name='烟柱   /  %02d'%j
    cloud.scale=(128*s,128*s,164*s)
    cloud.data.materials.append(mat)
    cloud.display_type='WIRE'
    light=b.data.lights.new('火光  ·  %02d'%j,'POINT')
    light.color=(1,.19,.036);light.shadow_soft_size=7*s
    obj=b.data.objects.new('余焰   /   %02d'%j,light);fx.objects.link(obj)
    obj.location=(x,-z-5,y+9*s)
    for f in range(1,866,4):
        t=(f-1)/fps;age=(36+t-delay)%36
        pulse=(1.-exp(-age*5))*exp(-age*1.34)
        strength=.64+.078*sin(t*2*pi+j)+.034*sin(8*t*pi+j*.31)+5*pulse
        light.energy=31000*s*s*strength
        insert(light,'energy',f)
        energy.inputs[1].default_value=88*strength/s
        insert(energy.inputs[1],'default_value',f)
for j,site in enumerate(seq['fires']):plume(j+1,*site)
b.ops.object.select_all(action='DESELECT')
sc.frame_set(1)
sc.camera=sc.timeline_markers[0].camera
sc['展览说明']='1937年淞沪会战期间上海空袭的历史情境演绎。火点与机群为艺术安排。'
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(ROOT/'Shanghai_1937.blend'),compress=True)
print('SAVED',sc.name,len(sc.objects),sc.frame_end,flush=True)
