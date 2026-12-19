class StatsCalculatorSkill:
    """Skill 2：计算平均分、最高分、及格人数"""

    def run(self, students):
        result = []
        for s in students:
            total = s["chinese"] + s["math"] + s["english"]
            avg = total / 3
            result.append({
                **s,
                "total": total,
                "average": round(avg, 2)
            })

        # 班级整体统计
        all_avg = [x["average"] for x in result]
        pass_count = sum(1 for x in result if x["average"] >= 60)
        top_student = max(result, key=lambda x: x["average"])

        return {
            "students": result,
            "class_average": round(sum(all_avg) / len(all_avg), 2),
            "pass_count": pass_count,
            "top_student": top_student
        }
