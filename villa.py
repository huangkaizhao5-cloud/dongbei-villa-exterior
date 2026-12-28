# -*- coding: utf-8 -*-
# Run with blender --background --factory-startup --python villa.py
import bpy as b, math, random, os, sys, time
from mathutils import Vector as V, Matrix
from math import sin, cos, pi, atan2, sqrt, radians
from collections import defaultdict
from pathlib import Path
out=Path(__file__).resolve().parent
R=random.Random(1234); rr=R.uniform
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene; s.name='象新林墅 12 • 唯乐 | 冬'
s.unit_settings.system='METRIC'
s.render.engine='CYCLES'
s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG'
s.cycles.samples=40;s.cycles.use_denoising=True;s.cycles.max_bounces=5;s.cycles.transparent_max_bounces=10
s.cycles.sample_clamp_indirect=6
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'
b.context.preferences.filepaths.save_version=0
p=b.context.preferences.addons['cycles'].preferences
p.compute_device_type='OPTIX';p.refresh_devices()
for device in p.devices:
    device.use=device.type=='OPTIX'
    if device.use: print('OPTIX',device.name);s.cycles.device='GPU'
A='01  正面 · 弧窗山墙';B='02  入户 · 雨棚及铭牌';C='03  厨房 · 露台翼';D='04  后院 · 主山墙';E='05  后院 · 折窗翼';F='06  两侧 · 推定墙面';G='07  坡屋顶 · 瓦与脊';H='08  院墙 · 铁艺门灯';I='09  前院 · 桌椅与伞';J='10  庭院 · 铺地台阶';K='11  雪层 · 可隐藏';L='12  窗内 · 氛围衬景';M='13  园艺 · 植被';N='14  灯光与相机';O='15  环境 · 远景'
cols={}
for i,n in enumerate([A,B,C,D,E,F,G,H,I,J,K,L,M,N,O]):
    c=b.data.collections.new(n);s.collection.children.link(c);cols[n]=c;c.color_tag='COLOR_0'+str(i%8+1)
def rgb(hex):
    return tuple((int(hex[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
def mat(n,col,r=.65,metal=0,emit=0,texture=0):
    m=b.data.materials.new(n);m.use_nodes=True;m.diffuse_color=rgb(col);m.roughness=r;m.metallic=metal
    t=m.node_tree; bs=t.nodes.get('Principled BSDF'); q=bs.inputs
    q['Base Color'].default_value=rgb(col);q['Roughness'].default_value=r;q['Metallic'].default_value=metal
    if emit:
        q['Emission Color'].default_value=rgb(col);q['Emission Strength'].default_value=emit
    if texture:
        noise=t.nodes.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=texture;noise.inputs['Detail'].default_value=4
        xyz=t.nodes.new('ShaderNodeTexCoord');t.links.new(xyz.outputs['Object'],noise.inputs['Vector'])
        bump=t.nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.48;bump.inputs['Distance'].default_value=.016
        t.links.new(noise.outputs[0],bump.inputs['Height']);t.links.new(bump.outputs[0],q['Normal'])
        mix=t.nodes.new('ShaderNodeMixRGB');mix.inputs[1].default_value=tuple(c*.52 for c in rgb(col)); mix.inputs[2].default_value=rgb(col)
        t.links.new(noise.outputs[0],mix.inputs[0]);t.links.new(mix.outputs[0],q['Base Color'])
        for a,loc in zip([xyz,noise,bump,mix],[(-970,0),(-740,0),(-450,-350),(-450,100)]):a.location=loc
    return m
stone=mat('象牙灰 · 石粉','e3dcc8',texture=8);shadow=mat('腰线 · 阴角','bbb5a3',texture=9)
cement=mat('水刷石','938f87',texture=16);mort=mat('灰缝','846964',texture=16)
brick=[mat('页岩砖 %02d'%k,v,.86,texture=24) for k,v in enumerate(['954735','934536','a04b3c','984737','823f32','914737','9a4b40','a4503a','8f4036','a35944'])]
teal=mat('孔雀绿 · 烤漆','11605c',.29,.29); iron=mat('铁艺 · 松石绿','1b6460',.34,.32)
dark=mat('深铁','262b32',.32,.54);wine=mat('门柱 · 暗朱','853629',.4,.26)
red=mat('遮阳篷 · 勃艮第','7d1630',.84,texture=42);plum=mat('标记 · 酒红','8e233c',.37)
white=mat('白字','fff4de',.36,0,.24);slate=mat('釉瓦底','30343c',.55)
tiles=[mat('青瓦'+str(i),v,.47) for i,v in enumerate(['41434a','3c3f47','454750','363942'])]
snow=mat('粉雪','f4f8ff',.83,texture=35);ice=mat('压实冰雪','cad6dd',texture=8)
wood=mat('白橡木','c88948',.48,texture=12); oak=mat('橡木心材','97572d',texture=11)
gold=mat('背光铜字','ffd587',.34,.44,1.4);lamp=mat('乳白灯罩','ffd695',.27,0,7)
fabric=mat('伞 · 靛青','242333',texture=20)
glass=mat('中空玻璃','477487',.125,.4)
t=glass.node_tree;mix=t.nodes.new('ShaderNodeMixShader');tr=t.nodes.new('ShaderNodeBsdfTransparent');mix.inputs[0].default_value=.67
t.links.new(t.nodes.get('Principled BSDF').outputs[0],mix.inputs[1]);t.links.new(tr.outputs[0],mix.inputs[2]);t.links.new(mix.outputs[0],t.nodes.get('Material Output').inputs[0])
curt=[mat('纱帘'+str(k),c,.8,0,a) for k,(c,a) in enumerate([('ffcd88',2.1),('ffc685',1.42),('ffdfaf',1.86),('ffdc9b',2.7)])]
back=mat('室内暖光','ffaa55',.8,0,2)
data=defaultdict(lambda:[[],[],[]]);Id=lambda x,y,z:(x,y,z)
# Mesh accumulation by editable part. All frames use inward local Y.
def mesh(key,m,vs,fs):
    v,f,ms=data[key];a=len(v);v.extend(vs);f.extend(tuple(i+a for i in face) for face in fs);ms.extend([m]*len(fs))
cube=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def box(key,m,x,y,z,w,d,h,T=Id):
    mesh(key,m,[T(x+i*w/2,y+j*d/2,z+k*h/2) for k in (-1,1) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],cube)
def prism(key,m,pts,y0,y1,T=Id):
    # polygon x,z CCW
    n=len(pts);mesh(key,m,[T(x,y,z) for y in (y0,y1) for x,z in pts],[tuple(range(n)),tuple(reversed(range(n,2*n)))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)])
def rod(k,m,a,c,r,e=None,n=10):
    a=V(a);c=V(c);axis=(c-a).normalized();u=axis.orthogonal().normalized();v=axis.cross(u)
    ring=[u*cos(i*2*pi/n)+v*sin(i*2*pi/n) for i in range(n)]
    mesh(k,m,[a+r*z for z in ring]+[c+(e if e!=None else r)*z for z in ring],[tuple(reversed(range(n))),tuple(range(n,n*2))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)])
def beam(k,m,a,c,w,h=None):
    a=V(a);c=V(c);u=(c-a).normalized();v=V((0,0,1)).cross(u)
    if v.length<.0001:v=V((0,1,0))
    v.normalize();q=u.cross(v)
    box(k,m,0,0,0,(c-a).length,w,h or w,lambda x,y,z:(a+c)*.5+u*x+v*y+q*z)
def mound(k,m,x,y,z,w,d,h,n=16,rings=7):
    vs=[];fs=[]
    for j in range(rings+1):
        a=pi*(j/rings-.5);r=cos(a)
        for i in range(n):
            t=2*pi*i/n;f=rr(.93,1.07)*r
            vs.append((x+w*f*cos(t),y+d*f*sin(t),z+h*sin(a)*rr(.96,1.04)))
            if j:
                b0=(j-1)*n+i;b1=(j-1)*n+(i+1)%n;fs.append((b0,b1,b1+n,b0+n))
    mesh(k,m,vs,fs)
def makeobj(name,dat,group):
    ob=b.data.objects.new(name,dat);cols[group].objects.link(ob);return ob
def flush():
    for (group,name),(verts,faces,mats) in data.items():
        me=b.data.meshes.new(name);me.from_pydata(verts,[],faces);ob=makeobj(name,me,group)
        lib={ma:i for i,ma in enumerate(dict.fromkeys(mats))}
        for m in lib:me.materials.append(m)
        me.polygons.foreach_set('material_index',[lib[m] for m in mats]);me.update()
        if group==K and ('堆' in name or '地面' in name):
            for f in me.polygons:f.use_smooth=True
        if group not in (M,O,K,L) and len(faces)<6500 and not any(i in name for i in ['玻璃','瓦','帘']):
            md=ob.modifiers.new('边缘高光','BEVEL');md.width=.006;md.segments=2;md.limit_method='ANGLE'
    data.clear()
fonts={}
def txt(k,string,T,x,y,z,size,m,font='calibri',dep=.012):
    if font not in fonts:fonts[font]=b.data.fonts.load('C:/Windows/Fonts/'+font+'.ttf')
    t=b.data.curves.new(string,'FONT');t.body=string;t.align_x='CENTER';t.align_y='CENTER';t.size=size;t.font=fonts[font];t.extrude=dep;t.bevel_depth=.002;t.bevel_resolution=1;t.resolution_u=8;t.materials.append(m)
    o=makeobj(string,t,k);o.location=T(x,y,z);u=V(T(1,0,0))-V(T(0,0,0));o.rotation_euler=(pi/2,0,atan2(u.y,u.x))
def light(name,pt,energy,r,col=(1,.54,.21)):
    l=b.data.lights.new(name,'POINT');l.energy=energy;l.color=col;l.shadow_soft_size=r
    ob=makeobj(name,l,N);ob.location=pt;return ob
def frame(x,y,theta):
    u=cos(theta);v=sin(theta)
    return lambda a,b,z:(x+u*a-v*b,y+v*a+u*b,z)
def shift(T,x,y=0):return lambda a,b,z:T(a+x,b+y,z)
def steps(a,c,n):
    for i in range(n):yield (a+(c-a)*i/n,a+(c-a)*(i+1)/n)
def strip(k,m,T,x1,x2,y,d,z1,z2,n=1):
    if z2-z1<.0001 or x2-x1<.0001:return
    for l,r in steps(x1,x2,n):box(k,m,(l+r)/2,y,(z2+z1)/2,r-l,d,z2-z1,T)
def wall(k,T,a,c,z0,z1,holes=[],curved=False,peak=None,finish=None):
    g,n=k; key=(g,n+' · 墙身');bk=(g,n+' · 红砖')
    def intervals(low,high,l,r):
        for p,q,u,v in sorted(holes):
            if high<=u+.00001 or low>=v-.00001:continue
            if p>l:yield l,min(p,r)
            l=max(l,q)
        if r>l:yield l,r
    h=.086;w=.267
    if peak:
        x=(a+c)*.5
        edges=sorted(set([z0,z1]+[z for _,_,lo,hi in holes for z in (lo,hi)]))
        for lo,hi in zip(edges,edges[1:]):
            delta=(c-a)*.5*(lo-z0)/(z1-z0);inc=(c-a)*.5*(hi-lo)/(z1-z0)
            for p1,p2 in intervals(lo,hi,a+delta,c-delta):
                pts=[(p1,lo),(p2,lo),(min(p2,c-delta-inc),hi)]
                if hi<z1:pts.append((max(p1,a+delta+inc),hi))
                prism(key,finish or mort,pts,0,.215,T)
    else:
        bounds=sorted(set([z0,z1]+[j for p,q,u,v in holes for j in (u,v) if z0<j<z1]))
        for lo,hi in zip(bounds,bounds[1:]):
            for l,r in intervals(lo,hi,a,c):strip(key,finish or mort,T,l,r,.105,.21,lo,hi,max(1,int((r-l)*6)) if curved else 1)
    if finish:return
    for j in range(math.floor(z0/h),math.ceil(z1/h)):
        lo=max(z0,j*h+.004);hi=min(z1,(j+1)*h-.004)
        if hi<=lo:continue
        inset=(c-a)/2*(hi-z0)/(z1-z0) if peak else 0
        for l,r in intervals(lo,hi,a+inset,c-inset):
            x=a+(j%2)*w*.5+math.floor((l-a)/w-.5*(j%2))*w
            while x<r:
                u=max(x+.004,l);v=min(x+w-.004,r)
                if v-u>.008:strip(bk,R.choice(brick),T,u,v,-.006+rr(-.001,.001),.021,lo,hi)
                x+=w
def band(k,T,a,c,h,depth=.32,n=1):
    for dz,m,d,hh in [(-.16,stone,.66,.11),(0,shadow,.78,.21),(.15,stone,1,.12)]:
        strip(k,m,T,a,c,.05-depth*d*.5,depth*d+.1,h+dz-hh/2,h+dz+hh/2,n)
    strip((K,'线脚积雪'),snow,T,a,c,-depth*.45,depth+.04,h+.21,h+.24,n)
def window(k,T,w,z0,z1,parts=3,trans=.50,trim=True,curved=False,small=False):
    g,n=k; q=(g,n+' · 窗框');st=(g,n+' · 窗套');l=-w/2;r=-l
    count=28 if curved else 1
    def S(kk,m,a,b,y,d,lo,hi):strip(kk,m,T,a,b,y,d,lo,hi,count if b-a>w*.2 else 1)
    if trim:
        for a,dep,bot in [(.105,.145,z0),(.195,.225,z1-.52)]:
            S(st,stone,l-a,r+a,-dep/2+.015,dep,z1+(0 if a<.15 else .1),z1+a)
            for sgn in [-1,1]:
                x=sgn*(r+a-(.05 if a<.15 else .045))
                S(st,stone,x-.05,x+.05,-dep/2+.015,dep,bot,z1+a)
        S(st,stone,l-.20,r+.20,-.092,.36,z0-.145,z0+.01)
        S(st,shadow,l-.09,r+.09,-.04,.28,z0-.21,z0-.14)
        S((K,'窗台雪'),snow,l-.18,r+.18,-.144,.25,z0+.01,z0+.041)
    S((g,n+' · 玻璃'),glass,l,r,.097,.016,z0,z1)
    clear=(g==A and z0<1) or (g==C and z0<1)
    if not clear:S((L,'窗内 · '+n),back,l,r,.40,.02,z0,z1)
    colsN=0 if clear else int(w*17)
    for j,(u,v) in enumerate(steps(l,r,colsN)):
        a=.277+.013*cos(j*pi/2);b0=.277+.013*cos((j+1)*pi/2)
        mesh((L,'纱帘 · '+n),curt[(j//10+int(w*8))%4],[T(u,a,z0),T(v,b0,z0),T(v,b0,z1),T(u,a,z1)],[(0,1,2,3)])
    for z in (z0+.033,z1-.033):S(q,teal,l,r,.049,.104,z-.035,z+.035)
    us=[l+.033,r-.033]+([w*j for j in parts] if type(parts)==list else [l+w*j/parts for j in range(1,parts)])
    for x in us:S(q,teal,x-.034,x+.034,.043,.118,z0,z1)
    if trans:
        z=z1-trans
        if small:
            for a,b0 in [(l,us[2]),(us[-1],r)]:S(q,teal,a,b0,.04,.12,z-.033,z+.033)
        else:S(q,teal,l,r,.04,.12,z-.035,z+.035)
    if trim:
        for x in (l+.10,r-.10):S(q,dark,x-.01,x+.01,.015,.024,z0+.4,z0+.54)
def facade(k,T,w,h,opens,base=-.4):
    wall(k,T,0,w,base,h,[(x-w0/2,x+w0/2,z,z2) for x,w0,z,z2,*args in opens])
    for i,(x,w0,z,z2,*args) in enumerate(opens):window((k[0],k[1]+str(i+1)),shift(T,x),w0,z,z2,*args)
    strip((k[0],k[1]+' · 勒脚'),cement,T,0,w,-.015,.27,-.72,-.23)
    band((k[0],k[1]+' · 檐口'),T,-.05,w+.05,h-.16)

# Entrance at (0,1.62,0). Front faces -Y. Rear faces +Y.
W=6.2; eave=6.45; apex=9.67; Y=13.6
front=frame(3.1,0,0);rear=frame(3.1,Y,pi)
for T,g,name in [(front,A,'迎宾'),(rear,D,'后园')]:
    wall((g,name+'三角墙'),T,-3.1,3.1,eave,apex,holes=([(-.77,.77,7.07,8.01)] if g==D else [(i-.12,i+.12,6.555,7.465) for i in (-.61,0,.61)]),peak=True)
    if g==A:
        for side in [-1,1]:
            t=shift(T,side*2.76)
            wall((g,'弧窗端垛'),t,-.34,.34,-.42,eave)
    for x in (-2.89,2.89):
        t=shift(T,x,-.105)
        wall((g,name+'墩柱'),shift(t,0,-.135),-.31,.31,-.36,3.57)
        for a in [-1,1]:
            face=lambda u,v,z,a=a:t(a*(.31-v),.135+a*u,z)
            wall((g,name+'墩侧'),face,-.27,.27,-.36,3.57)
        box((g,'柱基'),cement,0,0,-.43,.73,.64,.36,t)
        box((g,'柱头'),stone,0,.01,3.64,.82,.71,.34,t)
        box((K,'柱头雪'),snow,0,0,3.827,.81,.695,.046,t)
    if g==A:
        for x in (-.61,0,.61):
            box((g,'阁楼三竖窗'),dark,x,.177,7.01,.24,.061,.91,T)
            box((g,'阁楼三竖窗'),teal,x,.129,7.01,.108,.03,.86,T)
            box((g,'阁楼三竖窗'),glass,x,.103,7.01,.082,.02,.79,T)
            for i in range(3):box((g,'过梁立砖'),brick[i],x+(i-1)*.084,-.028,7.59,.077,.046,.249,T)
    else:
        window((g,'阁楼双扇'),shift(T,0,.031),1.54,7.07,8.01,[-.13],0,False)
        for j in range(18):
            for z in [6.956,8.124]:box((g,'阁窗过梁立砖'),R.choice(brick),(j-8.5)*.09,-.029,z,.083,.05,.217,T)
# Convex front window
arc=lambda u,v,z:(3.1+u,-.83*(1-(u/2.42)**2)+v,z)
wall((A,'圆弧墙'),arc,-2.42,2.42,-.42,eave,[(-2.02,2.02,.19,2.71),(-2.02,2.02,3.85,5.83)],True)
for z0,z1,bars in [(.19,2.71,4),(3.85,5.83,[-.32,0,.32])]:
    window((A,'弧形大窗 '+str(z0)),arc,4.04,z0,z1,bars,.53,True,True,z0>3)
for h in [3.21,6.36]:band((A,'弧形腰线'),arc,-2.48,2.48,h,.29,36)
strip((A,'弧形石基'),cement,arc,-2.43,2.43,0,.24,-.74,-.23,36)
wall((D,'后墙'),rear,-3.1,3.1,-.4,eave,[(-1.96,1.96,.19,2.71),(-1.96,1.96,3.82,5.72)])
window((D,'后园落地窗'),rear,3.92,.19,2.71,4,.54)
window((D,'主卧四扇'),rear,3.92,3.82,5.72,[-.34,0,.34],.55,True,False,True)
for z in [3.22,-.32]:band((D,'层线'),rear,-3.1,3.1,z,.20)
# Front porch
entry=frame(0,1.62,-pi/2)
wall((B,'招牌墙'),entry,-3.58,1.62,-.48,eave,[(-.76,.76,0,2.3)],False)
band((B,'檐线'),entry,-3.58,1.7,6.32)
strip((B,'石脚'),cement,entry,-3.58,1.62,.04,.14,-.65,-.19)
k=(B,'橡木门与双侧采光')
box(k,wood,0,.06,.429,1.55,.128,.858,entry)
box(k,wood,0,.06,2.227,1.55,.128,.147,entry)
for x in (-.727,-.425,.425,.727):
    box(k,wood,x,.06,1.505,.113,.128,1.329,entry)
for x in (-.707,-.424,.424,.707):
    box(k,oak,x,-.018,1.15,.065,.062,2.3,entry)
for x in [-.566,0,.566]:
    w=.595 if x==0 else .185
    for side in [-1,1]:
        box(k,wood,x+side*(w/2+.012),-.006,1.516,.028,.091,1.286,entry)
        box(k,wood,x,-.006,1.516+side*.629,w,.091,.037,entry)
    box(k,glass,x,.016,1.516,w,.015,1.228,entry)
    box(k,oak,x,-.012,.443,w+.02,.04,.725,entry)
    box(k,wood,x,-.034,.443,w-.029,.025,.657,entry)
    if x:
        for z in (1.26,1.704):box(k,wood,x,-.07,z,.221,.035,.04,entry)
box(k,wood,0,-.05,2.265,1.61,.12,.11,entry)
rod(k,dark,entry(.355,-.117,.82),entry(.355,-.117,1.12),.023)
box(k,gold,.335,-.082,.995,.08,.062,.12,entry)
for x in (-1.016,.982):
    k=(B,'双壁灯')
    box(k,dark,x,-.101,1.94,.176,.176,.49,entry)
    box(k,lamp,x,-.136,1.94,.143,.156,.417,entry)
    for a in (-.07,.07):box(k,dark,x+a,-.218,1.94,.012,.012,.44,entry)
    for a in (-.174,.174):box(k,dark,x,-.218,1.94+a,.16,.012,.012,entry)
    light('门灯',entry(x,-.34,1.98),46,.17)
box((B,'门禁'),stone,.97,-.055,1.47,.2,.1,.23,entry)
box((B,'门禁'),dark,.97,-.118,1.5,.151,.03,.096,entry)
k=(B,'雨棚 · 支撑及挑檐')
for v,top,d,h,m in [(-.54,2.891,1.14,.045,red),(-.705,2.563,1.48,.041,shadow)]:
    def tt(x,y,z):return entry(x,y+v,top+(.486 if m==red else .355)*y+z)
    box(k,m,0,0,0,2.48,d,h,tt)
    box((K,'雨棚积雪'),snow,-.084,0,.047,2.18,d-.088,.065,tt)
for a in (-1,1):
    x=a*1.184
    beam(k,dark,entry(x,-.04,2.08),entry(x,-1.3,2.35),.034)
    beam(k,dark,entry(x,-.04,3.10),entry(x,-1.09,2.625),.028)
    prism(k,red,[(0,2.49),(1.11,2.49),(1.11,2.62),(0,3.15)],-.015,.015,lambda u,v,z:entry(x+v,-u,z))
box(k,red,0,-1.1,2.531,2.49,.052,.186,entry)
txt(B,'Villa Homestay',entry,0,-1.132,2.566,.147,white,'calibrib',.004)
txt(B,'V',entry,-.866,-.077,5.012,1.586,gold,'calibril',.021)
txt(B,'illa',entry,-.213,-.065,5.216,.616,gold,'calibri',.018)
txt(B,'唯乐',entry,.716,-.063,5.216,.437,gold,'simhei',.018)
txt(B,'·',entry,.185,-.067,5.14,.65,gold,'calibri',.016)
txt(B,'Homestay',entry,.339,-.066,4.681,.532,gold,'calibri',.018)
for x in [-.72,.45]:light('铜字洗墙',entry(x,-.235,4.98),6,.55)
def brand(T,g,scale):
    k=(g,'华筑墅标记')
    def P(x,z):return T(x*scale,-.064,z*scale)
    for a,c in [((-.28,.09),(0,.289)),((0,.289),(.17,.16)),((-.27,.09),(-.27,-.116)),((-.176,.147),(-.176,-.107))]:
        beam(k,white,P(*a),P(*c),.018*scale)
    txt(g,'HZSL',T,.04*scale,-.068,.018*scale,.32*scale,white,'calibril',.003)
    txt(g,'华 筑 墅',T,0,-.068,-.205*scale,.099*scale,white,'simhei',.003)
badge=lambda u,v,z:(u+.20,v- .255,z+1.964)
box((B,'门牌'),plum,0,-.025,0,.535,.054,.51,badge);brand(badge,B,.752)
# Kitchen and terrace
facade((C,'厨房正窗'),frame(-3.02,3.05,0),3.02,3.22,[(1.54,2.155,.82,2.539,[-.28,.29],.51)])
facade((C,'厨房侧实墙'),frame(-3.02,5.2,-pi/2),2.15,3.22,[])
box((C,'一层露台'),cement,-1.51,4.125,3.172,3.28,2.42,.2)
box((K,'露台雪'),snow,-1.51,4.125,3.301,3.27,2.42,.097)
for p0,p1 in [((-3,3.09),(-.07,3.09)),((-3,5.15),(-3,3.09))]:
    for z in [3.385,3.53]:beam((C,'露台栏杆'),teal,(*p0,z),(*p1,z),.038)
    for a in [0,.5,1]:
        x,y=V(p0).lerp(V(p1),a);box((C,'露台栏杆'),teal,x,y,3.416,.037,.037,.22)
facade((C,'左翼'),frame(-4.65,5.2,0),4.65,eave,[(2.86,2.36,3.797,5.872,[-.239,.305],.47)])
def pipe(T,g,x,h):
    k=(g,'雨水管')
    rod(k,stone,T(x,-.088,-.442),T(x,-.088,h-.14),.049)
    rod(k,stone,T(x,-.088,h-.28),T(x,-.088,h-.145),.055,.086)
    for z in range(0,int(h)):rod(k,shadow,T(x,-.088,z),T(x,-.088,z+.04),.061)
pipe(frame(-3.02,3.05,0),C,.075,3.27)
# Rear faceted bay 
wing=frame(0,12.35,pi)
wall((E,'后翼墙'),wing,0,4.65,-.51,eave,[(.43,1.56,.83,2.604),(.415,1.565,3.71,5.802),(2.36,3.95,3.71,5.802),(1.93,4.65,-.51,3.24)])
window((E,'后翼方窗'),shift(wing,.995),1.13,.83,2.604,2,.53)
for x,w in [(.99,1.15),(3.155,1.59)]:window((E,'二层竖窗'+str(x)),shift(wing,x),w,3.71,5.802,2,.565)
for z in [3.18,6.31,-.31]:band((E,'横线'),wing,-.04,4.68,z,.23)
outline=[(1.93,0),(1.93,-.74),(2.67,-1.52),(3.94,-1.52),(4.65,-.74),(4.65,0)]
for j,((u,v),(x,y)) in enumerate(zip(outline,outline[1:])):
    length=math.hypot(x-u,y-v);theta=pi+atan2(y-v,x-u)
    T=frame(-u,12.35-v,theta);k=(E,'折窗'+str(j))
    if j in (1,2,3):
        w=length-.475
        wall(k,T,0,length,-.43,3.18,[(.2375,length-.2375,.607,2.617)])
        window(k,shift(T,length/2),w,.607,2.617,1,.676)
    else:wall(k,T,0,length,-.43,3.18)
    for z in [3.14,-.268]:band((E,'多边形凸窗压顶'),T,-.087,length+.092,z,.204)
    if j==3:pipe(T,E,length-.057,3.1)
for m,z in [(cement,3.25),(snow,3.335)]:
    coords=[wing(x,v,z) for x,v in outline]
    mesh((E if m==cement else K,'折窗顶'),m,coords,[tuple(range(6))])
# Side returns
facade((F,'后翼转角'),frame(0,13.6,-pi/2),1.25,eave,[])
facade((F,'西侧墙'),frame(-4.65,12.35,-pi/2),7.15,eave,[(x,1.47,z,z+1.65,2,.46) for x in (1.835,5.315) for z in ( .83,4.03)])
facade((F,'东侧墙'),frame(W,0,pi/2),Y,eave,[(x,w,z,z+1.72,2,.457) for x,w in [(2.22,1.28),(6.92,2.25),(10.39,1.59),(12.454,1.18)] for z in (.822,4.022)])
for T,w in [(frame(W,0,pi/2),Y),(frame(-4.65,12.35,-pi/2),7.15)]:
    band((F,'侧腰线'),T,0,w,3.212,.156)
    for x in (.217,w-.217):pipe(T,F,x,6.28)
# Removable floor silhouettes
for z in [-.102,3.083,6.285]:
    box((L,'层板占位'),shadow,3.1,6.8,z,6.18,13.57,.177)
    box((L,'层板占位'),shadow,-2.332,8.775,z,4.61,7.11,.177)
flush()
# Slate roofs and bargeboards
def roof(n,T,half,total,rise,h,backedge=False,dorm=False):
    k=(G,n+' · 檐板');sl=rise/half;dx=.33 if not dorm else .21;le=-.49 if not dorm else -.2;top=h+rise+.193
    for side in [-1,1]:
        def rt(x,y,z):return T(x,y,top-sl*abs(x)+z)
        bnd=half+dx
        box(k,slate,side*bnd/2,(le+total)/2,-.058,bnd,total-le,.164,rt)
        box(k,stone,side*(bnd-.164),(le+total)/2,top-sl*bnd-.128,.33,total-le,.245,T)
        box(k,shadow,side*(bnd-.19),(le+total)/2,top-sl*bnd-.264,.26,total-le,.088,T)
        if not dorm:box(k,stone,side*(bnd-.22),(le+total)/2,top-sl*bnd-.329,.217,total-le,.08,T)
        for end,sign in ([(le,1),(total,-1)] if backedge else [(le,1)]):
            for a,d,w,m,z in [(0,.38,bnd,stone,-.158),(.12,.468,bnd-.155,shadow,-.393),(.155,.442,bnd-.205,stone,-.463)]:
                if dorm and z<-.4:continue
                box(k,m,side*w/2,end+sign*(a+d*.5),z,w,d,.298 if z>-.2 else .193,rt)
        # tiled ridges with scalloped edges
        spans=int((total-le)/.182)+1;rows=int(bnd/.273)+1
        for col,(a,c) in enumerate(steps(le,total,spans)):
            for j,(l,r) in enumerate(steps(0,bnd,rows)):
                m=R.choice(tiles);y=(a+c)*.5;th=.058+rr(0,.008)
                rod((G,n+' · 筒瓦'),m,rt(side*l,y,th-.021),rt(side*(r+.03),y,th),.081,.096,8)
        # wind combed blanket with broken-up edges
        nx=rows*4;ny=spans*2;vs=[];fs=[]
        for i in range(nx+1):
            for j in range(ny+1):
                v=le+.057+(total-le-.086)*j/ny
                u=.055+(bnd-.122)*i/nx
                a=(sin(v*1.75+u*1.58)+.58*sin(v*2.45-u*4.17)+.21*sin(7*v+.41*u))
                th=.191+.031*a+.016*sin(u*4-v*2)+.022*cos(v*1.41-u*.41)+rr(-.009,.009)
                if i in [0,nx] or j in [0,ny]:th=.084
                vs.append(rt(side*u,v,th))
                if i and j:
                    idx=i*(ny+1)+j;f=(idx-ny-2,idx-1,idx,idx-ny-1)
                    fs.append(f if side>0 else f[::-1])
        mesh((K,'覆雪 · '+n),snow,vs,fs)
    for a,c in steps(le-.045,total+.042,int((total-le)/.29)+1):
        rod((G,n+' · 脊瓦'),R.choice(tiles),T(0,a,top+.057),T(0,c+.026,top+.057),.134,.145,16)
        rod((K,'脊雪'),snow,T(0,a,top+.153),T(0,c+.019,top+.153),.067,.074,12)
    if not dorm:
        for a,c in steps(le,total,math.ceil((total-le)/2.15)):
            rod((G,'避雷带'),dark,T(0,a,top+.182),T(0,a,top+.35),.008)
            rod((G,'避雷带'),dark,T(0,a,top+.35),T(0,c,top+.35),.009)
roof('主楼',front,3.1,14.09,3.22,eave,True)
wt=frame(-4.65,8.775,-pi/2)
wall((F,'侧山墙'),wt,-3.575,3.575,6.45,9.51,peak=True)
roof('横翼',wt,3.575,7.72,3.06,6.45)
st=frame(-.14,5.86,-pi/2)
wall((C,'入户山花'),st,-2.42,2.42,6.45,9.18,peak=True)
roof('入户横坡',st,2.42,3.16,2.73,6.45)
# Dormer with cheek walls
dt=frame(-2.14,11.814,pi)
wall((E,'老虎窗'),dt,-1,1,6.95,8.19,[(-.48,.48,7.085,8.09)],finish=stone)
wall((E,'老虎窗顶'),dt,-1,1,8.19,9.052,peak=True,finish=stone)
window((E,'阁楼出窗'),dt,.96,7.085,8.09,2,0,False)
box((E,'阁楼窗台'),shadow,0,-.042,7.075,1.17,.319,.147,dt)
for x in [-.921,.921]:box((E,'老虎窗侧'),stone,x,.876,7.635,.16,1.75,1.11,dt)
roof('老虎窗',dt,1,2.81,.862,8.19,False,True)
def AC(T,x,z):
    k=(F,'外机及支架')
    box(k,stone,x,-.233,z,.81,.362,.545,T)
    box(k,shadow,x+.321,-.43,z,.139,.05,.48,T)
    rod(k,dark,T(x-.085,-.413,z),T(x-.085,-.435,z),.223,n=32)
    for i in range(1,10):
        r=i*.023
        for a,c in steps(0,2*pi,27):rod(k,stone,T(x-.085+r*cos(a),-.441,z+r*sin(a)),T(x-.085+r*cos(c),-.441,z+r*sin(c)),.004,n=5)
    for a in range(8):rod(k,stone,T(x-.085,-.447,z),T(x-.085+.22*cos(a*pi/4),-.447,z+.22*sin(a*pi/4)),.005)
    for sign in [-1,1]:
        box(k,dark,x+.265*sign,-.239,z-.302,.052,.5,.056,T)
        beam(k,dark,T(x+.265*sign,-.426,z-.33),T(x+.265*sign,0,z-.562),.031)
    rod(k,shadow,T(x+.392,-.121,z),T(x+.433,-.063,z+.712),.022)
    box(k,teal,x+.323,-.462,z+.145,.098,.017,.046,T)
    box((K,'空调顶雪'),snow,x,-.232,z+.29,.795,.34,.037,T)
AC(st,.493,7.295);AC(frame(-4.65,5.2,0),.882,5.19)
for x in [1.217,8.83,11.36]:AC(frame(W,0,pi/2),x,5.48)
flush()
# Courtyard grade
pave=[mat('花岗岩'+str(i),c,texture=27) for i,c in enumerate(['9c968b','9b9993','a9a397','b9b6ad'])]
for i in range(3):
    d=1.039+(.322*i)
    box((J,'入户踏步'),cement,-d/2,1.575,-.59+(.56-.176*i)/2,d,2.819,.56-.176*i)
    box((J,'踏步鼻口'),pave[2],-d/2,1.575,-.036-.176*i,d+.048,2.88,.074)
    for j in [0,1]:
        box((K,'阶边雪'),snow,-d+.152,.261+2.631*j,.017-.176*i,.426,.196,.066)
        for k in range(3):box((J,'踏步止滑槽'),cement,-d+.025+k*.018,1.575,.002-.176*i,.007,2.607,.0035)
for j in range(15):
    for i in range(20):
        x=-5.89+i*.65;y=-4.675+j*.506
        if x>0 and y>-.1:continue
        box((J,'庭院石板'),R.choice(pave),x,y,-.596,.645,.499,.124)
box((J,'地基'),cement,.4,6.07,-.968,14.6,22.2,.774)
box((O,'场外雪原'),snow,0,0,-.868,260,260,.18)
# non-flat snow with shoveled path 
def terrain(x,y):
    wave=.021*sin(2.43*x+y)*sin(1.651*y)+.016*sin(5.4*x-2.1*y)+.006*cos(11*x+y)
    path=min(abs(x+2.715+.16*sin(y)) if y<1.62 else 10,math.hypot(x+2.686,y-1.61),abs(y-1.599) if -2.8<x<0 else 10)
    edge=min(abs(y+4.89),abs(16.66-y),abs(x-7.682),abs(x+6.86))
    return -.579+min(1,max(0,(path-.619+wave*2)*2.12))*(.191+wave+.148*math.exp(-edge*edge*4))+rr(-.01,.01)
vs=[];fs=[];nx=160;ny=249
for i in range(nx+1):
    for j in range(ny+1):
        x=-6.915+14.67*i/nx;y=-5.044+22.295*j/ny
        vs.append((x,y,terrain(x,y)))
        if i and j:
            p0=i*(ny+1)+j;fs.append((p0-ny-2,p0-1,p0,p0-ny-1))
mesh((K,'庭院地面雪'),snow,vs,fs)
vs_ground=vs
for i in range(94):
    x=rr(-6.58,7.37);y=R.choice([rr(-4.926,-4.42),rr(-1.256,-.74),rr(14.06,14.48),rr(16.34,16.89)])
    if abs(x+2.74)<1.07 or (.1<x<5.8 and y<0 and y>-2):continue
    mound((K,'院内堆雪'),snow,x,y,-.415,rr(.28,1.24),rr(.26,.617),rr(.104,.322))
# Wrought iron railings
def fence(T,width,num,gate=False):
    k=(H,'朱红小院门' if gate else '铁艺围栏');m=wine if gate else iron
    for i in range(num):
        w=width/num;t=shift(T,i*w)
        for z in [-.383,.429,.641]:
            box(k,m,w/2,0,z,w,.055,.045,t)
        box((K,'栏杆浮雪'),snow,w/2,0,.676,w,.057,.027,t)
        count=round(w/.151)
        for j in range(1,count):
            box(k,m,w*j/count,0,.023,.024,.03,.82,t)
        for j in [0,.34,.66,1]:box(k,m,w*j,0,.535,.03,.03,.205,t)
        if not gate:
            for dx in [-.125,0,.125]:
                for a,c in steps(0,2*pi,4):beam(k,m,t(w/2+dx+.106*cos(a),0,.536+.086*sin(a)),t(w/2+dx+.106*cos(c),0,.536+.086*sin(c)),.018)
        for x in ([0,w] if i==num-1 else [0]):
            box(k,m,x,0,.097,.079,.081,1.238,t)
            if not gate:
                rod(k,m,t(x,0,.704),t(x,0,.743),.059,.044)
                mound(k,m,*t(x,0,.779),.054,.054,.057,10,5)
        if not gate:box((J,'围栏基础'),cement,w/2,0,-.688,w,.271,.42,t)
fence(frame(-6.78,-4.91,0),3.144,2)
fence(frame(-3.636,-4.91,0),1.856,2,True)
fence(frame(-1.78,-4.91,0),9.41,5)
fence(frame(7.63,16.99,pi),14.41,7)
for x in (-6.78,7.63):fence(frame(x,-4.91,pi/2),21.90,11)
for x in [-3.636,-1.78]:
    k=(H,'柱头庭院灯');y=-4.91
    box(k,wine,x,y,.132,.124,.124,1.38)
    for z,w in [(.756,.196),(1.091,.421),(1.128,.425)]:box(k,dark,x,y,z,w,w,.042)
    v=[(x+a*w,y+c*w,z) for z,w in [(.793,.067),(1.083,.196)] for a,c in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    mesh(k,lamp,v,cube)
    for i in range(4):beam(k,dark,v[i],v[i+4],.025)
    mound((K,'门灯雪堆'),snow,x,y,1.143,.196,.19,.069)
    light('门柱灯',(x,y,1.008),12,.26)
T=frame(-.678,-5.01,0)
rod((H,'圆牌'),shadow,T(0,0,.27),T(0,-.046,.27),.438,n=64)
rod((H,'圆牌'),plum,T(0,-.047,.27),T(0,-.061,.27),.418,n=64)
brand(lambda u,v,z:T(u,v,z+.27),H,1.104)
flush()
# Patio furniture
k=(I,'长桌 · 铸铁')
cx,cy=1.392,-2.66
for u in (-1,1):
    for v in (-1,1):
        box(k,dark,cx+.856*u,cy+.377*v,-.165,.057,.057,.772)
    box(k,dark,cx+.937*u,cy,.202,.044,.94,.09)
    box(k,dark,cx,cy+u*.45,.202,1.884,.043,.09)
for i in range(9):box(k,dark,cx,cy+(i-4)*.103,.245,1.895,.095,.041)
box((K,'桌面积雪'),snow,cx,cy,.301,1.898,.921,.08)
for j in range(6):mound((K,'桌面雪堆'),snow,cx+rr(-.58,.58),cy+rr(-.172,.17),.326,rr(.231,.41),rr(.14,.291),rr(.042,.095))
for i,(x,y,ang) in enumerate([(cx-.53,cy-.779,.154),(cx+.45,cy-.819,-.081),(cx-.503,cy+.757,3.12),(cx+.473,cy+.788,3.18),(cx-1.339,cy,-1.69),(cx+1.39,cy,1.68)]):
    T=frame(x,y,ang);k=(I,'庭院椅 %02d'%(i+1))
    for u in [-.249,.249]:
        for v in [-.21,.21]:rod(k,dark,T(u,v,-.086),T(u,v*1.25,-.523),.018)
        rod(k,dark,T(u,-.205,-.101),T(u,-.29,.36),.018)
        beam(k,dark,T(u,-.25,.117),T(u,.161,.117),.027)
        rod(k,dark,T(u,.161,.117),T(u,.159,-.091),.016)
    for j in range(6):box(k,dark,0,j*.071-.175,-.078,.511,.062,.025,T)
    for j in range(4):box(k,dark,0,-.228-.014*j,.082+j*.079,.499,.031,.064,T)
    mound((K,'椅面雪堆'),snow,x,y,-.062,.237,.187,.049)
k=(I,'收拢的庭院伞')
x,y=3.86,-2.75
box(k,dark,x,y,-.468,.794,.761,.125)
rod(k,shadow,(x,y,-.435),(x,y,2.38),.048)
rod(k,dark,(x,y,2.351),(x-.44,y,2.351),.056)
x-=.44
vs=[];fs=[]
for i,(z,r) in enumerate([(-.075,.268),(.472,.221),(1.028,.109),(1.659,.216),(2.178,.104),(2.363,.053)]):
    for j in range(40):
        a=pi*j/20;d=r*(.82+.24*sin(a*10+i*.55))
        vs.append((x+cos(a)*d,y+sin(a)*d,z+(.059*sin(a*10) if not i else 0)))
        if i:
            t0=(i-1)*40+j;t1=(i-1)*40+(j+1)%40;fs.append((t0,t1,t1+40,t0+40))
mesh(k,fabric,vs,fs)
rod(k,dark,(x,y,.957),(x,y,1.051),.126)
mound((K,'伞尖雪堆'),snow,x,y,2.35,.086,.086,.039)
flush()
# small wall elbow
rod((C,'通气管'),stone,(-3.005,4.064,2.074),(-3.285,4.064,2.074),.071)
rod((C,'通气管'),stone,(-3.285,4.064,2.074),(-3.285,4.064,1.953),.072)
# cap front bay and linings, finish grade edges
for i,(a,c) in enumerate(steps(-2.42,2.42,40)):
    for z,m,k in [(-.04,pave[1],A),(3.24,stone,A),(6.54,stone,A),(6.581,snow,K)]:
        mesh((k,'弧形封板'),m,[arc(a,-.139,z),arc(c,-.139,z),front(c,.1,z),front(a,.1,z)],[(0,1,2,3)])
    mesh((A,'弧拱内收口'),stone,[arc(a,-.099,6.342),arc(c,-.099,6.342),arc(c,-.099,6.554),arc(a,-.099,6.554)],[(0,1,2,3)])
band((A,'一层弧窗下脚'),arc,-2.434,2.434,-.193,.17,34)
box((C,'厨房楼面'),cement,-1.51,4.125,-.097,3.024,2.157,.197)
box((L,'厨房室内反衬'),stone,-1.5,5.084,1.52,3,.049,3.08)
box((L,'厨房吊顶灯'),lamp,-1.37,4.09,2.928,.645,.69,.047)
for i in range(3):
    box((L,'厨房橡木柜'),wood,-2.32+i*.78,4.979,1.868,.763,.13,1.096)
    box((L,'厨房橡木柜'),dark,-2.06+i*.78,4.896,1.548,.114,.03,.021)
box((L,'厨房台面'),stone,-1.55,4.731,.888,2.83,.577,.078)
light('厨房灯',(-1.457,4.019,2.581),121,.43,(1,.755,.466))
# interior silhouettes detachable
k=(L,'弧窗 · 长桌与展示架')
box(k,stone,3.136,3.21,1.505,6.152,.088,3.046)
box(k,stone,5.95,1.6,1.56,.061,3.16,3.12)
for i in range(7):box(k,wood,5.685,1.73,i*.382+.218,.373,2.86,.033)
book=[mat('展品'+str(i),c) for i,c in enumerate(['af6246','9f4936','dfc09b','939986','909994'])]
for j in range(6):
    box(k,wood,5.685,.299+j*.571,1.39,.39,.038,2.55)
    for i in range(5):
        z=.238+i*.382
        for l in range(3):
            h=rr(.14,.31)
            box(k,R.choice(book),5.66,.403+j*.571+l*.102,z+h/2,.192,.082,h)
box(k,wood,3.14,.096,.753,3.3,.855,.084)
for i in [-1,1]:
    for j in [-1,1]:box(k,dark,3.14+1.5*i,.096+j*.33,.357,.046,.046,.717)
for i in range(4):
    x=2.04+i*.739
    box(k,oak,x,.858,.439,.461,.48,.076)
    box(k,oak,x,1.061,.729,.461,.058,.577)
    for u in [-1,1]:
        for v in [-1,1]:box(k,oak,x+.182*u,.858+.185*v,.225,.041,.041,.45)
    rod(k,white,(x,.18,.794),(x,.18,.896),.038,.049,16)
for i in [-1,0,1]:
    x=3.12+i*.981
    rod(k,dark,(x,.15,2.407),(x,.15,3.065),.006)
    rod(k,lamp,(x,.15,2.337),(x,.15,2.53),.18,.072,24)
light('窗内餐灯',(3.2,.789,2.235),257,.681,(1,.672,.36))
light('展示柜灯',(5.021,1.61,2.394),88,.421,(1,.756,.448))
for a,c in steps(-6.91,7.74,32):
    for y in [-5.01,17.22]:box((J,'收边石'),cement,(a+c)/2,y,-.699,c-a-.006,.126,.418)
for x in [-6.88,7.726]:box((J,'收边石'),cement,x,6.075,-.699,.18,22.153,.418)
for i in range(2):
    box((J,'院门石阶'),cement,-2.711,-5.167-.331*i,-.688-.116*i,1.97,.393,.227)
    box((K,'院门踏雪'),ice,-2.711,-5.167-.331*i,-.571-.116*i,1.953,.377,.021)
for i in range(35):
    for y in [-5.028,17.23]:
        x=rr(-6.91,7.74)
        if y<0 and abs(x+2.71)<1.17:continue
        mound((K,'路缘堆雪'),snow,x,y,-.67,rr(.46,1.12),rr(.23,.45),rr(.16,.271))
for y in [-5.044,17.227]:
    for i in range(nx):
        a=(i*(ny+1))+(0 if y<0 else ny)
        v0,v1=vs_ground[a],vs_ground[a+ny+1]
        mesh((K,'积雪立边'),snow,[v0,v1,(*v1[:2],-.566),(*v0[:2],-.566)],[(0,1,2,3)])
for x in [0,nx]:
    for i in range(ny):
        a=x*(ny+1)+i;v0,v1=vs_ground[a],vs_ground[a+1]
        mesh((K,'积雪立边'),snow,[v0,v1,(*v1[:2],-.654),(*v0[:2],-.654)],[(0,1,2,3)])
# Low raised beds, dormant shrubs & distant winter tree line
bark=mat('桦褐','553e33');pine=[mat('针叶'+str(i),c) for i,c in enumerate(['183831','224134','2c4837','2b4233'])]
def sapling(x,y,h,group=M,spread=.224):
    k=(group,'冬枝')
    def limb(a,az,zdir,length,rad,depth):
        zdir=max(.12,min(1.56,zdir));dx=cos(az)*cos(zdir);dy=sin(az)*cos(zdir)
        end=(a[0]+dx*length,a[1]+dy*length,a[2]+length*sin(zdir))
        rod(k,bark,a,end,rad,rad*.617,5)
        if depth>0:
            for j in range(3 if depth>2 else 2):
                limb(end,az+rr(-.642,.642)+j*2.5,zdir+rr(-.27,.347)-j*.217,length*rr(.559,.861),rad*.646,depth-1)
    for i in range(6):limb((x,y,-.51),i*2.4,rr(.96,1.49),h*rr(.238,.341),h*.011,4 if h>1.25 else 3)
def spruce(x,y,height,g=O):
    k=(g,'云杉');z=-.77 if g==O else -.47
    rod(k,bark,(x,y,z),(x,y,z+height),height*.023,.016,7)
    for i in range(11):
        levels=12;az=rr(0,2*pi);verts=[];fcs=[]
        for j in range(levels*2):
            a=az+pi*j/levels;w=height*(.028+.176*(1-i/11)**.724)*rr(.731,1.18)*(.675 if j%2 else 1)
            verts.append((x+w*cos(a),y+w*sin(a),z+height*(.134+.075*i+rr(-.047,.026))))
            fcs.append((j,(j+1)%(2*levels),2*levels))
        verts.append((x,y,z+height*(.35+i*.065)))
        mesh(k,R.choice(pine),verts,fcs)
        mesh((g if g==O else K,'树挂'),snow,[(x+(u-x)*.859,y+(v-y)*.859,w+height*.044) for u,v,w in verts],fcs)
for x,y,a,d in [(-4.88,1.398,1.604,5.23),(-4.09,-2.78,.74,2.84),(6.91,2.277,.759,10.944),(-5.659,11.51,1.044,7.14)]:
    for u in [-1,1]:
        box((M,'花圃'),oak,x+u*a/2,y,-.375,.059,d,.32)
        box((M,'花圃'),oak,x,y+u*d/2,-.375,a,.059,.32)
    box((K,'花圃积雪'),snow,x,y,-.236,a-.004,d-.004,.133)
    for j in range(int(d*1.4)):
        xx=x+rr(-.29,.29)*a;yy=y+rr(-.451,.451)*d
        mound((K,'花圃雪堆'),snow,xx,yy,-.171,.376,.45,.126)
        sapling(xx,yy,rr(.782,1.288))
for x,y,h in [(-5.6,15,2.64),(-5.3,1.58,2.24),(-4.8,.66,1.62),(6.9,-.79,2.2),(7.015,14.265,1.44)]:spruce(x,y,h,M)
for x,y,h in [(-4.62,14.7,2.44),(6.86,12.621,3.88),(-5.76,5.37,3.04),(-4.35,2.29,2.2),(-5.946,13.66,3.37)]:sapling(x,y,h)
for i in range(146):
    a=2*pi*i/146;r=rr(31,48)
    spruce(r*cos(a),6+r*sin(a),rr(4,10.6))
flush()

# Lighting
def camera(name,loc,target,lens,shift=0):
    dat=b.data.cameras.new(name);cam=makeobj(name,dat,N);cam.location=loc;cam.rotation_euler=(V(target)-V(loc)).to_track_quat('-Z','Y').to_euler()
    dat.lens=lens;dat.shift_y=shift;dat.clip_end=350;dat.passepartout_alpha=1;return cam
cams=[camera('01 · 前院',(-10.52,-14.53,2.37),(.37,2.46,2.96),32.5,.058),
      camera('02 · 背立面',(.59,34.15,1.89),(.63,13.47,2.69),39,.076),
      camera('03 · 鸟瞰',(-17.31,-23.24,25.48),(.31,5.92,1.83),42),
      camera('04 · 入户',(-6.06,-3.74,1.41),(.037,1.51,2.06),34,.045),
      camera('05 · 左立面',(-25,6.94,4.13),(0,6.94,4.13),34),
      camera('06 · 院门低视角',(-7.04,-8.12,1.014),(.4,1.92,2.678),30,.08)]
sun=b.data.lights.new('冬日斜阳','SUN');sun.angle=.125
so=makeobj('冬日斜阳',sun,N)
world=s.world=b.data.worlds.new('松雪 · 天色');world.use_nodes=True
tree=world.node_tree;nodes=tree.nodes;links=tree.links
bg=nodes.get('Background');sky=nodes.new('ShaderNodeBackground')
ray=nodes.new('ShaderNodeLightPath');mix=nodes.new('ShaderNodeMixShader')
sep=nodes.new('ShaderNodeSeparateXYZ');coords=nodes.new('ShaderNodeTexCoord');ramp=nodes.new('ShaderNodeValToRGB')
links.new(coords.outputs['Generated'],sep.inputs[0]);links.new(sep.outputs['Z'],ramp.inputs[0]);links.new(ramp.outputs[0],sky.inputs[0])
links.new(ray.outputs[0],mix.inputs[0]);links.new(bg.outputs[0],mix.inputs[1]);links.new(sky.outputs[0],mix.inputs[2]);links.new(mix.outputs[0],nodes.get('World Output').inputs[0])
for a,loc in zip([coords,sep,ramp,ray,sky,bg,mix,nodes.get('World Output')],[(-850,-400),(-630,-400),(-430,-400),(-420,290),(-90,-300),(-90,-100),(170,0),(440,0)]):a.location=loc
def setup(idx,night):
    s.camera=cams[idx]
    s.render.resolution_x,s.render.resolution_y=[(1920,1440),(1920,1440),(1920,1650),(1760,1600),(1920,1272),(1600,1730)][idx]
    ramp.color_ramp.elements[0].color=rgb('6a88ba' if night else 'c3dcfa')
    ramp.color_ramp.elements[1].color=rgb('1c2a50' if night else '447ecd');ramp.color_ramp.elements[1].position=.42
    sky.inputs[1].default_value=.59 if night else 1.52
    bg.inputs[0].default_value=rgb('83a1d4' if night else 'beDAff');bg.inputs[1].default_value=.422 if night else 1.12
    sun.energy=.24 if night else 3.8;sun.color=(.49,.62,1) if night else (1,.833,.648)
    so.rotation_euler=V((-4, -6 if idx==1 else 6,-6.62)).to_track_quat('-Z','Y').to_euler() if idx==1 else V((4.52,6,-6.58)).to_track_quat('-Z','Y').to_euler()
    for j,m in enumerate(curt+[back,gold,lamp]):
        q=m.node_tree.nodes.get('Principled BSDF').inputs
        q['Emission Strength'].default_value=([2.23,1.67,1.97,2.53,2,1.58,6] if night else [.026,.04,.017,.04,.015,.155,1])[j]
        q['Emission Color'].default_value=rgb(['ffbe6f','ffb465','ffcc89','ffda93','ffaa55','ffd175','ffd482'][j])
        if j<4:q['Base Color'].default_value=rgb('d3c6af' if night else '8596a0')
    for o in cols[N].objects:
        if o.type=='LIGHT' and o.data.type=='POINT':o.hide_render=not night
    s.view_settings.exposure=.66 if night else -.28
setup(0,True)
b.context.view_layer.update()
for scr in b.data.screens:
    for area in scr.areas:
        if area.type=='VIEW_3D':
            sp=area.spaces.active;sp.overlay.show_overlays=False;sp.shading.color_type='MATERIAL';sp.shading.light='STUDIO';sp.shading.show_cavity=True;sp.shading.cavity_type='WORLD';sp.shading.show_shadows=True
            sp.region_3d.view_distance=24;sp.region_3d.view_location=(.6,5,3.1);sp.region_3d.view_rotation=cams[0].rotation_euler.to_quaternion();sp.region_3d.view_perspective='CAMERA';sp.region_3d.view_camera_zoom=6
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
if 'save' in args:
    s['外观版本']='照片优先 · 左翼 7.15 m · 两层各二窗'
    s['参考基准']='门中心 (0,1.62,0) 米 · 楼层标高 0 / 3.2 / 6.4 m'
    # Origin per component, retain world transforms 
    b.ops.object.select_all(action='DESELECT')
    for obj in s.objects:
        if obj.type=='MESH':obj.select_set(True)
    b.ops.object.origin_set(type='ORIGIN_GEOMETRY',center='BOUNDS')
    b.ops.object.select_all(action='DESELECT')
    b.ops.file.pack_all()
    b.ops.wm.save_as_mainfile(filepath=str(out/'Weile_12.blend'),compress=True)
for j,(idx,night,name) in enumerate([(0,True,'Front'),(1,False,'Rear'),(2,False,'Aerial'),(0,False,'Day'),(3,True,'Door'),(4,False,'Side'),(5,True,'Villa')]):
    if str(j) not in args:continue
    setup(idx,night)
    if 'test' in args:s.render.resolution_percentage=46;s.cycles.samples=5
    s.render.filepath=str(out/(('review/' if 'test' in args else '')+name+'.png'))
    b.ops.render.render(write_still=True)
