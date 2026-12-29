"""Reload level with Unreal Python. Does not modify assets."""
import json,unreal as u
from pathlib import Path
root=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir()))
data=json.loads((root/'SourceAssets'/'layout.json').read_text('utf-8'))
level=u.get_editor_subsystem(u.LevelEditorSubsystem)
assert level.load_level('/Game/Weile12/L_SecondFloor')
sys=u.get_editor_subsystem(u.EditorActorSubsystem)
actors={o.get_actor_label():o for o in sys.get_all_level_actors()}
world=u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
sm=u.get_default_object(u.StaticMeshEditorSubsystem)
nc=0;active=0;errors=[]
for d in data['assets']:
    name=d['name'];a=actors[name]
    xyz=a.get_actor_location();px,py,pz=d['pivot']
    if max(abs(xyz.x-px*100),abs(xyz.y+py*100),abs(xyz.z-pz*100))>.1:errors.append(name+' location')
    c=a.static_mesh_component
    m=c.static_mesh
    if m.get_name()!=name:errors.append(name+' mesh')
    if sm.get_num_uv_channels(m,0)!=2:errors.append(name+' UV')
    hit=sm.get_convex_collision_count(m);nc+=hit
    if hit!=d['ucx']:errors.append(name+' collision')
    if d['open']:
        active+=1
        if c.mobility!=u.ComponentMobility.MOVABLE:errors.append(name+' mobility')
    for j,slot in enumerate(m.static_materials):
        if c.get_material(j).get_name()!=str(slot.material_slot_name):errors.append(name+' material')
print('WEILE RELOAD',len(actors),'actors',nc,'UCX',active,'movable hinges',errors)
assert not errors
def trace(a,b):
    return u.SystemLibrary.line_trace_single(world,u.Vector(*a),u.Vector(*b),u.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[],u.DrawDebugTrace.NONE,True)
for tag,p,q,should in [
 ('gallery',(358,-652,440),(358,-652,170),True),('void',(315,-142,440),(315,-142,170),False),
 ('doorE',(-50,-649,432),(48,-649,432),False),('doorD',(570,-616,432),(697,-616,432),False),
 ('doorC',(570,-1073,432),(697,-1073,432),False),('wall',(566,-778,430),(664,-778,430),True),
 ('BathC',(839,-1040,418),(839,-931,418),False),('BathD',(839,-650,418),(839,-752,418),False),
 ('BathE',(-52,-1160,418),(84,-1160,418),False),('stairs',(63,-801,461),(63,-801,306),True)]:
    h=trace(p,q)
    print('WEILE RAY',tag,h is not None,should)
    if (h is not None)!=should:errors.append(tag)
print('WEILE DONE',errors)
assert not errors

