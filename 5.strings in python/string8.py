#split function(it always returns a list of string means it converts a string into list. string ----> list)
msg = "hello guys i'm john  cena and i am from usa."
msg1 = msg.split()
print(msg1)
print(len(msg1))
print("\n")

countries = "india,japan,america,canada,china,russia,switzerland,france,italy"
country = countries.split(",",5)
country1 = countries.split()
print(country)
for i in countries:
    print(i,end=" ")
print()

for country in country:
    print(country)
print()

for country in country1:
    print(country)