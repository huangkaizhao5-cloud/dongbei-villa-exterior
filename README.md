# 东北北别墅 · 唯乐 12 幢

当前合并版包括庭院、一楼、二楼和阁楼预留口。二楼另有 UE 5.9 测试关卡。

[二楼离线图册](SecondFloor/index.html) · [整栋 Blender 工程](SecondFloor/Weile_12_2F.blend) · [UE 5.9 工程](SecondFloor/UE5/Weile12.uproject) · [二楼交接与验证](SecondFloor/README.md) · [一楼阶段版](GroundFloor/README.md)

![二楼剖视](SecondFloor/Dollhouse.png)

## 原始外景与庭院

![前院夜景](Villa.png)

## 使用模型

- 在 Blender 中打开 [Weile_12.blend](Weile_12.blend) 编辑场景。[villa.py](villa.py) 是参数化建模脚本。
- 网页端用 GLTFLoader 加载 [Weile_12.glb](Weile_12.glb)，保留根节点变换。门口约在 (12, 0, 1.2)，入户沿 −X。
- 重新导出时，在工程目录运行 `blender --background Weile_12.blend --python review/export.py`。这会覆盖同名 GLB。导出脚本会简化材质和网格，请在独立后台进程运行。

## 接入室内漫游

[室内项目](https://github.com/yylnb/dongbei-villa) · [在线漫游](https://villa.leonyeung.com) · [坐标与拼接说明](对接说明.md)

根目录的 Weile_12.glb 只提供外景。包含一楼和二楼的新版文件为 [Weile_12_2F.glb](SecondFloor/Weile_12_2F.glb)，两份外壳请勿同时加载。

## 其他视角

[日景](Day.png) · [正面](Front.png) · [背面](Rear.png) · [侧面](Side.png) · [入口](Door.png) · [鸟瞰](Aerial.png)
