# 东北北别墅 · 唯乐 12 幢

雪景外观与庭院模型，供 Blender 编辑和 Three.js 漫游项目接入。

![前院夜景](Villa.png)

## 使用模型

- 在 Blender 中打开 [Weile_12.blend](Weile_12.blend) 编辑场景。[villa.py](villa.py) 是参数化建模脚本。
- 网页端用 GLTFLoader 加载 [Weile_12.glb](Weile_12.glb)，保留根节点变换。门口约在 (12, 0, 1.2)，入户沿 −X。
- 重新导出时，在工程目录运行 `blender --background Weile_12.blend --python review/export.py`。这会覆盖同名 GLB。导出脚本会简化材质和网格，请在独立后台进程运行。

## 接入室内漫游

[室内项目](https://github.com/yylnb/dongbei-villa) · [在线漫游](https://villa.leonyeung.com) · [坐标与拼接说明](对接说明.md)

当前 GLB 只提供外景，尚未包含碰撞、开门交互或游戏逻辑。试装时先隐藏室内项目原有外壳和屋顶，核对门槛、楼层与楼梯，再接入移动和碰撞逻辑。

## 其他视角

[日景](Day.png) · [正面](Front.png) · [背面](Rear.png) · [侧面](Side.png) · [入口](Door.png) · [鸟瞰](Aerial.png)
