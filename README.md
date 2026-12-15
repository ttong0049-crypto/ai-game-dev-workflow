# AI 时代游戏制作全流程指南（AI-Native Game Development Pipeline）

![Workflow Version](https://img.shields.io/badge/Pipeline-2026_Edition-blue?style=flat-square)
![Focus](https://img.shields.io/badge/Focus-Agentic_%2B_MCP_Workflow-00b894?style=flat-square)
![Engines](https://img.shields.io/badge/Engines-Unreal_%7C_Unity_%7C_Godot_%7C_Web-orange?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-lightgrey?style=flat-square)

[English summary](README.en.md) · [案例研究](docs/case-study-asmr3drunner.md) · [路线图](docs/roadmap.md)

> 一套面向**独立游戏开发者（Solo Dev）与敏捷游戏团队**的 AI 原生游戏研发标准作业程序（SOP）。涵盖从灵感立项、灰盒原型、MCP 驱动的 3D/引擎自动化管线，到测试打磨与全球发行的完整闭环。

---

## 目录

- [核心理念：AI 时代游戏研发的范式转移](#核心理念ai-时代游戏研发的范式转移)
- [全景研发管线图](#全景研发管线图)
- [阶段 0：AI 原生工具链与基础设施搭建](#阶段-0ai-原生工具链与基础设施搭建)
- [阶段 1：立项、核心循环与数值策划](#阶段-1立项核心循环与数值策划)
- [阶段 2：极速灰盒与玩法原型验证（3C & Greybox）](#阶段-2极速灰盒与玩法原型验证3c--greybox)
- [阶段 3：AI 多模态美术与 3D 资产管线](#阶段-3ai-多模态美术与-3d-资产管线)
- [阶段 4：规范驱动的程序架构与引擎集成](#阶段-4规范驱动的程序架构与引擎集成)
- [阶段 5：音乐音效、角色配音与语境本地化](#阶段-5音乐音效角色配音与语境本地化)
- [阶段 6：自动化 QA、性能剖析与打磨](#阶段-6自动化-qa性能剖析与打磨)
- [阶段 7：发行宣发、商店页合规与长线运营](#阶段-7发行宣发商店页合规与长线运营)
- [附录 A：2026 AI 游戏研发工具矩阵](#附录-a2026-ai-游戏研发工具矩阵)
- [附录 B：三大常见陷阱与防翻车红线](#附录-b三大常见陷阱与防翻车红线)
- [配套模板与清单](#配套模板与清单)

---

## 核心理念：AI 时代游戏研发的范式转移

在传统游戏工业管线中，单人或小团队往往受困于**「策划想法大 -> 美术产能卡死 -> 代码架构失控 -> 无法完赛」**的死循环。进入 **Agent + MCP（Model Context Protocol）** 时代后，研发范式发生了三个根本变化：

1. **从「对话框复制粘贴」到「引擎直连执行」**：AI Agent 不再只是生成代码片段或单张图片，而是通过 **Blender MCP**、**Unreal / Unity MCP** 直接读写场景树、批量处理网格与材质、自动组装蓝图与预制体。
2. **从「先堆美术资源」到「极速灰盒高频试错」**：借助 AI Coding Agent 在数小时内跑通核心 3C（Character / Camera / Control）与可玩灰盒，先把**好玩（Fun Factor）**验证出来，再投入资产量产。
3. **人类聚焦「审美裁决与系统体验」，AI 接管「胶水工程与管线脏活」**：世界观调性、手感调优、核心乐趣与最终品控由人拍板；重拓扑、UV 规范化、配置表生成、多语言本地化、自动化回归测试等重复劳动交给 AI 管线。

---

## 全景研发管线图

```mermaid
flowchart TD
    P0["阶段 0：基础设施与 MCP 工具链搭建"] --> P1["阶段 1：立项策划与数值仿真"]
    P1 --> P2["阶段 2：极速灰盒与核心玩法原型"]
    P2 --> Gate1{"核心循环是否好玩？"}
    Gate1 -- "否：推翻或调优机制" --> P1
    Gate1 -- "是：锁定玩法与美术圣经" --> P3["阶段 3：AI 美术与 3D 资产工业化管线"]
    Gate1 -- "是：锁定系统边界" --> P4["阶段 4：模块化程序架构与引擎装配"]

    subgraph AssetPipeline["3D & 多模态资产子管线"]
        A1["概念设定 & 多视图生成"] --> A2["文/图生 3D 高模生成"]
        A2 --> A3["Blender MCP：减面 / UV / 绑定 / 轴心规范"]
        A3 --> A4["PBR 材质与动作重定向"]
    end

    P3 --> AssetPipeline
    AssetPipeline --> P4
    P4 --> P5["阶段 5：音频、配音与多语言本地化"]
    P5 --> P6["阶段 6：AI 辅助 QA、性能剖析与打磨"]
    P6 --> Gate2{"帧率 / 崩溃率 / 体验达标？"}
    Gate2 -- "未达标：定位瓶颈修复" --> P4
    Gate2 -- "达标：封包 Release Candidate" --> P7["阶段 7：AI 合规披露、宣发物料与上线运营"]
```

---

## 阶段 0：AI 原生工具链与基础设施搭建

在写第一行代码或建第一个模型前，先把「人机协同基座」一次性打通。

### 1. 打通 Agent + DCC + 游戏引擎的 MCP 闭环
- **AI 研发中枢**：配置支持 Agentic 工作流与 MCP 协议的开发环境（如 Antigravity / Cursor / Claude Code）。
- **DCC 建模桥接**：接入 **Blender MCP**，赋予 Agent 查看场景信息、执行 `bpy` 脚本、多角度视觉自检（`look`）、处理拓扑与导出的能力。
- **游戏引擎桥接**：接入 **Unreal MCP** / **Unity MCP** / **Godot MCP**，使 Agent 能直接读取关卡层级、创建 Actor/Prefab、绑定组件与材质实例。

### 2. 版本控制与工程规范前置（Spec-Driven）
- **仓库托管**：初始化 Git 仓库并强制启用 **Git LFS**（追踪 `.uasset`, `.umap`, `.blend`, `.fbx`, `.glb`, `.wav`, `.psd` 等二进制大文件），大型团队可选用 Perforce 或 Diversion。
- **编写根目录 `AGENTS.md`**：将引擎版本、目录命名规范（如 UE 的 `BP_`、`M_`、`MI_`、`SM_`、`T_` 前缀规范）、代码架构禁令写入 [`templates/AGENTS.md`](./templates/AGENTS.md)，让所有介入项目的 AI Agent 严格遵守同一套工程标准。

> [!IMPORTANT]
> **铁律**：永远不要在没有 `AGENTS.md` 架构约束的情况下让 AI 自由发挥写大型游戏逻辑，否则三天后代码就会退化为耦合严重的全局变量泥潭。

---

## 阶段 1：立项、核心循环与数值策划

### 标准工作流
1. **市场与体验锚定**
   - 与 AI 进行苏格拉底式对谈（Grill-Me 模式），明确：**目标受众、单局时长、核心情绪价值（USP）、最小可行范围（MVP Scope）**。
   - 控制体量：明确砍掉所有「大而空」的伪需求，确保核心机制能在 **2 周内**做出可玩灰盒。
2. **动态 GDD（游戏设计文档）共创**
   - 使用结构化 Markdown 维护 GDD（参考 [`templates/GDD_TEMPLATE.md`](./templates/GDD_TEMPLATE.md)），而非僵化的百页 Word。每当玩法调整，让 Agent 同步更新关联的系统文档与数据表 Schema。
3. **Python 数值仿真先行**
   - 在写引擎战斗/经济代码前，让 AI 用 Python 编写**蒙特卡洛战斗/经济模拟脚本**（模拟 10,000 场战斗或 50 小时资源产出消耗），提前揪出数值膨胀、必胜套路或卡关断层，输出平衡后的 CSV / JSON 配置表。

### 阶段交付物（DoD）
- [ ] 一页纸立项书（One-Pager）与核心循环图（30 秒循环 / 5 分钟循环 / 1 小时循环）
- [ ] 经过脚本仿真验证的基础数值表（`.csv` / `.json`）
- [ ] 视觉风格圣经（Art Bible）：确定色彩盘、光照基调、相机视角与渲染管线风格

---

## 阶段 2：极速灰盒与玩法原型验证（3C & Greybox）

> [!TIP]
> **灰盒黄金法则**：如果一个跳跃、挥砍或解谜机制在「纯白方块 + 胶囊体」下不好玩，换成 8K 贴图和次世代模型后依然不好玩，只会死得更贵。

### 标准工作流
1. **MCP 自动化灰盒搭建（Blockout）**
   - 描述关卡动线、掩体尺度、高低差与视线引导（Sightlines），让 Agent 通过 **Blender MCP** 或 **Unreal MCP** 自动生成精确比例的灰盒白模（例如固定门高 `2.2m`、楼梯踏步、跳跃极限间距）。
2. **3C 手感快速迭代（Character, Camera, Control）**
   - 让 Agent 生成角色移动、相机弹簧臂跟随、输入缓冲（Input Buffering）、土狼时间（Coyote Time）、受击顿帧（Hitstop）等手感参数，并将所有参数暴露到引擎编辑器面板（`UPROPERTY(EditAnywhere)` / `[SerializeField]`）供人工实时微调。
3. **早期白盒试玩（Playtest）**
   - 打包最小白盒 Demo 找 3~5 名目标玩家盲测（全程不口头教怎么玩），观察卡点与爽点。

### 阶段交付物（DoD）
- [ ] 具备完整核心循环（开始 -> 挑战 -> 反馈/奖励 -> 结算）的可玩白盒关卡
- [ ] 锁定角色比例、相机参数、碰撞尺度与输入映射方案

---

## 阶段 3：AI 多模态美术与 3D 资产管线

这是 AI 提效最显著、但也最容易出现「风格割裂」与「拓扑灾难」的环节，必须通过标准化管线收口。

```mermaid
flowchart LR
    S1["风格参考图 / Art Bible"] --> S2["AI 图像生成正交多视图\n(正 / 侧 / 背 / 四分之三视图)"]
    S2 --> S3["AI 3D 生成高模/初模\n(Meshy / Tripo / Rodin / Hunyuan3D)"]
    S3 --> S4["Blender MCP 自动化清洗\n(减面 / 展 UV / 轴心归零 / 碰撞体)"]
    S4 --> S5["PBR 材质规范化 & 烘焙"]
    S5 --> S6["骨骼绑定 & 动作资产重定向"]
    S6 --> S7["自动导出 FBX / glTF 入引擎"]
```

### 1. 2D 概念、贴图与 UI 管线
- **风格一致性锚定**：建立统一的角色/场景参考图垫图库或专属微调模型，固定光照方向（生成三视图时要求无强投影的均匀漫反射光，避免把阴影烘焙进固有色 Albedo 贴图）。
- **UI 与图标量产**：先用线框明确交互层级，再用 AI 生成统一边框材质、技能图标、道具图标，并通过脚本批量抠图、统一分辨率（2 的幂次或 Sprite Atlas 图集）与色彩校正。

### 2. 3D 资产生成与 Blender MCP 清洗标准（关键！）
AI 直接生成的原始 3D 网格（通常为高密度三角面、UV 碎片化、坐标轴悬空）**严禁直接拖入游戏引擎**，必须经过 **Blender MCP** 执行标准化洗模流水线：
1. **尺度与变换归零**：统一单位制（1 Unit = 1 Meter），底部中心对齐世界原点 `(0, 0, 0)`，执行 `Apply All Transforms`。
2. **拓扑与面数预算控制**：
   - 静态道具：按重要性执行 `QuadriFlow` 重拓扑或 `Decimate` 减面（小型道具 `500~2,000` 面，中型场景物件 `2,000~10,000` 面），并自动生成 `LOD0 / LOD1 / LOD2`。
   - 变形角色：必须重拓扑为遵循关节布线流向的四边面网格。
3. **UV 与材质整合**：重新展开干净的非重叠 UV，将高模颜色/法线烘焙到标准 PBR 通道（`BaseColor`, `Normal`, `ORM: Occlusion/Roughness/Metallic`），合并冗余材质球以降低 Draw Call。
4. **碰撞体生成**：在 Blender 中同步生成 `UCX_` 命名的凸包简化碰撞体（Convex Hull），随 FBX 一步导入引擎。

### 3. 动画与过场预演（Pre-vis）
- **视频分镜预演**：利用视频生成大模型（如可灵 Kling AI 等）快速把剧本转化为镜头运动与演出预演（Pre-vis），在正式制作昂贵的引擎 Sequencer 动画前锁定机位与剪辑节奏。
- **角色动画**：结合骨骼自动绑定（Auto-Rigging）、动作库（Mixamo / 引擎资产库）与 AI 视频动捕技术，通过引擎 Retargeting（骨骼重定向）统一复用到游戏角色上。

---

## 阶段 4：规范驱动的程序架构与引擎集成

### 1. AI 友好的四大游戏架构原则
为了让 AI Coding Agent 写得快、改得准、不改崩旧功能，工程架构应遵循：
- **数据与逻辑彻底分离（Data-Driven）**：技能倍率、怪物属性、掉落池、对话树全部放入 `DataTable` / `DataAsset` / `ScriptableObject` / `JSON`，严禁硬编码在逻辑脚本中。
- **事件总线与松耦合通信（Event-Driven）**：UI、音效、成就系统通过订阅事件（Observer / Gameplay Tag Event）响应状态变化，禁止系统间相互持有强引用。
- **组合优于继承（Composition / GAS / ECS）**：小模块职责单一（每个脚本控制在 200~400 行以内），极利于 Agent 在有限上下文窗口内精准理解与单元测试。
- **状态机显式化（FSM / Behavior Tree / StateTree）**：角色状态与敌人 AI 采用清晰的枚举状态机或行为树节点，方便复现与排查边缘 Bug。

### 2. 引擎 MCP 自动化装配
通过 **Unreal MCP / Unity MCP**，将繁琐的引擎操作自动化：
- 根据规范化贴图自动批量创建材质实例（Material Instance）并绑定到对应静态网格体。
- 根据关卡 JSON 布局或规则算法，批量散布植被、灯光、触发器与出生点。
- 自动扫描场景中缺失碰撞、负缩放（Negative Scale，会导致法线翻转）、未赋材质的异常 Actor 并一键修复。

---

## 阶段 5：音乐音效、角色配音与语境本地化

| 模块 | AI 协同工作流 | 工程集成要点 |
| :--- | :--- | :--- |
| **背景音乐 (BGM)** | 生成主旋律与不同情绪强度变体（探索态 / 警戒态 / 战斗高潮态），分离干轨（Stems） | 在引擎音频中间件（MetaSounds / FMOD / Wwise）中按战斗状态平滑交叉淡入淡出，切准无缝循环点（Zero-Crossing Loop） |
| **交互音效 (SFX)** | 生成脚步、挥砍、受击、UI 点击等素材，经 DAW 或 `ffmpeg` 批处理降噪、峰值归一化（`-1 dBTP`） | 每次播放随机微调音高（Pitch `±0.08`）与音量，彻底消除重复听觉疲劳 |
| **角色配音 (VO)** | 原型期用多情绪 AI TTS 快速铺满全流程剧情试听；正式版关键角色可实录或使用获合法商业授权的声音模型 | 自动生成时间轴字幕与口型权重数据（Viseme / Lip-Sync） |
| **全球本地化** | 将文本表连同**角色人设、上下文语境、字数长度限制**一并交给 LLM 翻译，而非逐词生硬机翻 | 所有 UI 文本强制走 String Table 本地化键值，严禁在代码/蓝图中拼接裸字符串；专门测试德语/俄语超长文本是否撑爆 UI |

---

## 阶段 6：自动化 QA、性能剖析与打磨

### 1. AI Agent 驱动的自动化测试
- **单元测试与配置表校验**：每次提交时，自动运行 AI 编写的校验脚本——检查所有配表是否存在断链 ID、空资产引用、负数异常值、死循环任务前置条件。
- **AI 跑图 Bot（Auto-Playtest）**：编写自动巡航/战斗 Bot 在关卡内连续挂机跑图数小时，自动记录卡地形坐标（Stuck Position）、帧率骤降点（FPS Spike）与内存泄漏曲线。
- **崩溃日志秒级诊断**：将引擎 Crash Callstack 与关联代码交给 Agent，快速定位空指针、生命周期悬垂引用或异步回调竞态问题。

### 2. 性能与打磨核查（Polish & Juiciness）
- **打击感与反馈打磨（Game Feel）**：逐项核查输入响应延迟、相机震动分级、粒子特效层级、音效瞬态对齐、UI 动效缓动曲线。
- **渲染与性能预算**：核查纹理流送池（Texture Streaming）、Shader 复杂度、透明叠层（Overdraw）、骨骼蒙皮数量与打包体积。

---

## 阶段 7：发行宣发、商店页合规与长线运营

### 1. 平台 AI 合规披露（必读！）
主流发行平台（尤其是 **Steam / Valve**、App Store 等）对游戏中的生成式 AI 有明确的透明度要求：

> [!WARNING]
> **Steam AI 内容披露规范**：
> - **预生成内容（Pre-Generated）**：研发期使用 AI 辅助生成的艺术资产、代码、音频等，必须在提交审核的《AI 内容调查问卷》中如实勾选披露说明，并确保拥有合法商业使用权、不包含侵权受保护 IP。
> - **实时生成内容（Live-Generated）**：若游戏运行时会调用云端或本地大模型实时生成文本/图像/语音，还必须披露安全护栏机制（Guardrails）并提供玩家举报违规生成内容的入口。

### 2. 宣发物料与社区飞轮
- **尽早公开商店页攒愿望单（Wishlist）**：在阶段 3 拥有首个视觉垂直切片（Vertical Slice）时即可建立商店页。
- **高转化宣发制作**：使用 AI 辅助提炼多语言商店短描述（Short Description）、剪辑前 5 秒直入核心玩法高潮的实机预告片（Trailer），并准备符合平台精确像素规范的多套胶囊图（Capsule Art）。
- **上线后评论聚类**：收集试玩节（Next Fest）与首发玩家评论、Discord 反馈，用 LLM 自动聚类高频痛点（如“第三关引导不清”、“手柄键位冲突”），按优先级排入 Day-1 / Week-1 热修补丁。

---

## 附录 A：2026 AI 游戏研发工具矩阵

| 研发环节 | 推荐工具 / 协议生态 | 核心用途 |
| :--- | :--- | :--- |
| **Agent 研发中枢** | Antigravity / Claude Code / Cursor | 规范驱动编码、多步骤任务编排、直连各类 MCP 服务 |
| **DCC 与引擎 MCP** | `mcp-for-blender` (Blender MCP)、`Unreal MCP`、`Unity MCP` | 场景读写、自动化洗模、材质/蓝图批量组装、视口截图自检 |
| **策划与原型验证** | Gemini / Claude + Python 科学计算栈 + Mermaid | GDD 推演、蒙特卡洛数值平衡仿真、状态机与架构图设计 |
| **2D 概念与贴图** | Nano Banana / Kling AI (可灵) / Midjourney / ComfyUI | 风格探索、正交多视图生成、无缝 PBR 材质贴图、UI 图标工作流 |
| **3D 资产生成** | Meshy / Tripo / Hyper3D Rodin / Hunyuan3D (混元 3D) | 文生 3D、多视图生 3D 初模与基础贴图生成 |
| **视频预演与动效** | Kling AI (可灵) / Gemini 视频生成 / 视频动捕工具 | 剧情过场分镜预演（Pre-vis）、宣传片氛围镜头、动作参考提取 |
| **音频与配音** | AI 音乐生成工具 / ElevenLabs / Gemini TTS / Reaper + `ffmpeg` | 分层情绪配乐、原型期多语种配音、批量响度标准化处理 |

---

## 附录 B：三大常见陷阱与防翻车红线

1. **陷阱一：「美术拼盘感」—— 每个资产单看很精美，放进同一个场景像五个不同游戏拼出来的**
   - **解法**：严格锁定统一色板（Color Palette）、统一法线细节颗粒度，并在引擎内通过统一的**主材质（Master Material）+ 全局后期调色（Post-Process LUT）+ 统一光照环境**将所有资产视觉锚定在同一世界观下。
2. **陷阱二：「Vibe Coding 技术债爆炸」—— 前三天进度神速，第四天改一个需求崩十个功能**
   - **解法**：坚持模块化数据驱动架构；每完成一个独立子系统，必须先跑通测试并提交干净的 Git Commit，再开启下一个功能任务；拒绝动辄上千行的巨型上帝类（God Class）。
3. **陷阱三：「未经清洗的 AI 原始资产直塞引擎」—— 包体暴涨数十 GB、帧率暴跌**
   - **解法**：所有 AI 生成的 4K 散图、数十万面原始网格、未裁剪 WAV 音频，在入库前必须经过自动化脚本 / Blender MCP 的**减面、重展 UV、贴图分辨率分级压缩与格式转换**。

---

## 配套模板与清单

本仓库内置了可直接复制到你实际游戏工程中的实战模板：

- [`templates/AGENTS.md`](./templates/AGENTS.md) —— 放在游戏工程根目录的 **AI Agent 研发宪章模板**（约束架构规范、命名标准与 MCP 操作安全边界）
- [`templates/GDD_TEMPLATE.md`](./templates/GDD_TEMPLATE.md) —— 面向 AI 协作时代的**轻量化敏捷游戏设计文档（GDD）模板**
- [`checklists/RELEASE_CHECKLIST.md`](./checklists/RELEASE_CHECKLIST.md) —— 从立项灰盒到资产入库、上线合规的**全阶段质量门禁检查清单**


## 真实案例：《ASMR3DRunner》

本工作流已在一款 3D ASMR 跑酷原型上完整跑通：人类负责策划决策、
问题定位与验收，AI 按指令生成与修改代码、产出资产初稿，每阶段
提交评审后推进。两关主题关卡已完成为可玩原型（第三关纸面方案
阶段），第 1 关迭代至 v17，公网试玩版可直接体验（横屏）：
https://asmr3drunner-r7.ttong0049.workers.dev/

完整复盘见 [docs/case-study-asmr3drunner.md](docs/case-study-asmr3drunner.md)。

## 可运行示例

`examples/` 下是标准库 Python 实现、带单元测试与 CI 的小工具：

- `validate_game_config.py` —— 校验数据驱动配置表：重复 ID、
  断链引用、负数异常值（阶段 6 的自动化 QA 最小实现）。
- `monte_carlo_balance.py` —— 蒙特卡洛战斗平衡仿真，在写引擎
  代码前先跑数值（阶段 1）。

```bash
python examples/validate_game_config.py examples/sample_config.json
python examples/monte_carlo_balance.py --runs 10000 --seed 42
python -m unittest discover -s tests -v
```

---

## 参与贡献与许可

欢迎提交 Issue 或 Pull Request 分享你在实际游戏研发中沉淀的 Agent 工作流、MCP 自动化脚本与避坑经验。本项目采用 [MIT License](./LICENSE) 开源许可，可自由用于个人及商业游戏研发团队。
