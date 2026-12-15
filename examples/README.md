# 可运行示例

本目录的脚本均为 Python 标准库实现（Python 3.10+），无需安装依赖，
对应仓库工作流的阶段 1（数值仿真）与阶段 6（自动化 QA）。

## validate_game_config.py

校验数据驱动的游戏配置表，抓三类 AI 生成配置最常见的错误：
重复 ID、断链引用（如敌人掉落了不存在的物品）、负数异常值。

```bash
python validate_game_config.py sample_config.json
python validate_game_config.py sample_config.json --strict   # 警告也算失败
```

校验通过输出 `OK` 并返回退出码 0；发现错误逐行打印并返回 1，
可直接挂进 CI。`sample_config.json` 是一份最小可用的示例配置，
结构为 `items / skills / enemies / levels` 四个集合。

## monte_carlo_balance.py

蒙特卡洛战斗平衡仿真：在写引擎战斗代码之前，先用脚本跑几千场
模拟战斗，看胜率、回合数分布与平局率，提前发现数值膨胀与必胜套路。

```bash
python monte_carlo_balance.py
python monte_carlo_balance.py --runs 10000 --seed 42 --csv results.csv
python monte_carlo_balance.py --attacker-attack 18 --defender-hp 140
```

相同 `--seed` 的结果完全可复现，适合把平衡调整前后的数据留档对比。

## 测试

```bash
python -m unittest discover -s tests -v
```
