# 磁力方块图纸 (cube-plans)

按年龄和主题浏览磁力方块成品。打开图纸先看正面，点图片或正背面按钮切换视角，也可以用方向键。收藏和搭过记录由用户手动标记。

每张 A4 纵向排两列三行，展示六款成品正面，末页按剩余数量排版。首页可下载全部作品的 PDF 图册，书签可跳转到对应页面。3–4 岁组只收录单层平面拼图，正背面都是方格图，独立图册为 `flat-3-4.pdf`，单页打印不会混入高龄组。详情页的「A4 图纸」打开该款所在的单页 PDF。

首页「查看进阶款」收录 20 款 13–15 块的作品，可单独下载 4 页的 `challenge-15.pdf`。这些作品也收录在完整图册中。进阶款定义见 `generator/challenge15.py`。

## 生成和运行

需要 Python 3.10 以上、NumPy、VTK、Pillow 和 pypdf。Linux 安装 fonts-noto-cjk，无桌面环境可使用 OSMesa。macOS 使用系统黑体。

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install numpy vtk 'Pillow>=9.1' 'pypdf>=5'
./build.sh
python3 tests/check_catalogue.py
python3 server.py
```

- 本地入口为 http://127.0.0.1:8120/ 。服务本身只依赖 Python 标准库。
- `./build.sh --flat34` 更新已有图册的 3–4 岁组并重排图册。
- `./build.sh c-tree c-dino` 可在已有成品图册上更新指定模型，并重建合集。
- 从旧版升级时用 `CUBE_OUTPUT=data.new ./build.sh` 生成到空目录，再执行 `python3 tests/check_catalogue.py data.new`。校验后将旧目录移出服务路径，切换到新版数据，保留独立的 `state.json`。
- `generator/plans.py` 和 `plans2.py` 定义模型。构型分组用于几何校验，网页、索引和 PDF 只输出成品。
- `generator/build.py` 生成封面和正背面视图，`sheet.py` 排版六宫格，`bundle.py` 生成带书签的 `data/all-plans.pdf`。
- `GET api/plans` 读取图册与标记。`POST api/state` 保存收藏或搭过状态。

## 部署

通过 GitHub 拉取代码并在服务器上生成图册。用户级 systemd 服务 `cube-plans` 监听回环端口 8120。Nginx 将项目网站下的 `/cubes/` 转发至服务，并通过项目网站登录鉴权。所有前端链接使用相对路径。
