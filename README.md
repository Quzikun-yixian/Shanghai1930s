# 江海晨光 · 上海外滩，约 1935 年

打开 [Shanghai_1935.blend](Shanghai_1935.blend) 查看可编辑场景。该文件在 Blender 5.2.4 中制作和验证，已内嵌天空，所有招牌已转为网格。单独复制这个文件即可继续制作。

## 淞沪会战 · 1937

[打开 1937 年互动场景](https://quzikun-yixian.github.io/Shanghai1930s/1937.html) · [返回 1935 年外滩](https://quzikun-yixian.github.io/Shanghai1930s/#explorer3d)

机群与烟火的动画长 36 秒，可循环观看。拖动环视，滚轮或双指缩放，拖动底部时间轴可定位到任意时刻。按空格暂停或继续，数字键 1 至 4 切换视角，R 键回到当前机位。环境音为合成音效，默认静音。浏览器启用减少动态效果时，页面从暂停状态开始。

画面沿用 1935 年的建筑、街景和船只。天空中的日军轰炸机采用原创艺术造型。飞行路径、场景时间与烟火位置为历史情境演绎，不能据此判断某次空袭的经过或建筑受损位置。历史背景参考[国家档案局的上海抗战档案介绍](https://www.saac.gov.cn/daj/xwdt/202009/8bf331194d1a4d40a81cdffa440b8eaf.shtml)和[上海党史网的八一三淞沪抗战资料](https://www.ccphistory.org.cn/shds/shhm/content/5abb466d-00b4-4e54-9d48-cde970ca0297.html)。

网页与本地工程共享 [动画数据](assets/1937/sequence.json)。网页复用外滩网格及 Cycles 烘焙贴图，叠加动态三维机群、按深度排序的烟雾粒子、火光和江面倒影。部署两版时保留同级的 HTML、CSS、JS 文件和整个 `assets/` 目录，使用 HTTP 服务访问。浏览器需支持 WebGL 2。

本地可编辑工程为 [Shanghai_1937.blend](Shanghai_1937.blend)，和原工程一样不随网站发布。Blender 时间轴共 864 帧，24 fps，四台相机在第 1、217、433、649 帧切换。用 F12 查看完整烟火效果。工程使用 Cycles 程序体积材质，网页使用实时粒子和独立音轨，两者画面会有差异。

如需从原工程重建，在项目根目录执行以下命令。第一条重新生成 1937 年工程和网页机群模型，会覆盖这两个同名文件。第二条仅用于重新计算网页烟雾贴图，需要 NumPy、SciPy 和 Pillow。

```powershell
blender -b Shanghai_1935.blend --python-exit-code 1 -P source/scene_1937.py
python source/clouds_1937.py
```

## 网页 3D 漫游

[在 GitHub Pages 查看可旋转的外滩](https://quzikun-yixian.github.io/Shanghai1930s/#explorer3d)。进入场景时默认选择「光追烘焙」，点下方机位按钮可以回到渲染时的构图。可用「晨光」「暮霭」和「白模」切换到常规实时着色。

网页使用真实的三维网格。前五个机位使用展廊中同名的 Cycles 渲染图，第六个机位单独渲染。着色器按每个表面的位置和拍摄深度决定可用的光影，转到画面以外时使用独立烘焙的立面、屋顶、天空及日照阴影。背面、反射和遮挡区域会随视角变化，和从该角度重新运行 Cycles 的结果有差异。

网页文件可独立部署，保留 `index.html`、`styles.css`、`app.js`、`baked.js` 与 `assets/`。网页使用 Draco 压缩版 GLB，模型和光影贴图分开下载，浏览器需支持 WebGL 2。下面两条命令仅用于从本地 Blender 工程重新生成网页资源。改动相机或模型时，需要同步更新 `baked.js` 的机位数据和展廊前五张成图，再重新生成深度图。

```powershell
blender -b Shanghai_1935.blend -P source/export_glb.py -- --web
blender -b Shanghai_1935.blend -P source/bake_web.py
```

## 取景与渲染

在时间轴切换第 1 至 5 帧，按 **F12** 渲染当前机位。数字小键盘 **0** 进出相机视角。五帧分别对应独立构图，人物、车辆和船只保持静止。

| 帧 | 成图 | 画面 |
|---|---|---|
| 1 | [江面全景](previews/Bund_01.png) | 从江上看帆船、客轮、汇丰银行与江海关 |
| 2 | [外滩电车](previews/Bund_02.png) | 雨后路面、架空线、电车、轿车与黄包车 |
| 3 | [沿江北望](previews/Bund_03.png) | 从钟楼旁俯瞰码头和街区 |
| 4 | [六时二十分](previews/Bund_04.png) | 四面钟、穹顶和屋顶细部 |
| 5 | [南京路口](previews/Bund_05.png) | 汇中饭店与沙逊大厦 |

主图为 3840 × 1728，另四张为 2304 × 1037。项目使用 Cycles、AgX、环境光和方向光。天空在合成器中与景深方向的薄雾一起合成，原始渲染通道的背景为透明。项目默认画幅为 3840 × 1728，采样上限为 96。预览图采用较低的采样上限和降噪，重新渲染时细微反射会有差异。

## 编辑与导入

- 场景按米建模，沿江向北是 +X，朝内陆是 +Y。道路约为 Z = 0，水面均值约为 Z = −2.89 m。
- 16 个集合中共 1,167 个对象。01、02、04 分别对应汇丰银行、江海关、沙逊大厦。07 至 09 为江面、码头、船只，10 至 15 为道路、街景、交通与群演。重复对象共享网格，需单独变形时先将网格设为单用户。
- [Shanghai_1935.glb](Shanghai_1935.glb) 用于几何交换，保留 188 组网格、1,161 个网格对象、63 个材质及按米投射的平铺 UV。独立网格约 382 万三角面，含重复摆放约 823 万。已在空白 Blender 场景中重新导入验证。
- GLB 保存基础色、金属度、粗糙度和部分发光参数。程序纹理、倒角修改器效果、布光、相机及雾效合成留在 Blender 文件中。UV 允许重叠，不能直接用作独立烘焙的光照贴图。
- 这是为外景镜头制作的历史风貌场景。主要地标按照片和建筑资料近似建模，街距、次要建筑、交通、人物、店招和晨光经过艺术调整。远景使用重复构件，人物适合中远景。没有完整室内、角色绑定、碰撞体、分级细节或游戏引擎性能测试。

## 重建场景

[source](source/) 内提供建模、渲染和导出脚本。仅在需要重新生成模型时使用。以下命令在工程目录运行，要求 Blender 5.2 的可执行文件位于 PATH。重建会覆盖同名文件，建议先保留自己修改过的副本。重建时文字造型使用 Windows 楷体与 Times New Roman Bold。

```powershell
blender -b --factory-startup --python-exit-code 1 -P source/build.py
blender -b Shanghai_1935.blend -P source/render.py -- render 1 3840 22 previews/Bund_0
blender -b Shanghai_1935.blend -P source/render.py -- render 2345 2304 16 previews/Bund_0
blender -b Shanghai_1935.blend -P source/export_glb.py
```

## 参考与素材

街道、船只与建筑的相对关系参考 Virtual Shanghai 的[外滩北望](https://www.virtualshanghai.net/Photos/Images?ID=32798)、[外滩明信片](https://www.virtualshanghai.net/Photos/Images?ID=32850)以及布里斯托大学历史照片项目的[约 1936 年外滩全景](https://hpcbristol.net/visual/JM-s47)。建筑形制参考上海市民政局的[外滩建筑介绍](https://mzj.sh.gov.cn/lnb-wsws/20200518/MZ_LNB12_9104.html)和[海关大楼修缮记录](https://m.thepaper.cn/baijiahao_13557347)。这些历史照片未作为纹理或背景打包。

环境天空使用 Poly Haven 的 [Kloppenheim 06 (Pure Sky)](https://polyhaven.com/a/kloppenheim_06_puresky)，Greg Zaal 摄影，Jarod Guest 处理，CC0 许可。场景网格与其余材质由本项目脚本生成。
