# 网页图册

`GroundFloor/index.html` 是一楼与庭院图册，共 15 个视角。
`SecondFloor/index.html` 是二楼图册，共 13 个视角，保留平面选房。
`Exterior/index.html` 是整栋外观图册，共 5 个视角。

三个页面共用 `gallery/gallery.css` 和 `gallery/gallery.js`。图册数据位于各页面的 `gallery-data` JSON 中。整栋外观图片继续保存在 `GroundFloor` 中，渲染脚本无需调整。

生产环境路径分别为 `/groundfloor/`、`/secondfloor/` 和 `/exterior/`。返回首页按钮指向 `/`，由现有三维主站承接。直接预览本仓库时，根目录是文件列表。

主站源码位于 `web/`，首页入口顺序为整栋外观、一楼图册、二楼图册。需要 Node.js、Python 和 Pillow。

```powershell
Set-Location web
npm ci
python -m pip install Pillow
npm run build
```

产物位于 `web/dist/`，可交给 Nginx 静态托管。构建过程从仓库读取各图册、生成 WebP 图片，并将相对路径转换为生产路径。原始 PNG、Blender 和 GLB 文件保持原位。

开发前先运行 `python scripts/prepare-groundfloor.py`，再运行 `npm run dev`。图册修改后重新运行导入脚本即可刷新开发素材。
