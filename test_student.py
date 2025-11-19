import unittest
from student import Student, count_winter_students

class TestStudent(unittest.TestCase):
    def test_is_winter_birth(self):
        """Перевірка методу is_winter_birth()"""
        s1 = Student("Коваль", "Ірина", 2, "ST102", "2005-12-21")
        s2 = Student("Бойко", "Марія", 2, "ST109", "2005-07-12")
        self.assertTrue(s1.is_winter_birth())
        self.assertFalse(s2.is_winter_birth())

    def test_count_winter_students(self):
        """Перевірка функції count_winter_students()"""
        students = [
            Student("Коваль", "Ірина", 2, "ST102", "2005-12-21"),
            Student("Петренко", "Олег", 1, "ST098", "2006-03-05"),
            Student("Сидорчук", "Антон", 2, "ST111", "2005-02-18"),
            Student("Бойко", "Марія", 2, "ST109", "2005-07-12"),
        ]
        result = count_winter_students(students)
        self.assertEqual(result, 2)

if __name__ == "__main__":
    unittest.main()
