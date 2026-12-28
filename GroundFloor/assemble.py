# -*- coding: utf-8 -*-
# Blender 5.3, background only. Read original procedural shell, keep original files intact.
import json
from pathlib import Path
DIR=Path(__file__).resolve().parent
src=(DIR.parent/'villa.py').read_text('utf-8-sig')
def section(a,end):
    return src[src.index(a):src.index(end,src.index(a)+len(a))]
def run(code):
    exec(compile(code,'villa-component','exec'),globals())
run(src[:src.index('# Entrance at')].replace('if not clear:', 'if not clear and z0>3 and g!=A:').replace('colsN=0 if clear else','colsN=0 if clear or z0<3 or g==A else'))
out=DIR
plan=json.loads((DIR/'plan.json').read_text('utf-8'))
parts=plan['parts'];layout=plan['GROUND_LAYOUT']
s.name='唯乐 12 | 一楼与庭院'
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
U='16 · 一楼｜墙体及饰面';V1='17 · 一楼｜地坪';V2='18 · 一楼｜挑空及灯具';V3='19 · 一楼｜卧室及卫浴';V4='20 · 一楼｜木楼梯';V5='21 · 一楼｜起居';V6='22 · 一楼｜弧窗餐区';V7='23 · 一楼｜厨房';V8='24 · 一楼｜电视与展柜';V9='25 · 一楼｜棋牌';V0='26 · 一楼｜门与窗';P='27 · 一楼｜绿植';Q='28 · 一楼｜照明与机位';X='29 · 东翼｜客房外墙'
for n in [U,V1,V2,V3,V4,V5,V6,V7,V8,V9,V0,P,Q,X]:
    c=b.data.collections.new(n);s.collection.children.link(c);cols[n]=c;c.color_tag='COLOR_04'
pave=[cement,cement]
# Keep the original 12 facade, entry, west wing, dormer and principal roofs in world space.
# Changes to the source here are limited to the ground floor openings.
code=section('# Entrance at','# Removable floor')
code=code.replace("(-1.96,1.96,.19,2.71)","(-2.64,1.96,0,2.71)").replace("window((D,'后园落地窗'),rear,3.92,.19,2.71,4,.54)","window((D,'后园落地窗'),shift(rear,.264),3.392,.19,2.71,4,.54)")
code=code.replace("(.19,2.71,4)","(.19,2.71,5)")
code=code.replace('entry,-3.58,1.62,-.48,eave,[(-.76,.76,0,2.3)],False','entry,-3.58,1.62,-.48,eave,[(-.76,.76,0,2.3),(-3.58,-1.43,-.1,3.02)],False')
code=code.replace("[(2.86,2.36,3.797,5.872,[-.239,.305],.47)])","[(2.86,2.36,3.797,5.872,[-.239,.305],.47)],3.22)")
code=code.replace('for z in (.822,4.022)])','for z in (4.022,)],3.19)').replace('pipe(T,F,x,6.28)','pipe(T,F,x,6.28) if w!=Y else None')
run(code)
wall((C,'厨房退台侧墙'),frame(-4.65,5.2,0),0,1.63,-.44,3.22)
strip((C,'厨房退台勒脚'),cement,frame(-4.65,5.2,0),0,1.63,-.01,.26,-.73,-.224)
run(section('# cap front bay',"box((C,'厨房楼面')"))
run(section('# Slate roofs','flush()').replace('for x in [1.217,8.83,11.36]','for x in [1.217]'))
flush()
# The extension begins behind the bow. Retain the roof of the main building.
east=frame(10.6,2.7,pi/2)
facade((X,'东侧客房'),east,10.9,3.16,[(5.115,.702,1.665,2.46,1,0),(6.545,.702,1.665,2.46,1,0)])
facade((X,'卧室B前墙'),frame(6.2,2.7,0),4.4,3.16,[(2.12,2.48,.79,2.54,[-.275,.275],.50,True,False,True)])
facade((X,'卧室A后墙'),frame(10.6,13.6,pi),4.4,3.16,[(2.346,2.416,.741,2.583,[-.275,.275],.50,True,False,True)])
wall((X,'展柜背墙'),frame(6.352,0,pi/2),0,2.7,-.433,3.207)
band((X,'展柜背墙腰线'),frame(6.352,0,pi/2),0,2.71,3.18,.2)
for origin,L0,windows,tag in [(frame(6.2,2.7,0),4.4,[(2.12,2.067,3.97,5.503,[-.264,.264],.44)],'前'),
                            (east,10.9,[(u,1.46,4.03,5.566,2,.46) for u in (2.02,8.901)],'侧'),
                            (frame(10.6,13.6,pi),4.4,[(2.346,2.11,3.96,5.566,3,.44)],'后')]:
    facade((X,'客房二楼'+tag),origin,L0,6.04,windows,3.15)
# Short hipped roof, eaves visible from the front, lowered ridge and no vent slots.
def guest_roof():
    h=6.148;rtop=7.43
    vertices=[(5.964,2.379,h),(10.896,2.379,h),(10.896,13.921,h),(5.964,13.921,h),(8.43,4.845,rtop),(8.43,11.455,rtop)]
    k=(G,'客房翼 · 四坡小屋顶')
    for i,j,u0,v0 in [(0,1,4,4),(1,2,4,5),(2,3,5,5),(3,0,5,4)]:
        a,c,u,v=[V(vertices[ind]) for ind in (i,j,u0,v0)]
        beam(k,stone,a-V((0,0,.128)),c-V((0,0,.128)),.225,.215)
        beam(k,shadow,a-V((0,0,.251)),c-V((0,0,.251)),.165,.063)
        def pp(t,r):return a.lerp(c,t).lerp(u.lerp(v,t),r)
        mesh(k,slate,[a,c,v,u] if u0!=v0 else [a,c,u],[(0,1,2,3)] if u0!=v0 else [(0,1,2)])
        for ra,rb in steps(0,.998,11):
            lo=pp(0,rb);hi=pp(1,rb)
            for ta,tb in steps(0,1,max(1,round((hi-lo).length/.19))):
                tt=(ta+tb)*.5
                B0=pp(tt,ra);B1=pp(tt,rb)
                rod(k,R.choice(tiles),B0,B1,.091,.084,n=8)
        cols0=76;vs=[];fs=[]
        for row in range(24):
            for col in range(cols0+1):
                t=col/cols0;r=.016+row*.984/23
                q=pp(t,r)
                drift=.13+.017*sin(q.x*3+q.y)+.017*cos(q.y*4-q.x*.78)+rr(-.008,.008)
                vs.append(q+V((0,0,drift if row else .057)))
                if row*col:
                    n=len(vs)-1;fs.append((n-cols0-2,n-cols0-1,n,n-1))
        mesh((K,'客房翼 · 屋面积雪'),snow,vs,fs)
    for i,j in [(0,4),(1,4),(2,5),(3,5),(4,5)]:
        for ta,tb in steps(0,1,math.ceil((V(vertices[i])-V(vertices[j])).length/.346)):
            a,c=[V(vertices[i]).lerp(V(vertices[j]),t) for t in (ta,tb)]
            rod(k,slate,a,c,.129,.145,14)
            rod((K,'客房翼 · 斜脊积雪'),snow,a+V((0,0,.127)),c+V((0,0,.127)),.069,.078,12)
guest_roof()
pipe(frame(6.2,2.7,0),X,4.302,5.875)
pipe(frame(10.6,13.6,pi),X,.14,5.875)
flush()
# Keep original fence on the left. Enlarge the yard only on the room side.
run(section('# Courtyard grade','flush()').replace('9.41,5)','14.41,8)').replace('7.63,16.99,pi),14.41,7','12.63,16.99,pi),19.41,10').replace('(-6.78,7.63)','(-6.78,12.63)'))
def yard(x,y,z):return (x if x<=5.64 else 5.64+(x-5.64)*3.51,y,z)
for (g,n),(vs,fs,ms) in data.items():
    if n in ['庭院地面雪','院内堆雪']:vs[:]=[yard(*pt) for pt in vs]
data.pop((J,'地基'),None)
box((J,'地基'),cement,2.974,6.07,-.968,19.65,22.2,.774)
flush()
run(section('# Patio furniture','flush()'))
assert (cx,cy)==(1.392,-2.66) and abs(x-3.42)<.0001 and y==-2.75
# Rotate the set about the original table centre. The front fence runs east-west.
# Keep the parasol, its base and its snow cap fixed in the doorway composition.
for (group, name), (verts, _, _) in data.items():
    if (group == I and (name == '长桌 · 铸铁' or name.startswith('庭院椅 '))) or (
        group == K and name in {'桌面积雪', '桌面雪堆', '椅面雪堆'}
    ):
        verts[:] = [(cx + (py - cy), cy - (px - cx), pz) for px, py, pz in verts]
flush()
run(section('for a,c in steps(-6.91,7.74,32):','# Low raised beds'))
for key in list(data):
    if key[1]!='积雪立边':data[key][0][:]=[yard(*p) for p in data[key][0]]
flush()
# Only the distant skyline, no beds, trees, tree snow or branches in the courtyard.
run(section('# Low raised beds','for x,y,a,d in [(-4.88'))
run(section('for i in range(146):','# Lighting').replace('rr(31,48)','rr(52,78)').replace('range(146)','range(90)').replace('/146','/90'))
# materials
def timber(n,col,light,axis='Z',r=.38):
    m=mat(n,col,r);t=m.node_tree;new=t.nodes.new;link=t.links.new
    xyz=new('ShaderNodeTexCoord');scale=new('ShaderNodeVectorMath');scale.operation='MULTIPLY';scale.inputs[1].default_value={'Z':(19,19,1.38),'X':(1.2,22,17),'Y':(20,1.21,16)}[axis]
    tex=new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=1.9;tex.inputs['Detail'].default_value=5;tex.inputs['Roughness'].default_value=.628;tex.inputs['Distortion'].default_value=.489
    ramp=new('ShaderNodeValToRGB');q=ramp.color_ramp.elements
    q[0].position=.237;q[0].color=rgb(col);q[1].position=.72;q[1].color=rgb(light)
    bs=t.nodes.get('Principled BSDF');bump=new('ShaderNodeBump');bump.inputs['Strength'].default_value=.172;bump.inputs['Distance'].default_value=.0023
    link(xyz.outputs['Object'],scale.inputs[0]);link(scale.outputs[0],tex.inputs[0]);link(tex.outputs[0],ramp.inputs[0]);link(ramp.outputs[0],bs.inputs[0]);link(tex.outputs[0],bump.inputs['Height']);link(bump.outputs[0],bs.inputs['Normal'])
    for i,node in enumerate([xyz,scale,tex,ramp,bump]):node.location=(-1130+i*185,100-i*65)
    return m
paint=mat('象牙白乳胶漆','f4f1eb',.79);ceil=mat('石膏板','fcfcfa',.87);seam=mat('填缝剂','afa79f')
marble=mat('珍珠灰岩板','b6b1ad',.225);bla=mat('碳黑','191b1c',.33,.24);steel=mat('拉丝不锈钢','b8bec1',.245,.83)
ash=timber('白蜡木','aa703e','f5d69d');wal=timber('蜂蜜橡木','813818','ce8445');top=timber('长拼板','b6783b','f8da90','X',.233)
board=[timber('柚木 '+str(i),c,d,'X') for i,(c,d) in enumerate([('692e12','a7582d'),('9b4926','db8b4a'),('74321a','bd6035'),('97431d','c47138')])]
trim=timber('踢脚线','833f21','b4723c','Y')
slabs=[mat('柔光瓷砖'+str(i),c,.147) for i,c in enumerate(['e1ded7','e2dfda','dfdcd7','dfdbd5'])]
for m in slabs:
    t=m.node_tree;bs=t.nodes.get('Principled BSDF');tex=t.nodes.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=.78;tex.inputs['Detail'].default_value=6
    xyz=t.nodes.new('ShaderNodeTexCoord');mix=t.nodes.new('ShaderNodeMixRGB');mix.inputs[1].default_value=rgb('bdbaba');mix.inputs[2].default_value=m.diffuse_color
    t.links.new(xyz.outputs['Object'],tex.inputs[0]);t.links.new(tex.outputs[0],mix.inputs[0]);t.links.new(mix.outputs[0],bs.inputs[0])
    for i,node in enumerate([xyz,tex,mix]):node.location=(-800+i*210,0)
def block(g,n,m,a,c,y0,y1,z0,z1):box((g,n),m,(a+c)*.5,(y0+y1)*.5,(z0+z1)*.5,c-a,y1-y0,z1-z0)
def tile(n,a,c,y0,y1,mats,dx=.801,h=0):
    block(V1,n+'地基',seam,a,c,y0,y1,-.222,h-.009)
    for u in range(math.ceil((c-a)/dx)):
        for v in range(math.ceil((y1-y0)/dx)):
            x=a+dx*u;y=y0+dx*v
            if min(c-x,y1-y)<.008:continue
            block(V1,n,R.choice(mats),x+.0014,min(c,x+dx)-.0014,y+.0014,min(y1,y+dx)-.0014,h-.013,h)
tile('客厅通铺',0,6.2,0,13.6,slabs)
tile('厨房前段',-3.02,0,3.05,5.2,slabs)
tile('厨房后段',-4.65,0,5.2,7.916,slabs)
tile('客房',6.2,10.6,2.7,13.6,slabs)
tile('后门平台',3.716,6.565,13.6,15.9,pave,.599,-.022)
block(J,'平台基础',cement,3.716,6.565,13.59,15.9,-.684,-.22)
for x in [3.74,6.54]:box((J,'后门平台收边'),stone,x,14.75,.032,.107,2.3,.119)
box((J,'后门平台收边'),stone,5.14,15.86,.032,2.85,.094,.119)
bay=arc
for a,c in steps(-2.42,2.42,48):
    mesh((V1,'弧窗延伸'),slabs[1],[bay(a,.06,.001),bay(c,.06,.001),(3.1+c,.0,.001),(3.1+a,.0,.001)],[(0,1,2,3)])
for x in [0,6.2]:
    block(V1,'弧窗地脚',cement,x,x+.02,0,.143,-.54,.028)
# Remap room partitions and door swings, retaining the door and furniture components.
walls=[]
def internal(i,x0,x1,y0,y1):
    walls.append((x0,x1,y0,y1))
    block(U,'室内墙 '+str(i),paint,x0,x1,y0,y1,0,3.026)
    block(U,'踢脚线',trim,x0-.014,x1+.014,y0-.014,y1+.014,0,.102)
internal(15,-4.65,0,7.825,8.025)
internal(18,-.095,.095,6.85,7.93)
for j,(a,c) in enumerate([(2.7,5.696),(6.896,10.117),(11.317,13.59)]):
    internal(19+j,6.1,6.3,a,c)
for i,name,m,x,y,z,w,d,h,*rot in parts:
    if i in [25,26,27,28,29]:
        yp={8.4:7.1,10.2:8.53,12:9.96}[y]
        internal(i,x-3.4-w/2,x-3.4+w/2,yp-.09,yp+.09)
    if 42<=i<=81:
        g0=(i-42)//8
        x-=[3.4,3.4,3.4,3.4,.739][g0]
        y-=[2.483,1.004,2.04,1.3,1.84][g0]
        if g0==1 and (i-42)%8>=4:y=2*6.296-y
        if m=='wall':z=2.715;h=.63
        k=(V0,'木门 '+str((i-42)//8+1))
        box(k,{'wall':paint,'wood':wal,'lightWood':oak,'metal':bla}[m],x,y,z,w,d,h)
        if (i-42)%8==4:
            for a in [-.028,.028]:
                box(k,wal,x,y,.92,w+.015,d+.015,.048)
internal(30,2.961,3.161,11.085,11.41)
internal(31,2.961,3.161,12.51,13.586)
internal(32,0,3.161,11.031,11.231)
internal(33,-.1,.1,11.09,13.601)
for x in [4.53,5.734]:box((V0,'后门框'),wal,x,13.5,1.35,.096,.196,2.7)
for z in [.052,2.26,2.66]:box((V0,'后门框'),wal,5.135,13.507,z,1.197,.16,.098)
box((V0,'后门采光'),glass,5.136,13.52,1.35,1.12,.031,2.634)
rod((V0,'后门把手'),bla,(5.556,13.334,.886),(5.556,13.334,1.29),.019)
block(U,'未标注区 · 占位',paint,-4.398,0,8.025,12.085,-.14,3.018)
block(U,'预留区东墙',paint,-.1,.115,7.84,11.11,0,3.032)
# inside reveals and joinery
def liner(t,length,opens,depth=.226,ht=3.06,lo=0,group=U,n='内衬',curve=False):
    walls=sorted(set([lo,ht]+[u for x,w,y,z in opens for u in (y,z) if lo<u<ht]))
    for a,c in zip(walls,walls[1:]):
        p=0
        for x,w,y,z in sorted(opens):
            if a>=z or c<=y:continue
            if x-w/2>p:strip((group,n),paint,t,p,x-w/2,depth,.033,a,c,26 if curve else 1)
            p=x+w/2
        if p<length:strip((group,n),paint,t,p,length,depth,.033,a,c,30 if curve else 1)
    for x,w,y,z in opens:
        tt=shift(t,x)
        for xx in [-w/2,w/2]:box((group,n+' · 侧口'),wal,xx,depth*.72,(y+z)/2,.068,depth*.82,z-y,tt)
        for zz in [z,y]:
            if zz>0:strip((group,n+' · 窗台'),ash,tt,-w/2,w/2,depth*.81,depth*.87,zz-.026,zz+.032,30 if curve else 1)
liner(frame(6.352,0,pi/2),2.7,[],.252)
liner(frame(0,3.05,-pi/2),3.05,[(1.43,1.52,0,2.3)])
liner(frame(-3.02,3.05,0),3.02,[(1.54,2.155,.82,2.539)])
liner(frame(-3.02,5.447,-pi/2),2.397,[])
liner(frame(-4.65,5.2,0),1.862,[])
liner(frame(-4.65,7.92,-pi/2),2.72,[(.885,1.47,.83,2.48)])
liner(east,10.9,[(5.115,.702,1.665,2.46),(6.545,.702,1.665,2.46)])
liner(frame(6.2,2.7,0),4.4,[(2.12,2.48,.79,2.54)])
liner(frame(10.6,13.6,pi),4.4,[(2.346,2.416,.741,2.583)])
liner(frame(6.2,13.6,pi),6.2,[(1.066,1.21,0,2.7),(3.364,3.392,.19,2.71)],.233)
liner(frame(0,0,0),.755,[],.274,6.22)
liner(frame(5.445,0,0),.755,[],.274,6.22)
liner(shift(bay,-2.42),4.84,[(2.42,4.04,.19,2.71),(2.42,4.04,3.85,5.83)],.238,6.26,curve=True)
for j,(z0,z1) in enumerate([(.19,2.71),(3.85,5.83)]):
    for i in range(6 if not j else 5):
        u=((i/5-.5) if not j else [-.5,-.32,0,.32,.5][i])*4.04
        box((V0,'弧窗内框'),wal,u,.178,(z0+z1)/2,.09,.095,z1-z0,bay)
    for zz in [z0+.042,z1-.53,z1-.041]:strip((V0,'弧窗内框'),wal,bay,-2.02,2.02,.176,.095,zz-.045,zz+.045,40)
for u in [-1.044,-.604,.625,1.044]:box((V0,'厨房内框'),wal,-1.48+u,3.219,1.68,.068,.078,1.715)
box((V0,'厨房内框'),wal,-1.48,3.219,2.029,2.155,.069,.073)
for sign in [-1,1]:
    for v,col0 in [(.04,teal),(.178,wal)]:
        strip((V0,'弧窗侧开启扇'),col0,bay,*sorted([sign*1.214,sign*2.02]),v,.106,1.119,1.164,10)
# Floor and gallery cutouts
for a,c,y0,y1 in [(0,6.2,2.256,7.38),(0,.106,7.38,10.953),(3.078,6.2,7.38,10.953),(0,6.2,10.953,13.6),(-4.65,0,5.2,12.35),(6.2,10.6,2.7,13.6),(-3.02,0,3.05,5.2)]:
    block(V2,'挑空楼板',ceil,a,c,y0,y1,3.02,3.19)
block(V2,'阁楼底',ceil,0,6.2,-.1,13.6,6.17,6.4)
block(V2,'阁楼底',ceil,-4.65,0,5.2,12.35,6.17,6.4)
block(V2,'左侧梁',ceil,-.11,.134,3.05,7.91,2.768,3.039)
block(V2,'过厅梁',ceil,.128,6.17,7.168,7.38,2.734,3.032)
block(V2,'挑空正梁',ceil,0,6.182,2.192,2.418,2.79,3.203)
block(V2,'二楼衬墙',paint,.233,5.978,7.13,7.22,3.19,6.241)
liner(frame(0,5.2,-pi/2),5.2,[],.29,6.25,3.15,V2)
liner(frame(6.2,0,pi/2),7.43,[(2.22,1.28,4.022,5.742)],.234,6.25,3.15,V2)
def guard(a,c):
    k=(V2,'白橡栏廊')
    a,c=V(a),V(c)
    beam(k,wal,(*a,4.2),(*c,4.2),.081,.088)
    beam(k,wal,(*a,3.226),(*c,3.226),.094,.071)
    N=math.ceil((c-a).length/.14)
    for j in range(N+1):
        x,y=a.lerp(c,j/N);w=.105 if j%12==0 or j==N else .04
        box(k,wal,x,y,3.712,w,w,1.113 if w>.1 else .98)
        if w>.1:mound(k,ash,x,y,4.292,.068,.068,.072)
guard((.34,2.335),(5.936,2.335));guard((3.136,7.31),(3.136,9.861));guard((.14,7.31),(3.136,7.31))
# direct step, spindle and riser dimensions
for i,n,m,x,y,z,w,d,h,rx,ry,rz in parts[161:254]:
    k=(V4,'踏步与平台' if m=='wood' else '栏杆')
    if rx or rz:continue
    box(k,wal if m=='lightWood' else R.choice(board),x,y,z,w,d,h)
    if abs(h-.15)<.001:
        if i<203:
            box(k,wal,x,y-.191,z+.054,1.23,.065,.048)
            for xx in [.16,1.44]:box((V4,'栏杆'),wal,xx,y-.148,z+.526,.042,.042,.971)
        else:box(k,wal,x-.155,y,z+.059,.057,1.246,.042)
for x in [.16,1.44]:
    beam((V4,'扶手'),wal,(x,8.09,1.02),(x,11.362,2.655),.077,.077)
    box((V4,'起步柱'),wal,x,8.105,.542,.113,.116,1.083)
    mound((V4,'起步柱'),ash,x,8.105,1.134,.083,.083,.082)
for y in [11.31,12.59]:beam((V4,'扶手'),wal,(1.4,y,2.601),(3.807,y,4.203),.078)
block(V4,'转角墙',wal,.132,3.8,11.318,12.663,0,1.56)
for j in range(28):
    u=.132;hi=min(3.802,max(1.4,1.41+(.12*j-1.37)*1.5))
    while u<hi-.004:
        v=min(hi,u+rr(.287,.87));box((V4,'木饰面错缝'),R.choice(board),(u+v)/2,11.274,.06+j*.12,v-u-.003,.069,.118);u=v
for j in range(26):
    u=1.4
    while u<3.799:
        v=min(3.8,u+rr(.311,.875));box((V4,'时钟墙'),R.choice(board),(u+v)/2,11.213,.059+j*.118,v-u-.003,.124,.117);u=v
clock=(V4,'木挂钟');ct=frame(2.826,11.137,0)
rod(clock,top,ct(0,0,2.145),ct(0,-.047,2.145),.257,n=64)
for j in range(1,13):
    a=pi*j/6;txt(V4,str(j),ct,.208*sin(a),-.054,2.145+.208*cos(a),.053,oak,'calibrib',.001)
for x,z in [(.03,.125),(-.161,.048)]:beam(clock,bla,ct(0,-.064,2.145),ct(x,-.064,2.145+z),.012)
flush()
# softgoods
cream=mat('奶油织布','e4dbcb',.82,texture=124);spice=mat('焦糖皮革','c87134',.58,texture=107);latte=mat('杏色抱枕','d78246',.673,texture=100)
emerald=mat('墨绿布艺','196064',.72,texture=125);forest=mat('椅面松绿','163d33',.51,texture=48);ivory=mat('象牙釉','f8f4ef',.254)
sheer=mat('银灰窗帘','c4c6c5',.783,texture=115)
def soft(k,m,x,y,z,w,d,h,T=Id,tilt=0,roll=0,p=.33,wrinkle=0):
    vs=[];fs=[];N=44;nr=25
    def spow(x):return math.copysign(abs(x)**p,x)
    for j in range(nr+1):
        a=pi*(j/nr-.5)
        for i in range(N):
            t=2*pi*i/N
            xx=spow(cos(a))*spow(cos(t));yy=spow(cos(a))*spow(sin(t));zz=spow(sin(a))
            f=1+wrinkle*(.024*sin(xx*29+zz*3.4)+.022*sin(xx*58-2.2*zz)+.021*cos(xx*14+zz*7))*(abs(zz)**4)
            u=xx*w*.5;v=yy*d*.5*f;q=zz*h*.5*(1+.018*wrinkle*cos(xx*13+yy*3))
            v,q=v*cos(tilt)-q*sin(tilt),q*cos(tilt)+v*sin(tilt)
            u,q=u*cos(roll)+q*sin(roll),q*cos(roll)-u*sin(roll)
            vs.append(T(x+u,y+v,z+q))
            if j:
                c=(j-1)*N+i;d0=(j-1)*N+(i+1)%N;fs.append((c,d0,d0+N,c+N))
    mesh(k,m,vs,fs)
def sofa(x,y,w,angle,name):
    T=frame(x,y,angle);k=(V5,name);p=(V5,name+' · 靠枕')
    soft(k,cream,0,.055,.307,w,.974,.322,T,p=.195)
    soft(k,spice,0,.421,.698,w-.13,.304,.763,T,p=.278)
    for side in [-1,1]:
        soft(k,cream,(w/2-.096)*side,0,.508,.201,1.067,.734,T,p=.235)
        for v in [-.352,.355]:
            u=(w/2-.204)*side;rod(k,ash,T(u,v,.015),T(u,v,.239),.029,.044)
    n=4 if w>3 else 3
    for j in range(n):
        a=(w-.39)/n;u=(j-(n-1)/2)*a
        soft(p,spice,u,.241,.866,a-.01,.289,.713,T,-.165,rr(-.058,.058),.375,1.6)
        soft(p,latte,u,-.04,rr(.713,.78),a*rr(.74,.917),.202,rr(.332,.424),T,rr(-.46,-.25),rr(-.217,.235),.419,1.95)
    soft(k,spice,0,-.096,.493,w-.354,.838,.148,T,p=.232)
    def cover(n,m):
        q=m.node_tree;nn=q.nodes.new;link=q.links.new
        a=nn('ShaderNodeTexCoord');sep=nn('ShaderNodeSeparateXYZ');link(a.outputs['Object'],sep.inputs[0])
        def op(typ,val,num):
            nd=nn('ShaderNodeMath');nd.operation=typ;link(val,nd.inputs[0])
            if type(num)==float:nd.inputs[1].default_value=num
            else:link(num,nd.inputs[1])
            return nd.outputs[0]
        axis=0 if angle==0 else 1
        xy=op('PINGPONG',sep.outputs[axis],.182)
        yy=op('ADD',xy,sep.outputs[1-axis]);cmp=op('GREATER_THAN',op('PINGPONG',yy,.221),.11)
        mix=nn('ShaderNodeMixRGB');mix.inputs[1].default_value=rgb('075458');mix.inputs[2].default_value=rgb('fff4d8')
        link(cmp,mix.inputs[0]);link(mix.outputs[0],q.nodes.get('Principled BSDF').inputs[0])
    covermat=mat('青白波纹 '+name,'286967',.75,texture=114);cover(name,covermat)
    soft((V5,name+' · 盖毯'),covermat,0,-.112,.527,w-.385,.867,.107,T,p=.181)
    soft(p,latte,w/2-.469,-.218,.698,.626,.347,.219,T,-.14,.188,.56,1.18)
for j,i in enumerate([262,288]):
    _,_,_,x,y,z,w,*_=parts[i];sofa(x,y,w,pi/2 if j==0 else 0,['长沙发','双人位'][j])
# dining window
for side in [-1,1]:
    vs=[];fs=[]
    for j in range(33):
        t=j/32;factor=1-.613*math.exp(-((t-.41)/.142)**2)
        for i in range(46):
            f=i/45
            vs.append((3.1+side*(2.054+(.67*f-.34)*factor),.257+.092*sin(45*f+.315*sin(t*6))*factor,.04+t*5.933))
            if j*i:
                q=j*46+i;fs.append((q-47,q-46,q,q-1))
    mesh((V6,'银灰落地帘'),sheer,vs,fs)
    soft((V6,'束带'),sheer,3.1+side*2.064,.234,2.464,.393,.154,.118)
rod((V6,'轨道'),steel,(.72,.289,6.018),(5.51,.289,6.018),.033)
dining=layout['dining'];tx=12-dining['x']-.7;ty=dining['z']
def chair(T,g,high=0):
    k=(g,'橡木椅')
    for u in [-.198,.198]:
        for v in [-.181,.178]:
            beam(k,ash,T(u*1.245,v*1.39,.012),T(u,v,.463+high),.043)
        beam(k,ash,T(u,.188,.427+high),T(u,.257,.889+high),.043)
        beam(k,ash,T(u,-.214,.159+high*.5),T(u,.214,.159+high*.5),.041)
    beam(k,ash,T(-.206,.01,.174+high*.5),T(.206,.01,.174+high*.5),.044)
    soft(k,forest,0,0,.497+high,.508,.517,.089,T,.013,0,.246)
    soft(k,forest,0,.241,.817+high,.508,.097,.247,T,-.158,0,.317)
k=(V6,'弧窗原木长桌')
box(k,top,tx,ty,.827,3.256,1.043,.093)
for a in [-1,1]:
    for v in [-.449,.449]:box(k,bla,tx+a*1.467,ty+v,.401,.048,.048,.797)
    box(k,bla,tx+a*1.467,ty,.116,.048,.92,.047)
    box(k,bla,tx,ty+a*.445,.769,3.001,.043,.049)
box(k,bla,tx,ty,.128,2.98,.043,.038)
for i in range(4):chair(frame(tx+(i-1.5)*.732,1.231,rr(-.047,.047)),V6)
# coffee and mahjong
for i,n,m,x,y,z,w,d,h,*_ in parts[314:359]:
    if i<=322:
        if i==322:continue
        box((V5,'岩板茶几'),{'stone':marble,'black':bla,'white':ivory}[m],x,y,z,w,d,h)
    if 327<=i<358:
        box((V9,'麻将桌'),{'wood':wal,'dark':dark,'felt':forest,'white':ivory}[m],x,y,z,w,d,h)
for i in range(4):
    a=i*pi/2;chair(frame(6-1.061*sin(a),9.5+1.061*cos(a),a),V9)
for y in (4.68,6.12):
    for i in range(5):box((V5,'岩板茶几'),bla,4.55+.073*(i-2),y,.278,.016,.025,.51)
for x in (4.24,4.86):box((V5,'岩板茶几'),bla,x,5.4,.033,.036,1.45,.036)
soft((V5,'抽纸'),cream,4.55,5.396,.728,.145,.027,.107,tilt=-.34)
box((V5,'遥控'),bla,4.703,5.768,.592,.061,.18,.021)
for i in range(6):box((V5,'遥控'),cement,4.703,5.714+.021*i,.605,.044,.01,.006)
flush()
run((DIR/'detail.py').read_text('utf-8-sig'))
# LIGHT RIG
run(section('# Lighting','cams=['))
run(section('sun=b.data.lights','def setup('))
ramp.color_ramp.elements[0].color=rgb('bdd4ea');ramp.color_ramp.elements[1].color=rgb('6c9fcf')
bg.inputs[0].default_value=rgb('d2e4ff');bg.inputs[1].default_value=1.35;sky.inputs[1].default_value=1.88
sun.energy=3.572;sun.color=(1,.875,.737)
so.rotation_euler=V((2,5,-4.32)).to_track_quat('-Z','Y').to_euler()
for o in cols[N].objects:
    if o.type=='LIGHT' and o.data.type=='POINT':o.data.energy*=.32
for m in curt+[gold,lamp,back]:m.node_tree.nodes.get('Principled BSDF').inputs['Emission Strength'].default_value=.152
glass.node_tree.nodes.get("Mix Shader").inputs[0].default_value=.928
def area(pt,energy,size,tgt=None,color=(1,.922,.853),rect=0):
    dat=b.data.lights.new('柔光','AREA');dat.energy=energy;dat.color=color;dat.size=size
    if rect:dat.shape='RECTANGLE';dat.size_y=rect
    dat.specular_factor=.4
    o=makeobj('柔光',dat,Q);o.location=pt
    if tgt:o.rotation_euler=(V(tgt)-V(pt)).to_track_quat('-Z','Y').to_euler()
    return o
glow=mat('乳白 LED','fff2d8',.37,0,4)
for x,y,en in [(3.294,4.48,171),(1.111,4.682,83),(5.231,4.545,78),(-1.598,5.85,137),(4.341,8.881,109),(4.427,12.469,77),(8.135,5.235,37),(8.35,11.409,57),(8.29,7.815,49),(8.28,9.245,49),(1.58,12.21,61)]:
    if x<0:box((V2,'厨房平板灯'),glow,x,y,2.987,.972,.35,.052)
    else:rod((V2,'吸顶灯'),glow,(x,y,2.964),(x,y,3.027),.234,n=40)
    area((x,y,2.905),en,1.919)
area((8.338,2.964,1.747),94,2.24,(8.967,5.27,.57),(.642,.79,1),1.497)
area((8.282,13.32,1.889),72,2.28,(9.048,11.1,.78),(.642,.79,1),1.5)
area((1.52,8.243,4.53),138,1.74)
area((3.1,.04,2.34),245,3.28,(3.1,4.45,.298),(.75,.882,1),2.412)
area((-1.544,3.392,1.95),78,1.61,(-1.721,5.422,.482),(.787,.862,1),1.265)
area((3.103,1.18,5.745),228,2.236)
for i in range(6):
    a=i*1.187;ctr=V((3.1+.298*cos(a),1.19+.317*sin(a),3.625+.37*i));radius=.628-.046*i
    U0=V((cos(a),sin(a),0));U1=V((-sin(a)*.875,cos(a)*.875,.484))
    def ring(t):return ctr+radius*(cos(t)*U0+sin(t)*U1)
    for a0,a1 in steps(0,2*pi,56):
        rod((V2,'六环吊灯'),glow,ring(a0),ring(a1),.016)
        rod((V2,'六环吊灯'),gold,ring(a0)+V((0,0,.02)),ring(a1)+V((0,0,.02)),.012)
    for ang in [0,2.09,4.189]:
        pos=ring(ang);rod((V2,'吊线'),dark,pos,(pos.x,pos.y,6.19),.0026,n=5)
flush()
# Fit the furniture to the existing building by moving room sets, keeping the window sizes.
for ob in list(cols[V3].objects)+list(cols[V2].objects):
    if ('卧室' in ob.name or '套卫' in ob.name or '磨砂玻璃' in ob.name) and '公卫' not in ob.name:
        ob.location.x-=3.4
for ob in cols[V0].objects:
    if '实木内框' in ob.name:ob.location.x-=3.4
for ob in cols[V8].objects:
    ob.location.x-=3.405
    if '电视' in ob.name:ob.location.y+=.058
for ob in cols[V4].objects:
    ob.scale.x=.805;ob.scale.y=.777
    ob.scale.z=.805 if ob.name=='木挂钟' else 1
    if ob.name=='木挂钟':ob.location.z+=2.145*.195
    ob.location.x*=.805;ob.location.y=ob.location.y*.777+1.096
for ob in cols[V5].objects:
    if '长沙发' in ob.name:ob.location.xy=(-1.052,-.39)
    elif '双人位' in ob.name:ob.location.xy=(-1.453,-1.169)
    else:ob.location.xy=(-1.272,-.884)
for ob in cols[V9].objects:
    ob.location.xy=(-1.88,-.886)
for group in [V5,V6,V7,V8,V3,P,V9]:
    for ob in cols[group].objects:
        if ob.type=='MESH':
            for poly in ob.data.polygons:
                if len(poly.vertices)==4 and poly.area<.014:poly.use_smooth=True
            for mod in list(ob.modifiers):
                if any(a in ob.name for a in ['靠枕','盖毯','窗帘','床品','盆栽','软垫']):ob.modifiers.remove(mod)
scene_views={
'Entry':((-4.834,-8.816,5.382),(1.617,.117,1.047),29),
'Patio':((.22,-4.17,9.75),(.755,-2.128,0),34),
'Living':((5.165,2.516,1.215),(2.459,5.708,1.223),20.2),
'Kitchen':((1.406,4.978,1.26),(-2.147,5.532,1.169),16.2),
'Dining':((3.533,3.883,1.516),(3.102,.343,1.201),24),
'Gallery':((2.001,.936,1.539),(4.361,6.118,2.003),16),
'Window':((2.178,6.812,1.579),(4.183,2.135,1.32),17.6),
'TV':((2.679,5.592,1.461),(5.523,2.398,1.277),20),
'Cards':((5.754,11.158,1.688),(3.265,8.259,1.087),21),
'Stair':((2.759,6.42,1.821),(1.401,9.751,1.606),18),
'Rooms':((6.804,6.441,1.488),(8.829,3.461,1.126),19.76),
'RoomA':((6.648,10.604,1.51),(9.257,12.027,1.12),19),
'Wing':((13.26,-15.827,3.169),(3.694,3.19,4.069),35),
'Rear':((4.76,34.384,3.388),(2.756,13.354,4.068),35),
'Outside':((-10.52,-14.53,2.37),(.377,2.46,2.96),32.5),
'Aerial':((-15.125,-22.181,25.865),(2.537,5.851,1.387),37),
'Porch':((-10.52,-14.53,2.37),(.377,2.46,2.96),32.5),
'Night':((3.161,-17.625,1.971),(3.091,2.112,4.31),32.5),
'Bay':((3.133,-2.249,1.328),(3.114,-.341,1.436),10.8),
'Plan':((2.981,7.49,35),(2.981,7.49,0),40)}
cams={key:camera(key,*spec) for key,spec in scene_views.items()}
cams['Plan'].data.type='ORTHO';cams['Plan'].data.ortho_scale=19.27
cams['Outside'].data.shift_y=.054;cams['Porch'].data.shift_y=.054
s.view_settings.look='AgX - Medium High Contrast'
s.cycles.max_bounces=8;s.cycles.diffuse_bounces=5;s.cycles.samples=64;s.cycles.adaptive_threshold=.035
s.render.resolution_x=1800;s.render.resolution_y=1260;s.camera=cams['Living'];s.view_settings.exposure=-1.39
s.render.filepath='//Living.png'
s['入户门中心 (米)']='0,1.62,0';s['来源']='yylnb/dongbei-villa · src/ground.js + layout.js / 照片与户型'
b.context.view_layer.update()
for scr in b.data.screens:
    for eng in scr.areas:
        if eng.type=='VIEW_3D':
            sp=eng.spaces.active;sp.shading.color_type='MATERIAL';sp.overlay.show_overlays=False;sp.shading.show_cavity=True
            sp.clip_start=.025;sp.region_3d.view_distance=3.4;sp.region_3d.view_location=(3.212,4.82,1.232);sp.region_3d.view_rotation=s.camera.rotation_euler.to_quaternion();sp.region_3d.view_perspective='CAMERA';sp.region_3d.view_camera_zoom=10
if 'save' in args:
    b.ops.object.select_all(action='DESELECT')
    for ob in s.objects:
        if ob.type=='MESH':ob.select_set(True)
    b.ops.object.origin_set(type='ORIGIN_GEOMETRY',center='BOUNDS')
    b.ops.object.select_all(action='DESELECT')
b.context.view_layer.update()
run((DIR/'overview.py').read_text('utf-8-sig'))
if 'save' in args:
    b.ops.file.pack_all()
    b.ops.wm.save_as_mainfile(filepath=str(out/'Weile_12_1F.blend'),compress=True)
for name,cam in cams.items():
    if name not in args:continue
    s.camera=cam;s.render.resolution_x=1800;s.render.resolution_y=1260
    s.view_settings.exposure=-.11 if name in ['Outside','Wing','Rear','Aerial','Entry','Patio'] else -1.39
    if name=='Rooms':
        for ob0 in cols[Q].objects:
            if ob0.type=='LIGHT' and ob0.location.x>6.3 and ob0.location.z>2.8:ob0.data.energy*=.35
        bg.inputs[1].default_value=2.396
    if name=='RoomA':bg.inputs[1].default_value=1.35
    if name in ['Porch','Night','Bay']:
        ramp.color_ramp.elements[0].color=rgb('496497');ramp.color_ramp.elements[1].color=rgb('061837')
        ramp.color_ramp.elements[1].position=.39;sky.inputs[1].default_value=.705
        bg.inputs[0].default_value=rgb('819dce');bg.inputs[1].default_value=.802
        sun.energy=.617;sun.color=(.63,.74,1)
        for ob0 in cols[N].objects:
            if ob0.type=='LIGHT' and ob0.data.type=='POINT':ob0.data.energy*=2.18 if name=='Porch' else 1
        for j,m0 in enumerate(curt+[back,gold,lamp]):
            m0.node_tree.nodes.get('Principled BSDF').inputs['Emission Strength'].default_value=[1.033,1.529,1.63,1.82,1.6,2.19,5][j]
        s.view_settings.exposure=-.389 if name!='Bay' else -1.037
    if name=='Plan':
        overview.render.filepath=str((out.parent/'review' if 'test' in args else out)/'Plan.png')
        if 'test' in args:overview.render.resolution_percentage=53;overview.cycles.samples=8
        b.ops.render.render(scene=overview.name,write_still=True)
        continue
    if 'test' in args:s.render.resolution_percentage=45;s.cycles.samples=6
    s.render.filepath=str((out.parent/'review' if 'test' in args else out)/(name+'.png'))
    b.ops.render.render(write_still=True)
