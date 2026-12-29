"""Build the separate 2F test level in a clean Weile12 project. Existing map is never overwritten."""
from pathlib import Path
import json,unreal as u
root=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir()))
assert (root/'Weile12.uproject').is_file()
project=json.loads((root/'SourceAssets'/'layout.json').read_text('utf-8'))
folder='/Game/Weile12'
editor=u.EditorAssetLibrary
tools=u.AssetToolsHelpers.get_asset_tools()
lib=u.MaterialEditingLibrary
ls=u.get_editor_subsystem(u.LevelEditorSubsystem)
act=u.get_editor_subsystem(u.EditorActorSubsystem)
mapname=folder+'/L_SecondFloor'
def make_material(name,desc):
    path=folder+'/Materials/'+name
    if editor.does_asset_exist(path):return editor.load_asset(path)
    mat=tools.create_asset(name,folder+'/Materials',u.Material,u.MaterialFactoryNew())
    mat.set_editor_property('two_sided',True)
    mp=u.MaterialProperty
    def const(a,val,y):
        if isinstance(val,list):
            p=lib.create_material_expression(mat,u.MaterialExpressionConstant3Vector,-440,y)
            p.set_editor_property('constant',u.LinearColor(*val,1.))
        else:
            p=lib.create_material_expression(mat,u.MaterialExpressionConstant,-440,y)
            p.set_editor_property('r',float(val))
        assert lib.connect_material_property(p,'',a)
    if desc['opacity']<1:
        mat.set_editor_property('blend_mode',u.BlendMode.BLEND_TRANSLUCENT)
        mat.set_editor_property('translucency_lighting_mode',u.TranslucencyLightingMode.TLM_SURFACE_PER_PIXEL_LIGHTING)
        const(mp.MP_OPACITY,desc['opacity'],500)
    const(mp.MP_BASE_COLOR,desc['color'],-90)
    const(mp.MP_ROUGHNESS,desc['roughness'],260)
    const(mp.MP_METALLIC,desc['metallic'],125)
    if desc['glow']>0:const(mp.MP_EMISSIVE_COLOR,[x*4 for x in desc['color']],380)
    # Compile on first load in the rendering editor.
    editor.save_loaded_asset(mat,False)
    return mat
mats={name:make_material(name,d) for name,d in project['materials'].items()}
sm=u.get_editor_subsystem(u.StaticMeshEditorSubsystem) or u.get_default_object(u.StaticMeshEditorSubsystem)
def find(d):return editor.load_asset(folder+'/Meshes/'+d['name'])
def check_import():
    issues=[];hulls=0
    for d in project['assets']:
        obj=find(d);assert obj,d['name']
        a=obj.get_bounds()
        xyz=[round(getattr(a.origin,i)+side*getattr(a.box_extent,i),3) for i in 'xyz' for side in [-1,1]]
        x0,x1,y0,y1,z0,z1=d['bounds']
        err=max(abs(a-b*100) for a,b in zip(xyz,[x0,x1,-y1,-y0,z0,z1]))
        nc=sm.get_convex_collision_count(obj);hulls+=nc
        slots=[str(a.material_slot_name) for a in obj.static_materials]
        uv=sm.get_num_uv_channels(obj,0)
        if err>.6 or nc!=d['ucx'] or uv!=2 or set(slots)!=set(d['slots']):
            issues.append((d['name'],round(err,4),nc,d['ucx'],uv,slots,d['slots']))
    print('WEILE validation',len(project['assets']),'UCX',hulls,'issues',len(issues))
    for issue in issues:print('CHECK',issue)
check_import()
def point(v):return u.Vector(100*v[0],-100*v[1],100*v[2])
def yaw(angle):return u.Rotator(roll=0,pitch=0,yaw=angle)
def spawn(klass,name,p,group,rot=None):
    ob=act.spawn_actor_from_class(klass,point(p),rot or yaw(0))
    ob.set_actor_label(name)
    ob.set_folder_path(group)
    return ob
def make_map():
    filename=root/'Content'/'Weile12'/'L_SecondFloor.umap'
    if filename.exists():
        assert ls.load_level(mapname)
        if any(a.get_actor_label().startswith('SM_F2_') for a in act.get_all_level_actors()):
            print('WEILE existing map preserved');return
    else:assert ls.new_level(mapname)
    for d in project['assets']:
        mesh=find(d)
        actor=spawn(u.StaticMeshActor,d['name'],d['pivot'],d['group'],yaw(-d['open'] if d['name'].startswith('SM_F2_Door_') else 0))
        comp=actor.static_mesh_component
        comp.set_mobility(u.ComponentMobility.MOVABLE if d['open'] else u.ComponentMobility.STATIC)
        comp.set_static_mesh(mesh)
        comp.set_collision_profile_name('BlockAllDynamic' if d['open'] else ('BlockAll' if d['ucx'] else 'NoCollision'))
        for ix,slot in enumerate(mesh.static_materials):
            comp.set_material(ix,mats[str(slot.material_slot_name)])
        if d['open']:actor.set_editor_property('tags',['Hinged','ClosedYaw_0','OpenYaw_%d'%(-d['open'])])
        if d['name'].startswith('SM_F2_Lamp_'):
            x,y,z=d['pivot']
            light=spawn(u.PointLight,'Light_'+d['name'],(x,y,z-.19),'Lighting')
            lc=light.get_component_by_class(u.PointLightComponent)
            lc.set_mobility(u.ComponentMobility.MOVABLE)
            lc.set_intensity(1450.0)
            lc.set_attenuation_radius(570.0)
            lc.set_light_color(u.LinearColor(1,.884,.748,1))
            lc.set_editor_property('source_radius',17.)
    spawn(u.PlayerStart,'Start_Gallery',(3.69,6.512,4.23),'Views',yaw(102.))
    cam=spawn(u.CameraActor,'Gallery',(1.218,6.87,4.711),'Views',u.Rotator(roll=0,pitch=-2.65,yaw=61.45))
    cam.get_component_by_class(u.CameraComponent).set_field_of_view(82.0)
    act.set_selected_level_actors([])
    assert ls.save_current_level()
    print('WEILE SAVED',len(act.get_all_level_actors()))
make_map()


