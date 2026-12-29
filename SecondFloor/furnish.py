# Soft furnishings. Bedheads in E face west, C/D face east.
slatecloth=mat('银灰遮光帘','817f82',.71,texture=145)
mint=mat('墨绿色釉','164d49',.23,.091)
terracotta=mat('陶土红','a14128',.55)
skyblue=mat('瓶身蓝','628899',.31)
glen=mat('远山黛','334645',.58)
weave=mat('驼色织物','aa8162',.86,texture=136)
def curtain(tag,T,span,high,closed=False):
    k=item(FAB,'Drape_'+tag)
    for sign in [-1,1]:
        pts=[];ff=[];nx=93;ny=30
        for j in range(ny+1):
            v=j/ny
            for i in range(nx+1):
                u=i/nx
                a=.003 if closed else span*.5-.51-.065*(1-v)
                x=sign*(a+u*(span*.5-a)+.028*sin(v*3.24)*sin(u*6.18))
                y=.397+(.057+.018*sin(pi*v))*sin((75 if closed else 36)*u+.51*sin(v*3+u*4))+.013*cos(u*19+v*2)
                z=.015+v*(high-.095)+.012*cos(u*40)*(1-v)**6
                pts.append(T(x,y,z))
                if i*j:
                    q=j*(nx+1)+i; ids=(q-nx-2,q-nx-1,q,q-1);ff.append(ids if sign<0 else ids[::-1])
        mesh(k,slatecloth,pts,ff)
    box(item(EQUIP,'Cornice_'+tag),paint,0,.365,high-.074,span+.136,.331,.171,T)
def blinds(tag,T,w,lo,hi):
    k=item(FAB,'Blind_'+tag)
    for a,c in steps(lo,hi,round((hi-lo)/.027)):
        box(k,darkoak,0,0,(a+c)/2,w,.031,.004,lambda u,v,z:T(u,.276+v*.673,z+v*.74))
    for i in [-1,1]:box(k,honey,i*w*.384,.293,(lo+hi)/2,.009,.003,hi-lo,T)
    box(k,oakY,0,.276,hi,w+.04,.046,.047,T)
curtain('Family',frame(-4.65,10.51,-pi/2),2.993,2.97,True)
curtain('FrontE',frame(-1.644,5.2,0),2.842,2.97)
curtain('BackE',frame(-2.332,12.35,pi),3.889,2.97)
blinds('E',frame(-4.65,7.035,-pi/2),1.606,.84,2.523)
for name,Y0,t in [('C',11.601,frame(8.254,13.6,pi)),('D',4.72,frame(8.32,2.7,0))]:
    curtain(name,t,3.395,2.694)
    blinds(name,frame(10.6,Y0,pi/2),1.574,.857,2.449)
def cabinet(g,tag,x,y,rot):
    T=frame(x,y,rot);k=item(g,'Cabinet_'+tag)
    for v in [-.231,.231]:
        box(k,honey,0,v,.324,.455,.028,.601,T)
    for z in [.067,.357,.615]:box(k,honey,0,0,z,.463,.511,.032,T)
    box(k,oakY,.188,0,.31,.046,.461,.592,T)
    box(k,honey,-.011,0,.476,.403,.448,.199,T)
    box(k,brass,-.216,0,.506,.012,.171,.018,T)
    box(k,ivory,0,0,.639,.479,.522,.018,T)
def bed(g,tag,x,y,W,rot):
    T=frame(x,y,rot)
    k=item(g,'Bed_'+tag)
    for u in [-.942,.962]:
        for v in [-W/2+.08,W/2-.08]:
            box(k,oakY,u,v,.136,.095,.089,.272,T)
    box(k,honey,0,0,.23,2.118,W+.072,.134,T)
    for z in [.426,.808]:box(k,oakY,1.041,0,z,.094,W+.079,.376,T)
    soft(k,sheet,-.025,0,.415,2.062,W,.278,T,p=.17)
    for j in range(2 if W>1.32 else 1):
        u=(j-.5)*W*.466 if W>1.32 else 0
        soft(k,linen,.702,u,.655,.596,min(W*.462 if W>1.32 else .76,.824),.255,T,rr(-.076,.07),-.236,.516,2.06)
    # Folded duvet with an overhanging edge, stitched hem and gently gathered foot.
    k=item(g,'Quilt_'+tag)
    q=[];ff=[];nx=98;ny=104;rand=rr(-1,1)
    for i in range(nx+1):
        a=i/nx
        for j in range(ny+1):
            c=j/ny;v=2*c-1;d=max(0,(abs(v)-.854)/.146);e=max(0,(.085-a)/.085)
            x=-1.163+a*1.67+.046*cos(v*4+rand)*a**4+.021*sin(v*21)*e
            y=v*(W*.5+.139)-math.copysign(.075*d*d,v)
            z=.623-.231*d**2-.17*e**2+.086*math.exp(-((a-.911+.019*sin(5*v))/.063)**2)
            z+=.011*sin(18*x+rand+2*cos(7*y))+.009*cos(y*24+sin(7*x))+.007*sin(14*x-11*y)+.004*sin(41*x+5*cos(5*y))+.003*sin(62*y+sin(24*x))
            z+=.009*sin(x*56+3*sin(v*4))*v**4+.012*cos(42*v)*e
            q.append(T(x,y,z))
            if i*j:
                n=i*(ny+1)+j;ff.append((n-ny-2,n-1,n,n-ny-1))
    mesh(k,linen,q,ff)
    if tag in ['C','D']:
        # A single folded wool throw laid over the foot.
        k=item(g,'Runner_'+tag)
        mesh(k,emerald,[p+V((0,0,.015)) if isinstance(p,V) else tuple(V(p)+V((0,0,.015))) for p in q[12*(ny+1):35*(ny+1)]],[tuple(n-12*(ny+1) for n in f) for f in ff[12*ny:34*ny]])
def splitAC(tag,T):
    k=item(EQUIP,'HVAC_'+tag)
    soft(k,ivory,0,.385,2.422,1.053,.268,.331,T,p=.215)
    box(k,dark,0,.509,2.322,.925,.029,.046,T)
    box(k,ceil,0,.538,2.307,.954,.058,.019,T)
    box(k,nickel,.382,.519,2.461,.102,.015,.027,T)
    pathrod(k,ivory,[T(.509,.343,2.407),T(.595,.329,2.371),T(.63,.267,2.138),T(.689,.264,2.116),T(.781,.254,2.168),T(.84,.254,2.47)],.009)
def bench(g,tag,x,y,rot,w=1.18):
    k=item(g,'Bench_'+tag);T=frame(x,y,rot)
    box(k,honey,0,0,.393,.421,w,.047,T)
    for v in [-w/2+.046,w/2-.046]:
        for u in [-.156,.156]:beam(k,honey,T(u*1.163,v,.007),T(u,v,.379),.047)
bed(RE,'Family',-3.181,7.033,1.726,pi)
bed(RE,'Single',-3.045,10.535,1.147,pi)
cabinet(RE,'E1',-4.079,8.24,pi);cabinet(RE,'E2',-3.716,9.55,pi)
bench(RE,'E',-1.684,7.05,0)
splitAC('E',frame(-3.736,5.2,0))
for g,tag,cy,sign in [(RC,'C',11.775,-1),(RD,'D',4.701,1)]:
    bed(g,tag,9.116,cy,1.695,0)
    cabinet(g,tag,10.013,cy+1.173*sign,0)
    cabinet(g,tag+'Window',9.973,cy-1.115*sign,0)
    splitAC(tag,frame(6.2,cy-.438*sign,-pi/2))
    # Shallow open wardrobe with a raised luggage shelf, shelf brackets and hangers
    k=item(g,'Wardrobe_'+tag);T=frame(6.586,cy-.504*sign,0)
    for v in [-.523,.523]:
        box(k,honey,0,v,1.072,.523,.034,2.144,T)
    for z in [.095,.426,1.969,2.15]:box(k,oakY,0,0,z,.547,1.09,.04,T)
    box(k,oakY,-.245,0,1.117,.027,1.026,2.05,T)
    rod(k,dark,T(0,-.505,1.818),T(0,.505,1.818),.018)
    for j in range(5):
        v=(j-2)*.124
        pathrod(k,brass,[T(-.028,v,1.803),T(-.018,v,1.858),T(.025,v,1.851),T(.024,v,1.806),T(0,v,1.737)],.006)
        pathrod(k,honey,[T(-.186,v,1.628),T(0,v,1.748),T(.189,v,1.628),T(-.186,v,1.628)],.014)
    for j in range(2):
        soft(k,linen,.011,-.227,.492+j*.092,.386,.434,.087,T,p=.255)
    reuse(plant,g,'Plant_'+tag,9.966,cy+sign*1.173,.651,.069,.338,4,ivory,True)
# Shared circular table and two chairs in E
def seating(g,name,x,y,ang):
    reuse(chair,g,'Chair_'+name,frame(x,y,ang),g)
def bottle(g,name,x,y,z):
    k=item(g,'Water_'+name)
    for a,c,r0,r1,m in [(0,.143,.031,.032,skyblue),(.143,.179,.032,.014,skyblue),(.179,.198,.014,.014,skyblue),(.194,.211,.016,.016,teal),(.057,.125,.033,.033,ivory),(.057,.068,.034,.034,teal)]:
        rod(k,m,(x,y,z+a),(x,y,z+c),r0,r1,24)
cx=-2.337;cy=8.761;k=item(RE,'RoundTable_E')
rod(k,darkoak,(cx,cy,.724),(cx,cy,.764),.476,n=64)
for i in range(3):
    ang=i*2*pi/3+.158
    beam(k,darkoak,(cx+.391*cos(ang),cy+.391*sin(ang),.016),(cx+.231*cos(ang),cy+.231*sin(ang),.739),.056)
seating(RE,'E1',cx-.682,cy,pi/2-.11)
seating(RE,'E2',cx+.687,cy,-pi/2-.13)
for j in range(3):bottle(RE,'E'+str(j),cx+.093*(j-1),cy-.094,.764)
# Sanitary modules stay inside the three suites. Re-use fixture craftsmanship, not merged room meshes.
for tag,yy in [('D',7.698),('C',9.133)]:
    reuse(vanity,BATH,'Vanity_'+tag,frame(6.593,yy,pi),tag)
    reuse(wc,BATH,'Toilet_'+tag,frame(7.442,yy+.291*(1 if tag=='D' else -1),pi/2 if tag=='D' else -pi/2),tag)
    reuse(shower,BATH,'Shower_'+tag,frame(10.297,yy+(-.058 if tag=='D' else .049),0),tag)
    for j in range(3):
        bottle(BATH,tag+'Soap'+str(j),6.527,yy+.291-.075*j,.878)
    k=item(BATH,'Towel_'+tag);T=frame(8.454,8.42,pi if tag=='D' else 0)
    pathrod(k,steel,[T(-.35,.083,1.25),T(-.35,.19,1.25),T(.35,.19,1.25),T(.35,.083,1.25)],.015)
    soft(k,cream,0,.19,1.001,.549,.079,.54,T,p=.162)
reuse(vanity,BATH,'Vanity_E',frame(1.448,11.453,-pi/2),'E')
reuse(wc,BATH,'Toilet_E',frame(2.672,11.815,0),'E')
reuse(shower,BATH,'Shower_E',frame(2.975,12.645,0),'E')
# Second-floor commons, from the walkthrough
k=item(HALL,'GatheringTable')
cx=2.76;cy=3.554
box(k,honey,cx,cy,.754,2.52,1.019,.064)
for sy0 in [-1,1]:
    box(k,oakY,cx,cy+.397*sy0,.675,2.369,.053,.112)
    for sx0 in [-1,1]:
        beam(k,honey,(cx+1.139*sx0,cy+.433*sy0,.009),(cx+1.093*sx0,cy+.391*sy0,.728),.079)
for tag,x,y,a in [('Left',1.089,3.554,1.536),('Right',4.433,3.554,-1.475),('BackL',2.237,4.334,.06),('BackR',3.326,4.376,-.107)]:
    seating(HALL,tag,x,y,a)
# Serving tray, green carafe, cups, laptop, notebooks.
k=item(HALL,'TeaTray')
rod(k,darkoak,(2.51,3.613,.79),(2.51,3.613,.816),.243,n=48)
k=item(HALL,'Carafe')
rod(k,mint,(2.481,3.55,.816),(2.481,3.55,1.077),.068,.057,32)
rod(k,nickel,(2.481,3.55,1.077),(2.481,3.55,1.109),.058,.061,32)
pathrod(k,mint,[(2.532,3.55,1.063),(2.591,3.55,1.044),(2.591,3.55,.92),(2.529,3.55,.906)],.013,14)
def cup(tag,x,y,z):
    k=item(HALL,'Cup_'+tag)
    rod(k,ivory,(x,y,z),(x,y,z+.084),.031,.047,28)
    rod(k,darkoak,(x,y,z+.084),(x,y,z+.085),.039,n=26)
    pathrod(k,ivory,[(x+.041,y,z+.074),(x+.067,y,z+.068),(x+.066,y,z+.032),(x+.032,y,z+.026)],.006)
for i,(x,y,z) in enumerate([(2.604,3.651,.816),(2.402,3.691,.816),(3.73,3.674,.788),(1.926,3.87,.788)]):cup(str(i),x,y,z)
k=item(HALL,'Laptop')
T=frame(3.29,3.821,pi+.14)
box(k,nickel,0,0,.798,.353,.242,.019,T)
box(k,dark,0,.042,.809,.308,.108,.004,T)
for i in range(5):
    for j in range(12):box(k,slate,-.141+.0255*j,.001+.02*i,.812,.022,.016,.003,T)
for m0,dy,w,h in [(bla,0,.35,.225),(glen,-.006,.333,.204)]:
    box(k,m0,0,0,0,w,.009,h,lambda x,y,z:T(x,.151+y+dy+.225*z,.919+z))
k=item(HALL,'Reading')
for j,m0 in enumerate([teal,terracotta,ivory]):
    T=frame(1.876,3.404,j*.158)
    box(k,m0,0,0,.803+.028*j,.219,.28,.025,T);box(k,sheet,.003,0,.803+.028*j,.219,.278,.018,T)
# TV and open console on the D partition
k=item(HALL,'TV')
box(k,bla,6.053,4.03,1.487,.077,1.432,.822)
screen=mat('待机屏幕','19212a',.157,.522)
box(k,screen,6.011,4.03,1.491,.012,1.401,.798)
box(k,nickel,6.003,4.03,1.086,.009,.05,.008)
k=item(HALL,'Console')
box(k,honey,5.893,4.03,.747,.412,1.68,.058)
for yy in [3.268,4.79]:
    for xx in [5.756,6.054]:box(k,oakY,xx,yy,.364,.055,.055,.727)
box(k,honey,5.893,4.03,.677,.367,1.527,.094)
box(item(HALL,'Receiver'),dark,5.859,4.219,.804,.229,.332,.048)
pathrod(k,dark,[(6.089,4.166,1.096),(6.092,4.156,.872),(5.94,4.217,.803)],.006)
reuse(plant,HALL,'Plant_TV',5.677,2.871,.003,.171,1.389,6,ivory,False,True)
reuse(plant,HALL,'Plant_Stair',2.05,7.095,.003,.166,1.227,5,ivory,True)
reuse(plant,HALL,'Plant_Landing',5.577,12.781,.003,.197,1.709,7,forest)
# Board-game storage opposite the television
k=item(HALL,'GameShelf')
for i in range(4):box(k,oakY,.394,4.079,.758+.405*i,.294,2.126,.042)
for i in range(6):box(k,honey,.394,3.037+.419*i,1.367,.303,.039,1.24)
covers=[mint,art[4],terracotta,glen,emerald,plum,ash,ivory]
for j in range(3):
    for i in range(5):
        if (i,j) in [(3,1),(0,0),(4,2)]:continue
        T=frame(.487,3.245+.419*i,0)
        z=.784+.405*j;h=rr(.221,.346);w=rr(.228,.353)
        k=item(HALL,'GameBox_%s%s'%(i,j))
        box(k,covers[(i+3*j)%8],-.056,0,z+h*.5,.154,w,h,T)
        box(k,white,.023,0,z+h*.723,.005,w*.775,.028,T)
        for p0 in [-1,0,1]:
            rod(k,covers[(i+3*j+p0+4)%8],T(.022,p0*.053,z+h*(.37+.1*p0)),T(.025,p0*.053,z+h*(.37+.1*p0)),.044,n=6)
# Landing bench and the plant rack next to the stairwell.
bench(HALL,'Rear',4.436,12.985,pi/2,1.533)
k=item(HALL,'PlantRack')
for yy in [8.073,8.916]:
    for xx in [5.675,6.03]:box(k,brass,xx,yy,.949,.023,.023,1.895)
for zz in [.132,.672,1.242,1.896]:box(k,honey,5.852,8.495,zz,.398,.92,.026)
for i,zz in enumerate([.145,.685,1.255]):
    reuse(plant,HALL,'Plant_Rack_'+str(i),5.823,8.483+(-.166 if i%2 else .129),zz,.101,.417,3,ivory,True)



