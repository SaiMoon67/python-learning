class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def info(self):
        print(f"Имя: {self.name}, оценка: {self.grade}")

    def is_excellent(self):
        return self.grade == 5

students = [Student("Анна", 4), Student("Иван", 5), Student("Мария", 3), Student("Олег", 5)]

for student in students:
    student.info()
print("Отличники:")
for grade_students in students:
    if grade_students.is_excellent():
        print(f"{grade_students.name}")
