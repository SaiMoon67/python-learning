class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade
    def info(self):
        print(f"Имя: {self.name}, оценка: {self.grade}")

anna = Student("Анна", 4)
maria = Student("Мария", 3)
anna.info()
maria.info()
maria.grade = 4
maria.info()
    