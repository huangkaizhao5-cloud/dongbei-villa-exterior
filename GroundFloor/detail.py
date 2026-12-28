# Interior components, coordinates in metres. +X points to the bedheads.
linen=mat('棉麻被芯','f8f9f9',.826,texture=218)
sheet=mat('白色床单','e7e6df',.779,texture=176)
drape=mat('铅灰色遮光帘','666872',.8,texture=113)
cherry=timber('樱桃木内窗','4a2012','9b5831')
nickel=mat('哑光镍','b2b5ba',.264,.66)
def pathrod(k,m,pts,r,n=9):
    for a,c in zip(pts,pts[1:]):rod(k,m,a,c,r,n=n)
def opening(name,t,width,z0,z1,split=.275):
    k=(V0,name+' · 实木内框')
    for u in [-width/2+.039,-width*split,width*split,width/2-.039]:
        box(k,cherry,u,.155,(z0+z1)/2,.081,.104,z1-z0,t)
    for z in [z0+.039,z1-.039]:box(k,cherry,0,.155,z,width,.104,.078,t)
    for sign in [-1,1]:
        L0=width*(.5-split);u=sign*(width-L0)*.5
        box(k,cherry,u,.155,z1-.5,L0,.113,.095,t)
        for edge in [-1,1]:box(k,cherry,u+edge*(L0/2-.061),.177,(z0+z1-.5)*.5,.035,.091,z1-z0-.55,t)
        for z in [z0+.075,z1-.563]:box(k,cherry,u,.173,z,L0-.117,.087,.05,t)
        u=sign*(split*width+.066)
        pathrod(k,bla,[t(u,.204,1.42),t(u,.273,1.42),t(u,.28,1.291)],.012)
    box(k,ivory,0,.188,z0-.023,width+.138,.295,.054,t)
    box((V2,name+' · 窗帘盒'),paint,0,.41,2.88,4.26,.334,.296,t)
    for sign in [-1,1]:
        vs=[];fs=[]
        for j in range(39):
            v=j/38
            for i in range(91):
                f=i/90
                x=sign*(width/2-.042+.643*f+.059*sin(v*2.98)*(.72-f))
                y=.378+(.052+.016*sin(v*pi))*sin(51*f+.38*cos(2*v+f*6))+.013*sin(25*f+v*1.7)
                vs.append(t(x,y,.013+2.849*v+.016*cos(43*f)*(1-v)**5))
                if j*i:
                    q=j*91+i;fs.append((q-92,q-91,q,q-1))
        mesh((V3,name+' · 落地窗帘'),drape,vs,fs)
opening('卧室 B',frame(11.72,2.7,0),2.48,.79,2.54)
opening('卧室 A',frame(11.654,13.6,pi),2.416,.741,2.583)
# Landscape print in the long black frame above each bed
art=[mat('原野'+str(i),c,.72,texture=63) for i,c in enumerate(['a4bbc7','8a9da3','6e817e','90814b','d3a03b','e5b64a','c89337','a4772e','695b2d','554327'])]
def horizon(side,y):
    k=(V3,side+' · 秋色'); T=frame(13.729,y,-pi/2)
    box(k,bla,0,0,1.743,1.659,.034,.417,T)
    box(k,art[0],0,-.019,1.743,1.636,.007,.397,T)
    for j in range(1,10):
        vs=[];fs=[]
        for i in range(142):
            x=(i/141-.5)*1.625
            z=1.85-.031*j+.018*sin(x*9+j*.82)+.012*cos(x*17-j*3)+rr(-.008,.008)
            vs.extend([T(x,-.023-j*.0006,1.55),T(x,-.023-j*.0006,max(1.551,z))])
            if i:fs.append((2*i-2,2*i,2*i+1,2*i-1))
        mesh(k,art[j],vs,fs)
    for j in range(145):
        x=rr(-.79,.79);z=rr(1.557,1.701)
        mesh(k,R.choice(art[4:]),[T(x,-.03,z),T(x+.012,-.03,z),T(x+.006,-.03,z+rr(.002,.013))],[(0,1,2)])
    for j in range(5):
        x=-.44+.083*j
        for f in [-1,1]:beam(k,bla,T(x,-.031,1.769),T(x+.018*f,-.031,1.785),.0028)
def duvet(name,cx,cy):
    # Variable roll-over, tuck beneath mattress and shallow quilted folds.
    k=(V3,name+' · 床品')
    vs=[];fs=[];nx0=99;ny0=115
    for i in range(nx0):
        f=i/(nx0-1)
        for j in range(ny0):
            g=j/(ny0-1);u=g*2-1
            x=cx-1.052+1.524*f
            y=cy+.974*u
            q=.014*sin(x*29+sin(y*12))+.011*cos(y*25+sin(9*x))+.011*sin(13*y+9*x)+.007*sin(17*x-y*8)
            q+=.012*math.cos(63*f+2*sin(12*g))*u**4+.023*sin(22*g+2*f)*f**3+.017*sin(11*f+7*g)
            z=.653+.115*math.exp(-((f-.904+.038*sin(4*u))/.082)**2)+q
            if abs(u)>.894:
                t=(abs(u)-.894)/.106;y-=math.copysign(.051*t**2,u)
                z-=.235*t**2
            if f<.06:z-=.105*(1-f/.06)**2
            x+=.059*sin(7*g+2)*f**4+.02*sin(22*g)*(f**6+(1-f)**6)
            vs.append((x,y,z))
            if i*j:
                a=i*ny0+j;fs.append((a-ny0-1,a-1,a,a-ny0))
    mesh(k,linen,vs,fs)
def room(name,idx,sg):
    _,_,_,x,y,_,w,*_=parts[idx];y-=.4 if sg>0 else 2.76;k=(V3,name+' · 榉木床')
    box(k,wal,12.593,y,.231,2.21,1.841,.182)
    for cx in (11.59,13.578):
        for sy in [-.803,.803]:box(k,wal,cx,y+sy,.125,.075,.073,.25)
    soft(k,wal,13.684,y,.563,.118,1.923,.972,p=.167)
    soft((V3,name+' · 床品'),sheet,12.61,y,.452,2.107,1.766,.27,p=.195)
    for dy in (-.419,.419):
        soft((V3,name+' · 床品'),linen,13.336,y+dy,.679,.565,.792,.267,tilt=rr(-.052,.052),roll=-.169,p=.515,wrinkle=2.15)
    duvet(name,12.607,y)
    horizon(name,y)
    k=(V3,name+' · 床头柜');cy=y+sg*1.283
    box(k,wal,13.42,cy,.292,.54,.492,.526)
    box(k,top,13.414,cy,.564,.595,.532,.043)
    for z in (.186,.42):
        box(k,wood,13.137,cy,z,.036,.451,.218)
        rod(k,bla,(13.115,cy,z+.046),(13.083,cy,z+.046),.02)
    for v in [-.097,.097]:
        box(k,ivory,13.735,cy+v,.768,.042,.134,.097)
        for u in [-.013,.013]:box(k,bla,13.709,cy+v+u,.768,.009,.005,.016)
    k=(V3,name+' · 空调'); yy=y-sg*.48
    soft(k,ivory,13.603,yy,2.599,.305,1.097,.34,p=.25)
    box(k,dark,13.469,yy,2.503,.051,.932,.045)
    box(k,ceil,13.445,yy,2.484,.025,.944,.026)
    box(k,steel,13.446,yy+.378,2.628,.011,.078,.023)
    k=(V3,name+' · 衣帽架');cy=3.992 if sg>0 else 12.399
    for sy in [-.41,.41]:
        box(k,bla,10.048,cy+sy,.969,.037,.037,1.923)
        box(k,bla,10.048,cy+sy,.032,.51,.037,.044)
    for z in [.17,.371,1.811,1.941]:rod(k,bla,(10.048,cy-.428,z),(10.048,cy+.428,z),.02)
    for i in range(5):box(k,wal,10.048,cy+(i-2)*.16,.196,.469,.145,.042)
    for i in range(4):
        t=frame(10.048,cy+(.081*i-.183),-.11*i)
        pathrod(k,steel,[t(.028,0,1.808),t(.019,0,1.846),t(-.027,0,1.846),t(-.038,0,1.819),t(0,0,1.745)],.004)
        pathrod(k,ash,[t(-.213,0,1.651),t(0,0,1.75),t(.213,0,1.651),t(-.213,0,1.651)],.011)
room('卧室 B',146,1)
room('卧室 A',153,-1)
flush()
for ob in cols[V3].objects:
    if '床品' in ob.name:
        md=ob.modifiers.new('被褥包边','SOLIDIFY');md.thickness=.025;md.offset=-1


# Across the lane. A shallow context facade for the view from B.
faience=mat('街对面 · 淡米色石材','e3decb',.714)
pane=mat('街对面 · 淡蓝窗','a9c6d1',.23,.38)
k=(O,'卧室窗外 · 对街背景')
box(k,cement,22,-22.7,6.92,32,.56,15.45)
box(k,brick[4],22,-22.329,1.223,32,.27,3.956)
box(k,stone,22,-22.191,3.317,32,.479,.204)
box(k,snow,22,-22.188,3.472,32,.5,.106)
for j in range(3):
    for i in range(10):
        x=7.6+3.2*i;z=5.318+j*3.65
        box(k,faience,x,-22.349,z,3.182,.173,3.621)
        box(k,dark,x,-22.248,z,2.304,.071,1.738)
        for u in [-.912,0,.912]:
            w0=1.265 if u==0 else .389
            box(k,pane,x+u,-22.202,z-.183,w0,.052,1.193)
            box(k,pane,x+u,-22.202,z+.61,w0,.052,.293)
        if j==0:
            box(k,slate,x,-22.163,1.529,1.92,.083,1.128)
            for u in [-.62,0,.62]:box(k,pane,x+u,-22.113,1.529,.568,.028,1.051)
        if i%3==0:
            box(k,stone,x+1.52,-22.178,z,.169,.269,3.65)
            box(k,stone,x+1.054,-21.989,z-1.076,.754,.362,.512)
            rod(k,slate,(x+1.05,-21.816,z-1.076),(x+1.05,-21.78,z-1.076),.199,n=22)
# Sanitary fittings are indicative, the three rooms and openings follow ground.js
grout=mat('浅灰防滑地砖','b5b5b3',.495,texture=28)
mirror=mat('浴室镜','e4eaec',.056,.993)
def vanity(T0,name):
    k=(V3,name+' · 面盆')
    box(k,trim,0,0,.483,.523,.838,.639,T0)
    box(k,ivory,0,0,.832,.57,.903,.082,T0)
    soft(k,ivory,0,0,.893,.394,.614,.095,T0,p=.577)
    rod(k,steel,T0(0,0,.932),T0(0,0,.944),.026)
    pathrod(k,steel,[T0(.198,.092,.871),T0(.198,.092,1.107),T0(.01,.092,1.108)],.018)
    box(k,wal,.239,0,1.628,.04,.827,.892,T0)
    box(k,mirror,.211,0,1.628,.022,.773,.843,T0)
    for sy in [-.203,.203]:
        box(k,ash,-.261,sy,.497,.024,.395,.57,T0)
        box(k,bla,-.284,sy,.692,.029,.172,.017,T0)
def wc(T0,name):
    k=(V3,name+' · 座便器')
    soft(k,ivory,0,0,.22,.456,.31,.397,T0,p=.53)
    soft(k,ivory,-.081,0,.34,.549,.406,.238,T0,p=.75)
    soft(k,marble,-.081,0,.437,.491,.398,.036,T0,p=.79)
    soft(k,ivory,-.081,0,.464,.499,.401,.037,T0,p=.79)
    soft(k,ivory,.216,0,.541,.173,.391,.519,T0,p=.29)
    rod(k,nickel,T0(.213,0,.8),T0(.213,0,.812),.031,n=22)
def shower(T0,name):
    k=(V3,name+' · 淋浴区')
    box(k,glass,-.831,.275,1.02,.022,.797,2.039,T0)
    for sy in [-.118,.67]:box(k,steel,-.831,sy,1.016,.024,.024,2.023,T0)
    box(k,steel,-.831,.275,2.051,.026,.822,.032,T0)
    pathrod(k,nickel,[T0(0,0,.91),T0(0,0,2.215),T0(-.346,0,2.215),T0(-.346,0,2.164)],.015)
    rod(k,nickel,T0(-.346,0,2.173),T0(-.346,0,2.14),.127,n=32)
    rod(k,nickel,T0(0,-.169,.937),T0(0,.169,.937),.035)
    box(k,steel,-.489,.388,.023,.136,.141,.017,T0)
for name,yy in [('套卫 B',7.815),('套卫 A',9.245)]:
    block(V3,name+' · 地坪',grout,9.7,13.76,yy-.624,yy+.624,.001,.016)
    wc(frame(12.713,yy+.273,pi/2),name)
    vanity(frame(9.984,yy,pi),name)
    shower(frame(13.687,yy-.079,0),name)
block(V3,'公卫 · 地坪',grout,.1,2.961,11.233,13.364,.001,.016)
wc(frame(.445,11.825,pi),'公卫')
vanity(frame(2.229,11.516,-pi/2),'公卫')
shower(frame(.186,12.609,pi),'公卫')
# Frost the tall slit windows and the public WC part of the rear glazing.
frost=mat('隐私玻璃','a9bdbe',.465,.08,.112)
for yy in [7.815,9.245]:box((V3,'磨砂玻璃'),frost,13.839,yy,2.061,.009,.73,.783)
box((V3,'公卫磨砂玻璃'),frost,2.073,13.426,1.46,1.86,.018,2.479)
flush()


# Wrap-around kitchen. Preserve sink/hob axes, mirror the peninsula fronts into the kitchen.
quartz=mat('烟灰石英石','b9b8bc',.176,.074)
cabinet=timber('实木门板','8d3d1b','d88037','Z',.337)
rails=timber('橱柜横档','9e4a20','d98442','X',.314)
handle=mat('黄铜拉手','c8a272',.22,.72)
screen=mat('黑晶面板','0d1014',.162,.343)
def cabinet_row(T0,length,num,z0=.088,z1=.771,depth=.616,upper=False):
    k=(V7,'吊柜' if upper else '橱柜')
    size=length/num;h=z1-z0
    mm=ash if upper else cabinet
    bar=top if upper else rails
    box(k,mm,0,depth/2+.031,z0+h/2,length,depth,h,T0)
    if not upper:box(k,oak,0,.28,z0/2,length-.043,.407,z0,T0)
    for j in range(num):
        u=(j+.5)*size-length/2
        box(k,mm,u,.02,z0+h/2,size-.009,.043,h-.007,T0)
        box(k,mm,u,-.004,z0+h/2,size-.151,.025,h-.157,T0)
        for sign in [-1,1]:
            box(k,mm,u+sign*(size/2-.039),-.018,z0+h/2,.066,.044,h-.012,T0)
            box(k,bar,u,-.018,z0+h/2+sign*(h/2-.042),size-.136,.044,.069,T0)
            box(k,bar,u,-.024,z0+h/2+sign*(h/2-.085),size-.152,.019,.023,T0)
        u+=(-1 if j%2 else 1)*(size/2-.043)
        z=z0+.129 if upper else z1-.128
        for dz in [-.064,.064]:rod(k,handle,T0(u,-.035,z+dz),T0(u,-.071,z+dz),.009)
        rod(k,handle,T0(u,-.073,z-.074),T0(u,-.073,z+.074),.01)
# Narrow part of original house is 3.02 m across. It steps out to 4.65 at y=5.2.
cabinet_row(frame(-2.181,4.56,pi/2),1.928,4,depth=.562)
cabinet_row(frame(-1.467,3.92,pi),1.399,3,depth=.592)
cabinet_row(frame(-.731,4.712,-pi/2),1.536,3,depth=.604)
cabinet_row(frame(-3.79,6.316,pi/2),1.771,3,depth=.571)
cabinet_row(frame(-2.456,7.155,0),2.958,6,depth=.614)
cabinet_row(frame(-2.942,6.038,pi),1.698,3,depth=.545)
k=(V7,'石英台面')
for x0,x1,y0,y1 in [(-4.396,-3.73,5.471,7.824),(-3.73,-.916,7.073,7.824),(-3.73,-2.094,5.465,6.1),(-2.76,-2.094,3.301,5.465),(-2.094,-1.877,3.301,3.984),(-1.078,.023,3.301,3.984),(-1.877,-1.078,3.301,3.436),(-1.877,-1.078,3.846,3.984),(-.798,.023,3.984,5.524)]:
    block(V7,'石英台面',quartz,x0,x1,y0,y1,.771,.824)
# Upper cabinets and slim range hood
for xx in [-3.397,-1.465]:cabinet_row(frame(xx,7.433,0),.906,2,1.692,2.529,.348,True)
cabinet_row(frame(-2.433,7.433,0),1.007,2,2.107,2.529,.348,True)
box((V7,'吊柜收边'),ash,-2.436,7.606,2.548,2.885,.412,.044)
# Recessed basin with gooseneck tap
k=(V7,'不锈钢水槽')
for dx in [-.231,.231]:
    box(k,steel,-5.386+dx,5.4,.827,.026,.916,.18)
    box(k,steel,-5.386+dx,5.4,.917,.059,.933,.018)
for dy in [-.444,.444]:
    box(k,steel,-5.386,5.4+dy,.827,.465,.027,.18)
    box(k,steel,-5.386,5.4+dy,.916,.51,.041,.018)
box(k,nickel,-5.386,5.4,.744,.479,.919,.016)
rod(k,dark,(-5.41,5.42,.747),(-5.41,5.42,.758),.058,n=32)
rod(k,steel,(-5.693,5.4,.906),(-5.693,5.4,1.021),.036,n=28)
pathrod(k,steel,[(-5.693,5.4,.978)]+[(-5.556-.137*cos(a*pi/24),5.4,1.192+.163*sin(a*pi/24)) for a in range(25)]+[(-5.419,5.4,1.162)],.016,16)
rod(k,steel,(-5.693,5.43,1.004),(-5.693,5.488,1.104),.012)
k=(V7,'烟机与双眼灶')
hx=parts[432][3]
box(k,dark,hx,7.782,2.022,.75,.38,.286)
box(k,steel,hx,7.649,1.876,1.168,.656,.102)
box(k,screen,hx,7.311,1.876,1.153,.025,.089)
for j in range(5):box(k,ivory,hx-.097+j*.043,7.294,1.872,.015,.009,.007)
box(k,nickel,hx,7.613,.925,1.124,.546,.029)
for u in [-1,1]:
    x=hx+.311*u
    for z,r,m in [(.943,.161,bla),(.958,.124,steel),(.968,.097,bla),(.985,.056,dark)]:
        rod(k,m,(x,7.61,z),(x,7.61,z+.013),r,n=40)
    for j in range(5):
        a=2*pi*j/5
        beam(k,bla,(x+.089*cos(a),7.61+.089*sin(a),1.009),(x+.161*cos(a),7.61+.161*sin(a),.966),.023,.038)
    rod(k,nickel,(hx+.057*u,7.433,.932),(hx+.057*u,7.433,.972),.031,n=24)
k=(V7,'微波炉')
box(k,bla,-4.104,7.675,1.079,.595,.43,.337)
box(k,screen,-4.164,7.448,1.079,.446,.025,.275)
for z in [.92,1.234]:box(k,steel,-4.104,7.431,z,.596,.025,.018)
for j in range(6):
    for i in range(3):box(k,nickel,-3.916+i*.026,7.451,1.012+j*.024,.015,.012,.009)
rod(k,nickel,(-3.884,7.455,.97),(-3.884,7.427,.97),.027,n=16)
k=(V7,'双门冰箱')
box(k,ivory,-.55,7.413,1.018,.804,.786,2.035)
for z,h in [(.372,.674),(1.378,1.298)]:
    soft(k,ivory,-.55,6.974,z,.803,.118,h,p=.103)
    box(k,nickel,-.858,6.896,z,.029,.036,.321)
box(k,slate,-.55,6.979,.72,.792,.063,.018)
box(k,steel,-.329,6.908,1.873,.164,.021,.049)
txt(V7,'FROST',frame(-.329,6.893,0),0,0,1.873,.036,bla,dep=.001)
# The sink was on the side wall of the wider repository layout.
# Rotate it beneath the original south window. Slide the other appliances as units.
for (g1,n1),(vs1,fs1,ms1) in data.items():
    if g1!=V7:continue
    if n1=='不锈钢水槽':
        vs1[:]=[(-1.478-(y-5.4)*.901,3.641+(x+5.386)*.899,z-.083) for x,y,z in vs1]
    if n1=='橱柜':
        vs1[:]=[(x,y,z-.129 if -1.891<x<-1.047 and 3.301<y<3.855 and z>.63 else z) for x,y,z in vs1]
    if n1=='烟机与双眼灶':
        vs1[:]=[(-2.433+(x+3)*.868,y-.179,z-.083 if z<1.4 else z) for x,y,z in vs1]
    if n1=='微波炉':
        vs1[:]=[(x+.772,y-.181,z-.083) for x,y,z in vs1]
    if n1=='双门冰箱':
        vs1[:]=[(x,y-.2,z) for x,y,z in vs1]
# electric fire faces the sitting room
k=(V7,'电壁炉');T0=frame(-.036,4.404,pi/2)
box(k,cream,0,.306,.389,2.184,.628,.77,T0)
box(k,screen,0,-.024,.446,1.95,.038,.627,T0)
for sg in [-1,1]:
    for delta,m in [(0,stone),(.048,ivory),(.073,ash)]:
        box(k,m,sg*(.982+delta),-.043,.45,.04,.047, .684+2*delta,T0)
        box(k,m,0,-.043,.45+sg*(.318+delta),1.971+2*delta,.047,.041,T0)
    for j in range(4):box(k,dark,0,-.054,.164+j*.019,1.787,.015,.008,T0)
fire=[mat('壁炉余烬'+str(i),col,.54,0,ev) for i,(col,ev) in enumerate([('6b1210',.52),('e53008',1.95),('fc6508',4.01),('ffc241',5.62)])]
box(k,fire[0],0,-.047,.483,1.773,.016,.398,T0)
for j in range(103):
    x=rr(-.828,.83);h=rr(.034,.246)
    for i in range(3):
        w=rr(.019,.056);a=-.056-i*.004
        mesh(k,fire[i+1],[T0(x-w,a,.291),T0(x+w,a,.291),T0(x+.022,a,.297+h*.56),T0(x+rr(-.05,.05),a,.297+h)],[(0,1,2,3)])
        h*=.593
for j in range(29):
    x=rr(-.797,.797)
    rod(k,R.choice([fire[0],dark,fire[1]]),T0(x-.078,-.067,.315),T0(x+.075,-.067,.324+rr(-.017,.046)),.026)
for j,m in enumerate([ivory,bla]):
    x=-.393;y=3.645+.31*j
    k=(V7,'电热水壶')
    rod(k,bla,(x,y,.907),(x,y,.939),.108,n=30)
    rod(k,m,(x,y,.932),(x,y,1.191),.102,.084,32)
    rod(k,bla,(x,y,1.186),(x,y,1.208),.077,.042,26)
    rod(k,m,(x-.048,y,1.121),(x-.142,y,1.178),.05,.021,20)
    pathrod(k,bla,[(x+.081,y,1.167),(x+.145,y,1.164),(x+.148,y,1.019),(x+.089,y,.991)],.016)
    box(k,nickel,x,y-.095,1.066,.019,.013,.147)
for j in range(6):rod((V7,'碗碟'),ivory,(-4.031,6.616,.828+j*.018),(-4.031,6.616,.867+j*.018),.085,.127,30)
for x in [-3.507,-1.435]:
    box((V7,'插座'),ivory,x,7.809,1.257,.232,.038,.108)
    for j in [-1,1]:
        for u in [-1,1]:box((V7,'插座'),dark,x+j*.05+u*.014,7.791,1.255,.006,.009,.017)
flush()


for ob in cols[V7].objects:
    if ob.name=='FROST':ob.location.y-=.2
    if ob.name=='电热水壶':ob.location.z-=.083
# Screens, display wall and house-shaped toy shelves
k=(V8,'电视及机顶盒')
for i in [324,325]:
    _,_,_,x,y,z,w,d,h,*_=parts[i]
    box(k,bla if i==324 else screen,x,y,z,w,d,h)
box(k,bla,9.46,3.8,1.52,.119,.468,.586)
box(k,top,9.218,3.876,.608,.472,2.57,.078)
for y in [2.622,5.13]:box(k,ash,9.218,y,.292,.443,.055,.587)
for z in [.29,.41,.53]:
    box(k,ivory,9.467,3.836,z,.029,1.258,.128)
    for j in range(6):box(k,slate,9.446,3.836,z-.044+j*.018,.012,1.219,.006)
box(k,bla,9.163,3.425,.678,.177,.227,.057)
box(k,steel,9.134,4.26,.675,.084,.185,.05)
for j in range(2):
    pathrod(k,bla,[(9.41,3.71+.213*j,1.013),(9.444,3.72+j*.222,.812),(9.441,3.785+.158*j,.735),(9.413,3.478+.706*j,.694),(9.22,3.416+.774*j,.65)],.006)
k=(V8,'木屋展柜')
for z in [.534,.914,1.333,1.826,2.264]:box(k,top,9.265,1.234,z,.35,1.853,.032)
for y in [.328,2.14]:box(k,ash,9.265,y,1.394,.35,.033,1.751)
for sy in [-1,1]:beam(k,wal,(9.265,1.235+.956*sy,2.239),(9.265,1.235,2.641),.405,.034)
toys=[mat('积木'+str(i),c,.28) for i,c in enumerate(['bd2c22','d58a19','f7c731','186644','2461a9','e6dcc4','802221'])]
def car(y,z):
    k=(V8,'木屋 · 小汽车')
    box(k,R.choice(toys),9.217,y,z+.055,.118,.222,.066)
    box(k,R.choice(toys),9.218,y+.028,z+.114,.102,.118,.062)
    box(k,pane,9.162,y+.028,z+.12,.008,.088,.034)
    for dy in [-.067,.067]:
        rod(k,bla,(9.14,y+dy,z+.037),(9.293,y+dy,z+.037),.034,n=16)
        rod(k,ivory,(9.136,y+dy,z+.037),(9.146,y+dy,z+.037),.015,n=16)
for j,(lo,hi) in enumerate(zip([.534,.914,1.333,1.826],[.914,1.333,1.826,2.264])):
    slots=[.328]+[[.748,1.219,1.713],[.945,1.64],[.741,1.299,1.593],[.902,1.331,1.809]][j]+[2.14]
    for a,c in zip(slots,slots[1:]):
        if a>.33:box(k,ash,9.265,a,(lo+hi)/2,.343,.026,hi-lo)
        if j==0 or rr(0,1)<.48:
            car((a+c)/2,lo+.016)
            if c-a>.53:box(k,R.choice(toys),9.231,c-.088,lo+.091,.14,.111,.15)
        else:
            y=(a+c)/2
            box(k,R.choice(toys),9.237,y,lo+.155,.151,.215,.274)
            box(k,ivory,9.154,y,lo+.157,.015,.19,.201)
            for dz in [.12,.156,.233]:box(k,R.choice(toys),9.144,y,lo+dz,.009,.141,.02)
for j in range(3):car(.949+j*.284,2.28)
for j in range(2):
    x=8.89+.508*j
    for y in [.51,.811]:
        for a in [-.189,.189]:box((V8,'儿童小椅'),toys[4],x+a,y,.156,.029,.031,.306)
    for a in [-.189,.189]:box((V8,'儿童小椅'),toys[3],x+a,.51,.43,.029,.031,.32)
    for i in range(4):
        box((V8,'儿童小椅'),toys[i],x,.546+i*.078,.297,.413,.073,.029)
        if i<3:box((V8,'儿童小椅'),toys[i],x,.506,.389+i*.073,.393,.032,.055)
# Door markers face down the corridor
for j,yy in enumerate([6.296,10.717]):
    t=frame(6.096,yy-.781,-pi/2)
    box((V0,'客房铭牌'),oak,0,-.027,1.913,.309,.038,.148,t)
    txt(V0,'A' if j else 'B',t,0,-.052,1.914,.127,ivory,'calibrib',.002)
    box((V0,'开关'),ivory,6.086,yy-.958,1.34,.039,.093,.098)
# A closed white return above the stair, base trim at bedroom wing
block(V2,'楼梯侧墙',paint,-.128,.111,7.38,11.219,3,6.24)
block(V2,'楼梯后墙',paint,.09,3.102,10.997,11.112,3.0,6.24)
block(U,'展柜收口',paint,6.071,6.101,.126,2.737,.101,3.017)
for x0 in [.572,5.628]:block(U,'弧窗柱包边',paint,x0-.198,x0+.198,.192,.41,0,6.17)
# Plants with curved, individually shaped leaf blades
greens=[mat('叶色'+str(i),c,.519) for i,c in enumerate(['16412a','345924','427339','468120','719939','99aa41','d3c886','563137'])]
soil=mat('盆土','3d2a20',.95,texture=36)
def plant(x,y,z,r,h,n=5,m=ivory,special=False,cordyline=False):
    k=(P,'盆栽 %.1f %.1f'%(x,y))
    ph=1.471*r
    rod(k,m,(x,y,z),(x,y,z+ph),.748*r,r,n=30)
    rod(k,m,(x,y,z+ph*.918),(x,y,z+ph),1.031*r,1.051*r,n=30)
    rod(k,soil,(x,y,z+ph),(x,y,z+ph+.003),.91*r,n=30)
    if m==forest:rod(k,handle,(x,y,z+ph*.248),(x,y,z+ph*.397),.834*r,.867*r,n=28)
    for a in range(n):
        az=a*2.39996;reach=r*rr(.49,1.768);hh=(h-ph)*rr(.615,1)
        p0=V((x,y,z+ph));p1=p0+V((cos(az)*reach,sin(az)*reach,hh*.846))
        rod(k,greens[1],p0,p1,r*.031,r*.012,n=6)
        for j in range(12):
            f=rr(.34,1) if not cordyline else rr(.931,1.056)
            start=p0.lerp(p1,f);al=az+j*2.41
            length=min(r*rr(1.27,2.47),h*.323) if not cordyline else r*rr(1.44,2.52)
            width=length*(rr(.137,.259) if not cordyline else .048)
            dx=V((cos(al),sin(al),0));dy=V((-sin(al),cos(al),0))
            vs=[];fs=[];slope=rr(.27,.81) if not cordyline else rr(.69,1.55)
            for q in range(8):
                u=q/7
                center=start+length*(u*dx+V((0,0,u*slope-(1.52 if cordyline else .384)*u**2)))
                for sign in [-1,0,1]:
                    vs.append(center+width*sin(pi*u)**.797*(sign*dy+V((0,0,.37*abs(sign)))))
                if q:
                    k0=q*3
                    fs.extend([(k0-3,k0,k0+1,k0-2),(k0-2,k0+1,k0+2,k0-1)])
            mesh(k,greens[7 if cordyline else (6 if special and j%3==1 else R.randrange(5))],vs,fs)
for j in [-1,0,1]:plant(tx+j*.694,ty-.13,.874,.091 if j else .079,.506 if j else .62,2 if j else 3,forest if j else ivory,j!=0)
plant(1.727,6.61,.001,.166,1.69,8)
plant(5.677,2.364,.001,.146,1.21,4,ivory,False,True)
plant(5.777,9.808,.001,.148,1.398,5)
plant(.619,.513,.001,.131,1.116,5)
plant(-2.388,3.463,.828,.091,.371,2,wal)
plant(-2.099,3.455,.828,.072,.285,3,ivory)
plant(-4.108,7.275,.828,.114,.499,4,forest)
plant(9.914,6.64,.018,.161,1.216,5)
plant(1.667,9.406,0,.135,1.239,6,forest)
# Thin laptop, table card and mouse
k=(V6,'桌上小物')
box(k,nickel,tx-1.219,ty+.093,.887,.339,.251,.022)
box(k,bla,tx-1.219,ty+.074,.899,.308,.136,.004)
soft(k,bla,tx-.96,ty+.139,.893,.06,.092,.035)
for i in range(5):
    for j in range(12):box(k,slate,tx-1.35+j*.024,ty+.025+.023*i,.903,.02,.017,.003)
box(k,teal,tx+.316,ty+.043,.983,.156,.031,.209)
txt(V6,'12',frame(tx+.316,ty+.066,pi),0,0,.996,.068,ivory,'calibrib',.001)
box((V5,'纸巾盒盖'),ash,4.55,5.4,.707,.241,.176,.009)
for i in range(4):
    T0=frame(6,9.5,i*pi*.5)
    for j in range(13):
        u=(j-6)*.066
        box((V9,'麻将牌'),ivory,u,.328,.856,.061,.045,.046,T0)
        box((V9,'麻将牌'),teal,u,.328,.884,.061,.045,.014,T0)
for j in range(13):
    x,y=6+rr(-.203,.203),9.5+rr(-.239,.233)
    t=frame(x,y,rr(0,3.14))
    box((V9,'麻将牌'),ivory,0,0,.85,.077,.054,.031,t)
    for u in [-.02,.02]:rod((V9,'麻将牌'),R.choice([wine,forest]),t(u,0,.865),t(u,0,.867),.008)
flush()

