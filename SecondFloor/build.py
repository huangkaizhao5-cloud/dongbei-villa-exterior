"""Weile 12. Run in a clean Blender process. Never saves over the stage-one files."""
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
TEMP=ROOT/'review'/'f2'
TEMP.mkdir(exist_ok=True,parents=True)
GF=ROOT/'GroundFloor'
def module(part):
    file=HERE/part
    exec(compile(file.read_text('utf-8-sig'),str(file),'exec'),globals())
# Build only the shared shell and furnished first floor, before its temporary gallery.
def base():
    src1=(GF/'assemble.py').read_text('utf-8-sig').split('scene_views={')[0]
    src1=src1.replace('DIR=Path(__file__).resolve().parent','DIR=GF')
    def change(a,c):
        nonlocal src1
        assert a in src1,a
        src1=src1.replace(a,c)
    change('run(src[:src.index',"""src=src.replace("    S((g,n+' · 玻璃')","    if 3.45 < z0 < 6: return\\n    S((g,n+' · 玻璃')")
# Stop the outer masonry at the junction with the guest wing, not through its bedrooms.
src=src.replace("frame(W,0,pi/2),Y,eave,","frame(W,0,pi/2),2.70,eave,").replace("[(2.22,1.28),(6.92,2.25),(10.39,1.59),(12.454,1.18)]","[(2.22,1.28)]")
# Upper wall cores are provided by the new floor, retain outer brick skins.
src=src.replace("bounds=sorted(set([z0,z1]+", "bounds=sorted(set([z0,z1]+([3.2] if z0<3.2<z1 else [])+")
src=src.replace("for l,r in intervals(lo,hi,a,c):strip(key,finish", "if 3.1999<=lo<6.45 and not curved and n not in ['弧窗端垛','迎宾墩柱','后园墩柱','迎宾墩侧','后园墩侧']:continue\\n            for l,r in intervals(lo,hi,a,c):strip(key,finish")
run(src[:src.index""")
    # 1.28 m opening would cross the east return by 16 cm. Shift it back by 19 cm.
    change('run(src[:src.index',"""src=src.replace("[(2.22,1.28)]","[(2.03,1.28)]").replace("[(frame(W,0,pi/2),Y),","[(frame(W,0,pi/2),2.7),")
src=src.replace("1.217,8.83,11.36","0.727")
run(src[:src.index""")
    change('[(.19,2.71),(3.85,5.83)]','[(.19,2.71)]')

    change('liner(shift(bay,-2.42),4.84,[(2.42,4.04,.19,2.71),(2.42,4.04,3.85,5.83)],.238,6.26,curve=True)','liner(shift(bay,-2.42),4.84,[(2.42,4.04,.19,2.71)],.238,3.2,curve=True)')
    change('[],.274,6.22)','[],.274,3.2)')
    src1=src1[:src1.index('# Floor and gallery')]+src1[src1.index("block(V2,'左侧梁'"):]
    src1=src1[:src1.index("block(V2,'二楼衬墙'")]+src1[src1.index('# direct step'):]
    # Keep the luminous rings at the double-height window. Remove temporary fill over stairs.
    change('area((1.52,8.243,4.53),138,1.74)','')
    exec(compile(src1,'base_1F','exec'),globals())
base()
import bpy as b,bmesh
module('roof.py')
# Remove stage-one stair closure only after the replacement partitions are in scope.
for label in ['楼梯侧墙','楼梯后墙']:
    b.data.objects.remove(cols[V2].objects[label],do_unlink=True)
from mathutils import Vector as V,Matrix
b.context.view_layer.update()
s.name='唯乐 12 | 二楼与整栋'
for ob in s.objects:
    if ob.type=='MESH':
        v=sum((V(p) for p in ob.bound_box),V())/8
        ob.data.transform(Matrix.Translation(-v)); ob.location+=ob.matrix_world.to_3x3()@v
# New components are modelled relative to the finished floor, Z = +3.20 m.
Z=3.2
groups=['40  二楼 · 楼板','41  二楼 · 木地板与瓷砖','42  二楼 · 承围墙','43  二楼 · 房间隔墙','44  二楼 · 天花板','45  二楼 · 踢脚及木作','46  二楼 · 固定窗框','47  二楼 · 外开窗扇','48  二楼 · 门套','49  二楼 · 合页门扇','50  二楼 · 护栏','51  二楼 · 上阁楼转梯','52  二楼 · 公共厅','53  二楼 · 卧室 C','54  二楼 · 卧室 D','55  二楼 · 家庭房 E','56  二楼 · 三间套卫','57  二楼 · 窗帘百叶','58  二楼 · 吸顶灯与设备','59  二楼 · 灯光与机位']
SLAB,SURF,EXT,WALL,TOP,TRIM,FIX,WIN,JAMB,DOOR,RAIL,STAIR,HALL,RC,RD,RE,BATH,FAB,EQUIP,LIGHTS=groups
for i,n in enumerate(groups):
    c=cols[n]=b.data.collections.new(n);s.collection.children.link(c);c.color_tag='COLOR_0'+str([5,5,5,5,5,5,3,3,3,3,1,1,4,4,4,4,4,4,4,2][i])
meta={};simple={};sectionwall=[];doorinfo=[];wininfo=[]
def item(g,tag,pivot=None,**props):
    name='SM_F2_'+tag
    if name not in meta:meta[name]=dict(pivot=pivot,**props)
    return (g,name)
def bounds(k,m,x0,x1,y0,y1,lo,hi,collide=False):
    assert x1>x0 and y1>y0 and hi>lo,(k,x0,x1,y0,y1,lo,hi)
    box(k,m,(x0+x1)/2,(y0+y1)/2,(lo+hi)/2,x1-x0,y1-y0,hi-lo)
    if collide:simple.setdefault(k[1],[]).append([x0,x1,y0,y1,lo,hi])
def proxy(k,*vals):simple.setdefault(k[1],[]).append(list(vals))
def reuse(fun,group,tag,*params):
    # Re-home geometry from shared 1F builders without merging individual chairs or fixtures.
    existing=set(data);fun(*params)
    for key in set(data)-existing:
        v,f,m=data.pop(key);target=item(group,tag)
        assert target not in data,tag
        data[target]=[v,f,m]
def finish():
    # Use local origins without changing assembled positions. One mesh per movable prop.
    pairs=list(data)
    flush()
    for g,n in pairs:
        ob=cols[g].objects[n];me=ob.data
        values=meta[n].copy();ori=values.pop('pivot',None)
        bb=[V(q) for q in ob.bound_box]
        if ori is None:
            ori=sum(bb,V())/8
            if g in [RC,RD,RE,BATH,HALL]:ori.z=min(q.z for q in bb)
        ori=V(ori)
        me.transform(Matrix.Translation(-ori));ob.location=ori+V((0,0,Z))
        ob['Floor']=2
        for a,c in values.items():ob[a]=c
        if n in simple:ob['SimpleBoxes']=json.dumps(simple[n])
        if g in [FAB,SURF] or 'Quilt' in n or 'Pillow' in n or 'Plant' in n:ob.modifiers.clear()
        for md in ob.modifiers:
            if md.type=='BEVEL':
                md.width=.0028 if g in [FIX,WIN,JAMB,DOOR,RAIL,TRIM] else .004
                md.segments=3;md.harden_normals=True
        if g in [RC,RD,RE,BATH,HALL,FAB,EQUIP,RAIL] or 'Quilt' in n:
            for poly in me.polygons:
                if len(poly.vertices)==4 and poly.area<.008 and ('Blind' not in n):poly.use_smooth=True
            me.set_sharp_from_angle(angle=.72)
        if 'Quilt' in n or 'Drape' in n:
            md=ob.modifiers.new('织物厚度','SOLIDIFY');md.thickness=.017 if 'Quilt' in n else .003;md.offset=-1
    b.context.view_layer.update()
module('shell.py')
module('furnish.py')
finish()
module('views.py')
# Keep soft furnishings removable but let them follow their bed when moved.
for room in ['C','D','Single','Family']:
    bedobj=b.data.objects['SM_F2_Bed_'+room]
    for part in ['Quilt','Runner']:
        child=b.data.objects.get('SM_F2_'+part+'_'+room)
        if child:
            child.parent=bedobj;child.matrix_parent_inverse=bedobj.matrix_world.inverted()
b.context.view_layer.update()
if 'save' in args:
    module('uv.py')
    b.ops.file.pack_all()
    b.ops.wm.save_as_mainfile(filepath=str(HERE/'Weile_12_2F.blend'),compress=True)
module('render.py')



