#positional arguement 
def calculator(a=100,b=50):
    add = a + b 
    sub = a - b
    mult = a * b
    divide = a / b
    mod = a % b
    print("the value of sum is =",add)
    print("the value of substraction is =",sub)
    print("the value of multiplication is =",mult)
    print("the value of divide  is =",divide)
    print("the value of mod is =",mod)

#1. if i pass value for the arguement.
calculator(200,40)
print("-"*60)
#2. if i dont pass any value for the arguement than it will take default arguements as input.
calculator()
print("-"*60)
calculator(500)