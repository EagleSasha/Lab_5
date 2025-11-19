import datetime

class Student:
    def __init__(self, last_name, first_name, course, student_id, birth_date):
        """
        Ініціалізація об'єкта Student.
        birth_date — у форматі 'YYYY-MM-DD'
        """
        self.last_name = last_name
        self.first_name = first_name
        self.course = course
        self.student_id = student_id
        self.birth_date = datetime.datetime.strptime(birth_date, "%Y-%m-%d").date()

    def is_winter_birth(self):
        """Перевіряє, чи студент народився взимку (грудень, січень, лютий)."""
        return self.birth_date.month in [12, 1, 2]

    def __str__(self):
        return f"{self.last_name} {self.first_name}, курс {self.course}, нар. {self.birth_date}"

def read_students_from_file(filename):
    """Зчитує список студентів з файлу у форматі:
       Прізвище,Ім'я,Курс,ID,Дата_народження
       (дата у форматі YYYY-MM-DD)
    """
    students = []
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                last, first, course, sid, birth = line.strip().split(",")
                students.append(Student(last, first, int(course), sid, birth))
    return students

def count_winter_students(students):
    """Підраховує кількість студентів 2-го курсу, народжених взимку."""
    return len([s for s in students if s.course == 2 and s.is_winter_birth()])

if __name__ == "__main__":
    students = read_students_from_file("students.txt")
    for s in students:
        print(s)
    print("Студентів 2-го курсу, народжених взимку:", count_winter_students(students))
