"""单元测试：验证三个 Skill 与 ScoreAgent 的核心逻辑。

运行方式（在项目根目录）：
    python -m unittest test_agent -v
"""
import unittest

from skills.file_reader import FileReaderSkill
from skills.stats_calculator import StatsCalculatorSkill
from skills.report_generator import ReportGeneratorSkill
from main import ScoreAgent


class TestFileReader(unittest.TestCase):
    def test_read_csv(self):
        students = FileReaderSkill().run("data/scores.csv")
        self.assertEqual(len(students), 4)
        self.assertEqual(students[0]["name"], "张三")
        self.assertAlmostEqual(students[0]["chinese"], 82.0)


class TestStatsCalculator(unittest.TestCase):
    def setUp(self):
        students = FileReaderSkill().run("data/scores.csv")
        self.stats = StatsCalculatorSkill().run(students)

    def test_per_student_total_and_average(self):
        zhang = next(s for s in self.stats["students"] if s["name"] == "张三")
        self.assertEqual(zhang["total"], 250.0)
        self.assertEqual(zhang["average"], 83.33)

    def test_class_statistics(self):
        self.assertEqual(self.stats["pass_count"], 4)
        self.assertEqual(self.stats["top_student"]["name"], "王五")
        self.assertAlmostEqual(self.stats["class_average"], 81.16)


class TestReportGenerator(unittest.TestCase):
    def test_report_contains_key_lines(self):
        students = FileReaderSkill().run("data/scores.csv")
        stats = StatsCalculatorSkill().run(students)
        report = ReportGeneratorSkill().run(stats)
        self.assertIn("===== 学生成绩统计报告 =====", report)
        self.assertIn("班级总人数：4", report)
        self.assertIn("最高分：王五，平均 90.33", report)
        self.assertIn("王五：总分 271.0，平均 90.33", report)


class TestScoreAgent(unittest.TestCase):
    def test_end_to_end(self):
        report = ScoreAgent().run("data/scores.csv")
        self.assertIn("班级平均总评：81.16", report)
        self.assertIn("及格人数：4", report)


if __name__ == "__main__":
    unittest.main()
