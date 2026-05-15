while True:
    num = int(input("enter your number :"))
    for i in range(1,11):
        print(f"{num} * {i} = {num*i}")
        
    ans = input("do you want to repeat this action (y/n)? ")
    ans = ans.casefold()
    if ans!= "y":
        break
