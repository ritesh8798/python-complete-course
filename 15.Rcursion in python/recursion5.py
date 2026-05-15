#finding factors of a number using recursive fucntion

def find_factors(number,divisor=1,factors=[]):
    if divisor > number :
        return factors
    
    elif number % divisor == 0:
        factors.append(divisor)

    return find_factors(number,divisor + 1,factors)

number = int(input("enter the number for which you want to check factors = "))
result = find_factors(number)
print(f"factor of the given numbers are {result}.")
