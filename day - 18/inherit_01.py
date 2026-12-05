class Person:
    def __init__(self, name):
        self.name = name
    def hello(self):
        print(f"Привет, я {self.name}")

class Teacher(Person):
    def teach(self):
        print(f"{self.name} ведет урок")

olga = Teacher("Ольга")
olga.hello()
olga.teach()
