class Student:
    pass
anna = Student()
ivan = Student()
anna.name = "Анна"
anna.grade = 4
ivan.name = "Иван"
ivan.grade = 5
print(f"Имя: {anna.name}, оценка: {anna.grade}")
print(f"Имя: {ivan.name}, оценка: {ivan.grade}")
boris = anna
boris.grade = 2
print(f"{anna.grade}, {ivan.grade}")
