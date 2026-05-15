import math
P = 100.25
LIST = [1,2,3,4,5,6,7,8,9]
TUPLE = ("vit","nit","iit",1)
studentdetails = {"name":"ramesh","branch":"cse","degree":"mca"}

def fun():
    print("welcome to thee user defined modules")

def disp(name):
    print(name)

#area of different shapes 

def arearectangle(l,b):
    A = l * b
    print("area of the rectangle is =",A)

def areacircle(radius):
    area = math.pi*radius*radius
    print("area of the circle is =",area)

def areatriangle(base,height):
    area = base * height/2
    print("area of the triangle is =",area)

def areasquare(side):
    area = side * side
    print("area of the square is =",area)

#perimeter of different shapes

def perrectangle(length,breadth):
    perimeter = 2*(length + breadth)
    print("the perimeter of the rectangle is =",perimeter)

def pertriangle(side1,side2,side3):
    perimeter = side1 + side2 + side3
    print("the perimeter of the triangle is =",perimeter)

def percircle(radius):
    perimeter = 2 * math.pi * radius
    print("the perimeter of the circle is =",perimeter)

def persquare(side):
    perimeter = 4 * side
    print("the perimeter of the square is =",perimeter)