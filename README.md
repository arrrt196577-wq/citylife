# CityLife 仓库索引

供 AI 按任务定位相关目录和文件。

## 技术选型

CityLife 使用 Unity 作为游戏引擎，并用 C# 编写游戏逻辑。

## 仓库根目录

| 路径 | 用途 |
| --- | --- |
| [README.md](README.md) | 仓库的目录和文件索引。 |
| [.gitignore](.gitignore) | 排除 Unity 缓存、日志、本机编辑器设置和 Python 字节码。 |
| [ArtSource/](ArtSource/) | 像素画原稿、参考图和 AI 素材生成记录。 |
| [doc/](doc/README.md) | 项目文档总索引，按任务查找业务和玩法文档。 |
| [Game/](Game/) | Unity 项目所在目录。 |

## 美术源文件

| 路径 | 用途 |
| --- | --- |
| [ArtSource/Scripts/](ArtSource/Scripts/) | 能重复生成成品的绘图脚本。[咖啡厅生成脚本](ArtSource/Scripts/draw_cafe.py)输出室内底图、外观和家具图集，也可用 `--preview` 导出内外对照图。[书店导出脚本](ArtSource/Scripts/export_bookstore.py)对齐并导出确认稿的室内外贴图和家具遮挡图集。 |
| [ArtSource/Originals/](ArtSource/Originals/) | Pixelorama 的 .pxo 等可编辑原稿，可按建筑或道具分子目录存放。 |
| 路灯生成记录：[亮灯](ArtSource/Drafts/streetlamp-v1.generation.json)、[未亮灯](ArtSource/Drafts/streetlamp-off-v1.generation.json) | 路灯两态使用内置 imagegen 的完整提示词、原图校验值和 Unity 导入参数。未亮灯版由亮灯版编辑生成，灯罩为灰青色玻璃。 |
| [ArtSource/Drafts/](ArtSource/Drafts/) | 角色草图、配色试稿、动画测试和场景规划草图。 |
| [书店室内外草稿](ArtSource/Drafts/Bookstore/bookstore-inside-outside-v1.png) | 参考咖啡厅的占地与居中南门。店外设图书橱窗，店内设书架、阅读角和南端贴墙、朝向中央过道的收银台。[生成记录](ArtSource/Drafts/Bookstore/bookstore-inside-outside-v1.generation.json) |
| [书店女店员站姿草稿](ArtSource/Drafts/Bookstore/bookstore-clerk-female-front-standing-v1.png) | 透明背景的正面全身像。店员戴圆框眼镜，穿梅紫色开衫，手里拿一本墨绿色书。[生成记录](ArtSource/Drafts/Bookstore/bookstore-clerk-female-front-standing-v1.generation.json) |
| [小超市初版草稿与归档](ArtSource/Drafts/Supermarket/V1/) | 收录[室内规划](ArtSource/Drafts/Supermarket/V1/supermarket-interior-layout-v1.png)、[室内外对照](ArtSource/Drafts/Supermarket/V1/supermarket-inside-outside-v1.png)、[收银员草稿](ArtSource/Drafts/Supermarket/V1/supermarket-cashier-front-standing-v1.png)和初版室内底图、外观覆盖层及其 Unity 导入设置。初版室内外贴图均为 448 × 384 px、16 PPU，外观覆盖层相对底图中心的局部 Y 为 `-5.8125`。 |
| [小超市第二版草稿](ArtSource/Drafts/Supermarket/V2/) | [外观](ArtSource/Drafts/Supermarket/V2/supermarket-exterior-v2.png)采用砖红平顶和沿街生鲜橱窗。[室内预览](ArtSource/Drafts/Supermarket/V2/supermarket-interior-layout-v2.png)展示浅色砖墙、地砖和六色选品地毯。 |
| [电影院室内外草稿第一版](ArtSource/Drafts/Cinema/cinema-inside-outside-v1.png) | 外墙设计占地为 448 × 348 px（16 PPU），约为超市的两倍。南侧前厅设售票和爆米花柜台，北侧设两个带独立入口的影厅。[生成记录](ArtSource/Drafts/Cinema/cinema-inside-outside-v1.generation.json) |
| [电影院室内外草稿第二版](ArtSource/Drafts/Cinema/cinema-inside-outside-v2.png) | 448 × 348 px 的影院大厅设一处影厅入口、四张电影介绍海报和售票台。右侧零食柜台朝向中央通道，店员可从柜台北端进入右侧操作区。[生成记录](ArtSource/Drafts/Cinema/cinema-inside-outside-v2.generation.json) |
| [电影院室内外草稿第三版](ArtSource/Drafts/Cinema/cinema-inside-outside-v3.png) | 售票亭向北移，窗口与排队栏之间留出站位，顾客从右侧进入队列。外墙设计占地 448 × 348 px（16 PPU）。[生成记录](ArtSource/Drafts/Cinema/cinema-inside-outside-v3.generation.json) |
| [电影院室内外草稿第四版](ArtSource/Drafts/Cinema/cinema-inside-outside-v4.png) | 室内外南门门槛、红毯与影厅入口对齐在同一条中线上。外墙设计占地 448 × 348 px（16 PPU）。[生成记录](ArtSource/Drafts/Cinema/cinema-inside-outside-v4.generation.json) |
| 街道素材原稿 | [道路第一版](ArtSource/Drafts/road-tiles-concept-v1.png)、[道路第二版](ArtSource/Drafts/road-tiles-concept-v2.png)、[人行道](ArtSource/Drafts/sidewalk-tiles-concept-v1.png)和[红绿灯](ArtSource/Drafts/traffic-signal-concept-v1.png)的设计草稿。 |
| [路边绿化生成记录](ArtSource/Drafts/roadside-landscaping-v1.generation.json) | 灌木丛和草坪的内置 imagegen 提示词、图集校验值和 Unity 导入参数。 |
| [初始房屋外观草稿](ArtSource/Drafts/starter-house-exterior-v1.png) | 以[第二版室内稿](ArtSource/Drafts/starter-house-interior-v2.png)为参考，采用砖红瓦尖顶、奶油色墙面和居中的木门与台阶。 |
| [初始房屋分层素材](ArtSource/Drafts/StarterHouse/) | 空房底图、床、餐桌、电视柜和电视分别为透明 PNG，按 16 PPU 使用。以 160 × 160 像素底图左上角为原点，床、餐桌、电视柜和电视的左上角分别为 `(24, 37)`、`(66, 80)`、`(106, 45)`、`(112, 35)`，电视绘制在柜子上方。 |
| [可购两居室室内草稿](ArtSource/Drafts/two-bedroom-interior-v1.png) | 透明像素画草稿。两间卧室各有门洞通向共用客餐厅，右侧设置开放式厨房，中间保留通道和可摆放家具的空地。 |
| [可购两居室室内草稿第二版](ArtSource/Drafts/two-bedroom-interior-v2.png) | 透明像素画草稿。右上房间改为书房，设有靠墙木书架、书桌和椅子，门口留出通道。 |

## Unity 游戏内容

| 路径 | 用途 |
| --- | --- |
| [Game/Assets/CityLife/](Game/Assets/CityLife/) | CityLife 的游戏代码和素材。 |
| [Scripts/PlayerMovement.cs](Game/Assets/CityLife/Scripts/PlayerMovement.cs) | 使用 Player/Move 输入移动角色，并驱动四方向走路与待机动画。 |
| [Scripts/CameraFollow.cs](Game/Assets/CityLife/Scripts/CameraFollow.cs) | 镜头跟随主角移动，保留初始取景偏移与相机深度，可从咖啡厅走向右侧超市。 |
| [Scripts/CafeInterior.cs](Game/Assets/CityLife/Scripts/CafeInterior.cs) | 根据角色脚下的位置切换建筑内外观，供 Cafe、Market、StarterHouse、Bookstore 和 Cinema 使用。未指定 Player 时，在启动后使用同一场景中唯一的 `PlayerMovement`。 |
| [Art/Characters/](Game/Assets/CityLife/Art/Characters/) | 女主角的正面站姿与四方向走路图集。 |
| [Animations/Player/](Game/Assets/CityLife/Animations/Player/) | 主角 Animator Controller 与四方向走路、待机动画。 |
| [Art/Props/](Game/Assets/CityLife/Art/Props/) | 招牌、售货机和家具等道具素材。 |
| [Art/Props/Roads/](Game/Assets/CityLife/Art/Props/Roads/) | Unity 中的街道素材预览。[道路第二版](Game/Assets/CityLife/Art/Props/Roads/road-tiles-concept-v2.png)包含直道、弯道、路口和道路尽头。[人行道](Game/Assets/CityLife/Art/Props/Roads/sidewalk-tiles-concept-v1.png)包含直段、转角、收边、坡道和铺砖。[红绿灯](Game/Assets/CityLife/Art/Props/Roads/traffic-signal-concept-v1.png)展示红、黄、绿三种状态。 |
| 路边绿化 | [灌木丛](Game/Assets/CityLife/Art/Props/Roads/roadside-shrubs-v1.png)有圆形、成簇和矮篱三种，轴心在底边中央。[草坪](Game/Assets/CityLife/Art/Props/Roads/lawn-tiles-v1.png)有 14 块可拼接的 32 × 32 px Sprite，包括填充、直边、内角和外角。两张图集均使用 16 PPU 和 Point 采样。 |
| [Art/Props/streetlamp-v1.png](Game/Assets/CityLife/Art/Props/streetlamp-v1.png) | 路灯的亮灯形态，青绿色灯杆、黄铜饰环和暖黄灯罩。保留 1086 × 1448 px 透明原图，使用 192 PPU、Point 采样和底座接地点轴心，主体约高 6.65 世界单位。 |
| [Art/Props/streetlamp-off-v1.png](Game/Assets/CityLife/Art/Props/streetlamp-off-v1.png) | 路灯的未亮灯形态，灰青色玻璃保留轻微反光。与亮灯形态共用画布尺寸、192 PPU、Point 采样和轴心 `{x: 0.5, y: 0.0448895}`，可在同一 SpriteRenderer 上切换。 |
| [Art/Props/Cafe/](Game/Assets/CityLife/Art/Props/Cafe/) | 咖啡厅的室内底图、外观覆盖层和独立家具图集。精灵均使用 16 PPU，外观和家具按接地点与角色排序。 |
| [Art/Props/Bookstore/](Game/Assets/CityLife/Art/Props/Bookstore/) | [Bookstore.prefab](Game/Assets/CityLife/Art/Props/Bookstore/Bookstore.prefab)使用 16 PPU 和 Point 采样，包含同尺度的室内外贴图、按接地点排序的家具遮挡切片、墙体与道具碰撞。收银台南端贴墙，北端留出店员入口。可在 `Cafe Interior` 组件中指定 `Player`，场景中只有一名主角时会自动绑定。 |
| [Art/Props/StarterHouse/](Game/Assets/CityLife/Art/Props/StarterHouse/) | [StarterHouse.prefab](Game/Assets/CityLife/Art/Props/StarterHouse/StarterHouse.prefab)组装红瓦外观、室内底图和独立家具，包含南面门洞、五段墙体以及床、餐桌和电视柜的 2D 碰撞。拖入其他场景后，将该场景的 `Player` 绑定到 `Cafe Interior` 组件的 `Player` 槽即可切换室内外。 |
| [Art/Props/Supermarket/](Game/Assets/CityLife/Art/Props/Supermarket/) | 小超市的 Unity 素材目录。[Market.prefab](Game/Assets/CityLife/Art/Props/Supermarket/Market.prefab)组装了第二版室内外、家具、六块独立地毯和墙体碰撞。拖入场景后调整 `Market` 父物体的 `Transform`，再将场景中的 `Player` 拖入 `Cafe Interior` 组件的 `Player` 槽，即可随进出切换外观。 |
| [Art/Props/Supermarket/Sprites/](Game/Assets/CityLife/Art/Props/Supermarket/Sprites/) | 预制体使用的室内底图、外观覆盖层、家具、购物车和选品地毯图集，均为 16 PPU。家具图集沿用初版切片。每块地毯为 104 × 15 px，轴心在下边中央。以底图中心为原点，左右列局部 X 为 `-5`、`5`，后、中、前排局部 Y 为 `4`、`0.75`、`-2.625`。 |
| [Art/Props/Cinema/](Game/Assets/CityLife/Art/Props/Cinema/) | [Cinema.prefab](Game/Assets/CityLife/Art/Props/Cinema/Cinema.prefab)使用第四版素材，建筑占地 28 × 21.75 世界单位。室内外各用 496 × 432 px 贴图，按 16 PPU 和 Point 采样。预制体原点位于南门门槛中心，墙体、售票亭、排队栏和零食设备设有 2D 碰撞。影厅入口保留可走入的门洞，门洞尽头设碰撞。 |
| [Game/Assets/Scenes/](Game/Assets/Scenes/) | [示例场景](Game/Assets/Scenes/SampleScene.unity)包含主角四方向移动与动画、跟随镜头以及可步行进出的初始小屋、咖啡厅、超市、书店和电影院。小屋在咖啡厅左侧，从出生点向左走到小屋南门即可进入。超市在咖啡厅右侧，从咖啡厅出发需先向下绕过超市左墙，再向右走到南门。书店位于咖啡厅南侧，从书店侧面绕到 BOOKS 招牌下的南门进入。电影院位于超市右侧，沿超市南侧向右走到 CINEMA 招牌，从南门进入大厅。 |
| [Game/Assets/Settings/](Game/Assets/Settings/) | 2D 渲染管线、输入动作和场景模板配置。 |
| [Game/Assets/Welcome/](Game/Assets/Welcome/) | Unity 2D 模板的欢迎页资源和脚本。 |
| [Game/Packages/](Game/Packages/) | Unity 包依赖清单和锁定版本。 |
| [Game/ProjectSettings/](Game/ProjectSettings/) | Unity 编辑器版本、构建场景和项目设置。 |

Library、Temp、Logs 和 UserSettings 等本机生成目录不纳入版本控制。
