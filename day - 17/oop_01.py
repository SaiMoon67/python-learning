class Student:
    pass 
anna = Student()
ivan = Student()
print(anna is ivan)
print(anna)
print(ivan)
boris = anna
maria = Student()
print(boris is anna)
print(maria is anna)
print(anna)
print(boris)
print(maria)
