# class Dog:
#     species = "german shepherd"

#     def __init__(self):
#         print("this is id of the self parameter = ",id(self))
#         print("i'm constructor.")

# dog1 = Dog()
# print("this is id of the object dog1 = ",id(dog1))

class Student:
    gender = "Male" #class attribute

    def __init__(self):
        self.name = "Rakesh" #instance attributes
        self.roll_no = 101 #instance attributes
        self.marks = 95 #instance attributes

std1 = Student()
print(std1.name,std1.gender,std1.roll_no,std1.marks)
print(std1.name)
print(std1.marks)
print(std1.roll_no)
print(std1.gender)