class Rectangle :

    def __init__(self,length,breadth):
        self.length = length
        self.breadth = breadth
    
    def area(self):

        return self.length * self.breadth
    
    def perimeter(self):

        return 2*(self.length + self.breadth)
    
rectangle1 = Rectangle(5,4)
print(rectangle1.area())
print(rectangle1.perimeter())
