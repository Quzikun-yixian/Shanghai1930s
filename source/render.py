import bpy as b,sys
from pathlib import Path
if 'args' not in globals():
    args=sys.argv[sys.argv.index('--')+1:]
    sc=b.context.scene;ROOT=Path(__file__).resolve().parent.parent
if 'render' in args:
    i=args.index('render')
    which,width,samples,label=args[i+1:i+5]
    sc.render.resolution_x=int(width);sc.render.resolution_y=round(int(width)*.45)
    sc.cycles.samples=int(samples);sc.cycles.max_bounces=4
    sc.cycles.adaptive_min_samples=min(5,int(samples))
    if int(samples)<=5:sc.cycles.diffuse_bounces=1
    sc.render.use_persistent_data=len(which)>1
    for j in which:
        sc.frame_set(int(j))
        sc.camera=next(o for o in sc.objects if o.type=='CAMERA' and int(o.name[:2])==int(j))
        sc.render.filepath=str(ROOT/label)+j+'.png'
        b.ops.render.render(write_still=True)
