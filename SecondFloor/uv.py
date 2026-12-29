"""Tiled metric UV0 plus packed local UV1. Applied to new meshes in the main scene."""
import numpy as np,time
from mathutils import Vector
start=time.time()
b.ops.object.select_all(action='DESELECT')
def charts(ob):
    me=ob.data
    # Collapse repeated poles and remove zero-area end faces on the soft fabric meshes.
    if any(t in ob.name for t in ['Bed_','Toilet','Chair','Vanity','Plant','HVAC','Towel','Wardrobe']):
        bm=bmesh.new();bm.from_mesh(me)
        bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=.000012)
        bmesh.ops.dissolve_degenerate(bm,edges=bm.edges[:],dist=.0000004)
        bm.to_mesh(me);bm.free();me.update()
    uv=me.uv_layers.new(name='UV0_Metric')
    # Dominant plane projection in metres. Use continuous parametric coordinates on fabrics.
    nl=len(me.loops);nf=len(me.polygons)
    pos=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',pos)
    idx=np.empty(nl,np.int32);me.loops.foreach_get('vertex_index',idx)
    p=pos.reshape((-1,3))[idx];norm=np.empty(nf*3,np.float32);me.polygons.foreach_get('normal',norm)
    counts=np.empty(nf,np.int32);me.polygons.foreach_get('loop_total',counts)
    normals=np.repeat(norm.reshape((-1,3)),counts,axis=0)
    axis=np.argmax(abs(normals),axis=1)
    xy=np.where((axis==2)[:,None],p[:,[0,1]],np.where((axis==0)[:,None],p[:,[1,2]],p[:,[0,2]]))
    xy[:,0]*=np.where((normals[np.arange(nl),axis]<0)^(axis==1),-1.,1.)
    if 'Quilt' in ob.name or 'Runner' in ob.name:
        xy[:,0]=(idx//105)*.0172;xy[:,1]=(idx%105)*((ob.dimensions.y+.25)/104)
    if 'Drape' in ob.name:
        xy[:,0]=(idx%94)*(ob.dimensions.x/2 if 'Family' in ob.name else .76)/93
        xy[:,1]=(idx//94%31)*ob.dimensions.z/30
    uv.data.foreach_set('uv',np.ascontiguousarray(xy,np.float32).ravel())
    me.uv_layers.new(name='UV1_Packed')
    me.uv_layers.active_index=1
    b.context.view_layer.objects.active=ob;ob.select_set(True)
    b.ops.object.mode_set(mode='EDIT');b.ops.mesh.select_all(action='SELECT')
    b.ops.uv.smart_project(angle_limit=radians(57),margin_method='SCALED',island_margin=.009,correct_aspect=False)
    b.ops.object.mode_set(mode='OBJECT')
    ob.select_set(False)
    me.uv_layers.active_index=0;me.uv_layers[0].active_render=True
    for u in me.uv_layers:
        coords=np.empty(len(me.loops)*2,np.float32);u.data.foreach_get('uv',coords)
        assert np.isfinite(coords).all() and np.ptp(coords)>.0001,(ob.name,u.name)
        if u.name=='UV1_Packed':assert coords.min()>-.0005 and coords.max()<1.0005,(ob.name,coords.min(),coords.max())
targets=[ob for g in groups for ob in cols[g].objects if ob.type=='MESH']
for ix,ob in enumerate(targets):
    charts(ob)
    if ix%25==0:print('UV',ix,ob.name,round(time.time()-start,2),flush=True)
print('UV completed',len(targets),round(time.time()-start,2),flush=True)
b.context.view_layer.objects.active=None

