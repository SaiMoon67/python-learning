class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def is_excellent(self):
        if self.grade == 5:
            return True
        else:
            return False

anna = Student("Анна", 4)
ivan = Student("Иван", 5)
result_ann = anna.is_excellent()
result_iv = ivan.is_excellent()
print(result_ann)
print(result_iv)
if result_iv == True:
    print(f"{ivan.name} отличник")

x = anna.is_excellent()
print(x)
print(type(x))