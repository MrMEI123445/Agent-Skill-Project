# 学生成绩统计智能体（Agent + Skill）

## 项目简介
本项目演示一个 **Agent（智能体）+ Skill（技能）** 的分层结构：
智能体 `ScoreAgent` 本身不做具体计算，只负责按顺序调度三个 Skill，每个 Skill 各司其职、可独立替换。

| 模块 | 类名 | 职责 |
| --- | --- | --- |
| 数据读取 | `FileReaderSkill` | 读取 `data/scores.csv`，把每行成绩转成字典 |
| 统计计算 | `StatsCalculatorSkill` | 计算每人总分、平均分，以及班级平均分、及格人数、最高分学生 |
| 报告生成 | `ReportGeneratorSkill` | 把统计结果拼成可读的文字报告 |
| 智能体 | `ScoreAgent` | 依次调用以上三个 Skill，串联完整流程 |

## 目录结构
```
Agent-Skill-Project/
├── main.py              # 智能体调度入口
├── test_agent.py        # 单元测试
├── README.md
├── .gitignore
├── skills/              # 各个 Skill
│   ├── __init__.py
│   ├── file_reader.py
│   ├── stats_calculator.py
│   └── report_generator.py
└── data/
    └── scores.csv       # 测试数据
```

## 环境要求
- Python 3.9 及以上（开发环境为 Python 3.14）
- 本项目只使用 Python 标准库（`csv`、`unittest`），**无需安装任何第三方依赖**。

## 运行方式
在项目根目录（能看到 `main.py` 的那一层）打开终端：

```bash
python main.py
```

正常会打印：

```
===== 学生成绩统计报告 =====
班级总人数：4
班级平均总评：81.16
及格人数：4
最高分：王五，平均 90.33
------------------------------
张三：总分 250.0，平均 83.33
李四：总分 243.0，平均 81.0
王五：总分 271.0，平均 90.33
赵六：总分 210.0，平均 70.0
```

## 运行测试
在项目根目录执行：

```bash
python -m unittest test_agent -v
```

测试覆盖：CSV 读取、个人总分/平均分、班级统计、报告关键行、端到端流程。

## 设计说明
- **职责分离**：读取、计算、报告分别封装在独立 Skill 中，修改其中一块不影响其他模块。
- **Agent 只做编排**：`ScoreAgent.run()` 按「读取 → 统计 → 报告」顺序调用，便于后续新增 Skill（如排序、可视化）插入流程。
- **数据与逻辑分离**：成绩数据放在 `data/scores.csv`，更换数据无需改动代码。

## 常见问题
- 如果报 `No module named skills`，确认终端当前目录是 `Agent-Skill-Project`，而不是在 `skills` 里面。
- 如果中文乱码，确认终端编码为 UTF-8；CSV 文件本身以 UTF-8 保存。
