class Student:
    def __init__(self, name, grade):
        print("self:", self)
        self.name = name
        self.grade = grade

anna = Student("Анна", 4)
ivan = Student("Иван", 5)
maria = Student("Мария", 3)

print(f"{anna.name} {anna.grade}")
print(f"{ivan.name} {ivan.grade}")
print(f"{maria.name} {maria.grade}")

print(anna)
print(ivan)
print(maria)