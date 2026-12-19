from skills.file_reader import FileReaderSkill
from skills.stats_calculator import StatsCalculatorSkill
from skills.report_generator import ReportGeneratorSkill


class ScoreAgent:
    """智能体：按顺序调用各个 Skill"""

    def __init__(self):
        self.reader = FileReaderSkill()
        self.calculator = StatsCalculatorSkill()
        self.reporter = ReportGeneratorSkill()

    def run(self, file_path):
        # 第一步：读取
        students = self.reader.run(file_path)
        # 第二步：统计
        stats = self.calculator.run(students)
        # 第三步：生成报告
        report = self.reporter.run(stats)
        return report


if __name__ == "__main__":
    agent = ScoreAgent()
    output = agent.run("data/scores.csv")
    print(output)
