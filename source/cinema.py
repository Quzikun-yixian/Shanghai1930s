group('90   /   摄影机与照明   •   Camera & light')
def camera(label,p,target,lens,shift=0,focus=None):
    c=b.data.cameras.new(label)
    c.clip_start=.1;c.clip_end=2800;c.lens=lens;c.sensor_width=36;c.shift_y=shift
    c.passepartout_alpha=.95
    if focus:
        c.dof.use_dof=True;c.dof.aperture_fstop=4.5;c.dof.focus_distance=focus;c.dof.aperture_blades=9
    o=b.data.objects.new(label,c);coll.objects.link(o)
    o.location=p;o.rotation_euler=(Vector(target)-Vector(p)).to_track_quat('-Z','Y').to_euler()
    cameras.append(o)
cameras=[]
camera('01   /   黄浦江上   •   First Light',(-150,-199,12.8),(2,0,15),33,.048)
camera('02   /   電車   •   Tramlines',(-88,-26.5,1.63),(3,5,4.58),33,.060)
camera('03   /   北望   •   Northbound',(-134,-115,53),(97,0,22),32,.04)
camera('04   /   六時二十分   •   Clocktower',(93,-126,56),(11,10,54),43)
camera('05   /   華懋飯店   •   The Cathay',(139,-112,14),(244,0,24),26,.073)
sc.frame_start=1;sc.frame_end=len(cameras)
for j,cam in enumerate(cameras):
    marker=sc.timeline_markers.new(cam.name,frame=j+1);marker.camera=cam
sc.frame_set(1)
sc.camera=cameras[0]
world=b.data.worlds.new('Sky   /   Kloppenheim 06 • Poly Haven CC0')
sc.world=world
t=world.node_tree
bg=t.nodes.get('Background');bg.inputs[1].default_value=.355
env=new(t,'ShaderNodeTexEnvironment',-410,0)
env.image=b.data.images.load(str(ROOT/'source'/'kloppenheim_06_puresky_4k.hdr'))
env.image.pack()
env.image.filepath='//source/kloppenheim_06_puresky_4k.hdr'
mp=new(t,'ShaderNodeMapping',-670,0);mp.inputs['Rotation'].default_value[2]=radians(-54)
tc=new(t,'ShaderNodeTexCoord',-960,0)
link(t,tc.outputs[0],mp,0);link(t,mp.outputs[0],env,0)
sep=new(t,'ShaderNodeSeparateXYZ',-619,-435);link(t,tc.outputs[0],sep,0)
hz=new(t,'ShaderNodeMapRange',-388,-391);hz.interpolation_type='SMOOTHERSTEP'
hz.inputs[1].default_value=-.014;hz.inputs[2].default_value=.104
link(t,sep.outputs[2],hz,0)
blend=mix(t,(1.814,1.552,1.29,1),env.outputs[0],-117,-60,blend='MIX',f=hz.outputs[0])
bg.location=(133,0);t.nodes.get('World Output').location=(408,0)
link(t,blend,bg,0)
def sun():
    d=b.data.lights.new('Low amber sun','SUN')
    d.energy=4.2;d.color=(1.0,.595,.307);d.angle=.026
    o=b.data.objects.new('晨光   /   Key',d);coll.objects.link(o)
    o.location=(80,-40,112);o.rotation_euler=Vector((-.89,.4,-.247)).to_track_quat('-Z','Y').to_euler()
sun()
world.mist_settings.start=38
world.mist_settings.depth=1090
sc.render.film_transparent=True
b.context.view_layer.use_pass_environment=True
world.mist_settings.falloff='LINEAR'
b.context.view_layer.use_pass_mist=True
g=b.data.node_groups.new('On the river   /   mist, lens diffusion','CompositorNodeTree')
sc.compositing_node_group=g
g.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
rl=new(g,'CompositorNodeRLayers',-830,0)
fog=ramp(g,rl.outputs['Mist'],-536,-210,[(0.,(.0,.0,.0,1)),(.235,(.088,.088,.088,1)),(.45,(.46,.46,.46,1)),(.74,(.97,.97,.97,1)),(1.,(1.,1.,1.,1))])
mx=new(g,'ShaderNodeMix',-167,35,data_type='RGBA')
link(g,fog,mx,0);link(g,rl.outputs['Image'],mx,6)
mx.inputs[7].default_value=(.644,.551,.458,1)
gl=new(g,'CompositorNodeGlare',120,0)
gl.inputs['Type'].default_value='Fog Glow';gl.inputs['Quality'].default_value='High'
gl.inputs['Threshold'].default_value=1.07;gl.inputs['Size'].default_value=.61;gl.inputs['Strength'].default_value=.24
# Keep the sky out of the aerial perspective pass.
tint=new(g,'ShaderNodeMix',-490,306,data_type='RGBA',blend_type='MULTIPLY')
tint.inputs[0].default_value=1.0;tint.inputs[6].default_value=(.644,.551,.458,1)
link(g,rl.outputs['Alpha'],tint,7);link(g,tint.outputs[2],mx,7)
plus=new(g,'ShaderNodeMix',90,322,data_type='RGBA',blend_type='ADD')
plus.inputs[0].default_value=1.0
link(g,mx.outputs[2],plus,6);link(g,rl.outputs['Environment'],plus,7)
opaque=new(g,'CompositorNodeSetAlpha',355,287)
opaque.inputs['Type'].default_value='Replace Alpha'
link(g,plus.outputs[2],opaque,'Image')
gl.location=(625,235)
link(g,opaque.outputs[0],gl,0)
out=new(g,'NodeGroupOutput',901,235);link(g,gl.outputs[0],out,0)
for screen in b.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            v=area.spaces.active;v.clip_end=2700;v.clip_start=.15
            v.shading.color_type='MATERIAL';v.shading.light='STUDIO';v.shading.show_cavity=True;v.shading.cavity_type='WORLD';v.shading.curvature_ridge_factor=1.1
            v.overlay.show_overlays=False
            v.region_3d.view_distance=125;v.region_3d.view_location=(-15,0,25)
            v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=12

