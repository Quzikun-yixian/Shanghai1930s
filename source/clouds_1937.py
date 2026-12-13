"""Procedural volume sprites for the 1937 exhibit. Requires numpy, scipy, pillow."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from scipy.ndimage import map_coordinates, gaussian_filter
from PIL import Image

out = Path(__file__).resolve().parents[1]/'assets'/'1937'
out.mkdir(exist_ok=True)
N = 184
def field(seed):
    rng = np.random.default_rng(seed)
    v = np.linspace(-1, 1, N, dtype='f')
    z,y,x = np.meshgrid(v,v,v,indexing='ij',sparse=True)
    # Evaluate a distorted envelope and an octave series of 3-D density fields.
    def noise(scale, c=None):
        grid = rng.standard_normal((48,48,48),dtype='f')
        if c is None: c = (z,y,x)
        return map_coordinates(grid,np.array(np.broadcast_arrays(*(a*scale+24 for a in c))),
                               order=1,mode='grid-wrap',prefilter=False)
    warped = [a+.095*noise(3.1)+.039*noise(8) for a in (z,y,x)]
    r = np.sqrt(sum(a*a for a in warped))
    m = .74-r
    for i in range(5):
        m += (.175*.62**i)*noise(3.7*2**i,warped)
    density = np.clip((m+.04)*2.7,0,1) * np.clip((.99-x*x-y*y-z*z)*4.,0.,1.)
    # Integrate shadow from high rear right, then trace each pixel front to back.
    shadow = np.zeros_like(density)
    for j in range(1,N):
        shadow[:,j] = gaussian_filter(np.roll(shadow[:,j-1],(1,-1),axis=(0,1)),.66)+density[:,j]
    optical = density*.20
    through = np.exp(-np.cumsum(optical,axis=0)+optical)
    weight = through*(1.-np.exp(-optical))
    a = weight.sum(axis=0)
    direct = (weight*np.exp(-.086*shadow)).sum(axis=0)
    result = np.stack([direct/(a+.0001), (weight*(1.-z)*.5).sum(axis=0)/(a+.0001),
                       np.clip(m.max(axis=0)+.13,0,1),a],axis=2)
    return Image.fromarray(np.uint8(np.clip(result*255,0,255)))

if __name__ == '__main__':
    sheet=Image.new('RGBA',(N*3,N*2))
    with ThreadPoolExecutor(max_workers=3) as pool:
        for i,tile in enumerate(pool.map(field,range(1937,1943))):
            sheet.paste(tile,(N*(i%3),N*(i//3)))
    sheet.save(out/'soot.png',optimize=True)
    print(out/'soot.png')
