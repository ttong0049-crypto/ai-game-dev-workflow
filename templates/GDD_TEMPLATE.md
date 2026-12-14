# 敏捷游戏设计文档模板（AI-Ready GDD Template）

## 1. 一页纸概览（One-Pager）
- **游戏暂定名**：
- **一句话电梯演讲（Logline）**：`[在什么样的世界里] + [玩家扮演谁] + [通过什么核心机制解决什么冲突] + [获得什么独特体验]`
- **游戏品类与视角**：（如：俯视角动作肉鸽 / 第三人称箱庭解谜）
- **对标参考作品**：`作品 A（参考其核心战斗手感） + 作品 B（参考其局外成长循环）`
- **单局 / 通关目标时长**：

## 2. 核心玩法循环（Core Loop）

```mermaid
flowchart LR
    Explore["探索 / 遭遇挑战"] --> Action["核心交互 / 战斗决策"]
    Action --> Feedback["即时正反馈 & 战利品掉落"]
    Feedback --> Upgrade["构筑强化 / 解锁新能力"]
    Upgrade --> Explore
```

- **微观循环（每 30 秒玩家在做什么）**：
- **中观循环（每 10~15 分钟玩家达成什么阶段目标）**：
- **宏观循环（每 1~3 小时玩家解锁什么长线内容）**：

## 3. 3C 设计规格（Character, Camera, Control）
- **角色机动能力**：基础移速、冲刺/闪避无敌帧（i-frames）、跳跃高度与滞空控制
- **相机规则**：FOV、跟随延迟阻尼、战斗锁定逻辑、边缘遮挡剔除策略
- **输入响应保障**：输入缓冲窗口（如 `0.15s`）、土狼时间（如 `0.12s`）、手柄与键鼠双端键位映射

## 4. 美术圣经摘要（Art Bible）
- **主色板与情绪基调**：
- **渲染风格**：（写实 PBR / 三渲二卡通着色 / 低多边形风格化手绘）
- **光照与后期统一规范**：主光源色温、阴影软硬度、全局 Post-Process 调色基准

## 5. 核心系统与数据表结构（Schema）
> 在此处列出需要由 AI 辅助做 Python 数值仿真并导出为配置表的数据字段：
- **角色/敌人属性表 (`DT_CharacterStats`)**：`ID, MaxHP, MoveSpeed, AttackPower, Defense, Poise, CritRate`
- **技能/武器表 (`DT_Abilities`)**：`ID, Cooldown, Cost, StartupFrames, ActiveFrames, RecoveryFrames, DamageMultiplier`

## 6. MVP 范围红线（In-Scope vs Out-of-Scope）
- **首版垂直切片（Vertical Slice）必做**：1 个完整白盒+美术打磨关卡、3 种差异化敌人、1 场小型 Boss 战、完整核心 UI 闭环。
- **坚决砍掉 / 延后至正式版**：多人联机、开放世界大地图、复杂的捏脸系统、超过 20 种缺乏机制区分度的数值换皮武器。
