class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def info(self):
        print(f"{self.name}, возраст: {self.age}")

Rex = Dog("Рекс", 3)
Bim = Dog("Бим", 5)
Rex.info()
Bim.info()
