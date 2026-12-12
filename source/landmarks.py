# Reusable stonework. Negative Y is the street side in each local frame.
def glazing(prob=.16):
    return pick(lit) if random.random()<prob else pick(glass)
def win(x,y,z,w,h,style=1,mat=plain,prob=.16,gl=None,metal=frame):
    # Projecting sill, deep shadow reveal, dropped sash and transom
    box(x,y-.032,z,w+.15,.10,h+.18,black)
    pane=gl or glazing(prob)
    box(x,y-.095,z,w,.07,h,pane)
    if style and pane in lit:
        for a in [-1,1]:
            for u in range(3):
                box(x+a*w*(.46-u*.067),y-.14,z,.063*w,.016,h,pane if u==1 else lit[3])
        if z>6:
            for j in range(7):box(x,y-.143,z+h*.48-j*.087,w,.026,.041,frame)
    if style==0:return
    for a in (-1,1):
        box(x+a*(w/2+.092),y-.122,z,.16,.27,h+.36,mat)
        box(x+a*(w/2-.03),y-.16,z,.077,.09,h,metal)
    box(x,y-.17,z-h/2-.082,w+.57,.44,.17,mat)
    box(x,y-.123,z+h/2+.1,w+.38,.28,.19,mat)
    box(x,y-.161,z+h*.209,w,.091,.084,metal)
    for i in seq(2 if w>2.25 else 1,w/3):box(x+i,y-.164,z,.067,.086,h,metal)
    if style>=2:
        box(x,y-.17,z-h*.16,w,.072,.047,metal)
        box(x,y-.145,z+h/2+.32,w+.63,.46,.17,mat)
        for a in (-1,1):box(x+a*w*.42,y-.21,z-h/2-.275,.195,.25,.24,mat)
        if style==3:
            pediment(x,y-.25,z+h/2+.4,w+.6,.63,mat)
def pediment(x,y,z,w,h,m):
    prism([(x-w/2,z),(x+w/2,z),(x,z+h)],y,.32,m)
    for i in (-1,1):
        line([(x+i*w*.51,y-.11,z),(x,y-.11,z+h+.045)],.12,m,6)
        line([(x+i*w*.5,y-.23,z-.07),(x,y-.23,z+h-.035)],.046,cement)
def corn(x,y,z,w,d,m=plain,s=1):
    for dz,hw,h,col in [(0,.09,.26,m),(.195,.20,.115,m),(.32,.38,.135,m),(.46,.55,.17,m),(.58,.48,.063,cement),(.685,.63,.17,m)]:
        box(x,y,z+dz*s,w+2*hw*s,d+2*hw*s,h*s,col)
def band(x,y,z,w,dep,m=plain):
    box(x,y-.18,z,w,dep,.31,m);box(x,y-.21,z+.22,w+.24,dep+.18,.13,m)
def column(x,y,z,h,r,m=plain,ionic=True):
    box(x,y,z+.14*r,r*2.7,r*2.7,r*.28,m)
    turned(x,y,[(z+r*a,r*f) for a,f in [(.23,1.24),(.36,1.3),(.5,1.14),(.57,1.13),(.65,1.21),(.73,1.17),(.8,1.01)]],m,32)
    turned(x,y,[(z+r*.77,r),(z+h*.27,r*1.005),(z+h-r*1.02,r*.842)],m,80,20)
    turned(x,y,[(z+h+r*a,r*f) for a,f in [(-1.05,.859),(-.96,.94),(-.84,.9),(-.72,.99),(-.48,1.19),(-.29,1.24)]],m,32)
    if ionic:
        for a in (-1,1):
            disk(x+a*r*.968,y,z+h-r*.52,r*.345,r*2.21,m,20)
            disk(x+a*r*.968,y-r*1.13,z+h-r*.52,r*.216,.065,cement,16)
            disk(x+a*r*.968,y-r*1.18,z+h-r*.52,r*.125,.085,m,16)
        for i in seq(7,.216*r,x):ball(i,y-r*.99,z+h-.51*r,.084*r,.118*r,.151*r,m,7,4)
    box(x,y,z+h-.15*r,2.62*r,2.62*r,.3*r,m)
def archwin(x,y,z,w,h,m=plain,door=False,detail=1):
    r=w/2;cz=z+h-r
    profile=[(x-r,z),(x+r,z)]+[(x+r*cos(a),cz+r*sin(a)) for a in np.linspace(0,pi,19)]
    prism(profile,y-.064,.13,glazing(.52 if door else .29))
    for a in (-1,1):
        box(x+a*(r+.138),y-.16,(z+cz)/2,.285,.38,cz-z,m)
        box(x+a*(r+.12),y-.21,cz,.53,.48,.23,m)
        box(x+a*(r+.09),y-.14,z+.27,.52,.38,.56,m)
    arc(x,y-.135,cz,r,r+.3,.35,m)
    arc(x,y-.249,cz,r-.075,r+.022,.17,bronze)
    if detail:
        for i in range(13):
            arc(x,y-.22,cz,r+.027,r+(.54 if i==6 else .365),.33,m,i*pi/13+.006,(i+1)*pi/13-.006,2)
        for a in np.linspace(0,pi,9)[1:-1]:
            bar((x,y-.186,cz),(x+cos(a)*r,y-.186,cz+sin(a)*r),.033,bronze,6)
        arc(x,y-.186,cz,r*.48,r*.53,.08,bronze)
    for j in seq(5,w/4,x):box(j,y-.174,(z+cz)/2,.084,.102,cz-z,bronze)
    for zz in (cz,cz-.28,z+.65):box(x,y-.18,zz,w,.13,.11,bronze)
    if door:
        box(x,y-.18,z+.57,w,.132,1.12,bronze)
        for j in seq(4,w/4,x):box(j,y-.26,z+.57,w/4-.14,.055,.88,frame)
        for a in (-1,1):box(x+a*.12,y-.255,z+1.49,.057,.1,.61,brass)
def balustrade(x,y,z,w,m=plain):
    for j in (0,1.03):box(x,y,z+j,w,.47,.17,m)
    for j in np.linspace(x-w/2+.19,x+w/2-.19,round(w/.48)):
        turned(j,y,[(z+.09,.135),(z+.23,.135),(z+.3,.096),(z+.58,.146),(z+.79,.082),(z+.94,.12)],m,8)
    for i in np.linspace(x-w/2,x+w/2,max(2,round(w/5)+1)):
        box(i,y,z+.54,.49,.54,1.14,m);box(i,y,z+1.13,.59,.63,.16,m)
def stairs(x,y,z,w,n=6,run=.34,rise=.165):
    for j in range(n):box(x,y-(n-j-.5)*run,z+rise*(j+1)/2,w,run+.012,rise*(j+1),cement)
def sides(w,d,z0,nfloor,h,n,mat=stone,style=1):
    for s in (-1,1):
        with at(s*w/2,d/2,0,s*pi/2):
            for j in seq(n,d/n):
                for i in range(nfloor):win(j,-.269 if i==0 else 0,z0+i*h,min(2.35,d/n*.57),h*.614,style,mat,.084)
    with at(0,d,0,pi):
        for j in seq(round(w/4.5),w/round(w/4.5)):
            for i in range(nfloor):win(j,-.269 if i==0 else 0,z0+i*h,2.05,h*.58,0,mat,.06)
def finial(x,y,z,h,m=bronze):
    cyl(x,y,z+h/2,.12,h,m,12,.055);ball(x,y,z+h,.145,.145,.145,brass)
def flag(x,y,z,w,h,m=red):
    pts=[(x+w*i,y+sin(9*i+1.2*j)*.22*i,z-h*j-.21*i+.18*i*sin(8*i+j)) for i in np.linspace(0,1,17) for j in np.linspace(0,1,6)]
    add(pts,[(k,k+1,k+7,k+6) for k in range(96) if k%6!=5],m,True)
def hsbc():
    group('01   /   12 本埠滙豐銀行   •   HSBC')
    w=87;d=58
    box(0,d/2,14.7,w,d,29.4,stone)
    box(0,d/2,4.25,w+.39,d+.36,8.5,cut)
    for z,s in ((.45,.78),(8.47,1.05),(23.7,1.47),(29,1.2)):
        corn(0,d/2,z,w+.29,d+.34,plain,s)
    for s in (-1,1):
        x=36*s
        box(x,1.25,14.8,14.9,4.1,29.6,lim)
        box(x,1.25,4.23,15,4.3,8.47,cut)
        for z in (8.35,23.7,29.1):corn(x,1.25,z,15,4.28)
    box(0,-.48,4.21,30.7,3.06,8.42,cut)
    corn(0,-.5,8.41,31,3.38,plain,1.15)
    box(0,-.62,24.96,31.72,3.85,2.23,lim)
    corn(0,-.62,26.01,31.8,3.95,plain,1.17)
    box(0,9.8,28.6,30.57,22.39,4.28,lim)
    corn(0,9.8,30.52,30.69,22.5)
    box(0,10,32,27.3,19.1,2.1,stone)
    corn(0,10,33,27.54,19.3)
    flush('12.01  /  Rusticated podium & entablatures',.045)
    for side in (-1,1):
        for i in range(6):
            x=side*(17.47+4.59*i);y=-.82 if i>=3 else 0
            archwin(x,y-.145,1.11,2.62,5.85,stone)
            for j in range(3):
                win(x,y,11.7+j*4.78,2.22,3.03,3 if j==0 else 2,plain,.18)
            win(x,y,27.04,2.04,2.18,1)
            if i<3:
                for edge in (-1,1):
                    xx=x+edge*2.215
                    box(xx,y-.18,16.52,.74,.47,14.61,lim)
                    box(xx,y-.32,23.36,.99,.67,.57,plain)
            else:
                box(x+side*2.08,y-.13,16.49,.7,.27,14.58,lim)
        balustrade(29*side,-.53,30.12,27.28)
    for x in seq(3,8.45):
        archwin(x,-2.065,1.09,4.49,6.55,lim,True)
        for i in range(3):
            win(x,-.035,11.72+4.77*i,4.13,3.43,2,plain,.28)
            if i==0:balustrade(x,-1.35,9.42,5.2)
        win(x,-1.43,28.77,3.03,2.03,2)
    for x in (-13.46,-5.6,-2.99,2.99,5.6,13.46):
        column(x,-1.72,9.36,14.49,1.087)
        box(x,-2.23,4.57,2.15,.48,6.99,stone)
    for j in seq(45,.7):box(j,-2.76,25.93,.32,.45,.42,plain)
    for j in seq(114,.757):box(j,-.477,23.62,.35,.56,.42,plain)
    stairs(0,-2.37,.09,30.8)
    pediment(0,-1.98,31.17,29.71,3.87,plain)
    pediment(0,-2.29,31.48,24,2.65,lim)
    disk(0,-2.61,32.58,.94,.25,cement)
    arc(0,-2.78,32.58,.71,.87,.26,plain,0,tau,40)
    for s in (-1,1):
        for i in range(7):ball(s*(1.44+i*.76),-2.54,32.22-.084*i,.49,.21,.34-.029*i,plain)
    text3('THE  HONGKONG  AND  SHANGHAI  BANKING  CORPORATION',0,-2.606,25.02,28.3,.657,bronze)
    flush('12.02  /  Six Ionic orders • fanlights • pediment')
    sides(w,d,3.99,6,4.65,13)
    flush('12.03  /  Side courts')
    with at(0,12):
        turned(0,0,[(32,12.4),(33.37,12.45),(33.76,11.57),(34.3,11.52),(34.7,10.98),(39.5,10.98),(39.9,11.46),(40.33,11.49),(40.67,11.06),(40.94,11.05)],plain,64)
        for i in range(28):
            with at(a=tau*i/28):
                win(0,-11,37.16,1.25,3.26,1,cement,.24)
                column(1.22,-11.08,34.71,4.89,.279,plain,False)
        for z,r,h in [(33.9,11.99,.25),(34.52,11.71,.19),(39.63,11.69,.24),(40.29,11.85,.24),(41.05,11.19,.34)]:
            cyl(0,0,z,r,h,cement,80)
        profile=[(41.05+9.22*sin(a),10.95*cos(a)) for a in np.linspace(0,1.326,25)]
        turned(0,0,profile,jade,112)
        for i in range(32):
            with at(a=tau*i/32):line([(0,-r-.047,z+.052) for z,r in profile],.096,bronze if i%4==0 else jade,7)
        for a in (.188,.493,.782,1.06):cyl(0,0,41.05+9.22*sin(a),10.95*cos(a)+.026,.073,bronze,96)
        turned(0,0,[(49.95,2.83),(50.29,2.71),(50.6,2.35),(51.22,2.28),(51.5,2.51),(51.67,2.39),(51.95,1.4),(52.1,.73)],jade,48)
        finial(0,0,52.03,4.34)
    flush('12.04  /  Rotunda • patinated ribbed cupola')
    for x in (-35,35):
        box(x,7,31.2,12.2,12,2.2,lim)
        corn(x,7,32.15,12.3,12)
        for i in seq(4,2.77,x):win(i,.94,31.29,1.45,1.5,1)
        finial(x,2.42,33,6.49)
    flush('12.05  /  Pavilions')
def clock_face(y,z):
    disk(0,y-.09,z,3.17,.32,bronze,72)
    disk(0,y-.268,z,2.74,.08,dial,88)
    for r,h,m in ((3.1,.17,plain),(2.75,.12,brass),(2.52,.056,iron),(1.82,.044,bronze),(.53,.062,bronze)):
        arc(0,y-.331,z,r-h,r,.098,m,0,tau,80)
    for k in range(60):
        a=tau*k/60
        def point(r,t=0):return (sin(a)*r+cos(a)*t,y-.404,z+cos(a)*r-sin(a)*t)
        bar(point(2.65),point(2.42 if k%5==0 else 2.555),.047 if k%5==0 else .024,black,6)
        if k%5==0:
            bar(point(.125),point(1.85),.024,bronze,6)
            word=['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI'][k//5]
            for ch,dx in zip(word,seq(len(word),.242)):
                for u in (-1,1) if ch!='I' else (0,):
                    bar(point(1.915,dx+(u*.127 if ch=='X' else 0)),point(2.39,dx-u*.127),.051,black,6)
    for a,r,d in [(6.333*tau/12,1.67,.115),(tau/3,2.34,.083)]:
        bar(point(-.52),point(r),d,black,10,d*.64)
    disk(0,y-.48,z,.237,.21,brass)
def customs():
    group('02   /   13 江海關   •   Customs House')
    w=54;d=55
    box(0,d/2,19.66,w,d,39.32,stone)
    box(0,14.21,21,21.44,29.56,42,lim)
    box(0,d/2,5.65,w+.5,d+.56,11.3,cut)
    box(0,-.23,5.62,22.23,1.19,11.22,cut)
    for z,s in ((.79,.5),(11.23,1.03),(34.46,1.2),(39.35,1.32)):
        corn(0,d/2,z,w+.29,d+.31,plain,s)
        corn(0,8.14,z,21.77,17.83,plain,s)
    box(0,-1.41,11.53,21.92,3.38,2.09,stone)
    corn(0,-1.41,12.53,22.21,3.4)
    stairs(0,-2.99,.12,22.47,7)
    box(0,-1.67,.65,22.47,2.71,1.22,cement)
    flush('13.01  /  Granite courses • temple portico',.046)
    for i in seq(4,5.88):column(i,-2.07,1.27,9.24,.886,plain,False)
    for x in seq(3,5.88):
        win(x,-.84,4.93,3.44,6.86,1,bronze,.2,glazing(.34),bronze)
        for j in seq(11,.276,x):box(j,-1.064,5,.055,.078,6.59,bronze)
        for z in (2.2,5.62,6.19):box(x,-1.13,z,3.31,.143,.23,brass)
        band(x,-1.01,8.6,4,.44,cement)
    text3('C  U  S  T  O  M  S     H  O  U  S  E',0,-3.13,11.61,15,.83,bronze)
    for s in (-1,1):
        for x in seq(4,3.83,18.76*s):
            for z in (4.24,9.14):win(x,-.31,z,2.13,4.69 if z<6 else 2.45,2,cement)
    for x in seq(13,4.038):
        y=-.66 if abs(x)<10.4 else -.07
        for j in range(5):
            z=14.62+j*4.36
            if j==0 and abs(x)<10.4:z+=.53
            box(x,y-.085,z,3.19,.196,4.28 if j else 3.8,bronze)
            win(x,y-.177,z,2.62,2.81 if j else 2.51,1,bronze,.13,None,iron)
            if j<4:
                for i in seq(8,.318,x):box(i,y-.33,z+2.161,.08,.127,.75,frame)
        win(x,y,37.34,2.47,2.75,1)
    for x in seq(14,4.038):
        y=-.84 if abs(x)<10.4 else -.29
        box(x,y,23.64,.95,.74,21.58,lim)
        for z in (13.25,34.04):box(x,y-.1,z,1.21,.94,.69,plain)
    for j in seq(77,.7):box(j,-1.06 if abs(j)<11 else -.5,34.5,.34,.59,.44,plain)
    flush('13.02  /  Four Doric orders • bronze spandrels')
    sides(w,d,4,8,4.7,13)
    flush('13.03  /  Office returns')
    with at(0,9.83):
        for z1,z2,w0 in [(40.2,43,21.14),(43,46.19,18.95),(46.19,52.71,16.68),(52.6,61.9,13.79),(61.9,67.65,12.63),(67.65,70.55,11.43)]:
            box(0,0,(z1+z2)/2,w0,w0,z2-z1,lim)
            corn(0,0,z2-.23,w0,w0,plain,.79)
        for k in range(4):
            with at(a=k*pi/2):
                for i in seq(5,2.9):win(i,-8.37,49.76,1.55,3.76,1,cement,.14)
                for i in seq(5,2.85):win(i,-9.5,44.72,1.77,1.45,1)
                for i in seq(7,2.68):win(i,-10.59,41.73,1.31,1.37,1)
                for i in seq(6,2.94):box(i,-8.59,49.65,.81,.82,5.54,plain)
                for i in (-5.84,-4.51,4.51,5.84):
                    box(i,-7.04,57.65,.87,.84,8.92,plain)
                    box(i,-7.2,61.31,1.21,1.01,.69,cement)
                clock_face(-6.96,57.62)
                for i in seq(5,1.83):
                    box(i,-6.42,64.93,1.03,.24,3.87,black)
                    for zz in seq(13,.27,64.98):box(i,-6.56,zz,1.04,.24,.082,bronze)
                    box(i,-5.82,69.34,.89,.19,1.16,iron)
                for i in seq(6,1.83):box(i,-6.52,64.86,.43,.61,4.58,plain)
        hip(0,0,71,11.59,11.59,2.03,jade,6.4)
        box(0,0,73.58,6.55,6.55,1.27,plain)
        hip(0,0,74.24,6.97,6.97,1.57,bronze,1.01)
        finial(0,0,75.58,3.62)
    flush('13.04  /  Lantern & four clock faces • 06:20')
    for s in (-1,1):
        for j in seq(3,10.8,22):
            box(19.1*s,j,41.17,8.4,7,2.22,cement)
            hip(19.1*s,j,42.28,8.67,7.27,1.14,slate,5.42,4.1)
    flush('13.05  /  Attic')
with at(-46.5):hsbc()
with at(30.5):customs()
group('01   /   12 本埠滙豐銀行   •   HSBC')
def skylight(x,y,z,w,d):
    box(x,y,z+.26,w,d,.52,cement)
    for s in (-1,1):
        band(x,y+s*d*.5,z+.46,w,.18,cement)
        prism([(x-w/2,z+.46),(x+w/2,z+.46),(x,z+1.9)],y+s*d*.485,.16,bronze)
    for s in (-1,1):
        add([(x+s*w/2,y-d/2,z+.54),(x+s*w/2,y+d/2,z+.54),(x,y+d/2,z+1.85),(x,y-d/2,z+1.85)],[(0,1,2,3)],glass[0])
        for j in np.linspace(y-d/2,y+d/2,13):bar((x+s*w/2,j,z+.56),(x,j,z+1.87),.063,bronze)
    box(x,y,z+1.89,.18,d+.2,.16,bronze)
for x in (-66.5,-26.5):skylight(x,17,29.41,6,11.8)
for x in (-88.4,-4.6):
    for yy in seq(7,6.52,32):
        box(x,yy,30.39,.75,.76,1.36,stone)
        box(x,yy,31.09,.92,.92,.18,plain)
for x in (-46.5-11.22,-46.5+11.22):
    box(x,-4.46,.907,1.62,2.02,1.61,cut)
    box(x,-4.46,1.75,1.75,2.21,.18,plain)
    box(x,-4.46,1.89,1.41,1.88,.17,bronze)
    with at(x,-4.34,1.96):
        ball(0,.28,.498,.48,.56,.57,bronze)
        ball(0,-.12,.825,.424,.46,.639,bronze)
        ball(0,-.331,1.256,.421,.404,.478,bronze)
        ball(0,-.605,1.29,.301,.271,.313,bronze)
        for s in (-1,1):
            ball(.31*s,-.449,1.528,.096,.103,.139,bronze)
            ball(.121*s,-.805,1.216,.144,.137,.113,bronze)
            ball(.124*s,-.846,1.377,.048,.053,.044,iron)
            ball(.312*s,-.324,.496,.149,.183,.502,bronze)
            ball(.312*s,-.494,.092,.18,.271,.117,bronze)
            for j in range(5):
                ball(s*(.302+.041*sin(j)),.04*j-.48,1.101+.346*cos(j*.72),.126,.194,.227,bronze,9,6)
flush('12.06   /   Roof lanterns & bronze lions')
group('02   /   13 江海關   •   Customs House')
for s in (-1,1):
    for j in seq(3,10.8,22):
        x=30.5+19.1*s
        for v in seq(3,2.21,x):
            win(v,j-3.51,41.17,1.47,1.41,1,cement,.02,glass[1])
            for zz in seq(5,.227,41.15):box(v,j-3.73,zz,1.59,.21,.073,bronze)
        for i in [-1,1]:
            with at(x+i*4.205,j,0,i*pi/2):
                for v in seq(3,2.1):
                    box(v,-.047,41.17,1.63,.157,1.48,iron)
                    for zz in seq(6,.22,41.17):box(v,-.191,zz,1.63,.172,.093,bronze)
    for i in seq(10,5.71,27.7):
        cyl(30.5+s*26.59,i,40.61,.052,1.081,bronze)
    for z in (40.48,41.11):box(30.5+s*26.59,27.7,z,.086,51.5,.082,bronze)
    finial(30.5+s*25.81,2.8,40.19,5.07,bronze)
flush('13.06   /   Louvers & cast railings')

