"""The Bund | first light, c.1935. Blender 5.2. Distances in metres."""
import bpy as b, numpy as np, math, os, sys, random, time
from math import pi,tau,sin,cos,sqrt,atan2,radians,exp
from pathlib import Path
from mathutils import Vector, Euler, Matrix
from contextlib import contextmanager
ROOT=Path(__file__).resolve().parent.parent
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
t0=time.time()
def report(*args): print('BUND',round(time.time()-t0,2),*args,flush=True)
def include(name): exec(compile((ROOT/'source'/name).read_text('utf-8-sig'),name,'exec'),globals())
b.ops.wm.read_factory_settings(use_empty=True)
sc=b.context.scene
sc.name='江海晨光   •   The Bund   /   1935'
sc.unit_settings.system='METRIC'
sc.render.engine='CYCLES'
sc.render.resolution_x=3840
sc.render.resolution_y=1728
sc.render.resolution_percentage=100
sc.render.image_settings.file_format='PNG'
sc.render.image_settings.color_mode='RGB'
sc.render.image_settings.color_depth='8'
sc.render.filepath='//previews/Bund_'
sc.render.film_transparent=False
sc.view_settings.view_transform='AgX'
sc.view_settings.look='AgX - Medium High Contrast'
sc.view_settings.exposure=0.0
sc.cycles.samples=96
sc.cycles.max_bounces=4
sc.cycles.diffuse_bounces=2
sc.cycles.glossy_bounces=3
sc.cycles.use_denoising=True
sc.cycles.preview_samples=12
sc.cycles.use_preview_denoising=True
sc.cycles.sample_clamp_indirect=4
sc.cycles.caustics_reflective=False
sc.cycles.caustics_refractive=False
sc.cycles.filter_width=1.25
sc.cycles.adaptive_threshold=.025
sc.cycles.use_auto_tile=False
sc.cycles.denoising_use_gpu=False
random.seed(1935)
U=random.uniform
pick=random.choice
def seq(n,step,mid=0): return [mid+(j-(n-1)*.5)*step for j in range(n)]
def rgba(h):
    if type(h)!=str:return h
    return tuple((int(h[j:j+2],16)/255)**2.2 for j in (0,2,4))+(1.,)
def new(t,typ,x,y,**kw):
    n=t.nodes.new(typ);n.location=(x,y)
    for k,v in kw.items():setattr(n,k,v)
    return n
def link(t,out,n,i):t.links.new(out,n.inputs[i])
def ramp(t,out,x,y,colors):
    r=new(t,'ShaderNodeValToRGB',x,y)
    for i,(f,c) in enumerate(colors):
        e=r.color_ramp.elements[i] if i<2 else r.color_ramp.elements.new(f)
        e.position=f;e.color=rgba(c)
    link(t,out,r,0);return r.outputs[0]
def noise(t,src,x,y,scale=1,detail=3,rough=.63,distort=0):
    n=new(t,'ShaderNodeTexNoise',x,y)
    for key,v in zip(['Scale','Detail','Roughness','Distortion'],[scale,detail,rough,distort]):n.inputs[key].default_value=v
    link(t,src,n,0);return n.outputs[0]
def vscale(t,src,x,y,fac):
    n=new(t,'ShaderNodeVectorMath',x,y,operation='MULTIPLY')
    link(t,src,n,0);n.inputs[1].default_value=fac;return n.outputs[0]
def mix(t,a,c,x,y,blend='MULTIPLY',f=1.0):
    m=new(t,'ShaderNodeMixRGB',x,y,blend_type=blend)
    for i,val in enumerate((f,a,c)):
        if isinstance(val,b.types.NodeSocket):link(t,val,m,i)
        else:m.inputs[i].default_value=rgba(val)
    return m.outputs[0]
def bump(t,src,bs,dist=.012,strength=.4,under=None,x=0,y=-250):
    n=new(t,'ShaderNodeBump',x,y);n.inputs['Strength'].default_value=strength;n.inputs['Distance'].default_value=dist
    link(t,src,n,'Height')
    if under:link(t,under,n,'Normal')
    link(t,n.outputs[0],bs,'Normal');return n.outputs[0]
def shader(name,c,r=.62,m=0,emit=None,kind='',dark=None):
    a=b.data.materials.new(name)
    a.diffuse_color=rgba(c);a.metallic=m;a.roughness=r
    t=a.node_tree;bs=t.nodes.get('Principled BSDF');bs.location=(300,400);t.nodes.get('Material Output').location=(650,400)
    for key,val in zip(['Base Color','Roughness','Metallic'],[rgba(c),r,m]):bs.inputs[key].default_value=val
    if emit:
        bs.inputs['Emission Color'].default_value=rgba(emit[0]);bs.inputs['Emission Strength'].default_value=emit[1]
        a.cycles.emission_sampling='NONE'
    if kind:
        p=new(t,'ShaderNodeNewGeometry',-1700,0).outputs['Position']
        v=vscale(t,p,-1450,60,{'wood':(.7,7,9),'water':(.69,2.6,1),'road':(.55,1,1),'glass':(2,2,.38)}.get(kind,(1.9,1.9,.35)))
        fac=noise(t,v,-1220,0, .58 if kind!='water' else 1.25,5,.66,.18)
        grain=noise(t,p,-1020,-440,48 if kind!='water' else 7,3)
        base=ramp(t,fac,-895,0,[(.26,dark or '413930'),(.65,c)])
        if kind in ['brick','block','quay','slab']:
            sep=new(t,'ShaderNodeSeparateXYZ',-1450,560);link(t,p,sep,0)
            ad=new(t,'ShaderNodeMath',-1230,630,operation='ADD')
            link(t,sep.outputs[0],ad,0);link(t,sep.outputs[1],ad,1)
            co=new(t,'ShaderNodeCombineXYZ',-1020,680)
            link(t,ad.outputs[0],co,0);link(t,sep.outputs[2],co,1)
            br=new(t,'ShaderNodeTexBrick',-790,780)
            link(t,p if kind=='slab' else co.outputs[0],br,0)
            w,h,g={'brick':(.29,.088,.005),'block':(1.21,.56,.008),'quay':(1,.42,.016),'slab':(1.04,.65,.009)}[kind]
            for k,d in zip(['Scale','Brick Width','Row Height','Mortar Size','Mortar Smooth','Color1','Color2','Mortar'],[1,w,h,g,.06,rgba('fdfcf8'),rgba('bcb7b1'),rgba('615c58' if kind!='brick' else 'b29e84')]):br.inputs[k].default_value=d
            base=mix(t,base,br.outputs[0],-390,520)
            n=bump(t,grain,bs,.014,.50,x=-530)
            bump(t,br.outputs[0],bs,.025,.55,n)
        elif kind=='water':
            big=noise(t,v,-900,-840,.32,3,.62,.6)
            n=bump(t,big,bs,.28,.54,x=-560,y=-710)
            n=bump(t,fac,bs,.113,.55,n,-330,-410)
            bump(t,grain,bs,.009,.38,n)
            bs.inputs['IOR'].default_value=1.34
        elif kind=='road':
            pools=noise(t,v,-1030,600,.4,5,.64,.27)
            base=mix(t,base,'332f29',-180,300,f=ramp(t,pools,-730,530,[(.42,'bdbdbd'),(.58,'292929')]))
            link(t,ramp(t,pools,-380,650,[(.425,'4a4a4a'),(.54,'cacaca')]),bs,'Roughness')
            n=bump(t,fac,bs,.035,.45,x=-460)
            bump(t,grain,bs,.011,.6,n)
        elif kind=='glass':bump(t,fac,bs,.012,.28)
        elif kind=='wood':bump(t,fac,bs,.014,.58)
        else:
            n=bump(t,fac,bs,.022,.35,x=-440)
            bump(t,grain,bs,.012,.4,n)
        link(t,base,bs,0)
    return a
lim=shader('Portland • 石灰岩','dfd4bd',kind='block',dark='968573')
stone=shader('Jinshan • 黄灰石','c7bca9',kind='block',dark='85796a')
cut=shader('Ashlar • 粗面花岗岩','a39886',kind='block',dark='615d56')
plain=shader('Cornice • 象牙石','e0d7c2',kind='rock',dark='b4a48d')
cement=shader('Spandrels • 水刷石','aa9f8d',kind='rock',dark='6d645a')
brick=shader('Vermilion • 清水红砖','af6143',kind='brick',dark='64372e')
buff=shader('Umber • 褐砖','937158',kind='brick',dark='483931')
slate=shader('Welsh slate • 瓦','565355',kind='rock',dark='272630')
roof=shader('Marseille • 红瓦','9c4c32',kind='rock',dark='59352b')
jade=shader('Verdigris • 铜绿','568e7d',.49,.48,kind='rock',dark='193932')
bronze=shader('Weathered bronze • 古铜','604d39',.37,.7,kind='rock',dark='302821')
brass=shader('Brass • 黄铜','da9b4b',.27,.78)
gold=shader('Gilt • 鎏金','eab564',.26,.61,('ffb44c',.2))
iron=shader('Cast iron • 铸铁','30312d',.39,.75)
steel=shader('Steel • 钢','9d9f98',.28,.84)
black=shader('Recess • 阴影','100f12',.83)
frame=shader('Painted teak • 窗框','42372c',.46,.17)
glass=[shader('Glazing %02d • 浮法玻璃'%j,c,.13,.5,kind='glass',dark='141923') for j,c in enumerate(['41525c','303e41','262831','584939','647073'])]
lit=[shader('Interior %02d • 窗灯'%j,'955732',.24,.27,(c,v)) for j,(c,v) in enumerate([('ffad54',.65),('ffbd71',2.2),('ff9a3a',3.6),('ffda9a',.3)])]
lamp=shader('Tungsten • 钨丝灯','fff3c3',.22,.08,('ffb44a',11))
dial=shader('Opal • 乳白钟面','e7d1a1',.36,.1,('ffcc79',1.4))
road=shader('Rain • 潮湿路面','605958',.4,.12,kind='road',dark='22222a')
quay=shader('Retaining wall • 水渍','716b58',.83,kind='quay',dark='2f322a')
pave=shader('Flagstone • 铺地','ae9980',.52,kind='slab',dark='64605b')
water=shader('Huangpu • 黄浦江','343f41',.115,.24,kind='water',dark='1c282b')
wood=shader('Oak • 旧木','955831',kind='wood',dark='352419')
teak=shader('Teak • 柚木','c4844c',kind='wood',dark='61331d')
tar=shader('Pitch • 沥青木','42312a',kind='wood',dark='151410')
rope=shader('Hemp • 麻索','867051',.84)
red=shader('Vermilion • 朱漆','a62719',.38,.13)
cream=shader('Enamel • 奶油漆','ebd2a0',.32,.14)
green=shader('Shanghai green • 墨绿','15413b',.29,.39)
burg=shader('Oxblood • 枣红','6f1c18',.28,.42)
navy=shader('Prussian blue • 宝蓝','192f43',.31,.23)
fontcache={}
collections={}
def group(name):
    global coll
    if name not in collections:
        c=b.data.collections.new(name);sc.collection.children.link(c);collections[name]=c
    coll=collections[name]
# Orthogonal planar frames. Facades face -Y, north is +X.
T=(0,0,0,1,0)
@contextmanager
def at(x=0,y=0,z=0,a=0):
    global T
    old=T
    tx,ty,tz,c,s=T
    T=(tx+x*c-y*s,ty+x*s+y*c,tz+z,c*cos(a)-s*sin(a),s*cos(a)+c*sin(a))
    try:yield
    finally:T=old
def xyz(x,y,z):
    tx,ty,tz,c,s=T
    return (tx+c*x-s*y,ty+s*x+c*y,z+tz)
def reset():
    global V,F,I,S,M
    V=[];F=[];I=[];S=[];M={}
reset()
def add(verts,faces,mat,smooth=False):
    j=len(V);i=M.setdefault(mat,len(M));n=len(F)
    tx,ty,tz,c,s=T
    V.extend((tx+c*x-s*y,ty+s*x+c*y,z+tz) for x,y,z in verts)
    F.extend(tuple(j+k for k in f) for f in faces)
    I.extend([i]*(len(F)-n))
    if smooth:S.extend(range(n,len(F)))
def flush(name,bevel=0,origin=None):
    if not V:return None
    mesh=b.data.meshes.new(name)
    mesh.from_pydata(V,[],F)
    for mat in M:mesh.materials.append(mat)
    mesh.polygons.foreach_set('material_index',np.array(I,dtype=np.int32))
    if S:
        sm=np.zeros(len(F),bool);sm[S]=True;mesh.polygons.foreach_set('use_smooth',sm)
    if origin==None:origin=tuple((a+d)*.5 for a,d in zip(np.min(V,axis=0),np.max(V,axis=0)))
    mesh.transform(Matrix.Translation(-Vector(origin)));mesh.update()
    obj=b.data.objects.new(name,mesh);coll.objects.link(obj);obj.location=origin
    if bevel:
        m=obj.modifiers.new('Catchlight • 棱边倒角','BEVEL');m.width=bevel;m.segments=2;m.limit_method='ANGLE';m.angle_limit=.6;m.harden_normals=True
        m=obj.modifiers.new('Weighted faces','WEIGHTED_NORMAL');m.keep_sharp=True
    reset()
    return obj
def copy(obj,x,y,z=0,rot=0,scale=1):
    o=obj.copy();coll.objects.link(o);o.location=xyz(x,y,z);o.rotation_euler.z=rot+atan2(T[4],T[3])
    o.scale=(scale,)*3 if isinstance(scale,(int,float)) else scale
    return o
boxfaces=((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))
quad=((-1,-1),(1,-1),(1,1),(-1,1))
def box(x,y,z,w,d,h,mat):
    add(((x+i*w*.5,y+j*d*.5,z+k*h*.5) for k in (-1,1) for i,j in quad),boxfaces,mat)
def prism(poly,y,depth,mat):
    # CCW, XZ
    n=len(poly)
    add([(x,u,z) for u in (y-depth*.5,y+depth*.5) for x,z in poly],[tuple(range(n)),tuple(reversed(range(n,2*n)))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],mat)
def rings(loft,mat,smooth=False,caps=True):
    n=len(loft[0]);l=(len(loft)-1)*n
    faces=[(j+i,j+(i+1)%n,j+(i+1)%n+n,j+i+n) for j in range(0,l,n) for i in range(n)]
    if caps:faces.extend([tuple(reversed(range(n))),tuple(range(l,l+n))])
    add([p for row in loft for p in row],faces,mat,smooth)
def hip(x,y,z,w,d,h,m,top=.05,ty=None):
    rings([[(x+i*dx*.5,y+j*dy*.5,f) for i,j in quad] for dx,dy,f in [(w,d,z),(top,ty or top,z+h)]],m)
def turned(x,y,profile,m,n=24,flutes=0,smooth=True):
    coords=[(cos(tau*i/n),sin(tau*i/n),1-.035*(1+cos(tau*i*flutes/n)) if flutes else 1) for i in range(n)]
    rings([[(x+r*c*f,y+r*s*f,z) for c,s,f in coords] for z,r in profile],m,smooth)
def cyl(x,y,z,r,h,m,n=16,rt=None):
    turned(x,y,[(z-h/2,r),(z+h/2,rt if rt!=None else r)],m,n,smooth=n>7)
def ball(x,y,z,rx,ry,rz,m,n=12,l=7):
    rings([[(x+rx*cos(a)*cos(i*tau/n),y+ry*cos(a)*sin(i*tau/n),z+rz*sin(a)) for i in range(n)] for a in seq(l+1,3.14/l)],m,True)
def bar(a,d,r,m,n=8,r2=None):
    a=Vector(a);d=Vector(d);vec=d-a
    if vec.length<.00001:return
    u=vec.orthogonal().normalized();v=vec.cross(u).normalized()
    L=[u*cos(i*tau/n)+v*sin(i*tau/n) for i in range(n)]
    rings([[p+s*f for f in L] for p,s in [(a,r),(d,r2 if r2!=None else r)]],m,n>=8)
def line(points,r,m,n=7):
    for a,d in zip(points,points[1:]):bar(a,d,r,m,n)
def disk(x,y,z,r,d,m,n=32):bar((x,y-d/2,z),(x,y+d/2,z),r,m,n)
def arc(x,y,z,ri,ro,dep,m,a=0,end=pi,n=24):
    rings([[(x+cos(t)*r,y+j*dep/2,z+sin(t)*r) for r,j in ((ri,-1),(ro,-1),(ro,1),(ri,1))] for t in np.linspace(a,end,n+1)],m,False,end-a<tau-.0001)
def text3(word,x,y,z,w,h,m,font='timesbd.ttf',extr=.012):
    if font not in fontcache:
        fn=Path('C:/Windows/Fonts')/font
        fontcache[font]=b.data.fonts.load(str(fn)) if fn.exists() else b.data.fonts[0]
    cu=b.data.curves.new(word,'FONT');cu.font=fontcache[font]
    cu.body=word;cu.align_x='CENTER';cu.align_y='CENTER';cu.size=1;cu.resolution_u=4;cu.extrude=extr
    cu.materials.append(m)
    ob=b.data.objects.new(word,cu);coll.objects.link(ob)
    ob.location=xyz(x,y,z);ob.rotation_euler=(pi/2,0,atan2(T[4],T[3]))
    fontlist.append((ob,w,h))
fontlist=[]
def finishtext():
    b.context.view_layer.update()
    for ob,w,h in fontlist:
        x,_,z=ob.dimensions
        bbox=ob.bound_box
        width=bbox[4][0]-bbox[0][0];height=bbox[2][1]-bbox[0][1]
        if width>0 and height>0:ob.scale=(w/width,h/height,min(h*2,2))
        old=ob.data
        mesh=b.data.meshes.new_from_object(ob)
        newobj=b.data.objects.new(ob.name,mesh);ob.users_collection[0].objects.link(newobj)
        newobj.location=ob.location;newobj.rotation_euler=ob.rotation_euler;newobj.scale=ob.scale
        b.data.objects.remove(ob,do_unlink=True);b.data.curves.remove(old)
def build():
    report('start')
    for script in ['landmarks.py','city.py','waterfront.py','street.py','traffic.py','cinema.py']:
        if (ROOT/'source'/script).exists():
            include(script);report(script)
    finishtext()
    for f in list(b.data.fonts):
        if not any(o.type=='FONT' for o in sc.objects):b.data.fonts.remove(f,do_unlink=True)
    notes=b.data.texts.new('00  ·  阅读我   /   CAMERAS')
    notes.write("""上海外灘    |    THE BUND     •     c. 1935   
江海晨光    /    06:20

时间轴 1–5 为独立静帧摄影机。左右方向键切换视角，F12 渲染当前机位。
01   江景全貌  |  02   電車  |  03   北望  |  04   海關鐘樓  |  05   華懋飯店
Five stills. Change frame to switch camera. Use F12 for the final composite.
The sky is restored by the compositor. Raw Cycles output has a transparent sky.

米制。+X 朝北，+Y 向内陆，路面约在 Z = 0。主建筑按分件组织，车辆、树及群演复用网格。
历史风貌创作，尺度与街区经过艺术调整。仅外景，适合中远景。
Historical interpretation for architectural exteriors, not a survey.

Reference archive   Virtual Shanghai, images 32798, 32850
Sky   Kloppenheim 06 (Pure Sky) • Greg Zaal / Jarod Guest • Poly Haven • CC0
https://polyhaven.com/a/kloppenheim_06_puresky
""")
    b.context.view_layer.update()
    report('geometry',sum(len(m.vertices) for m in b.data.meshes),'verts',sum(len(m.polygons) for m in b.data.meshes),'polygons', len(sc.objects),'objects')
    if 'test' not in args:
        sc.render.filepath='//previews/Bund_'
        b.context.preferences.filepaths.save_version=0
        b.ops.wm.save_as_mainfile(filepath=str(ROOT/('work/study.blend' if 'study' in args else 'Shanghai_1935.blend')),compress=True,relative_remap=False)
        report('saved')
    if 'render' in args:include('render.py')
build()
