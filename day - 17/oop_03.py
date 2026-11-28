class Student:
    pass
def fill(student, name, grade):
    student.name = name
    student.grade = grade
anna = Student()
ivan = Student()
maria = Student()
fill(anna, "Анна", 4)
fill(ivan, "Иван", 5)
fill(maria, "Мария", 3)
print(f"{anna.name}: {anna.grade}")
print(f"{ivan.name}: {ivan.grade}")
print(f"{maria.name}: {maria.grade}")

def raise_grade(s):
    s.grade += 1
raise_grade(maria)
print(maria.grade, anna.grade)