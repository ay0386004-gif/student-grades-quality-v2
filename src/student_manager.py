class StudentManager:
    PASSING_GRADE = 60.0

    def __init__(self):
        self.students = {
            "S101": {
                "name": "إبراهيم خالد موانس",
                "course": "الأمن السيبراني",
                "grade": 98.0,
                "status": "ناجح"
            },
            "S102": {
                "name": "أحمد علي عمر",
                "course": "شبكات الحسابات",
                "grade": 85.5,
                "status": "ناجح"
            },
            "S103": {
                "name": "محمد صالح العبسي",
                "course": "تشفير البيانات",
                "grade": 52.0,
                "status": "راسب"
            }
        }

    def add_student(self, student_id, name, course="عام", grade=None):
        # دعم الاستدعاء القديم الذي يرسل الدرجة كثالث معامل
        if grade is None and isinstance(course, (int, float)):
            grade = course
            course = "عام"

        if not student_id or not isinstance(student_id, str):
            raise ValueError("معرف الطالب غير صحيح.")

        if not name or not isinstance(name, str):
            raise ValueError("اسم الطالب غير صحيح.")

        if grade is None or isinstance(grade, bool):
            raise ValueError("يجب إدخال درجة صحيحة.")

        try:
            grade = float(grade)
        except (TypeError, ValueError):
            raise ValueError("الدرجة يجب أن تكون رقمية.")

        if not 0 <= grade <= 100:
            raise ValueError("الدرجة يجب أن تكون بين 0 و100.")

        if student_id in self.students:
            raise ValueError("رقم الطالب مسجل مسبقاً.")

        self.students[student_id] = {
            "name": name.strip(),
            "course": course if course else "عام",
            "grade": grade,
            "status": "ناجح" if grade >= self.PASSING_GRADE else "راسب"
        }

        return True

    def get_student(self, student_id):
        student = self.students.get(student_id)
        return student.copy() if student else None

    def get_all_students(self):
        return {
            student_id: student.copy()
            for student_id, student in self.students.items()
        }

    def calculate_average(self):
        if not self.students:
            return 0.0

        total = sum(student["grade"] for student in self.students.values())
        return round(total / len(self.students), 1)

    def calculate_stats(self):
        total = len(self.students)

        passed = sum(
            1 for student in self.students.values()
            if student["status"] == "ناجح"
        )

        return {
            "total": total,
            "avg": self.calculate_average(),
            "passed": passed,
            "failed": total - passed
        }
