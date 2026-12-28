import bpy as b,sys,math
from pathlib import Path
out=Path(b.data.filepath).parent
sc=b.context.scene
for other in list(b.data.scenes):
    if other!=sc:b.data.scenes.remove(other)
assert len(next(c for c in sc.collection.children if c.name.startswith("09")).objects)==8
assert len(next(c for c in sc.collection.children if c.name.startswith("13")).objects)==0
assert len([o for o in sc.objects if o.name.startswith('西侧墙') and '玻璃' in o.name])==4
print('OBJECTS',len(sc.objects),'VERTS',sum(len(o.data.vertices) for o in sc.objects if o.type=='MESH'))
print('RESOURCES',b.utils.blend_paths(absolute=True,packed=False))
# strip production shaders to core glTF PBR
for m in b.data.materials:
    if not m.use_nodes:continue
    t=m.node_tree;t.nodes.clear()
    bs=t.nodes.new('ShaderNodeBsdfPrincipled');q=bs.inputs
    t.links.new(bs.outputs[0],t.nodes.new('ShaderNodeOutputMaterial').inputs[0])
    q['Base Color'].default_value=m.diffuse_color
    q['Roughness'].default_value=m.roughness;q['Metallic'].default_value=m.metallic
    if m.name=='中空玻璃':
        q['Alpha'].default_value=.168;m.surface_render_method='BLENDED'
    if '灯罩' in m.name or '铜字' in m.name or '壁炉余烬' in m.name or 'LED' in m.name:
        q['Emission Color'].default_value=m.diffuse_color;q['Emission Strength'].default_value=.54
b.ops.object.select_all(action='DESELECT')
groups=[]
for c in list(sc.collection.children):
    if c.name[:2] in ['12','14','15','28']: continue
    objects=list(c.objects)
    if not objects:continue
    p=b.data.objects.new(c.name,None);sc.collection.objects.link(p);groups.append(p)
    p.select_set(True)
    for o in objects:
        o.select_set(True);o.parent=p
        if o.type=='MESH':
            o.modifiers.clear()
            if '红砖' in o.name:
                import bmesh
                bm=bmesh.new();bm.from_mesh(o.data)
                # retain the outward face of each recessed brick
                remove=[f for i,f in enumerate(bm.faces) if i%6!=2]
                bmesh.ops.delete(bm,geom=remove,context='FACES')
                bm.to_mesh(o.data);bm.free();o.data.update()
b.context.view_layer.objects.active=next(o for o in sc.objects if o.type=='FONT')
b.ops.object.convert(target='MESH')
root=b.data.objects.new('Weile_12_1F | Three ground entry 12,0,1.2',None);sc.collection.objects.link(root)
for p in groups:p.parent=root;p.select_set(True)
root.rotation_euler.z=math.pi;root.location=(12,.42,0);root.select_set(True)
b.context.view_layer.update()
b.ops.export_scene.gltf(filepath=str(out/'Weile_12_1F.glb'),export_format='GLB',use_selection=True,export_yup=True,export_animations=False,export_texcoords=False,export_cameras=False,export_lights=False)



