#when a function calls itself is called recursive function.
#printing numbers in a reverse order like 10 9 8 7 6 5 4 3 2 1
#DIRECT RECURSION
n = int(input("enter number : ")) 
def count(n):
    if n==0:
        return
    print(n,end=" ")
    return count(n-1)

count(n)
print()

#INDIRECT RECURSION

n = int(input("enter number : "))
def num(n):
    if n<=0:
        return
    print(n,end=" ")
    num1(n-1)

def num1(n):
    if n==0:
        return
    print(n,end=" ")
    num(n-1)

num1(n)