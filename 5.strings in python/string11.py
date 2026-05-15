#validate phone number using string function
mob_number = input("enter your 10 digit mobile number : ")
print(len(mob_number))
if len(mob_number)==10 and mob_number.isdigit() == True:
    print(f"the given mobile number {mob_number} is a valid mobile number.")

else:
    print("please enter a valid mobile number.") 
