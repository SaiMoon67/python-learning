class Animal:
    def __init__(self, name):
        self.name = name

    def info(self):
        print(f"Это {self.name}")

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def info(self):
        print(f"Это {self.name}, порода: {self.breed}")

murka = Animal("Мурка")
rex = Dog("Рекс", "овчарка")
murka.info()
rex.info()
