#checking if the given number is prime or not prime

def is_prime(n,divisor = 2):
    if n <= 1 :
        return False
    if divisor * divisor > n:
        return True
    if n% divisor == 0:
        return False
    
    return is_prime(n,divisor + 1)

def find_factors(n,divisor=1,factors=[]):
    if divisor > n :
        return factors
    if n % divisor == 0:
        factors.append(divisor)

    return find_factors(n,divisor+1,factors)

def check_prime(n) :
    if is_prime(n):
        return 1
    else:
        return f"the number is not prime and factors of the given number is {find_factors(n)}"

n = int(input("enter the number which you want to check = "))
result = check_prime(n)

if result ==1 :
    print(f"the given number {n} is prime .")

else :
    print(result)