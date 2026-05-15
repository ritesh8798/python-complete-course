#wihtout f string i'm printing with format
letter = "hey my name is {} and i'm from {}"
name = input('enter your name :')
country = input("enter your country name :")
#print(letter.format(name,country))

#now i'm using f string
print(f"hey my name is {name} and i'm from {country}.")