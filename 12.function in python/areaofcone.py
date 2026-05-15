import math
def area(r,h):
    pi = 22/7
    l = math.sqrt(r**2 + h**2)
    return pi*r*(r+l)
m = float(input("enter radius of cone:"))
n = float(input("enter height of cone:"))
print("the are of cone is =",area(m,n))