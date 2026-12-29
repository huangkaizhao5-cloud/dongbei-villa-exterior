# 唯乐 12 幢 · 二楼

[点平面图选房](index.html)　[二楼剖视](Dollhouse.png)　[家庭房 E](Family.png)　[临窗休闲厅](Gallery.png)　[UE 5.9 工程](UE5/Weile12.uproject)　[Blender 整栋](Weile_12_2F.blend)

![正面朝下的二楼平面](Plan.png)

## 看图与改模

- 图册可离线打开。点选房间、使用左右方向键，或点击图片放大。图册的 13 张图由 Blender 渲染。
- Blender 5.3.1 的主场景保留庭院、一楼、二楼和坡屋顶。用另一个场景「二楼平面 | 正面朝下」核对房间关系。平面图里的门按示意角度打开，62 集合控制文字标注。主体家具与主场景联动。
- UE 5.9 工程只含二楼测试关卡 `/Game/Weile12/L_SecondFloor`。默认视点可在场景大纲中找到 Gallery 相机和 Start_Gallery。下楼口没有复制一楼梯段，上楼口没有完整三楼，跨层漫游使用 Blender 合并版检查。
- [网页 GLB](Weile_12_2F.glb) 含庭院、一楼和二楼，沿用既有的 Three.js 根变换，在同一场景中只加载一份合并模型。省略远景、灯光和相机，简化砖面、布料与倒角，仅保留新网格的贴图 UV。该文件约 42 MB。请保留根节点，Blender 的 (x, y, z) 米对应 Three.js 的 (12−x, z, y−0.42) 米。

## 依据与估建

- 压缩包内的二楼结构图决定房间关系。前院在下方，右后是 C、右前是 D，套卫位于两房中间。左边的 E 有一大一小两张床，套卫在后侧。三间卫浴都从对应卧室进入。入口前的长桌和四把椅子靠挑空，电视位于 D 房外侧。
- 《二楼卧室 E》两张照片用于确定西侧床头、灰帘、木百叶、分区地面、床尾凳、圆桌、绿垫椅和空调。《别墅视频（二楼拍摄）》约 0–7 秒见回廊、电视、房门与转梯，约 8–12 秒可俯看一层弧窗。《别墅内视频》约 56–82 秒补充了木门、格架、桌面和楼梯细节。
- 参考了 [室内项目的空间说明](https://github.com/yylnb/dongbei-villa/blob/main/docs/SPACE.md) 和 [坐标布局](https://github.com/yylnb/dongbei-villa/blob/main/src/layout.js)。二楼直接对齐本地一楼楼梯、外墙与窗洞，替代此前的临时轮廓与封墙。东翼接入处截短旧外墙，转角侧窗向前调 0.19 米，室外机随之避让，屋面内侧相交的檐板已裁切。
- C、D 各放一张约 1.70 米宽的双人床。E 房床宽约 1.73、1.15 米。C、D 软装、三套洁具、门窗开启方向、转梯几何和具体尺寸均依风格推定。未做现场测量，比例供游戏与空间预演使用。

## UE5 交接

| 对象 | 交接方式 |
|---|---|
| 40–45 集合 | 楼板、面层、外墙、隔墙、天花和收边分开。主要外墙芯厚 0.242 米，内隔墙厚 0.164 米。楼面标高 3.20 米，主厅净高约 2.97 米，东翼约 2.69 米。 |
| 46–49 集合 | 6 个门扇与 11 个外开窗扇各有局部合页轴。弧窗固定。Blender 绕本地 Z 轴从 0 转到 OpenDeg，门为 ±90°，窗为 −55°。UE Yaw 符号相反，测试关卡将门预打开、窗关闭。角度见 Actor 标签。 |
| 50–59 集合 | 18 级回转梯、护栏、休闲区、客房、洁具、织物、照明。床品随床架移动，桌椅和柜体可单独编辑。 |
| 资产 | [源文件与清单](UE5/SourceAssets/layout.json) 同目录有逐件 FBX。每个网格按自身原点导出，清单 pivot 为 Blender 世界坐标米，UE 坐标取 (100x, −100y, 100z) 厘米。bounds 为局部包围盒，open 为 Blender 角度。 |
| UV 与材质 | 新增 207 个网格都有 UV0_Metric 和 UV1_Packed。第一套用于按米平铺，局部可重叠，第二套逐件智能投影打包。UE 用 59 个基础材质与关卡内的组件材质覆盖。独立拖入原始静态网格时应按清单赋材质。高精度木纹、棉麻和灯光效果在 Blender 主文件中，高清贴图待后续制作。 |

## 复查记录

- 重开 Blender 主文件，以 5° 为步长对每扇门窗从关闭到目标角度做三角面相交检查，17 个活动件均未检测到干涉。楼梯踏步中心与出口向上射线抽查的最小净空，一楼上二楼约 2.60 米，二楼上阁楼约 2.01 米。阁楼出口偏紧，后续建三楼时应按角色胶囊和坡屋面再检查。
- UE 5.9.0 后台实际导入并重开关卡，核对 207 个静态网格、两套 UV、159 个 UCX 凸碰撞体、17 个可动组件，关卡共 219 个 Actor。十条射线检查了楼板、挑空、隔墙、转梯和六个打开的门洞中心。
- 当前检查基于几何和 UE 无渲染模式。未做角色胶囊实走、游戏输入、门窗交互蓝图、烘焙贴图或 Lumen 视觉验收。沿用的一楼、庭院与外景资产尚未成批迁移至 UE。建模约定见 [AGENTS.md](../AGENTS.md)。

## 复现

先另存手改版本。下面的 Blender 命令在工程根目录执行，只在独立后台进程运行。第一条会重写二楼主文件和图册图片。最后两条分别导出网页和 UE 源资产。

```powershell
$blender = 'D:\Games\blender.exe'
$master = 'SecondFloor/Weile_12_2F.blend'
& $blender -b --factory-startup --python-exit-code 1 -P SecondFloor/build.py -- save Plan Dollhouse Gallery Library Landing Stair Family Beds RoomC RoomD Bath Atrium Exterior
& $blender -b $master --python-exit-code 1 -P SecondFloor/check.py -- strict
& $blender -b $master --python-exit-code 1 -P SecondFloor/export.py -- web
& $blender -b $master --python-exit-code 1 -P SecondFloor/export.py -- ue
```

UE 工程已带关卡。以下为复核命令。首次从空 Content 重建时，按顺序将 verify.py 换成 import_floor.py、level.py，再运行 verify.py。导入脚本会跳过碰撞数量已匹配的资产，关卡脚本会保留已布置的关卡。手工修改过的工程应另存后再更新需要的资产。

```powershell
$project = (Resolve-Path SecondFloor/UE5/Weile12.uproject).Path
$script = (Resolve-Path SecondFloor/UE5/verify.py).Path
& 'D:\UE_5.9\Engine\Binaries\Win64\UnrealEditor-Cmd.exe' $project -run=pythonscript "-script=$script" -unattended -nop4 -NullRHI -NoShaderCompile -stdout
```

