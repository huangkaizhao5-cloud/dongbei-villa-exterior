"""Read-only reopened Blender check: openings versus scene geometry and vertical centre lines."""
import bpy as b,math,sys,json
from mathutils import Vector as V,Matrix
from mathutils.bvhtree import BVHTree
s=b.context.scene
assets=[o for o in s.objects if o.type=='MESH' and o.name.startswith('SM_F2_')]
assert all(len(o.data.uv_layers)==2 and (o.scale-V((1,1,1))).length<.0001 for o in assets)
print('ASSETS',len(assets),sum(len(o.data.vertices) for o in assets),'verts',sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in assets),'triangles')
print('ATTACHED',b.utils.blend_paths(absolute=True,packed=False))
doors=[o for o in assets if 'OpenDeg' in o]
assert len(doors)==17,len(doors)
dg=b.context.evaluated_depsgraph_get()
def clearance(points):
    heights=[]
    for i,(x,y,z) in enumerate(points):
        ok,pos,n,ix,ob,m=s.ray_cast(dg,V((x,y,z+.03)),V((0,0,1)),distance=6)
        if not ok:continue
        heights.append((round(pos.z-z,3),i,ob.name))
        if pos.z-z<2.0:print('LOW',i,round(pos.z-z,3),ob.name,tuple(round(a,3) for a in [x,y,z]))
    print('MIN',min(heights) if heights else 'clear')
    return min(heights)[0] if heights else 6.
stairs1=[(.644,1.096+.777*(8.3+.4*i),.2*(1+i)) for i in range(8)]+[(.644,10.38,1.6)]+[(.805*(1.55+.3*i),10.381,1.8+i*.2) for i in range(8)]+[(3.43,10.381,3.2)]
stairs2=[]
for j in range(18):
    if j<6:x,y=.624,7.875+.3*j
    elif j<12:
        a=math.pi-(j-5.5)*math.pi/6;x,y=1.227+.604*math.cos(a),9.525+.604*math.sin(a)
    else:x,y=1.832,7.875+.3*(17-j)
    stairs2.append((x,y,3.2+(j+1)*3.2/18))
stairs2.append((1.832,7.477,6.4))
min1=clearance(stairs1);min2=clearance(stairs2)
def tree(o,m):
    return BVHTree.FromPolygons([m@v.co for v in o.data.vertices],[p.vertices[:] for p in o.data.polygons])
geometry={}
def near(ob,pt,r):
    a=[ob.matrix_world@V(q) for q in ob.bound_box]
    return all(min(v[i] for v in a)<pt[i]+r and max(v[i] for v in a)>pt[i]-r for i in range(3))
failed=[]
for ob in doors:
    p=ob.location.copy();p.z+=ob.dimensions.z/2
    static=[o for o in s.objects if o.type=='MESH' and o!=ob and near(o,p,1.32)]
    hit={}
    for j in range(0,int(abs(ob['OpenDeg']))+1,5):
        m=Matrix.Translation(ob.location)@Matrix.Rotation(math.radians(j*(1 if ob['OpenDeg']>0 else -1)),4,'Z')
        t=tree(ob,m)
        for o in static:
            if o.name not in geometry:geometry[o.name]=tree(o,o.matrix_world)
            if o.name not in hit and t.overlap(geometry[o.name]):hit[o.name]=j
    print('SWING',ob.name,ob['OpenDeg'],hit)
    if hit:failed.append(ob.name)
print('TEST',len(doors),'swings checked,',len(failed),'intersections')
if 'strict' in sys.argv:assert not failed and min1>2 and min2>2

