# Metres above the finished floor. All horizontal bounds are shared with the plan.
R.seed(211)
honey=timber('浅色橡木 · 横纹','98623e','e0b379','X')
oakY=timber('原木封边 · 顺纹','8c522b','d7ab73','Y')
doorwood=timber('花梨木门芯','8a4621','d49351')
darkoak=timber('烟熏胡桃','43281a','885631','Z')
brass=mat('磨砂黄铜','c29c61',.27,.68)
floorwood=[timber('自然橡木地板 %02d'%i,a,d,'X',.37) for i,(a,d) in enumerate([('a2754d','dabe93'),('90603b','deb889'),('a56d3a','e1bb8a'),('976b45','d9ad79'),('a1724d','e4be91')])]
limestone=[mat('卫浴灰米石 '+str(i),a,.38,texture=49) for i,a in enumerate(['cec6b8','dbd6cc','e5dfd6'])]
# Primary cutouts follow the existing L stair and the double-height dining room.
plates=[('Landing',.00,6.2,2.256,7.38),('StairEdge',0,.106,7.38,10.953),
        ('Return',3.064,6.2,7.38,10.953),('Rear',0,6.2,10.953,13.6),
        ('Family',-4.65,0,5.2,12.35),('Guests',6.2,10.6,2.7,13.6),
        ('Bridge',1.255,3.064,7.38,9.801),('FirstStep',.106,1.255,7.38,7.805)]
for tag,x0,x1,y0,y1 in plates:
    bounds(item(SLAB,'Slab_'+tag),ceil,x0,x1,y0,y1,-.18,-.018,True)
# Old patio base remains on the first floor.
for name,x0,x1,y0,y1 in [('Front',0,6.2,-.09,7.725),('Side',2.43,6.2,7.725,10.97),('Rear',0,6.2,10.97,13.6),('Wing',-4.65,0,5.2,12.35),('East',6.2,10.6,2.7,13.6)]:
    low=2.694 if name=='East' else 2.97
    bounds(item(TOP,'Ceiling_'+name),ceil,x0,x1,y0,y1,low,low+(.14 if name=='East' else .23),True)
# curve extension over double-height lobby
for aa,cc in steps(-2.42,2.42,48):
    box(item(TOP,'Ceiling_Bow'),ceil,(aa+cc)/2,.5,3.054,cc-aa,1,.168,lambda u,v,z:(3.1+u,(1-v)*(-.83*(1-(u/2.42)**2))+.045*v,z))
def flooring(tag,x0,x1,y0,y1,style='oak'):
    materials={'oak':floorwood,'tile':slabs,'bath':limestone}[style]
    k=item(SURF,'Floor_'+tag)
    bounds(k,seam if style!='oak' else trim,x0,x1,y0,y1,-.018,-.004)
    dx,dy=(1.38,.164) if style=='oak' else ((.6,.6) if style=='bath' else (.802,.802))
    gap=.00065 if style=='oak' else .00135
    for j in range(math.ceil((y1-y0)/dy)):
        y=y0+dy*j;x=x0-((j*5%9)/9)*dx if style=='oak' else x0
        while x<x1-.001:
            if min(x+dx,x1)-max(x,x0)>2*gap and min(y+dy,y1)-y>2*gap:
                bounds(k,R.choice(materials),max(x,x0)+gap,min(x+dx,x1)-gap,y+gap,min(y+dy,y1)-gap,-.004,0)
            x+=dx
for tag,x0,x1,y0,y1 in plates:
    if tag not in ['Family','Guests','Rear']:flooring(tag,x0,x1,y0,y1)
flooring('RoomE_Wood',-4.65,0,5.2,8.71)
flooring('RoomE_Tile',-4.65,0,8.71,12.35,'tile')
bounds(item(TRIM,'RoomE_Brass'),brass,-4.44,-.076,8.696,8.724,0,.003)
for tag,y0,y1,style in [('D',2.7,6.99,'oak'),('BathD',6.99,8.42,'bath'),('BathC',8.42,9.85,'bath'),('C',9.85,13.6,'oak')]:
    flooring(tag,6.2,10.6,y0,y1,style)
flooring('BathE',0,3.1,10.953,13.6,'bath')
flooring('North',3.1,6.2,10.953,13.6)
# Exterior opening coordinates follow the shell, including corner returns.
def facade2(tag,axis,fixed,start,end,sign,cuts,ht=2.97):
    k=item(EXT,'Outer_'+tag)
    def add(a,c,lo,hi):
        if c-a<.0001 or hi-lo<.0001:return
        u,v=sorted((fixed,fixed+sign*.242))
        rect=(a,c,u,v) if axis=='x' else (u,v,a,c)
        bounds(k,paint,*rect,lo,hi,True)
    cursor=start
    for center,w,l,h,code,count in sorted(cuts):
        a=center-w/2;c=center+w/2
        add(cursor,a,0,ht);add(a,c,0,l);add(a,c,h,ht);cursor=c
        # local +Y faces in
        ang=(0 if sign==1 else pi) if axis=='x' else (-pi/2 if sign==1 else pi/2)
        t=frame(center,fixed,ang) if axis=='x' else frame(fixed,center,ang)
        window2(t,w,l,h,code,count)
    add(cursor,end,0,ht)
    if ht<2.97 and tag=='EastFront':bounds(item(EXT,'GuestCorner'),paint,6.055,6.251,2.675,2.947,0,2.97,True)
def window2(T,w,bot,top0,tag,num,arcwin=False):
    k=item(FIX,'Window_'+tag)
    def cross(part,m,aa,cc,mid,d,lo,hi):
        strip(part,m,T,aa,cc,mid,d,lo,hi, max(1,round((cc-aa)*9)) if arcwin else 1)
    if tag=='Rear':xs=[-1.96,-1.333,0,1.333,1.96]
    elif tag=='Bow':xs=[-2.02,-1.2928,0,1.2928,2.02]
    elif num==3:xs=[-w/2,-w*.254,w*.254,w/2]
    else:xs=[w*(j/num-.5) for j in range(num+1)]
    divider=top0-(.53 if arcwin else .434)
    for u in xs:
        cross(k,teal,u-.031,u+.031,.054,.101,bot,top0)
        cross(k,cherry,u-.036,u+.036,.143,.097,bot,top0)
    for zz in [bot+.032,top0-.032,divider]:
        for m,v in [(teal,.049),(cherry,.145)]:cross(k,m,-w/2,w/2,v,.102,zz-.032,zz+.032)
    cross(k,ivory,-w/2-.055,w/2+.055,.187,.245,bot-.044,bot+.001)
    for i,(left,right) in enumerate(zip(xs,xs[1:])):
        a=left+.048;c=right-.075;lo=bot+.072;hi=divider-.04
        glazing=frost if tag=='Rear' and i>=2 else glass
        cross(k,glazing,a-.01,c+.01,.095,.012,divider+.026,top0-.061)
        if i==0 and tag!='Bow':
            pivot=T(a,.006,lo)
            part=item(WIN,'Sash_'+tag,pivot,Action='Swing',OpenDeg=-55.0,ClearWidth=round(c-a,4))
            wininfo.append((part[1],pivot,c-a,hi-lo))
            for u in [a+.019,c-.019]:
                for m,v in [(teal,.038),(cherry,.118)]:cross(part,m,u-.019,u+.019,v,.078,lo,hi)
            for zz in [lo+.019,hi-.019]:
                for m,v in [(teal,.038),(cherry,.118)]:cross(part,m,a+.033,c-.033,v,.078,zz-.019,zz+.019)
            cross(part,glazing,a+.026,c-.026,.095,.012,lo+.028,hi-.028)
            pathrod(part,dark,[T(c-.054,.152,lo+.51),T(c-.054,.215,lo+.51),T(c-.054,.215,lo+.39)],.012)
        else:
            cross(k,glazing,a-.015,c+.015,.095,.012,lo-.015,hi+.016)
    winSpan=(T(-w/2,.105,bot),T(w/2,.105,top0))
    if not arcwin:
        v1,v2=winSpan
        proxy(k,min(v1[0],v2[0])-.025,max(v1[0],v2[0])+.025,min(v1[1],v2[1])-.025,max(v1[1],v2[1])+.025,bot,top0)
facade2('West','y',-4.65,5.2,12.35,1,[(7.035,1.47,.822,2.472,'E1',2),(10.515,1.47,.822,2.472,'E2',2)])
facade2('Balcony','x',5.2,-4.65,0,1,[(-1.79,2.36,.597,2.672,'Balcony',3)])
facade2('WestRear','x',12.35,-4.65,0,-1,[(-3.155,1.59,.51,2.602,'E3',2),(-.99,1.15,.51,2.602,'E4',2)])
facade2('Sign','y',0,0,5.2,1,[])
facade2('EastReturn','y',6.2,0,2.7,-1,[(2.03,1.28,.822,2.542,'Landing',2)])
facade2('NorthReturn','y',0,12.35,13.6,1,[])
facade2('Back','x',13.6,0,6.2,-1,[(3.1,3.92,.62,2.52,'Rear',4)])
facade2('EastFront','x',2.7,6.2,10.6,1,[(8.32,2.067,.77,2.303,'D1',3)],2.694)
facade2('East','y',10.6,2.7,13.6,-1,[(4.72,1.46,.83,2.366,'D2',2),(11.601,1.46,.83,2.366,'C2',2)],2.694)
facade2('EastRear','x',13.6,6.2,10.6,-1,[(8.254,2.11,.76,2.366,'C1',3)],2.694)
for a,c in [(-3.1,-2.02),(2.02,3.1)]:
    strip(item(EXT,'BowPier'),paint,arc,max(a,-2.42),min(c,2.42),.215,.083,0,2.97,8)
    strip(item(EXT,'BowPier'),paint,front,a,c,.236,.068,0,2.97)
for lo,hi in [(0,.65),(2.63,2.97)]:strip(item(EXT,'BowWall'),paint,arc,-2.02,2.02,.212,.073,lo,hi,42)
window2(arc,4.04,.65,2.63,'Bow',4,True)
# All jambs and leaves independent. Axis runs along the opening. swing = direction into room.
def partition(tag,axis,at,start,end,cuts,ht=2.97,thick=.164):
    def seg(a,c,lo=0):
        if c-a<.0001:return
        rect=(a,c,at-thick/2,at+thick/2) if axis=='x' else (at-thick/2,at+thick/2,a,c)
        k=item(WALL,'Wall_'+tag)
        bounds(k,paint,*rect,lo,ht,True)
        if lo==0:
            sectionwall.append(rect)
            x0,x1,y0,y1=rect
            bounds(item(TRIM,'Plinth_'+tag),oakY if axis=='y' else honey,x0-.012,x1+.012,y0-.012,y1+.012,0,.086)
    p=start
    for a,c,name,swing,hand in cuts:
        seg(p,a);seg(a,c,2.192);p=c
        T=frame(a,at,0) if axis=='x' else frame(at,a,pi/2)
        direction=swing if axis=='x' else -swing
        door2(T,c-a,name,direction,hand,thick)
    seg(p,end)
def door2(T,w,tag,sign,hand,th):
    k=item(JAMB,'Jamb_'+tag)
    for u in [.027,w-.027]:
        box(k,honey,u,0,1.097,.054,th+.022,2.194,T)
        for sd in [-1,1]:box(k,honey,u+(.028 if u>w/2 else -.028),sd*(th/2+.019),1.118,.075,.036,2.236,T)
    box(k,honey,w/2,0,2.169,w,th+.032,.064,T)
    for sd in [-1,1]:box(k,honey,w/2,sd*(th/2+.02),2.198,w+.084,.039,.076,T)
    offset=.072 if hand==1 else w-.072
    length=w-.144
    # Barrel centre on the opening face. Right-hand leaves use a 180-degree local frame.
    H0=sign*(th/2+.008)
    pivot=T(offset,H0,.011)
    leaf=item(DOOR,'Door_'+tag,pivot,Action='Swing',OpenDeg=sign*hand*90.,ClearWidth=round(length,4),Room=tag)
    doorinfo.append((leaf[1],pivot,T(offset+hand*length,H0,.011),sign*hand))
    def L(x,y,z):return T(offset+hand*x,H0+hand*y,z)
    d=-sign*hand*.029
    box(leaf,doorwood,length/2,d,1.069,length,.049,2.116,L)
    for z in [.122,.909,2.039]:
        box(leaf,honey,length/2,d,z,length-.012,.06,.127,L)
    for u in [.058,length-.058]:box(leaf,doorwood,u,d,1.069,.099,.062,2.113,L)
    for side in [-1,1]:
        for z0,z1 in [(.198,.835),(.986,1.958)]:
            for u in [.116,length-.116]:box(leaf,honey,u,d+side*.028,(z0+z1)/2,.017,.014,z1-z0,L)
            for z in [z0,z1]:box(leaf,honey,length/2,d+side*.028,z,length-.221,.014,.017,L)
        u=length-.087
        box(leaf,bla,u,d+side*.032,1.019,.061,.014,.206,L)
        pathrod(leaf,dark,[L(u,d+side*.033,1.064),L(u,d+side*.086,1.064),L(u-.129,d+side*.086,1.064)],.014,16)
        rod(leaf,brass,L(u,d+side*.039,.964),L(u,d+side*.046,.964),.013)
    for z in [.226,1.103,1.915]:rod(leaf,brass,L(0,0,z-.056),L(0,0,z+.056),.011,n=18)
    if len(tag)==1:
        # Raised inlaid brass room letter set into a smoked oak plaque. Convert to mesh on export.
        pt=T(w/2,-sign*(th/2+.041),2.398)
        box(k,darkoak,w/2,-sign*(th/2+.036),2.398,.247,.035,.154,T)
        face=lambda x,y,z:T(w/2+sign*x,-sign*(th/2+.055)+y*sign,z)
        txt(JAMB,tag,face,0,-.002,2.398+Z,.112,brass,'calibrib',.002)
        obj=cols[JAMB].objects[-1];obj.name='ID_F2_'+tag
partition('Family','y',.0,5.2,12.35,[(5.935,7.063,'E',-1,1),(11.135,12.071,'BathE',1,-1)])
partition('FamilyBath','x',11.013,.082,3.184,[])
partition('FamilySide','y',3.102,11.095,13.44,[])
partition('EastHall','y',6.2,2.7,13.6,[(5.584,6.716,'D',1,1),(10.166,11.298,'C',1,-1)])
partition('SouthBath','x',6.99,6.282,10.37,[(7.91,8.961,'BathD',1,-1)],2.694)
partition('BathDivider','x',8.42,6.282,10.37,[],2.694)
partition('NorthBath','x',9.85,6.282,10.37,[(7.91,8.961,'BathC',-1,-1)],2.694)
# Lowered lintel and short returns divide the two parts of room E.
bounds(item(TOP,'FamilyBeam'),paint,-4.43,-.06,8.545,8.875,2.515,2.97)
for a,c in [(-4.43,-3.891),(-.55,-.065)]:bounds(item(WALL,'FamilyPier'),paint,a,c,8.545,8.875,0,2.515,True)
for a,c,y in [(-4.432,-.081,5.448),(-4.421,-.082,12.106),(6.28,10.354,2.949),(6.28,10.354,13.352),(.09,6.13,13.352)]:
    bounds(item(TRIM,'SkirtX'),honey,a,c,y-.011,y+.011,.001,.089)
for x,a,c in [(-4.401,5.436,12.109),(10.351,2.937,13.35),(.249,2.298,5.199)]:
    bounds(item(TRIM,'SkirtY'),oakY,x-.011,x+.011,a,c,.001,.089)

# Railing and two-flight stair. The outer run sits directly over the 1F flight.
def balustrade(name,a,c,h=1.046,m=oakY):
    k=item(RAIL,'Guard_'+name)
    u=V(a);v=V(c);length=(v-u).length
    beam(k,m,(*u,h),(*v,h),.089,.074);beam(k,honey,(*u,.049),(*v,.049),.093,.072)
    n=math.ceil(length/.131)
    for i in range(n+1):
        x,y=u.lerp(v,i/n)
        if i%11==0 or i==n:
            box(k,m,x,y,h*.545,.098,.098,h*1.09)
            for z in [.143,h-.138,h+.073]:box(k,honey,x,y,z,.113,.113,.046)
            rod(k,brass,(x,y,h+.091),(x,y,h+.108),.043,n=18)
            mound(k,honey,x,y,h+.17,.066,.066,.068,20,11)
        else:box(k,m,x,y,h*.505,.038,.038,h*.972)
    proxy(k,min(a[0],c[0])-.05,max(a[0],c[0])+.05,min(a[1],c[1])-.05,max(a[1],c[1])+.05,0,h+.05)
balustrade('Atrium',(.298,2.339),(5.892,2.339))
balustrade('StairFoot',(1.213,7.739),(2.348,7.739))
balustrade('StairEdge',(2.945,9.75),(1.268,9.75))

# Six straight treads, six winders, six returns. 3.20 / 18 rise, central newel.
sx=1.227;sy=9.525;inner=.073;outer=1.133
ris=3.2/18
st=item(STAIR,'Attic_Treads')
for i in range(18):
    z=ris*(i+1)
    if i<6 or i>=12:
        f=i if i<6 else 17-i
        x0,x1=(sx-outer,sx-inner) if i<6 else (sx+inner,sx+outer)
        y0=sy-1.8+f*.3;y1=y0+.30
        bounds(st,oakY,x0,x1,y0,y1,z-ris-.067,z-.041,True)
        bounds(st,honey,x0-.006,x1+.006,y0-(.028 if i<6 else 0),y1+(.028 if i>=12 else 0),z-.041,z)
        yy=y0+.024 if i<6 else y1-.024
        bounds(st,darkoak,x0+.04,x1-.04,yy-.004,yy+.004,z-.002,z+.0004)
        simple[st[1]][-1][-1]=z
    else:
        a=pi-(i-6)*pi/6;c=a-pi/6
        for j in range(5):
            al=a+(c-a)*j/5;be=a+(c-a)*(j+1)/5
            for depth,high,mat0 in [(z-ris-.065,z-.04,oakY),(z-.04,z,honey)]:
                pp=[(sx+r*cos(t),sy+r*sin(t),zz) for zz in [depth,high] for r,t in [(inner,be),(outer,be),(outer,al),(inner,al)]]
                mesh(st,mat0,pp,cube)
        
        # Store inscribed oriented box data separately at export for the turn.
rod(st,doorwood,(sx,sy,.7),(sx,sy,3.143),.079,n=24)
k=item(STAIR,'Attic_Banister')
for side in [-1,1]:
    xx=sx+side*(outer-.037)
    def railpt(u):
        return (xx,7.725+u*1.8,1.064+(u*6 if side==-1 else 18-u*6)*ris)
    beam(k,oakY,railpt(0),railpt(1),.073,.082)
    for j in range(12):
        x,y,z=railpt(j/12)
        box(k,honey,x,y,z-.49,.051,.051,1.02)
    x,y,z=railpt(0)
    box(k,doorwood,x,y,z-.46,.109,.109,1.186)
    mound(k,honey,x,y,z+.181,.074,.074,.071)
    def midrail(u):return (sx+side*.069,7.725+u*1.8,railpt(u)[2])
    beam(k,honey,midrail(0),midrail(1),.082,.086)
    for j in range(13):
        x,y,z=midrail(j/12)
        box(k,oakY,x,y,z-.51,.046,.046,1.03)
for j in range(26):
    def point0(u):
        t=pi-pi*u;return (sx+1.096*cos(t),sy+1.096*sin(t),1.064+(6+6*u)*ris)
    beam(k,honey,point0(j/26),point0((j+1)/26),.075,.084)
    x,y,z=point0(j/26);box(k,oakY,x,y,z-.505,.047,.047,1.026)
# guard behind the second flight and the raised attic perimeter
balustrade('Attic', (2.471,7.792),(2.471,9.75))





