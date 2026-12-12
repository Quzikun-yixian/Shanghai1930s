group('12   /   有轨电车   •   Tramways')
rubber=shader('Rubber','18181a',.83)
leather=shader('Seat leather','4d271e',.48)
saloon=shader('Cabin glass','273136',.108,.64,('825337',.22))
enamel=shader('Piano black','15161a',.21,.49)
windshield=shader('Motorman • front glazing','526772',.14,.63)
nt=windshield.node_tree
trans=new(nt,'ShaderNodeBsdfTransparent',35,-313)
trans.inputs[0].default_value=(.704,.747,.77,1)
link(nt,trans.outputs[0],nt.nodes.get('Material Output'),0)
def wheel(x,y,z,r,w,m,spokes=False):
    disk(x,y,z,r*.84,w,rubber,24)
    arc(x,y,z,r*.79,r,w*.83,rubber,0,tau,32)
    arc(x,y,z,r*.64,r*.76,w*1.04,cream if spokes else iron,0,tau,32)
    disk(x,y,z,r*.61,w*1.09,m,24)
    if spokes:
        for j in range(12):
            a=j*tau/12
            for s in (-1,1):
                y0=y+w*.557*s
                bar((x,y0,z),(x+r*.627*cos(a),y0,z+r*.627*sin(a)),.011,steel,5)
    disk(x,y,z,r*.24,w*1.28,steel,16)
def tram(idx,col):
    box(0,0,.622,10.82,2.17,.34,iron)
    box(0,0,.891,11.07,2.29,.36,col)
    box(0,0,1.42,8.06,2.31,.87,col)
    box(0,0,2.455,7.93,2.183,1.27,saloon)
    box(0,0,3.016,11.24,2.363,.293,cream)
    # curved bonnet roof with clerestory
    for s in (-1,1):
        with at(0,0,0,pi if s>0 else 0):
            for i in seq(9,.875):
                box(i,-1.116,2.42,.792,.067,1.11,glazing(.42))
                box(i,-1.18,2.57,.839,.058,.046,teak)
                box(i,-1.185,2.767,.83,.043,.035,brass)
                for zz in (1.95,2.08,2.21):box(i,-1.198,zz,.878,.033,.025,brass)
                box(i,-1.173,1.379,.738,.064,.591,green if col==green else burg)
                box(i,-1.208,1.379,.642,.032,.5,col)
            for i in seq(10,.875):
                box(i,-1.169,2.42,.098,.134,1.23,cream)
                box(i,-1.165,1.39,.069,.068,.97,col)
            for z,c,w in [(1.79,brass,.046),(1.87,teak,.074),(1.04,cream,.046),(.86,iron,.094),(3.17,bronze,.105)]:
                box(0,-1.193,z,8.07 if z<3 else 11.32,.094,w,c)
            for x in (-4.589,4.589):
                for u in seq(2,.437,x):
                    box(u,-1.097,1.97,.434,.093,2.16,wood)
                    box(u,-1.153,2.331,.339,.033,1.054,glass[1])
                    box(u,-1.161,1.326,.344,.025,.544,col)
                for v in (-1,1):
                    box(x+v*.51,-1.145,1.93,.119,.152,2.263,cream)
                    cyl(x+v*.487,-1.29,1.77,.029,1.647,brass)
                for j in range(2):box(x,-1.317+j*.11,.448+j*.228,1.067,.287,.103,iron)
            for x in (-5.42,5.42):
                box(x,-1.094,1.94,.511,.18,2.296,col)
                box(x,-1.192,2.386,.376,.034,1.096,saloon)
            box(0,-1.218,1.383,6.43,.044,.579,cream)
            box(0,-1.249,1.383,6.356,.017,.506,burg)
            text3('雙  妹  牌   •   花  露  水' if idx%2==0 else '上  海   •   商 務 印 書 館',0,-1.265,1.386,5.92,.355,cream,'simkai.ttf')
            box(0,-1.203,3.01,7.675,.066,.279,col)
            text3('S H A N G H A I     E L E C T R I C     T R A M W A Y S',0,-1.247,3.019,6.8,.179,cream)
            for x in seq(2,5.87):
                box(x,-.827,.469,1.974,.223,.39,iron)
                for u in (-.55,.55):
                    wheel(x+u,-.705,.356,.35,.189,iron)
                    disk(x+u,-.977,.405,.138,.102,bronze,14)
        with at(5.63*s,0,0,s*pi/2):
            box(0,0,1.349,2.191,.222,1.026,col)
            box(0,.011,2.438,2.143,.019,1.175,windshield)
            box(0,-.009,2.867,2.08,.026,.085,lit[0])
            box(0,1.47,2.346,2.13,.13,1.29,lit[0])
            for k in (-.64,0,.64):box(k,1.35,2.346,.074,.22,1.25,frame)
            if s<0:
                ball(-.336,.61,2.084,.227,.148,.302,navy)
                ball(-.336,.6,2.454,.098,.112,.138,wood)
                ball(-.336,.598,2.559,.142,.153,.061,iron)
                for k in (-1,1):
                    bar((-.336+k*.201,.6,2.199),(-.336+k*.178,.136,1.997),.059,navy)
            bar((.57,-.069,1.916),(.232,-.071,2.598),.013,iron)
            bar((.57,-.069,1.916),(.787,-.071,2.258),.013,iron)
            for i in seq(4,.697):box(i,-.063,2.426,.09,.126,1.156,cream)
            box(0,-.148,1.874,2.322,.16,.119,teak)
            box(0,-.094,3.002,2.312,.244,.261,cream)
            box(0,-.25,3.223,1.838,.314,.442,black)
            text3('外  灘   1   靜安寺',0,-.416,3.218,1.656,.254,dial,'simkai.ttf')
            text3('%d'%(216+idx),0,-.151,1.652,.522,.214,cream)
            disk(0,-.207,1.226,.237,.211,brass);disk(0,-.329,1.226,.191,.062,lamp)
            for i in (-.877,.877):
                disk(i,-.136,1.479,.085,.097,brass);disk(i,-.203,1.479,.057,.068,red)
            box(0,-.116,.827,2.374,.303,.121,iron)
            for i in seq(15,.144):bar((i,-.124,.811),(i,-.411,.29),.024,iron)
            box(0,-.429,.29,2.276,.122,.087,iron)
            for z in (1.011,1.547):box(0,-.12,z,2.12,.027,.028,brass)
    for z,h,l,w,c in [(3.22,.136,11.66,2.58,green),(3.31,.106,11.4,2.42,cement),(3.43,.198,9.31,1.81,teak),(3.61,.166,9.59,1.99,cement)]:
        box(0,0,z,l,w,h,c)
    for s in (-1,1):
        for x in seq(14,.63):box(x,s*.927,3.427,.512,.098,.112,black)
    for x in (-2,1,2.8):
        cyl(x,0,3.783,.211,.19,iron);cyl(x,0,3.926,.294,.113,bronze,16,.195)
    box(0,0,3.78,1.04,.797,.256,iron)
    bar((0,0,3.87),(4.91,0,6.154),.046,iron)
    bar((.39,0,3.78),(1.55,0,4.533),.063,bronze)
    bar((4.91,0,6.1),(5.79,0,1.78),.017,rope)
    disk(4.91,0,6.087,.119,.11,iron)
    flush('Tram   /   № %d'%(216+idx))
for idx,(x,y,rot) in enumerate([(-65,-18.83,0),(24,-15.42,pi),(148,-18.83,0),(237,-15.42,pi),(-204,-15.42,pi),(378,-18.83,0)]):
    with at(x,y,0,rot):tram(idx,green if idx%2==0 else burg)
group('13   /   汽车与黄包车   •   Traffic')
def car(c):
    box(-.17,0,.486,4.127,1.414,.291,enamel)
    # Radiused sheet metal via stacked sections
    def body(profile,m):
        rows=[]
        for z,x,l,w in profile:
            row=[]
            for k,(i,j) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
                for a in np.linspace(k*pi/2,(k+1)*pi/2,5):
                    row.append((x+i*(l/2-.176)+.176*cos(a),j*(w/2-.176)+.176*sin(a),z))
            rows.append(row)
        rings(rows,m,True)
    body([(.44,-.54,2.84,1.476),(.66,-.54,2.98,1.62),(1.092,-.54,2.97,1.589),(1.132,-.54,2.901,1.574)],c)
    body([(1.09,-.55,2.88,1.53),(1.694,-.62,2.54,1.455)],saloon)
    body([(1.639,-.57,2.823,1.522),(1.711,-.57,2.824,1.541),(1.779,-.62,2.732,1.441),(1.816,-.63,2.467,1.345)],enamel)
    body([(.56,1.37,1.592,1.133),(1.071,1.37,1.594,1.074),(1.19,1.37,1.489,.936)],c)
    for s in (-1,1):
        y=s*.798
        for xx in (-1.436,1.424):
            wheel(xx,y,.417,.414,.207,c,True)
            arc(xx,y,.424,.478,.549,.392,enamel,-.193,pi+.19,28)
        box(0,s*.863,.397,2.19,.286,.079,enamel)
        box(0,s*.991,.394,2.141,.039,.049,steel)
        box(-.567,y,1.106,2.745,.038,.053,steel)
        for xx,dx in [(-1.88,.12),(-1.087,0),(-.25,-.04),(.819,-.179)]:
            bar((xx,y*.941,1.098),(xx+dx,y*.881,1.68),.058,c,6)
            box(xx,y,.819,.021,.021,.529,iron)
        for xx in (-.49,-.122):box(xx,y*1.038,1.013,.151,.052,.033,steel)
        for xx in seq(13,.062,1.543):box(xx,s*.549,.892,.031,.043,.297,iron)
        bar((.681,y,1.14),(.81,y*1.226,1.34),.018,steel)
        ball(.81,y*1.226,1.34,.031,.076,.076,steel)
        ball(-1.986,y*.878,.764,.071,.083,.062,red)
    with at(2.143,0,0,pi/2):
        box(0,0,.851,.866,.118,.726,steel)
        box(0,-.064,.847,.759,.054,.664,black)
        for j in seq(17,.044):box(j,-.11,.847,.017,.056,.664,steel)
        for s in (-1,1):
            disk(.646*s,.13,.929,.163,.239,steel);disk(.646*s,-.014,.929,.129,.066,lamp)
            disk(.646*s,.254,.929,.128,.11,iron)
        box(0,-.193,.368,1.93,.126,.11,steel);box(0,-.272,.447,.45,.032,.164,black)
        ball(0,-.017,1.254,.044,.077,.061,steel)
    box(-2.16,0,.374,1.88,.156,.147,steel)
    box(-2.041,0,.862,.279,1.027,.621,leather)
    with at(-2.197,0,0,-pi/2):
        box(0,0,.707,.446,.042,.174,black)
        for s in (-1,1):
            box(s*.326,0,.91,.037,.029,.522,bronze)
            disk(s*.593,.11,.63,.093,.17,steel)
            disk(s*.593,.021,.63,.078,.074,red)
    return flush('Touring saloon • '+c.name,origin=(0,0,0))
cars=[car(m) for m in [enamel,burg,navy,green,cream]]
for j,o in enumerate(cars):o.location=(j*13+6,-8.69,.011)
for j,y in enumerate((-8.4,-11.93,-22.37,-25.94)):
    for i in range(-15,28):
        x=i*17.2+U(-3,3)
        if -98<x<-40 or (j==0 and -6<x<70) or (j>=2 and -90<x<1) or random.random()<.42:continue
        copy(pick(cars),x,y+U(-.3,.3),.011,pi if j>=2 else 0,U(.92,1.09))
for i,x,y,rot in [(0,-69,-11.24,0),(1,-52,-24.84,pi),(4,-37,-22.74,pi),(2,-61,-8.46,0),(3,-10,-24.5,pi)]:
    copy(cars[i],x,y,.015,rot)

group('14   /   行人与船工   •   Figures')
skin=shader('Skin • amber','b47755')
silk=shader('Silk • 云青','527579',.43)
wool=shader('Wool • 驼色','92816a',.79)
cotton=shader('Cotton • 米白','c1b398',.81)
def person(idx,runner=False):
    # Local heading +X. Made for medium and long views.
    fem=idx in (2,5,8,11)
    jacket=[navy,black,silk,iron,wool,burg,frame,cotton,green,navy,wool,red][idx]
    trouser=black if idx%2 else navy
    if runner:jacket=cotton
    dx=.31 if runner else (.185 if idx%3 else .048)
    tilt=.157 if runner else .013
    f=1 if idx%2 else -1
    for s in [-1,1]:
        x=s*dx*f;y=s*.096
        q=(0,y,.887);u=(x*.44+.105,y,.482);v=(x,y,.101+(.15 if runner and x<0 else 0))
        bar(q,u,.092,trouser,9,.073)
        bar(u,v,.078,skin if fem else trouser,9,.05)
        ball(x+.051,y,v[2]-.043,.142,.062,.052,enamel,9,5)
    def garment(contour,mat):
        rings([[(tilt*max(0,z-.87)*1.62+rx*cos(a),ry*sin(a),z) for a in seq(14,tau/14)] for z,rx,ry in contour],mat,True)
    if fem:garment([(.291,.238,.17),(.69,.145,.174),(.897,.13,.167),(1.102,.097,.129),(1.304,.128,.167),(1.378,.106,.177),(1.44,.077,.093)],jacket)
    else:
        garment([(.72 if runner or idx%4 else .52,.161,.219),(.92,.128,.181),(1.139,.115,.168),(1.323,.143,.217),(1.396,.101,.203),(1.448,.081,.132)],jacket)
        if not runner:
            for s in [-1,1]:bar((tilt+.094,s*.091,1.422),(tilt+.121,0,1.23),.024,cotton,6)
            bar((tilt+.123,0,1.367),(tilt+.128,0,1.129),.021,burg,6)
    cyl(tilt,0,1.46,.067,.152,skin,9)
    ball(.022+tilt,0,1.598,.113,.096,.142,skin,12,8)
    ball(.12+tilt,0,1.583,.03,.021,.034,skin,7,4)
    ball(tilt-.016,0,1.65,.116,.107,.109,black)
    umbrella=fem and idx!=8
    for s in (-1,1):
        shoulder=(tilt,s*(.166 if fem else .21),1.34)
        elbow=(tilt-s*dx*.56*f,s*.232,1.091)
        palm=(tilt-s*dx*f+.061,s*.217,.837)
        if runner:palm=(.071,s*.332,.847)
        if umbrella and s>0:palm=(.181,.218,1.221)
        bar(shoulder,elbow,.071,jacket,9,.054)
        ball(*shoulder,.072,.071,.074,jacket,8,5)
        bar(elbow,palm,.058,jacket,9,.043)
        ball(*palm,.052,.046,.069,skin,8,5)
        if idx in (1,4,9) and s<0 and not runner:
            box(palm[0],-.259,.617,.432,.113,.277,leather)
            box(palm[0],-.259,.774,.109,.057,.092,black)
    if fem:
        ball(-.12,0,1.567,.086,.091,.082,black)
        if umbrella:
            bar((.181,.218,1.159),(0,.106,2.211),.012,wood)
            turned(0,.106,[(1.873,.654),(2.014,.51),(2.109,.309),(2.159,.03)],pick([burg,cream,red,navy]),12,smooth=False)
            for j in range(12):
                a=j*tau/12
                bar((.654*cos(a),.106+.654*sin(a),1.873),(0,.106,2.106),.006,teak,5)
    elif runner:cyl(tilt,0,1.738,.253,.163,rope,16,.045)
    else:
        hat=iron if idx%4 else wool
        cyl(tilt,0,1.696,.188,.023,hat,16)
        cyl(tilt,0,1.754,.125,.12,hat,14,.092)
        cyl(tilt,0,1.719,.127,.036,black,16)
crowd=[]
for j in range(12):
    person(j)
    o=flush('Bund • pedestrian %02d'%j,origin=(0,0,0))
    o.location=(-58+j*2.68,-30.53-U(0,.94),.18);o.rotation_euler.z=U(0,tau)
    crowd.append(o)
random.seed(311)
for i in range(448):
    x=U(-224,371)
    y=pick([U(-5.51,-4.7),U(-4.5,-3.4),U(-33.14,-30.11),U(-44.78,-42.72)])
    if y>-6 and min(abs(x+46.5)-16,abs(x-30.5)-12)<0:y=U(-5.58,-5.04)
    if -34<y<-30 and min(abs(x-a) for a in [-124,-21,71,224,310])<2.1:continue
    if -34<y<-30 and -93<x<-77:continue
    if y>-6 and x>240 and x<306:y=-5.34
    copy(pick(crowd),x,y,.18,pick([0,pi])+U(-.48,.48),U(.891,1.059))
for i in range(63):
    x=pick([-238,-91,59,181,328])+U(-5.81,5.78)
    copy(pick(crowd),x,U(-69,-65),-1.58,U(0,tau),U(.87,1.028))
for x,y in [(-114,-94.03),(-111.9,-94.88),(-10,-126.83),(-5.95,-127.08),(-17,-81.47),(-21.4,-80.85)]:
    copy(crowd[7],x,y,WL+(1.42 if y<-90 else 2.04),U(0,tau),.95)
for x in [-19,92,256,318,-144]:
    for j in range(5):copy(pick(crowd),x+U(0,1),-8.5-j*4.5,0,pi/2 if j%2 else -pi/2,.94)
def rickshaw():
    for s in (-1,1):
        y=s*.568
        arc(0,y,.576,.523,.575,.065,black,0,tau,36)
        arc(0,y,.576,.504,.524,.056,steel,0,tau,36)
        for i in range(20):bar((0,y,.576),(.51*cos(tau*i/20),y,.576+.51*sin(tau*i/20)),.007,steel,5)
        disk(0,y,.576,.075,.213,brass)
        bar((-.42,s*.424,.663),(2.303,s*.301,.863),.041,wood)
        bar((-.13,s*.416,.727),(-.48,s*.431,1.729),.024,wood)
        bar((-.13,s*.416,.727),(.391,s*.431,1.739),.023,wood)
    box(-.061,0,.733,.748,.88,.223,burg)
    box(-.41,0,1.096,.138,.88,.84,leather)
    box(.442,0,.572,.321,.886,.084,wood)
    prism([(-.551,1.64),(.51,1.72),(.39,1.793),(-.193,1.833),(-.53,1.751)],0,.986,black)
    with at(1.858,0):person(7,True)
    return flush('Hand-pulled rickshaw   /   黄包车',origin=(0,0,0))
rick=rickshaw();rick.location=(-74.5,-8.41,0)
for x,y,r in [(-46,-7.11,0),(-39,-26.78,pi),(69,-7.44,0),(125,-26.97,pi),(229,-12,0),(287,-7.41,0),(-133,-26.79,pi)]:
    copy(rick,x,y,.014,r)
group('15   /   江鸥   •   River air')
def gull(phase):
    ball(0,0,0,.214,.064,.066,cement)
    ball(.184,0,.058,.067,.056,.067,plain)
    bar((.22,0,.061),(.316,0,.067),.026,teak,6,.006)
    for s in [-1,1]:
        p=[(-.14,0,.021),(.102,0,.021),(.146,.278*s,.165),(-.051,.35*s,.183),(-.091,.675*s,.18+phase),(-.162,.553*s,.169+phase*.53)]
        add(p,[(0,1,2,3),(3,2,4,5)],plain)
        add([p[4],p[5],(-.173,.755*s,.17+phase*1.46)],[(0,1,2)],black)
    return flush('Gull',origin=(0,0,0))
flock=[gull(t) for t in [-.223,.12,-.066]]
for i,o in enumerate(flock):o.location=(41+5*i,-88,U(11,17))
for x,y,z,n in [(-74,-49,38,7),(-19,-101,24,5),(124,-57,31,10),(22,-34,57,4),(107,-79,12,6),(-49,-125,19,4)]:
    for i in range(n):copy(pick(flock),x+U(-13,13),y+U(-14,14),z+U(-4.2,4.2),U(-.91,.8),U(.83,1.41))

