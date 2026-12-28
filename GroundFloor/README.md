# 唯乐 12 幢 · 一楼与庭院

[打开离线图册](index.html) · [门口近景](Entry.png) · [桌椅俯视](Patio.png) · [一楼平面](Plan.png) · [卧室 B](Rooms.png)

在 Blender 中打开 [Weile_12_1F.blend](Weile_12_1F.blend)。主场景包含建筑和庭院，场景「一楼平面 | 正面朝下」展示一楼布局。平面图上方是后院。第 31 号集合控制房间标注。桌椅在第 09 号集合，桌面和椅面上的雪在第 11 号集合。

## 照片与布局

- 门口的长桌和六把椅子围绕桌心顺时针转了 90°，短边朝前院围栏。伞的位置不变。院内没有树，远景树在围栏外。
- 沿用原版厨房正窗和露台，左侧墙每层两扇窗。右侧客房翼前方为卧室 B，后方为卧室 A，中间是两间独立套卫。右侧小屋顶按低四坡顶估建。
- 房间布局参考[朋友的室内项目](https://github.com/yylnb/dongbei-villa)、手绘平面和实拍。尺寸根据本地别墅外墙和门窗调整。左后方未标用途的区域暂作预留，卧室 A 的陈设参考卧室 B。二楼保留外观和挑空周边。模型未按实测尺寸校准。

## 对接与重建

[Weile_12_1F.glb](Weile_12_1F.glb) 已包含外壳、庭院和一楼家具。将 GLTFLoader 返回的 gltf.scene 加入场景时保留根变换，避免叠加原项目同位置的墙面和家具。Blender 的 (x, y, z) 米对应 Three.js 的 (12−x, z, y−0.42) 米，门口约为 (12, 0, 1.2)。GLB 使用简化材质，省略相机、灯光及远景，未包含碰撞和开门交互。

建模脚本读取上级目录的 villa.py 和本目录的 plan.json、detail.py、overview.py。以下 PowerShell 命令从工程根目录执行。前两条会覆盖合并版工程、渲染图和 GLB，手动编辑后请先另存。第三条只读核对。

```powershell
& 'D:\Games\blender.exe' -b --factory-startup --python-exit-code 1 -P GroundFloor/assemble.py -- save Entry Patio Living Kitchen Dining Gallery Window TV Cards Stair Rooms RoomA Wing Rear Outside Aerial Porch Night Bay Plan
& 'D:\Games\blender.exe' -b GroundFloor/Weile_12_1F.blend --python-exit-code 1 -P GroundFloor/export.py
& 'D:\Games\blender.exe' -b --factory-startup --python-exit-code 1 -P GroundFloor/verify.py
```
