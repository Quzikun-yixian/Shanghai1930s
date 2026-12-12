def cupola(r,h,m):
    cyl(0,0,.31,r+.23,.62,plain,36)
    for k in range(12):
        with at(a=k*pi/6):
            column(0,-r*.853,.52,h*.52,r*.067,plain,False)
    cyl(0,0,h*.26,r*.706,h*.56,bronze,36)
    cyl(0,0,h*.56,r+.28,.55,plain,36)
    turned(0,0,[(h*(.56+.44*sin(a)),r*cos(a)) for a in np.linspace(0,1.47,16)],m,48)
    finial(0,0,h,2)
def block(name,x0,w,d,n,stories,mat,style=0,title='',y0=0):
    # Italianate / Edwardian / stone office fronts
    pitch=w/n;h=4.42;z=7.8+stories*h
    with at(x0,y0):
        box(0,d/2,z/2,w,d,z,mat)
        box(0,d/2,3.85,w+.36,d+.39,7.7,cut if style!=2 else stone)
        for level,s in ((.25,.71),(7.63,1.08),(z-h,.65),(z,1.18)):
            corn(0,d/2,level,w+.37,d+.44,plain,s)
        for i in seq(n,pitch):
            if style==2 or style==4:
                win(i,-.24,3.54,pitch*.7,5.46,1,bronze,.41)
                box(i,-.75,5.98,pitch*.78,1.28,.16,green)
                box(i,-1.32,5.67,pitch*.78,.14,.48,green)
            else:archwin(i,-.26,.45,pitch*.604,5.76,stone,abs(i)<3,0)
            for j in range(stories):
                if style==2 and j in [stories-2,1]:
                    archwin(i,0,8.49+j*h,pitch*.51,3.24,plain,False,0)
                else:win(i,0,10.16+j*h,pitch*.52,2.84,2 if style in (0,2) and j%2==0 else 1,plain,.14)
                if style==2 and j in [0,stories-2]:
                    box(i,-.76,8.58+j*h,pitch*.81,1.38,.17,plain)
                    box(i,-1.34,9.47+j*h,pitch*.8,.099,.091,iron)
                    for u in seq(10,pitch*.08,i):box(u,-1.34,9+j*h,.034,.04,.89,iron)
        for j,i in enumerate(seq(n+1,pitch)):
            if style in (0,1,3) and (j==0 or j==n or (style==1 and j in range(2,n-1))):
                column(i,-.48,8.54,z-h-8.45,.57,plain,style!=1)
            else:
                box(i,-.18,(z-h+8.32)/2,.69,.52,z-h-8.32,lim if style!=4 else cement)
                box(i,-.25,z-h-.38,.99,.71,.44,plain)
        for i in seq(n*5,pitch/5):box(i,-.55,z-.08,.34,.54,.46,plain)
        for s in (-1,1):
            with at(s*w/2,d/2,0,s*pi/2):
                for j in seq(round(d/4.7),d/round(d/4.7)):
                    for i in range(stories):win(j,0,10.16+i*h,2.11,2.72,1 if style==2 or abs(x0)<230 else 0,plain,.072)
                    win(j,-.23,3.87,2.29,4.71,1,cement,.079)
        if title:text3(title,0,-.575,6.99,w*.83,.64,bronze)
        if style==2:
            hip(0,d/2,z+.87,w+.68,d+.56,4.34,roof,w-8,d-9)
            for i in seq(n,pitch):
                box(i,1.27,z+2.02,2.12,2.8,2.69,stone);win(i,-.16,z+2.12,1.35,1.46,1)
                pediment(i,-.29,z+3.36,2.63,.93,plain)
            for s in (-1,1):
                xx=s*(w/2-4.19)
                box(xx,4.13,z+2.6,8.83,8.79,5.38,lim)
                corn(xx,4.13,z+5.01,8.67,8.73)
                hip(xx,4.13,z+5.78,9.01,8.92,5.25,slate,3.3)
                archwin(xx,-.39,z+1.2,2.25,3.47,plain)
                finial(xx,4.13,z+11.03,3)
        elif style==3:
            for i in (-1,1):
                with at(i*(w/2-4.86),5,z+.6):cupola(4.3,7.52,slate)
        elif style==0:
            pediment(0,-.67,z+.7,min(18,w*.74),3.26,plain)
            balustrade(0,.08,z+.94,w-.7)
        else:
            box(0,11,z+2.09,w-6,18,3.47,cement)
            corn(0,11,z+3.68,w-6,18)
            for i in seq(n-2,pitch):win(i,1.89,z+2.37,1.9,1.95)
        for i in range(4):
            a=U(-.35*w,.35*w);u=U(.45*d,.8*d)
            box(a,u,z+1.21,3.79,4.77,2.53,cement)
            box(a,u,z+2.57,4.13,5.28,.26,slate)
            for j in (-1,1):cyl(a+j,u,z+3.1,.35,1.26,bronze)
    flush(name)
group('03   /   福州路至南京路   •   Northern façades')
block('15  /  華俄道勝銀行',77,27,32,5,2,lim,0,'RUSSO - ASIATIC   BANK',1.7)
block('16  /  臺灣銀行',104,24,34,5,3,stone,1,'BANK   OF   TAIWAN',.9)
block('17  /  字林西報',137,38,49,9,7,stone,3,'NORTH - CHINA   DAILY   NEWS')
block('18  /  麥加利銀行',175,33.4,41,7,4,lim,1,'CHARTERED   BANK')
block('19  /  匯中飯店',214,38,53,9,5,brick,2,'P A L A C E    H O T E L')
group('04   /   20 沙遜大廈   •   Sassoon House')
def step(x,y,w,d,z1,z2,floors,n,ns):
    box(x,y+d/2,(z1+z2)/2,w,d,z2-z1,stone)
    corn(x,y+d/2,z2-.43,w,d,cement,.75)
    h=(z2-z1)/floors
    for s in range(4):
        wid=(w,d)[s%2];k=(n,ns)[s%2];a=s*pi/2
        with at(x+sin(a)*(w/2),y+d/2-cos(a)*d/2,0,a):
            for i in seq(k,wid/k):
                box(i,-.08,(z1+z2)/2,wid/k*.73,.23,z2-z1-.62,bronze)
                for j in range(floors):win(i,-.188,z1+h*(j+.5),wid/k*.56,h*.61,1 if s!=2 else 0,cement,.25,metal=bronze)
            for i in seq(k+1,wid/k):
                box(i,-.34,(z1+z2)/2,.78,.77,z2-z1+.15,lim)
                box(i,-.49,z2-.04,.85,.74,1.37,lim)
                box(i,-.87,z2-.22,.21,.09,.94,bronze)
with at(273):
    box(0,27,4.52,47,54,9.04,cut)
    for s in (0,1,3):
        with at(sin(s*pi/2)*23.5,27-cos(s*pi/2)*27,0,s*pi/2):
            for j in seq(10 if not s else 12,4.51):
                win(j,0,4.24,3.16,6.96,1,bronze,.39)
                for k in seq(4,.73,j):box(k,-.26,4.31,.045,.13,6.69,brass)
            for j in seq(11 if not s else 13,4.5):
                box(j,-.34,4.71,.84,.78,9.41,stone)
            band(0,-.57,8.73,47 if not s else 54,.76)
            box(0,-1.82,5.34,16.7,4.69,.42,bronze)
            box(0,-4.24,5.22,17,.29,.95,green)
            text3('C A T H A Y    H O T E L',0,-4.43,5.27,13,.54,gold)
    step(0,0,47,54,9.1,39.39,7,12,14)
    step(0,1,42,48,39.39,44.2,1,11,12)
    step(-4,1.8,31.9,33.5,44.2,52.71,2,9,9)
    step(-5,2.6,24.62,24.62,52.71,59.16,1,7,7)
    text3('S A S S O O N     H O U S E',0,-.32,8.01,21,.68,bronze)
    flush('20.01  /  Cathay • stepped bays')
    with at(-5,14.91):
        hip(0,0,59.23,24.68,24.68,18.95,jade,1.43)
        for j in range(4):
            with at(a=j*pi/2):
                for x in seq(17,1.543):
                    bar((x,-12.38,59.24),(x*.058,-.735,78.24),.069 if abs(x)<12 else .157,jade,7)
                for k in range(1,15):
                    z=59.23+1.25*k;w=24.76-1.533*k
                    box(0,-w/2,z,w,.067,.068,jade)
                for x in (-8.79,8.79):
                    box(x,-10.87,60.94,2.94,3.99,4.25,lim)
                    hip(x,-10.87,63.08,3.32,4.04,2.9,jade,.78)
                    win(x,-12.92,61.05,1.8,2.38,1,bronze,.51)
        box(0,0,78.53,1.6,1.6,.75,brass);finial(0,0,78.8,2.59)
    flush('20.02  /  Copper pyramid • raised seams')
group('05   /   南段与远景   •   Skyline')
block('09  /  輪船招商局',-115,31,28,7,2,brick,0,'CHINA   MERCHANTS',5.1)
block('07  /  大北',-152,37,35,8,4,lim,1,'GREAT   NORTHERN')
block('06  /  中國通商銀行',-190,36,43,8,2,brick,2)
block('05  /  日清',-235,43,45,9,5,buff,4)
block('03  /  有利',-281,44,47,10,6,stone,3)
block('02  /  上海總會',-334,44,51,9,4,lim,0)
block('01  /  亞細亞',-382,43,46,9,6,stone,1)
for k,(x,w,n,m) in enumerate([(338,34,4,stone),(379,43,6,buff),(433,54,4,stone),(488,39,5,brick)]):
    block('North  /  %02d'%k,x,w,43,round(w/4.6),n,m,[0,4,1,2][k],y0=2+k)
# Roofscape in the concessions
group('06   /   街区屋顶   •   Inland blocks')
def roofdetail(x,y,z,w,d):
    box(x,y,z+.06,w-.5,d-.5,.1,slate)
    for j in (-1,1):
        box(x+j*(w*.5-.17),y,z+.52,.34,d,1.04,cement)
        box(x,y+j*(d*.5-.17),z+.52,w,.34,1.04,cement)
    for _ in range(6):
        u=x+U(-.39,.39)*w;v=y+U(-.39,.39)*d
        box(u,v,z+.83,2.8,4.2,1.69,cement);hip(u,v,z+1.7,3.24,4.51,.82,slate,1.9,2.07)
    for _ in range(4):
        u=x+U(-.39,.39)*w;v=y+U(-.39,.39)*d
        box(u,v,z+1.51,1.06,1.62,3.02,buff);box(u,v,z+3.09,1.22,1.83,.24,cut)
roofdetail(-46.5,41.6,29.43,86,31)
roofdetail(30.5,40.4,39.33,53,27)
flush('Roof plant   /   12 + 13')
for row in range(6):
    for i in range(28):
        x=-475+i*39+U(-3,3);y=80+row*37+U(-2,2);w=U(23,34);d=U(19,32)
        n=random.randint(2,7 if row<3 else 9)
        h=n*3.91
        m=pick([cement,buff,stone,cut,brick])
        box(x,y,h/2,w,d,h,m)
        if n<5:
            hip(x,y,h,w+.77,d+.77,4.23,pick([roof,roof,slate]),w-9,d*.28)
            for k in seq(4,w/4.5,x):box(k,y-.19*d,h+2.69,.96,.93,5.5,buff)
        else:
            for z in (h,h-4.04):box(x,y,z,w+.68,d+.73,.66,plain)
            box(x,y,h+1.6,w*.65,d*.7,3.2,cement)
            if i%3==1:
                cyl(x,y,h+6,2.85,5.7,wood,16);cyl(x,y,h+9.6,3.23,1.37,iron,16,.21)
        for j in range(n):
            for u in seq(7,w/7,x):box(u,y-d*.5,h-1.98-j*3.91,1.78,.24,2.32,glazing(.063))
            for s in [-1,1]:
                for v in seq(5,d/5,y):box(x+s*w/2,v,h-1.98-j*3.91,.27,1.94,2.31,glazing(.03))
    flush('Lane houses & warehouses   /   %02d'%(row+1))
for x,y in [(62,254),(74,255),(371,158),(377,161),(393,151),(-171,267),(-282,205)]:
    h=U(38,71);cyl(x,y,h/2,2.1,h,buff,18,1.24);cyl(x,y,h,1.38,1.45,bronze)
flush('Industrial chimney stacks')

group('06   /   街区屋顶   •   Inland blocks')
for i in range(6):
    k=0
    for row in range(4):
        for x in seq(8,33):
            x+=U(-2,2);y=U(-2.5,2.5)+row*31
            w=U(22,32);d=U(20,29)
            h=U(8,33)
            if random.random()<.09:h+=U(10,28)
            box(x,y,h/2,w,d,h,pick([cut,buff,cement,stone,brick]))
            box(x,y,h,w+.6,d+.6,.84,plain)
            if h>30:box(x,y,h+2.1,w*.7,d*.7,4.26,cement)
            else:hip(x,y,h,w+1,d+1,4,roof,w-5,d*.29)
            for j in range(int(h/4)):
                for u in seq(5,w/5,x):box(u,y-d/2,2.43+j*4,2.3,.17,2.24,glass[1])
    district=flush('Distance   /   %d'%i,origin=(0,0,0))
    district.location=(-560+i*272,310,0)
    for k in range(1,5):copy(district,-560+i*272+U(-11,11),310+128*k,0)
    if i<=3:copy(district,667,29+i*120,0)
    if i>=3:copy(district,-572,26+(i-3)*121,0)

