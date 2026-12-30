
import unittest
from src.student_manager import StudentManager


class TestStudentManager(unittest.TestCase):

    def setUp(self):
        self.manager = StudentManager()
        self.manager.students = {}

    def test_add_student_success(self):
        result = self.manager.add_student("S001", "أحمد علي", 85.5)
        self.assertTrue(result)
        student = self.manager.get_student("S001")
        self.assertEqual(student["name"], "أحمد علي")
        self.assertEqual(student["status"], "ناجح")

    def test_add_student_invalid_grade(self):
        with self.assertRaises(ValueError):
            self.manager.add_student("S002", "خالد محمد", 105.0)

    def test_calculate_average(self):
        self.manager.add_student("S001", "أحمد علي", 80.0)
        self.manager.add_student("S002", "سارة محمود", 90.0)
        self.assertEqual(self.manager.calculate_average(), 85.0)

    def test_duplicate_student(self):
        self.manager.add_student("S001", "أحمد علي", 80.0)
        with self.assertRaises(ValueError):
            self.manager.add_student("S001", "محمد علي", 90.0)

    def test_empty_average(self):
        self.assertEqual(self.manager.calculate_average(), 0.0)

    def test_grade_zero(self):
        self.manager.add_student("S003", "خالد", 0)
        self.assertEqual(self.manager.get_student("S003")["grade"], 0.0)

    def test_grade_one_hundred(self):
        self.manager.add_student("S004", "سارة", 100)
        self.assertEqual(self.manager.get_student("S004")["grade"], 100.0)

    def test_negative_grade(self):
        with self.assertRaises(ValueError):
            self.manager.add_student("S005", "محمد", -5)

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            self.manager.add_student("S006", "", 80)

    def test_empty_student_id(self):
        with self.assertRaises(ValueError):
            self.manager.add_student("", "أحمد", 80)

    def test_failed_student(self):
        self.manager.add_student("S007", "علي", 50)
        self.assertEqual(self.manager.get_student("S007")["status"], "راسب")

    def test_get_nonexistent_student(self):
        self.assertIsNone(self.manager.get_student("S999"))


if __name__ == "__main__":
    unittest.main()

