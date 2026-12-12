group('10   /   外滩马路与轨道   •   Bund roadway')
box(20,-16.85,-.082,1220,23.63,.157,road)
box(20,-36.38,.064,1220,15.36,.232,pave)
box(20,-3.43,.079,1220,4.97,.196,pave)
for y in (-5.98,-28.81):
    for j in seq(635,1.47,20):
        box(j,y,.086,1.454,.37,.193,cement)
    for x in seq(64,14.53,20):
        u=y-.37 if y>-10 else y+.37
        box(x,u,.008,.94,.38,.023,black)
        for i in seq(13,.07,x):box(i,u,.028,.033,.38,.033,iron)
for y in (-15.42,-18.83):
    for s in (-1,1):
        y0=y+s*.7175
        box(20,y0,.004,1210,.248,.017,black)
        box(20,y0,.021,1210,.093,.025,steel)
        box(20,y0-s*.102,.017,1210,.029,.028,iron)
        box(20,y0+s*.11,.018,1210,.018,.027,steel)
    for x in seq(29,32.8,20):
        pts=[(x+d,y,6.12+.19*(d/16.4)**2) for d in seq(9,4.1)]
        line(pts,.024,bronze)
for x in seq(30,32.8,20):
    for y in (-5.21,-29.63):
        cyl(x,y,3.56,.134,7.04,iron,10,.073)
        turned(x,y,[(.1,.29),(.23,.32),(.32,.22),(1.04,.21),(1.27,.15)],iron,12)
        for z in (1.19,6.46,6.88,7.07):cyl(x,y,z,.161,.1,bronze)
        ball(x,y,7.16,.125,.125,.19,iron)
    line([(x,-5.21,6.85),(x,-15.42,6.33),(x,-18.83,6.33),(x,-29.63,6.85)],.022,iron)
    for y in (-15.42,-18.83):
        box(x,y,6.33,.31,.13,.1,bronze);cyl(x,y,6.45,.053,.23,iron)
flush('Overhead • 双线架空电网 / 1435 mm')
for i in range(-170,210):
    x=i*2.56
    if min(abs(x-p) for p in [-238,-91,59,181,328])<3:continue
    cyl(x,-45.3,.82,.078,1.23,iron,10)
    ball(x,-45.3,1.48,.11,.11,.133,bronze,8,4)
    for z in (.5,.84,1.24):box(x+1.28,-45.3,z,2.56,.055,.06,iron)
    for k in seq(8,.282,x+1.28):box(k,-45.3,.83,.031,.04,.83,iron)
flush('Embankment  /  ironwork')
group('11   /   煤气灯与花园   •   Quayside')
def lamp_post():
    turned(0,0,[(.0,.33),(.13,.34),(.21,.25),(.41,.23),(.48,.21),(1.07,.19),(1.27,.23),(1.41,.134),(3.89,.093),(3.94,.16),(4.04,.16),(4.23,.1),(4.77,.11),(4.86,.19),(4.97,.12)],iron,16)
    for z,r in [(1.23,.236),(3.97,.17),(4.78,.17)]:cyl(0,0,z,r,.059,brass)
    for s in [-1,0,1]:
        z=4.96 if s==0 else 4.42
        x=.819*s
        if s:
            bar((0,0,4.26),(x,0,4.26),.051,iron)
            arc(s*.394,0,4.2,.316,.372,.082,iron,pi,tau,13)
            cyl(x,0,4.32,.11,.26,iron)
        cyl(x,0,z,.19,.13,iron,12,.27)
        ball(x,0,z+.301,.282,.282,.32,lamp,16,9)
        cyl(x,0,z+.58,.169,.086,bronze,12,.087)
        ball(x,0,z+.68,.051,.051,.085,brass,9,4)
    return flush('Three-globe standard   /   路灯',origin=(0,0,0))
lampobj=lamp_post()
for x in range(-380,507,23):
    copy(lampobj,x,-31.06,.19)
    copy(lampobj,x+8,-44,.18,0,.8)
    if abs(x+46)>12 and abs(x-31)>9:copy(lampobj,x,-5.42,.17,0,1.09)
lampobj.location=(-64,-5.17,.177)
for x in [-60.21,-52.02,-40.98,-32.79,19.88,41.12]:
    copy(lampobj,x,-4.2,.19,0,.67)
def bench():
    for j in seq(5,.119):box(0,j,.471,2.28,.096,.058,teak)
    for j in seq(4,.131,.84):box(0,.28,j,2.28,.074,.102,teak)
    for i in (-.87,.87):
        for u in (-.22,.22):bar((i,u*1.21,0),(i,u,.47),.046,iron)
        bar((i,.25,.4),(i,.32,1.1),.036,iron)
        bar((i,-.3,.42),(i,.32,.42),.047,iron)
    return flush('Teak bench',origin=(0,0,0))
seat=bench()
for x in range(-337,431,13):copy(seat,x,-41.95,.184)
seat.location=(37,-33,.18)
# Garden beds & London plane trees, linked meshes
soil=shader('Earth • 泥土','473b2a',.9)
bark=shader('Bark • 树皮','7a6a4c',kind='wood',dark='373124')
leaves=[shader('Plane leaves • %d'%i,c,.66) for i,c in enumerate(['455122','747235','626c2a','3d4c2f','898239','334324','afa253'])]
def crown(origin,radius):
    for _ in range(52):
        a=U(0,tau);z=U(-1,1);r=radius*sqrt(1-z*z)*U(.35,1.08)
        c=origin+Vector((r*cos(a),r*sin(a),z*radius*.74))
        ang=U(0,tau);L=U(.109,.267)
        u=Vector((cos(ang)*L,sin(ang)*L,U(-.15,.15)))
        v=Vector((-sin(ang)*L*.55,cos(ang)*L*.55,U(-.097,.109)))
        add([c-u,c+v,c+u,c-v],[(0,1,2,3)],pick(leaves[:6] if z<.28 else leaves[1:]))
def treeobj(idx):
    p=Vector((0,0,0))
    for j in range(4):
        q=p+Vector((U(-.15,.15),U(-.15,.15),U(.59,.89)))
        bar(p,q,.27-.033*j,bark,10,.24-.033*j);p=q
    def branch(p,angle,length,dz,r,level):
        q=p+Vector((cos(angle)*length,sin(angle)*length,dz))
        bar(p,q,r,bark,7,r*.52)
        if level==0:crown(q,U(.44,.71))
        else:
            for j in [-1,0,1]:
                branch(q,angle+.97*j+U(-.39,.39),length*U(.51,.87),dz*U(.21,1.05),r*.55,level-1)
    for j in range(7):branch(p,j*tau/7,U(.64,1.36),U(1.21,2.22),.136,3)
    return flush('Plane tree • %02d'%idx,origin=(0,0,0))
trees=[treeobj(i) for i in range(3)]
for j,o in enumerate(trees):o.location=(-13+j*12,-37.04,.32)
for i in range(-32,41):
    x=i*12-1
    if min(abs(x-p) for p in [-238,-91,59,181,328])<6:continue
    box(x,-37,.21,9.93,5.8,.123,soil)
    for s in [-1,1]:
        box(x+s*5.03,-37,.26,.21,6.1,.27,cement)
        box(x,-37+s*2.94,.26,10.26,.22,.27,cement)
    if abs(i)>1:copy(pick(trees),x,-36.89,.29,U(0,tau),U(.74,1.19))
    for j in range(21):
        ball(x+U(-4.54,4.54),U(-39.24,-34.94),.452,U(.43,.91),U(.48,.82),U(.34,.71),pick(leaves[:4]),8,4)
flush('Sunken garden / borders')
# Street furnishings and a newspaper kiosk
def kiosk(tag):
    box(0,0,1.42,3.5,2.21,2.83,green)
    for s in (-1,1):
        for j in seq(5,.656):
            box(j,1.13*s,1.77,.57,.11,1.24,lit[0])
            box(j,1.212*s,1.55,.51,.028,.74,cream)
            for z in seq(8,.066,1.58):box(j,1.234*s,z,.417,.011,.021,frame)
            box(j,1.248*s,1.844,.44,.021,.062,red)
        box(0,s*1.29,1.067,3.84,.47,.128,teak)
        box(0,s*1.19,2.74,3.56,.23,.64,burg)
        with at(a=pi if s>0 else 0):
            text3(tag,0,-1.34,2.76,2.85,.448,cream,'simkai.ttf')
    hip(0,0,3.034,4.43,3.22,.73,jade,2.47,.35)
    for i in (-1,1):finial(i,0,3.63,.55)
for k,x in enumerate([-124,-21,71,224,310]):
    with at(x,-32.46,.18):kiosk('報 申' if k%2 else '報 新 聞 新')
    flush('News stand   /   %d'%k)
for x in [-115,1,61,117,194,241,313]:
    with at(x,-5.14,.18):
        cyl(0,0,1.97,.055,3.89,iron)
        ball(0,0,3.96,.109,.109,.128,brass)
        for k,tag in enumerate(['THE  BUND','SHANGHAI']):
            with at(.08,0,0,k*pi/2):
                box(.87,0,3.63-k*.45,1.93,.118,.389,green)
                text3(tag,.87,-.071,3.63-k*.45,1.74,.22,cream)
flush('Enamel plates')

