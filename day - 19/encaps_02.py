class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade
    @property
    def grade(self):
        return self._grade

    @grade.setter
    def grade(self, value):
        if value not in range(1, 6):
            raise ValueError("Оценка должна быть от 1 до 5")
        self._grade = value

anna = Student("Анна", 4)
anna.grade = 5
print(anna.grade)
try:
    anna.grade = 10
    print(anna.grade)
except ValueError as err:
    print(err)

print(anna.grade)
