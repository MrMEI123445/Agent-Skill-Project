# 学生成绩统计智能体（Agent + Skill）

## 项目简介
使用一个智能体 ScoreAgent，依次调度三个 Skill：
1. FileReaderSkill：读取 CSV 成绩
2. StatsCalculatorSkill：计算个人与班级统计
3. ReportGeneratorSkill：生成文本报告

## 目录结构
```
Agent-Skill-Project/
├── main.py              # 智能体调度入口
├── README.md
├── skills/              # 各个 Skill
│   ├── __init__.py
│   ├── file_reader.py
│   ├── stats_calculator.py
│   └── report_generator.py
└── data/
    └── scores.csv       # 测试数据
```

## 运行方式
在项目根目录（能看到 `main.py` 的那一层）打开终端：

```bash
python main.py
```

正常会打印：

```
===== 学生成绩统计报告 =====
班级总人数：4
班级平均总评：...
及格人数：4
最高分：...
------------------------------
张三：总分 252.0，平均 84.0
...
```

## 常见问题
- 如果报 `No module named skills`，确认终端当前目录是 `Agent-Skill-Project`，不是在 `skills` 里面。
- 跑通后再整体拖到 GitHub 上传；如果报错，把终端红字发出来排查。
