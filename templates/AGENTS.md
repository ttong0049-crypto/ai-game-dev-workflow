# 游戏工程 AI 协同规范模板（`AGENTS.md`）

> 使用方法：将本文件复制到你的游戏项目根目录（重命名或保留为 `AGENTS.md`），并根据你使用的实际引擎调整参数。所有支持规范读取的 AI Agent 会自动遵循以下架构与资产准则。

## 1. 项目基础信息
- **项目代号**：`<Project_Codename>`
- **游戏引擎与版本**：`Unreal Engine 5.x`（或 `Unity 6` / `Godot 4.x`）
- **目标平台与帧率基准**：`PC (Steam) 1080p/2K @ 60 FPS`
- **DCC 与 MCP 工具链**：`Blender 5.x (blender-mcp)` + `Unreal MCP`

## 2. 代码与架构硬性约束
1. **数据与逻辑分离**：所有战斗倍率、冷却时间、掉落概率、升级经验、文案键值严禁硬编码在源码或蓝图中，必须通过 `DataTable` / `DataAsset` / `JSON` 配置驱动。
2. **模块边界与文件体积**：单个类或源码文件保持职责单一（建议不超过 400 行）；跨子系统通信优先走事件分发或 Gameplay Tag，禁止 UI 直接修改底层核心逻辑状态。
3. **可调参暴露**：所有涉及 3C 手感（移动加速度、转向阻尼、相机偏移、受击顿帧）的参数必须暴露到编辑器属性面板，并附带清晰的注释与合理取值范围（`ClampMin` / `ClampMax`）。
4. **本地化就绪**：一切面向玩家展示的 UI 字符串必须走本地化文本系统（如 `LOCTEXT` / `StringTable`），禁止直接拼接裸字符串。

## 3. 资产命名与目录规范（以 Unreal 为例）

| 资产类型 | 前缀规范 | 示例 |
| :--- | :--- | :--- |
| Blueprint（蓝图类） | `BP_` | `BP_PlayerCharacter` |
| Static Mesh（静态网格体） | `SM_` | `SM_WoodenCrate_01` |
| Skeletal Mesh（骨骼网格体） | `SK_` | `SK_BossKnight` |
| Material / Material Instance | `M_` / `MI_` | `M_MasterPBR`, `MI_WoodenCrate_01` |
| Texture（贴图：固有色/法线/ORM） | `T_` + 后缀 `_D` / `_N` / `_ORM` | `T_WoodenCrate_01_D` |
| UI Widget | `WBP_` | `WBP_MainHUD` |
| DataTable / DataAsset | `DT_` / `DA_` | `DT_WeaponStats`, `DA_EnemyConfig` |

## 4. Blender MCP & 引擎 MCP 操作守则
1. **修改前先快照检查**：在执行破坏性修改前，必须先通过 `get_scene_info` 读取当前场景对象与层级，操作完成后通过 `look` 视口截图自检比例、朝向与穿模情况。
2. **3D 资产导出前必检四项**：
   - 世界坐标原点位于模型底部几何中心（或逻辑旋转枢轴点），朝向符合引擎坐标轴约定；
   - `Location = (0,0,0)`, `Rotation = (0,0,0)`, `Scale = (1,1,1)`（已执行 `Apply All Transforms`）；
   - 面数符合预算（小道具 `< 2k` 三角面，中大型道具 `< 10k` 三角面），不存在非流形边与翻转法线；
   - 贴图尺寸为 2 的幂次（`512` / `1024` / `2048`），禁止将未压缩的原始超大散图直接导入主工程。
