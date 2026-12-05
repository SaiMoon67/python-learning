class Person:
    def __init__(self, name):
        self.name = name
    def hello(self):
        print(f"Привет, я {self.name}")

class Teacher(Person):
    def teach(self):
        print(f"{self.name} ведет урок")
    def hello(self):
        print(f"Здравствуйте, я преподаватель {self.name}")

olga = Teacher("Ольга")
ivan = Person("Иван")
olga.hello()
ivan.hello()
print(Teacher.__mro__)
