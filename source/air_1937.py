"""Original non-functional exterior scenery for the Shanghai exhibit, Blender 5.2.
Run with Blender in background mode on Shanghai_1935.blend, then run scene_1937.py.
"""
import bpy as b, bmesh, math, random
from math import pi, sin, cos, sqrt
from mathutils import Vector
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
ASSETS=ROOT/'assets'/'1937'
ASSETS.mkdir(exist_ok=True,parents=True)
sc=b.context.scene
def collection(name):
    co=b.data.collections.new(name)
    sc.collection.children.link(co)
    return co
air=collection('37   /   天际  ·  Air silhouettes')
def paint(name,rgb,metal=.25,rough=.43):
    m=b.data.materials.new(name)
    m.diffuse_color=(*rgb,1)
    bs=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    bs.inputs[0].default_value=m.diffuse_color
    bs.inputs['Metallic'].default_value=metal
    bs.inputs['Roughness'].default_value=rough
    return m
green=paint('Oxidised olive',(.103,.124,.098),.48)
tin=paint('Worn tin',(.345,.336,.274),.5)
ash=paint('Ash grey',(.222,.234,.209),.4)
lead=paint('Dark trim',(.045,.05,.045),.54)
glass=paint('Smoke glass',(.053,.127,.158),.65,.18)
red=paint('Roundel',(.522,.021,.015),.21)
rim=paint('Aged ivory',(.693,.58,.387))
black=paint('Graphite',(.012,.015,.017))
slots=[green,tin,ash,lead,glass,red,rim,black]
V,F,M=[],[],[]
def patch(loops,mat,cap=True):
    offset=len(V)
    n=len(loops[0])
    for row in loops: V.extend(row)
    for j in range(1,len(loops)):
        for i in range(n):
            a=offset+(j-1)*n+i
            a1=offset+(j-1)*n+(i+1)%n
            F.append((a,a1,a1+n,a+n))
            M.append(slots.index(mat(j,i) if callable(mat) else mat))
    if cap:
        for row in [offset,offset+n*(len(loops)-1)]:
            F.append(tuple(range(row,row+n)))
            M.append(slots.index(mat(1,0) if callable(mat) else mat))
def oval(x,w,h,z=0,y=0,n=32):
    return [(x,y+w*cos(2*pi*i/n),z+h*sin(2*pi*i/n)) for i in range(n)]
def line(a,c,r,m=lead):
    d=(Vector(c)-Vector(a)).normalized()
    e=d.orthogonal().normalized()*r
    f=d.cross(e)
    patch([[tuple(Vector(p)+cos(i*pi/3)*e+sin(i*pi/3)*f) for i in range(6)] for p in (a,c)],m)
def mark(pos,r,axis,m):
    v=Vector(pos)
    a=Vector(axis).normalized()
    e=Vector((1,0,0))
    f=a.cross(e)
    patch([[tuple(v+a*h+r*(cos(i*pi/24)*e+sin(i*pi/24)*f)) for i in range(48)] for h in (0,.01)],m)
profile=[(-10,.07,.10,.8),(-9.6,.35,.42,.72),(-8,.49,.63,.55),(-6,.67,.81,.33),
         (-4,.86,1.01,.18),(-2,1.04,1.19,.05),(0,1.16,1.31,0),(2.7,1.18,1.34,0),
         (4.8,1.12,1.22,0),(6.1,.98,1.04,-.05),(6.6,.85,.94,-.08),
         (7.4,.76,.81,-.09),(7.95,.54,.61,-.09),(8.27,.28,.32,-.09),(8.36,.04,.04,-.09)]
patch([oval(*v) for v in profile],lambda j,i: glass if j>10 else (green if i<18 or i>=30 else ash))
for x,w,h,z in profile[1:-1]:
    patch([oval(x+d,w+.009,h+.009,z) for d in (-.018,.018)], lead if x>6 else ash)
for k in range(10):
    a=k*pi/5
    belt=[(x,(w+.02)*cos(a),z+(h+.02)*sin(a)) for x,w,h,z in profile[10:]]
    for p,q in zip(belt,belt[1:]):line(p,q,.026)
# Rounded glazed cabin with framing and a stepped rear fairing.
cabin=[(1.2,.48,.12,1.21),(2.5,.78,.55,1.33),(3.35,.78,.64,1.31),(4.4,.69,.60,1.29),(5.32,.56,.16,1.12)]
patch([oval(*s,n=12) for s in cabin],lambda j,i: glass if j>=2 else green)
for x,w,h,z in cabin:
    loop=oval(x,w+.01,h+.01,z,n=12)
    for p,q in zip(loop[:6],loop[1:7]):line(p,q,.034,ash)
for i in [0,2,4,6]:
    chain=[oval(*s,n=12)[i] for s in cabin]
    for p,q in zip(chain,chain[1:]):line(p,q,.035,ash)
def wing(y,c,w,h,z):
    return [(c+w*cos(i*pi/12),y,z+h*sin(i*pi/12)) for i in range(24)]
for s in (-1,1):
    patch([wing(s*y,x,w,h,z) for y,x,w,h,z in [(0,1,2.85,.5,-.27),(4,.96,2.6,.41,-.16),
        (8,.63,2.15,.29,.07),(12,.13,1.43,.19,.35),(13.7,-.12,1.06,.14,.47),(14.2,-.2,.69,.1,.5),(14.45,-.25,.08,.02,.53)]],
        lambda j,i: (green if i<12 else tin) if i not in (10,11,12,13) else (lead if i<12 else ash))
    patch([wing(s*y,x,w,h,z) for y,x,w,h,z in [(0,-8,1.61,.22,.8),(3,-8.32,.98,.15,.92),
        (4.95,-8.75,.57,.09,1.05),(5.45,-8.95,.05,.025,1.08)]],lambda j,i: green if i<12 else ash)
    for t in (1,-1):
        mark((.38,10*s,.215+t*.239),1.08,(0,-s*.07,t),red)
        line((-1.15,7*s,.02+t*.17),(-.97,13.6*s,.46+t*.095),.018)
    # Painted roundels follow the surface, as do the dark windows.
    def badge(x,z,r,m,push):
        def point(dx,dz,offset):
            u=x+dx
            for p,q in zip(profile,profile[1:]):
                if p[0]<=u<=q[0]:
                    w,h,v=[p[i]+(q[i]-p[i])*(u-p[0])/(q[0]-p[0]) for i in [1,2,3]]
                    return u,s*(offset+w*sqrt(max(.005,1-((z+dz-v)/h)**2))),z+dz
        centre=len(V)
        V.append(point(0,0,push))
        for i in range(48):V.append(point(r*cos(i*pi/24),r*sin(i*pi/24),push))
        for i in range(48):
            f=(centre,centre+i+1,centre+(i+1)%48+1)
            F.append(f if s<0 else f[::-1]);M.append(slots.index(m))
    badge(-3.01,.17,.81,rim,.026)
    badge(-3.01,.17,.714,red,.06)
    for x in (-1.42,-.64,.14,.92,1.7):badge(x,.64,.169,black,.039)
    pos=4.45*s
    for rings,mat in [
        ([(-2,.06),(-1.1,.46),(1.4,.85),(3.3,.94),(4.45,.93)],green),
        ([(3.8,.95),(4.15,1.02),(5.53,1.01),(5.7,.92),(5.73,.77)],lead),
        ([(5.74,.78),(5.75,.75)],black), ([(5.71,.32),(6,.32),(6.35,.13),(6.42,.04)],ash)]:
        patch([oval(x,r,r,-.13,pos) for x,r in rings],mat)
    for x in (4.2,5.47):
        patch([oval(t,1.028,1.028,-.13,pos) for t in (x,x+.052)],ash)
    for i in range(15):
        a=i*2*pi/15
        line((3.65,pos+.89*cos(a),-.13+.89*sin(a)),(4.11,pos+1.018*cos(a),-.13+1.018*sin(a)),.045,black)
# Single swept silhouette, with painted stripe and fine aerial line.
for part,mat in [([(.46,-8.13,1.76,.18),(1.98,-8.64,1.22,.15),(3.2,-9.09,.79,.1)],green),
        ([(3.2,-9.09,.79,.1),(3.45,-9.18,.73,.09)],rim),
        ([(3.45,-9.18,.73,.09),(3.88,-9.35,.43,.07),(3.98,-9.42,.04,.025)],red)]:
    patch([[(x+w*cos(i*pi/10),d*sin(i*pi/10),z) for i in range(20)] for z,x,w,d in part],mat)
line((1,0,1.24),(.65,0,2.65),.052)
line((.65,0,2.65),(-9.4,0,3.88),.015)
me=b.data.meshes.new('Air study • 1937')
me.from_pydata(V,[],F)
for m in slots:me.materials.append(m)
for p,i in zip(me.polygons,M):
    p.material_index=i;p.use_smooth=len(p.vertices)==4
bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(me);bm.free()
for poly in me.polygons:
    if len(poly.vertices)==3 and poly.center.y*poly.normal.y<0:poly.flip()
me.update()
prop=b.data.objects.new('天际  ·  机影',me);air.objects.link(prop)
b.ops.object.select_all(action='DESELECT')
prop.select_set(True)
b.context.view_layer.objects.active=prop
b.ops.export_scene.gltf(filepath=str(ASSETS/'silhouette.glb'),export_format='GLB',use_selection=True,export_animations=False,export_yup=True)
print('SILHOUETTE',len(me.vertices),len(me.polygons))
