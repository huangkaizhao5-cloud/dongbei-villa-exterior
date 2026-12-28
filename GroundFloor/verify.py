"""Run with a clean Blender background process. Checks both finished files without saving them."""
from pathlib import Path
import bpy as b
import sys
from mathutils import Vector

directory = Path(__file__).resolve().parent
b.ops.wm.open_mainfile(filepath=str(directory / "Weile_12_1F.blend"))
scene = b.context.scene
assert len(b.data.scenes) == 2
assert scene.camera.name == "Living"
assert not b.utils.blend_paths(absolute=True, packed=False)
def group(prefix):
    return next(c for c in scene.collection.children if c.name.startswith(prefix))
furniture = [o.name for o in group("09").objects]
snow = ["桌面积雪", "桌面雪堆", "椅面雪堆", "伞尖雪堆"]
turned = {name for name in furniture if name.startswith(("长桌", "庭院椅"))}
turned.update(snow[:3])
assert len(furniture) == 8 and len([n for n in furniture if "庭院椅" in n]) == 6
assert len(group("13").objects) == 0
windows = [o.name for o in scene.objects if "玻璃" in o.name and o.name.startswith("西侧墙")]
bedrooms = [o.name for o in scene.objects if "墙1 · 玻璃" in o.name and o.name.startswith("卧室")]
assert len(windows) == 4 and len(bedrooms) == 2
match = ("厨房正窗", "厨房侧实墙", "一层露台", "露台栏杆", "左翼1", "入户山花", "西侧墙")
# The procedural snow drifts vary between the original villa and the furnished
# version. Check them vertex-for-vertex when a furnished baseline is supplied.
base = directory.parent / "Weile_12.blend"
drifts = snow[:1]
if "--" in sys.argv:
    base = Path(sys.argv[sys.argv.index("--")+1]).resolve()
    drifts = snow
exact = furniture + drifts + [o.name for o in scene.objects if o.type == "MESH"
                     and any(tag in o.name for tag in match)
                     and not any(tag in o.name for tag in ("红砖", "纱帘", "窗内"))]
def bounds(obj):
    points = [obj.matrix_world @ v.co for v in obj.data.vertices]
    return (Vector(tuple(map(min, zip(*points)))), Vector(tuple(map(max, zip(*points)))))
expected = {key: bounds(scene.objects[key]) for key in furniture + snow + windows + bedrooms}
lo, hi = expected["长桌 · 铸铁"]
centre = (hi + lo) * .5
assert abs(centre.x - 1.392) < 1e-5 and abs(centre.y + 2.66) < 1e-5
assert (hi.y - lo.y) > 1.9 and (hi.x - lo.x) < .95
for coat in snow[:2]:
    low, high = expected[coat]
    assert low.x >= lo.x-.03 and high.x <= hi.x+.03
    assert low.y >= lo.y-.03 and high.y <= hi.y+.03
chairs = [expected[n] for n in furniture if n.startswith('庭院椅')]
min_y = min(v.y for v, _ in chairs)
assert min_y > -4.91 + .4 and min(v.x for v, _ in chairs) > 0
print('Table dimensions X, Y and distance from closest chair to fence axis:', hi.x-lo.x, hi.y-lo.y, min_y+4.91)
def target_position(name, point):
    if name in turned:
        return Vector((1.392 + (point.y + 2.66), -2.66 - (point.x - 1.392), point.z))
    return point
with b.data.libraries.load(str(base), link=True) as (library, imported):
    assert set(exact).issubset(library.objects)
    imported.objects = exact
for src in imported.objects:
    target = scene.objects[src.name]
    assert not src.parent and len(target.data.vertices) == len(src.data.vertices), src.name
    diff = max((target_position(src.name, src.matrix_basis @ p.co) - (target.matrix_world @ q.co)).length
               for p, q in zip(src.data.vertices, target.data.vertices))
    assert diff < 0.00001, (src.name, diff)
print("Quarter-turn and unaltered exterior verified:", len(exact))
b.ops.wm.read_factory_settings(use_empty=True)
assert "FINISHED" in b.ops.import_scene.gltf(filepath=str(directory / "Weile_12_1F.glb"))
b.context.view_layer.update()
scene = b.context.scene
root = next(o for o in scene.objects if o.name.startswith("Weile_12_1F"))
# Back in Blender Z-up, the GLB entrance must be at (12, -1.2, 0).
assert ((root.matrix_world @ Vector((0, 1.62, 0))) - Vector((12, -1.2, 0))).length < 0.0001
for key, (low, high) in expected.items():
    box = bounds(scene.objects[key])
    mapped = [root.matrix_world @ v for v in (low, high)]
    ref = (Vector(tuple(map(min, zip(*mapped)))), Vector(tuple(map(max, zip(*mapped)))))
    assert max((p - q).length for p,q in zip(box,ref)) < 0.0001, (key, box, ref)
print("GLB reimport verified:", len(scene.objects), "nodes and", len(expected), "bounding boxes")
