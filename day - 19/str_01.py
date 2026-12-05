class Student:
    def __init__(self, name, grade):
        self.name = name.strip().title()
        self.grade = grade
    def __str__(self):
        return f"Студент {self.name}, оценка: {self.grade}"
    def __repr__(self):
        return f"Student({self.name!r}, {self.grade})"
anna = Student(" анна ", 4)
ivan = Student(" иван ", 5)
maria = Student(" мария ", 3)
students = [anna, ivan, maria]

for student in students:
    print(student)

print(students)

