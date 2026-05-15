#area of a circle using user defined function

def area(r):
    pi = 22/7
    return pi*r*r
a = float(input("enter your radius:"))
print(f"area of the circle is = {area(a)}")
