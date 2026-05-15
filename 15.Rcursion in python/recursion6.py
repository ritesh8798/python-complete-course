#count of digits in a given number

def count(number):
    if number < 10 :
        return 1
    return 1 + count(number//10)

number = int(input("enter number = "))
result = count(number)

print(f" digits in the given number are {result} .")