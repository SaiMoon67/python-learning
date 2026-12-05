class Person:
    def __init__(self, name):
        self.name = name.strip().title()

    def hello(self):
        print(f"Привет, я {self.name}")

class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def info(self):
        print(f"{self.name} преподает {self.subject}")

olga = Teacher("   ольга", "математика")
olga.hello()
olga.info()