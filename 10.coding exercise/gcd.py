def gcd(num1,num2):
    common_factors = []

    for i in range(1,min(num1,num2)+1):
        if num1 % i == 0 and num2 % i == 0 :
            common_factors.append(i)
    print(f"total common factors of the given numbers is = {common_factors}")
    print(f'gcd of the given numbers {num1} and {num2} is {common_factors[-1]} .')

m = int(input("enter your first number = "))
n = int(input("enter your second number = "))

gcd(m,n)