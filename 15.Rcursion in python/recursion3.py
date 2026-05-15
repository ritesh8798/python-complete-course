#printing name multiple without using loop or without multiple print statement 
name = input("enter your name : ")
n = int(input("how many times you want to print your name ? = "))
i = 0
def display(name):
    global i,n
    if i == n:
        return
    i = i +1
    print(f"{name},{i} times")
    
    return display(name)

display(name)

#calculating power of a number
n = int(input("enter the number : "))
p = int(input("how many power for the given number ? = "))
def power(n,p):
    if p == 0:
        return 1
    
    return n*power(n,p-1)
    
res = power(n,p)
print(f"the value of {n} to the power of {p} is equal to {res}.")