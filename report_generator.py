class ReportGeneratorSkill:
    """Skill 3：生成文字报告"""

    def run(self, stats):
        lines = []
        lines.append("===== 学生成绩统计报告 =====")
        lines.append(f"班级总人数：{len(stats['students'])}")
        lines.append(f"班级平均总评：{stats['class_average']}")
        lines.append(f"及格人数：{stats['pass_count']}")
        top = stats["top_student"]
        lines.append(
            f"最高分：{top['name']}，平均 {top['average']}"
        )
        lines.append("-" * 30)

        for s in stats["students"]:
            lines.append(
                f"{s['name']}：总分 {s['total']}，平均 {s['average']}"
            )

        return "\n".join(lines)
