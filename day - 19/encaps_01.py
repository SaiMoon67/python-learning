class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def set_grade(self, new_grade):
        if new_grade not in range(1, 6):
            raise ValueError("Оценка должна быть от 1 до 5")
        else:
            self.grade = new_grade
try:
    anna = Student("Анна", 4)
    anna.set_grade(new_grade=5)
    print(anna.grade)
    anna.set_grade(new_grade=10)
except ValueError as e:
    print(e)

print(anna.grade)
anna.grade = 10
print(anna.grade)

