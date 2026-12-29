# Can also be run independently on the saved model.
import bpy as b,sys
from pathlib import Path
s=b.context.scene;overview=next(sc for sc in b.data.scenes if '二楼平面' in sc.name)
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
HERE=Path(__file__).resolve().parent;TEMP=HERE.parent/'review'/'f2'
for name in args:
    if name not in b.data.objects or b.data.objects[name].type!='CAMERA':continue
    sc=overview if name in ['Plan','Dollhouse'] else s
    sc.camera=b.data.objects[name]
    if sc==overview:
        b.data.collections['62  二楼平面 · 标注'].hide_render=name!='Plan'
        sc.render.resolution_y=1900 if name=='Plan' else 1610
    else:sc.view_settings.exposure=-.18 if name=='Exterior' else -1.124
    if 'test' in args:sc.render.resolution_percentage=42;sc.cycles.samples=7
    sc.render.filepath=str((TEMP if 'test' in args else HERE)/(name+'.png'))
    b.ops.render.render(scene=sc.name,write_still=True)
