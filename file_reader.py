import csv


class FileReaderSkill:
    """Skill 1：读取 CSV 成绩文件"""

    def run(self, file_path):
        students = []
        with open(file_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                students.append({
                    "name": row["姓名"],
                    "chinese": float(row["语文"]),
                    "math": float(row["数学"]),
                    "english": float(row["英语"]),
                })
        return students
