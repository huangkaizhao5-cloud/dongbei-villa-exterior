"""Run on the saved master in an independent Blender process. No save of the blend."""
import bpy as b, bmesh, math, sys, json, re
from mathutils import Vector as V,Matrix
from pathlib import Path
out=Path(b.data.filepath).parent
s=b.context.scene
for sc in list(b.data.scenes):
    if sc!=s:b.data.scenes.remove(sc)
assets=[o for o in s.objects if o.type=='MESH' and o.name.startswith('SM_F2_')]
assert len(assets)>200
pbr={}
for j,m in enumerate(list(b.data.materials)):
    if not m.use_nodes:continue
    t=m.node_tree;t.nodes.clear()
    bs=t.nodes.new('ShaderNodeBsdfPrincipled');q=bs.inputs
    t.links.new(bs.outputs[0],t.nodes.new('ShaderNodeOutputMaterial').inputs[0])
    q['Base Color'].default_value=m.diffuse_color
    q['Roughness'].default_value=m.roughness;q['Metallic'].default_value=m.metallic
    if m.name=='中空玻璃':
        q['Alpha'].default_value=.162;m.surface_render_method='BLENDED'
    if any(i in m.name for i in ['LED','灯罩','铜字','壁炉余烬']):
        q['Emission Color'].default_value=m.diffuse_color;q['Emission Strength'].default_value=.62
    pbr[m.name]={'color':[round(a,5) for a in m.diffuse_color[:3]],'roughness':round(m.roughness,4),'metallic':round(m.metallic,4),'opacity':round(q['Alpha'].default_value,3),'glow':round(q['Emission Strength'].default_value,3)}
def web():
    b.ops.object.select_all(action='DESELECT')
    groups=[]
    for c in list(s.collection.children):
        if c.name[:2] in ['12','14','15','28','59']:continue
        objects=list(c.objects)
        if not objects:continue
        root=b.data.objects.new(c.name,None);s.collection.objects.link(root);groups.append(root)
        root.select_set(True)
        for o in objects:
            o.select_set(True)
            if not o.parent:o.parent=root
            if o.type!='MESH':continue
            o.modifiers.clear()
            if 'SimpleBoxes' in o:del o['SimpleBoxes']
            if '红砖' in o.name:
                bm=bmesh.new();bm.from_mesh(o.data)
                bmesh.ops.delete(bm,geom=[f for i,f in enumerate(bm.faces) if i%6!=2],context='FACES')
                bm.to_mesh(o.data);bm.free();o.data.update()
            if 'SM_F2_' in o.name:
                o.data.uv_layers.remove(o.data.uv_layers[1])
                if any(name in o.name for name in ['Quilt','Drape','Runner']):
                    md=o.modifiers.new('Web','DECIMATE');md.ratio=.24
    b.context.view_layer.objects.active=next(o for o in s.objects if o.type=='FONT')
    b.ops.object.convert(target='MESH')
    master=b.data.objects.new('Weile_12_2F | Three entry 12,0,1.2',None);s.collection.objects.link(master)
    for root in groups:root.parent=master;root.select_set(True)
    master.rotation_euler.z=math.pi;master.location=(12,.42,0);master.select_set(True)
    b.context.view_layer.update()
    b.ops.export_scene.gltf(filepath=str(out/'Weile_12_2F.glb'),export_format='GLB',use_selection=True,export_yup=True,export_animations=False,export_texcoords=True,export_cameras=False,export_lights=False,export_extras=True)
def engine():
    folder=out/'UE5'/'SourceAssets';folder.mkdir(exist_ok=True,parents=True)
    b.ops.object.select_all(action='DESELECT')
    record={'units':'meters','floor_z':3.2,'assets':[],'materials':{}}
    mats=record['materials']
    for j,m in enumerate(sorted({m for ob in assets for m in ob.data.materials},key=lambda mat:mat.name)):
        name='M_F2_%03d'%j
        mats[name]=dict(pbr[m.name],title=m.name)
        m.name=name
    for ob in assets:
        if ob.parent:
            w=ob.matrix_world.copy();ob.parent=None;ob.matrix_world=w
    b.context.view_layer.update()
    # Axis-aligned convex collision solids in each asset's local frame.
    poly=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    for ob in sorted(assets,key=lambda a:a.name):
        name=ob.name;short=name[6:];pos=ob.location.copy()
        bounds=[min(pt[i] for pt in ob.bound_box) if sign==0 else max(pt[i] for pt in ob.bound_box) for i in range(3) for sign in range(2)]
        boxes=json.loads(ob.get('SimpleBoxes','[]'))
        hulls=[]
        for rect in boxes:
            # Raise collision on top of the separate finish layer.
            if short.startswith('Slab'):rect[-1]=0
            hulls.append([V((x,y,z+3.2))-pos for z in rect[4:] for x,y in [(rect[0],rect[2]),(rect[1],rect[2]),(rect[1],rect[3]),(rect[0],rect[3])]])
        if short=='Attic_Treads':
            for i in range(6):
                a=math.pi-(i+1)*math.pi/6
                hulls.append([V((1.227+r*math.cos(t),9.525+r*math.sin(t),3.2+3.2/18*(6+i+h)))-pos for h in [0,1] for r,t in [(.073,a),(1.133,a),(1.133,a+math.pi/6),(.073,a+math.pi/6)]])
        if short.startswith(('Bed_','Cabinet_','Wardrobe_','GatheringTable','Chair_','Bench_','Console','RoundTable','Vanity','Toilet','GameShelf','PlantRack','Door_','Sash_')):
            a,c,d,e,f,g=bounds
            if short.startswith('Door'):
                if c-a<e-d:a,c=(a+c)/2-.031,(a+c)/2+.031
                else:d,e=(d+e)/2-.031,(d+e)/2+.031
            hulls.append([(x,y,z) for z in [f,g] for x,y in [(a,d),(c,d),(c,e),(a,e)]])
        # Keep the tread volume free from a single enclosing stair collision.
        jobs=[]
        for j,pts in enumerate(hulls):
            label='UCX_%s_%02d'%(name,j)
            m=b.data.meshes.new(label);m.from_pydata(pts,[],poly);m.update()
            collider=b.data.objects.new(label,m);s.collection.objects.link(collider)
            collider.select_set(True);jobs.append(collider)
        entry={'name':name,'group':ob.users_collection[0].name,'pivot':[round(x,6) for x in pos],'bounds':[round(x,6) for x in bounds],'slots':[m.name for m in ob.data.materials],'ucx':len(jobs),'open':ob.get('OpenDeg',0),'width':ob.get('ClearWidth',0)}
        record['assets'].append(entry)
        ob.location=(0,0,0);ob.select_set(True);b.context.view_layer.objects.active=ob
        b.context.view_layer.update()
        b.ops.export_scene.fbx(filepath=str(folder/(name+'.fbx')),use_selection=True,object_types={'MESH'},apply_unit_scale=True,apply_scale_options='FBX_SCALE_NONE',axis_forward='-Y',axis_up='Z',use_mesh_modifiers=True,mesh_smooth_type='FACE',use_triangles=True,bake_anim=False,use_custom_props=False)
        for co in jobs:b.data.objects.remove(co,do_unlink=True)
        ob.select_set(False);ob.location=pos
    (folder/'layout.json').write_text(json.dumps(record,indent=1,ensure_ascii=False),encoding='utf-8')
if 'ue' in sys.argv:engine()
else:web()

