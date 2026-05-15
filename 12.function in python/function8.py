''' MIXING DIFFERENT TYPE OF ARGUEMENTS
we follow the given order 
positional arguement --> variable length positional arguement --> keyword arguement
 --> variable length keyword arguement --> default arguement
'''

def display(name,city,age,sallery=50000):
    print(f"my name is {name} , i live in {city} , my age is {age} and my sallery is {sallery} USD per annum.")

display("john","london",35,50000) #this is called positional arguement.
print() 
display(name="john",sallery=50000,city="london",age=50) #this is called keyword arguement.

def detail(name,*city,age,sallery=100000):
    print(f"my name is {name} , i live in {city} , my age is {age} and my sallery is {sallery} USD per annum.")

#in this function called i have mixed different type of variables.
detail("john cena","newyork","paris","london",age=35)