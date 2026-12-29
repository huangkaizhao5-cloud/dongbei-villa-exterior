"""Run with UnrealEditor-Cmd -run=pythonscript in the dedicated Weile12 project only."""
from pathlib import Path
import unreal as u, json,sys
FOLDER=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())).resolve()
assert (FOLDER/'Weile12.uproject').is_file()
src=FOLDER/'SourceAssets'
data=json.loads((src/'layout.json').read_text('utf-8'))
assets=data['assets']
editor=u.EditorAssetLibrary
tools=u.AssetToolsHelpers.get_asset_tools()
sm=u.get_editor_subsystem(u.StaticMeshEditorSubsystem) or u.get_default_object(u.StaticMeshEditorSubsystem)
print('WEILE subsystems',sm,u.get_editor_subsystem(u.LevelEditorSubsystem),u.get_editor_subsystem(u.EditorActorSubsystem))
folder='/Game/Weile12'
def load(r):
    key=folder+'/'+r
    return editor.load_asset(key) if editor.does_asset_exist(key) else None
def import_all(entries):
    tasks=[]
    for d in entries:
        mesh=load('Meshes/'+d['name'])
        if mesh and sm.get_convex_collision_count(mesh)==d['ucx']:continue
        task=u.AssetImportTask()
        task.filename=str(src/(d['name']+'.fbx'))
        task.destination_path=folder+'/Meshes'
        task.automated=True;task.save=True;task.replace_existing=True;task.replace_existing_settings=True
        opt=u.FbxImportUI();opt.automated_import_should_detect_type=False
        opt.import_mesh=True;opt.import_materials=False;opt.import_textures=False
        opt.import_as_skeletal=False;opt.mesh_type_to_import=u.FBXImportType.FBXIT_STATIC_MESH
        opt.static_mesh_import_data.combine_meshes=False
        opt.static_mesh_import_data.generate_lightmap_u_vs=False
        opt.static_mesh_import_data.auto_generate_collision=bool(d['ucx'])
        opt.static_mesh_import_data.one_convex_hull_per_ucx=True
        opt.static_mesh_import_data.normal_import_method=u.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS
        task.options=opt
        tasks.append(task)
    for j in range(0,len(tasks),24):tools.import_asset_tasks(tasks[j:j+24])
    print('WEILE Imported',len(tasks))
def bounds(ob):
    a=ob.get_bounds()
    return [round(getattr(a.origin,i)+side*getattr(a.box_extent,i),3) for i in 'xyz' for side in [-1,1]]
def inspect(entries):
    for d in entries:
        ob=load('Meshes/'+d['name'])
        if ob:
            print('WEILE',d['name'], 'geo',bounds(ob), 'input',d['bounds'],'slots',[str(a.material_slot_name) for a in ob.static_materials], 'COL',sm.get_simple_collision_count(ob),sm.get_convex_collision_count(ob),'UV',sm.get_num_uv_channels(ob,0))
        else:print('WEILE missing',d['name'])
if True:
    initial=[a for a in assets if a['name'] in ['SM_F2_Door_E','SM_F2_Door_C','SM_F2_Wall_EastHall','SM_F2_Bed_Family','SM_F2_Floor_Landing','SM_F2_Slab_Return','SM_F2_Attic_Treads']]
    import_all(assets);inspect(initial)



