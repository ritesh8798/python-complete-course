#function with arguement and with the return type.
def simple_interest(p,n,r):
    si = p * n * r /100
    return si
a = float(input("enter the value of principle in rupees = "))
b = float(input("enter the value of time in years = "))
c = float(input("enter rate of interest = "))
total = simple_interest(a,b,c)
print("simple interest is = ",total)

#alias in function
def display(message):
    print(message)

display("hello world")
res = display #this is called function alias we can assign function into another variable and we can call that variable.
res("hello world")