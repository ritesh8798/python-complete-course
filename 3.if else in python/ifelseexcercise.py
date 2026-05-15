n = int(input("enter the number :"))
if (n%3==0 and n%5==0) or (n%15==0):
    print(f"{n} is divisible by both 3 and 5")
elif n%3==0:
    print(f"{n} is divisible by 3.")
elif n%5==0:
    print(f"{n} is divisible by 5.")
else:
    print(f"{n} is neither divisible by 3 nor divisible by 5.")