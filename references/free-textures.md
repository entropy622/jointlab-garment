# 为角色服装选取公开面料

在编写新的织物着色器或提高贴图分辨率前，先看真实面料和现有资产。适合已经定好裁片、需要把缎面和皮革等质感拉开的阶段。

## 从设计图确定搜索词

按部件写出织法、反光方向和实物尺度。先查已有资产，网站操作遵循当前浏览器规则。记录公开来源时去掉登录参数。

| 目标 | 可以直接搜的词 | 筛选依据 |
| --- | --- | --- |
| 主裙、抹胸、缎带 | crepe satin, silk charmeuse, duchess satin, double faced satin | 观察亮带是否随经纬旋转，优先有各向异性强度、方向和高光贴图的实拍材料 |
| 透纱和小荷叶边 | silk georgette, chiffon, organza, tulle, sheer gauze | 看孔隙、透光和纱线密度。透明度通道是否存在要逐项核实 |
| 束腰和包扣 | smooth leather, nappa leather, fine grain leather | 看皮纹大小，规避整张带座椅压痕和过重磨损的面料 |
| 首饰五金 | brushed silver, polished steel, tarnished silver | 看划痕尺度、拉丝和凹槽氧化，独立区分金属与漆层 |

## 选来源和许可

1. 优先从 [Poly Haven 织物库](https://polyhaven.com/textures/fabric)、[ambientCG](https://ambientcg.com/list?type=Material&q=fabric) 查找可平铺 PBR。读单项作者、扫描或制作方法、实物尺寸和许可。没有注明扫描方法的资产不要写成实物扫描。保存资产本体，网站预览图不能代替贴图。
2. 到 [Fab](https://www.fab.com/) 勾选免费、材质与纹理，查清所选档位、包含格式和下载条件。UE 包先看材质实例的父材质、Texture 参数、UV 倍率、开关和通道说明。有授权时在兼容的独立 UE 工程导出所需 Texture2D，保留数据图的线性空间。不要把 .uasset 直接塞入 Blender。已有通用贴图版本时优先选通用格式。
3. 记录源页面、作者、许可链接、格式、尺寸和使用位置。免费只说明价格。视频渲染、带贴图的工程共享、可提取贴图的 Mod 分发要分别判断。优先选择明确允许再分发和改作的 CC0。分发时按实际条款处理源文件和衍生贴图，不擅自购买、接受新协议或公开发布。
4. 先取官网提供的 1K 或 2K 样片，数据图优先无损格式。对照页面核对实物尺寸、通道、精度和 GL / DX 法线方向。按实际说明拆 ARM、ORM 或 ORMH，A 可能存高度。只补缺失项。

## 黑天鹅选材

| 来源 | 用途和限制 |
| --- | --- |
| [Crepe Satin](https://polyhaven.com/a/crepe_satin) · colormass、Rico Cilliers | 主裙、抹胸和缎带。金色原样须重染，检查金属度 |
| [Crepe Georgette](https://polyhaven.com/a/crepe_georgette) · 同上 | 纱层，缺独立透光图 |
| [Leather White](https://polyhaven.com/a/leather_white) · Rob Tuytel | 腰封和包扣，缺独立高光强度图 |
| [Satin 001](https://www.fab.com/listings/09f60d81-ccaf-4411-a314-6e5ccc22e9c7) · Yi-Art | Fab 的 UE 候选，未使用。此包 ORMH 的 A 存高度 |

前三套采用 [Poly Haven CC0](https://polyhaven.com/license)。取图后按[材质导入](material-iteration.md)标定织向和染色。
