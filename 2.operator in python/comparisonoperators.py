n = int(input("enter your age:"))
if n >0 and n<= 13:
    print("childrens")
elif n >13 and n<=19 :
    print("teenagers")
elif n >19 and n<=25:
    print("young adults")
elif n>25 and n <=45:
    print("Adults")
elif n > 45 and n <= 60:
    print("middle age adults")
elif n > 60 :
    print("senior citizen")
else:
    print("enter valid age") 