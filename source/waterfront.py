group('07   /   黄浦江   •   The Huangpu')
WL=-2.89
def river():
    x=np.r_[-1400,-700,-450,np.arange(-340.,520,.68),740,1300]
    y=np.r_[-980,-520,-306,np.arange(-267.,-39,.44)]
    X,Y=np.meshgrid(x,y);Z=np.zeros_like(X)
    for a,bv,c,v in [(1.1,.7,2.7,.044),(.49,-1.96,.2,.031),(.26,.077,1.31,.046),(.647,3.29,.38,.021),(.31,.672,.24,.048)]:
        Z+=np.sin(X*a+Y*bv+np.sin(X*.24+Y*.32)*c)*v
    vs=np.c_[X.ravel(),Y.ravel(),Z.ravel()+WL].astype('f')
    ids=np.arange(len(vs)).reshape(X.shape)[:-1,:-1].ravel()
    fs=(ids[:,None]+np.array([0,1,len(x)+1,len(x)])).astype('i')
    mesh=b.data.meshes.new('黄浦江 • 多向涌浪')
    mesh.vertices.add(len(vs));mesh.vertices.foreach_set('co',vs.ravel())
    mesh.loops.add(fs.size);mesh.loops.foreach_set('vertex_index',fs.ravel())
    mesh.polygons.add(len(fs));mesh.polygons.foreach_set('loop_start',np.arange(len(fs),dtype='i')*4)
    mesh.polygons.foreach_set('use_smooth',np.ones(len(fs),dtype=bool))
    mesh.materials.append(water);mesh.update()
    coll.objects.link(b.data.objects.new(mesh.name,mesh))
river()
box(0,659,-3.23,2150,1403,6.38,cement)
box(0,-44,-2.72,2150,4.1,5.79,quay)
box(0,-45.78,.07,1610,1.05,.42,cement)
for i in range(-87,108):
    x=i*5
    box(x,-46.04,-1.41,.63,.42,3.12,cut)
    box(x,-46.1,-2.21,5,.28,.35,quay)
    for s in (-1,1):
        cyl(x+s*.97,-46.42,-1.7,.185,4.82,tar)
        for z in (-1.67,-.45,.26):cyl(x+s*.97,-46.42,z,.208,.13,rope)
flush('Bund   /   Waterline & timber fenders')
group('08   /   躉船与浮桥   •   River landings')
def crate(x,y,z,s):
    box(x,y,z+s*.5,s,s,s,wood)
    for u in (-1,1):
        for i in (-1,1):
            box(x+i*s*.432,y+u*s*.51,z+.5*s,s*.08,.042,s,teak)
            box(x,y+u*s*.518,z+s*(.5+i*.44),s,.046,.091,teak)
        bar((x-.38*s,y+u*s*.546,z+.062),(x+.38*s,y+u*s*.546,z+s-.062),.054,teak,5)
def landing(idx):
    # Sloping gangway to pontoon
    for k in range(61):box(0,-46-k*.304,.22-.03*k,4.65,.296,.158,wood)
    for s in (-1,1):
        x=s*2.19
        for h in [-.22,.43,1.2]:
            bar((x,-46,.22+h),(x,-64.47,-1.61+h),.085,iron)
        for j in range(15):
            y=-46-j*1.31;z=.22-j*.13
            cyl(x,y,z+.49,.065,1.46,iron)
            if j<14:bar((x,y,z),(x,y-1.31,z+1.02),.054,iron)
    box(0,-69.02,-2.69,36,10.49,2.01,tar)
    for i in seq(100,.359):box(i,-69.02,-1.65,.343,10.53,.144,wood)
    for y in (-74.2,-64):
        for x in seq(11,3.48):
            cyl(x,y,-1.98,.259,3.82,tar)
            cyl(x,y,-.21,.28,.174,rope)
            if y<-70:arc(x,y-.36,-2.06,.41,.55,.17,black,0,tau,16)
    for x in (-12,12):
        box(x,-68.92,-.21,9.44,6.41,2.76,pick([cream,wood,green]))
        for j in seq(5,1.71,x):win(j,-72.16,-.09,1.23,1.42,1,wood,.46)
        for j in (-1,1):
            box(x+j*4.78,-68.92,-.18,.13,5.44,1.5,glass[1])
        hip(x,-68.92,1.31,12,8.42,2.67,slate,7,.08)
        box(x,-68.92,3.94,7.47,.22,.21,iron)
        for i in seq(16,.63,x):bar((i,-73.14,1.31),(x+(i-x)*.7,-68.99,3.97),.042,iron)
        for i in seq(5,2.63,x):cyl(i,-73.01,-.21,.064,3.01,iron)
    for j in range(12):crate(U(-5,5),U(-72.9,-66.8),-1.578,U(.47,1.14))
    finial(5.83,-71.63,-1.58,10.4,wood);flag(5.83,-71.63,8.63,3.39,1.33,red)
    for s in (-1,1):bar((5.83,-71.63,7.4),(5.83+s*6,-73.01,-1.34),.024,rope)
    box(0,-73.1,1.6,10,.18,1.45,cream)
    for s in (-1,1):box(s*4.51,-73.11,.2,.13,.18,3.53,tar)
    text3(['申 滬 輪 渡','江 海 關 碼 頭','上 海 輪 渡','招商局輪船','浦 江 輪 渡'][idx][::-1],0,-73.215,1.63,8.76,.93,black,'simkai.ttf')
    flush('Jetty %02d   /   cargo & landing stages'%(idx+1))
for i,x in enumerate((-238,-91,59,181,328)):
    with at(x):landing(i)
group('09   /   江船与帆索   •   Junks & tenders')
canvas=[shader('Barkcloth • %d'%j,c,.86,kind='wood',dark=d) for j,(c,d) in enumerate([('b4522a','733018'),('a44120','572218'),('bd804a','8e452a'),('debc7d','976338'),('874125','542516')])]
def hull(l,w,h,m,up=.52):
    def outline(r,z,s):
        res=[]
        for i in range(64):
            a=tau*i/64;u=cos(a);v=sin(a)
            res.append((l*.5*r*u,w*.5*r*v*(1-.24*u+.35*u*u),h*(z+s*up*abs(u)**5)))
        return res
    rings([outline(.7,-.73,0),outline(.98,.15,.14),outline(1,.92,1)],m,True)
    rings([outline(1.011,.83,1),outline(1.011,.936,1)],teak)
    rings([outline(1.014,.33,.33),outline(1.014,.42,.33)],red)
    rings([outline(.98,.934,1),outline(.98,.952,1)],wood)
    for side in (-1,1):
        pts=[]
        for a in np.linspace(0,pi,33):
            u=cos(a);v=sin(a);pts.append((l*.5*u,side*w*.5*v*(1-.24*u+.35*u*u),h*(.946+up*abs(u)**5)))
        line(pts,.062,wood,6)
def junk_sail(x,z,H,W,n,idx):
    # Stiffened Chinese lug sail. Cloth bows between each pair of battens.
    cyl(x,0,z+H*.44,.159,H*1.22,tar,12,.093)
    cyl(x,0,z+H*1.038,.138,.32,brass)
    def sailpoint(f,s):
        a=x+W*(-.688-.201*sin(f*2.6)+.54*f**3)
        d=x+W*(.24-.13*f+.16*sin(pi*f))
        height=z+H*(f*(1-.103*(1-s))+.146*f**3*s+.066*s-.08*f)
        return (a+(d-a)*s,-.14-W*(.117*sin(s*pi)+.066*(1-s)+.031*sin(f*pi*n)**2),height)
    for j in range(n):
        col=canvas[idx if j%3!=0 else min(idx+1,4)]
        pts=[sailpoint((j+a/5)/n,u/12) for a in range(6) for u in range(13)]
        add(pts,[(a,a+1,a+14,a+13) for a in range(65) if a%13!=12],col,True)
        for s in (0,.12,.83,1):
            line([sailpoint((j+a/5)/n,s) for a in range(6)],.018,rope,5)
    for j in range(n+1):
        line([sailpoint(j/n,s) for s in np.linspace(-.021,1.025,13)],.047 if j in (0,n) else .031,tar,7)
        bar(sailpoint(j/n,0),(x-W*.92,-.48,z-.63),.017,rope,5)
    for s in (-1,1):
        bar((x,0,z+H*1.04),(x+s*W*.73,.98*s,1.42),.027,rope)
        bar((x,0,z+H*1.04),sailpoint(1,.5+s*.49),.032,rope)
    for j in range(5):
        f=j*.2;bar((x,-.05,z+H*f),sailpoint(f,.64),.042,tar)
    flag(x,0,z+H*1.055,1.95,.49,red)
def junk(idx):
    hull(22.8,5.31,1.36,tar,.77)
    box(-6.32,0,2.31,5.19,3.71,1.82,wood)
    for s in (-1,1):
        for i in seq(5,.898,-6.3):
            box(i,s*1.875,2.57,.72,.08,.82,glazing(.18))
        bar((-10.65,s*1.07,2.33),(-9.29,s*1.53,4.17),.132,wood)
        bar((-10.34,s*1.35,4.17),(-8.58,s*1.73,4.17),.097,wood)
        for i in seq(5,.91,-6.24):cyl(i,s*1.97,2.43,.057,2.13,tar)
        line([(-9.47,s*1.97,2.14),(-4.14,s*2.51,1.86),(6.18,s*1.89,1.84),(10.1,s*.96,2.57)],.063,teak)
        for i in seq(11,1.2):cyl(i,s*2.19,1.55,.041,.66,teak)
    hip(-6.31,0,3.24,5.94,4.73,.56,tar,4.86,1.05)
    for j in range(11):crate(U(-3.3,4.79),U(-1.47,1.47),1.29,U(.54,1.12))
    junk_sail(1.96,3.06,15.47,8.62,10,idx)
    junk_sail(-6.32,4.02,9.22,5.27,7,idx)
    junk_sail(8.31,2.93,7.95,4.29,6,idx)
    line([(-10.31,0,2.68),(-6.32,0,13.78),(1.96,0,19.03),(8.31,0,11.21),(11.94,0,3.07)],.029,rope)
    bar((8.61,0,1.62),(12.48,0,3.29),.117,tar)
    bar((-10.44,0,.11),(-11.73,0,3.33),.11,wood)
    flush('Three-masted junk   /   %d'%idx,origin=xyz(0,0,0))
for x,y,a,idx in [(-14,-125,-.16,0),(-118,-92,-.32,2),(261,-125,.38,2),(-232,-184,.18,1)]:
    with at(x,y,WL,a):junk(idx)
def sampan():
    hull(8,2.27,.67,wood,.48)
    for i in seq(9,.53):box(i,0,.69,.37,1.65,.08,teak)
    with at(-.91,0,0,pi/2):
        arc(0,0,.82,.95,1,3.38,rope)
        for k in seq(6,.66):arc(0,k,.82,.985,1.036,.068,tar)
    bar((-1.63,1.06,1.12),(3.93,1.71,-.18),.043,teak)
    return flush('Sampan   /   烏篷船',origin=(0,0,0))
boat=sampan()
for x,y in [(-64,-90),(-52,-105),(16,-93),(-22,-151),(93,-121),(158,-88),(-74,-134),(24,-54),(79,-65),(-156,-58),(-165,-58),(215,-62),(340,-72),(-246,-74)]:
    for j in range(1+(x in [79,158,-142,215])):copy(boat,x+j*12.3,y+U(-3,3),WL,U(-.69,.69),U(.84,1.32))
boat.location=(105,-99,WL)
def ferry():
    hull(34.6,7.74,2.14,iron,.17)
    for s in (-1,1):
        for j in seq(17,1.38):
            y=s*3.87*sqrt(1-(j/17.3)**2)*(1-.24*j/17.3+.35*(j/17.3)**2)
            disk(j,y,1.31,.246,.125,brass,16);disk(j,y+s*.081,1.31,.181,.12,black,16)
    for z,w,x,y in [(2.02,23,-1,5.79),(4.78,13,2.5,4.88)]:
        box(x,0,z+1.19,w,y,2.38,cream)
        for s in (-1,1):
            for a in seq(round(w/1.4),1.346,x):
                box(a,s*y/2,z+1.34,1.08,.09,1.27,wood)
                box(a,s*(y/2+.061),z+1.37,.91,.065,1.04,glazing(.28))
                cyl(a,s*(y/2+.53),z+1.28,.043,2.56,cream)
            for i in seq(3,1.36):box(x+s*(w/2+.029),i,z+1.47,.103,1.18,1.26,glass[0])
            for i in seq(round(w),1,x):cyl(i,s*(y/2+.42),z+3.16,.032,.93,iron)
            for h in (2.91,3.5):box(x,s*(y/2+.42),z+h,w,.058,.051,iron)
        box(x,0,z+2.49,w+1.83,y+1.68,.26,wood)
        box(x,0,z+2.65,w+1.9,y+1.77,.153,cream)
    for offset,r,d,m in [(0,1.12,4.52,red),(1.58,1.152,1.37,iron),(-1.87,1.18,.85,black),(2.29,1.21,.13,iron)]:
        bar((-5.74-offset*.17,0,9.13+offset-d*.5),(-5.74-(offset+d)*.17,0,9.13+offset+d*.5),r,m,26)
    for x in (-11.1,11.4):
        finial(x,0,2,12.77,wood)
        bar((x,-2.21,11),(x,2.21,11),.061,wood)
        for s in (-1,1):
            bar((x,0,14.66),(x+s*5.06,s*1.61,2.42),.028,rope)
            for j in range(5):bar((x,0,12.8),(x+(j-2)*.73,s*2.08,2.31),.018,iron)
        flag(x,0,14.7,2.31,1.04,red)
    bar((-11.1,0,13.81),(11.4,0,13.81),.025,iron)
    for j in seq(8,2.97):cyl(j,0,7.82,.068,1.37,brass)
    return flush('Passenger steamer   /   客輪',origin=(0,0,0))
steamer=ferry();copy(steamer,157,-149,WL,2.96,1.17);copy(steamer,-172,-108,WL,-.23,.91)
steamer.location=(-24,-77,WL);steamer.rotation_euler.z=-.27

