#factorial of a number

n = int(input("enter any positive integer : "))

def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n * factorial(n-1)

if n==0 or n==1:
    print(f"factorial of the number {n} is {factorial(n)}.")
elif n<0 :
    print("factorial of negavtive number couldn't defined.")
else:
    result = factorial(n)
    print(f"factorial of the number {n} is {result}.")    

