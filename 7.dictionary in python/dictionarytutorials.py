#comprehensions in dictionaries
A = {x:x**2 for x in [1,2,3,4]}
print(A)
D = {c:c*4 for c in "RITESH"}
print(D)
D = {c.lower():c+'@' for c in ['SPAM','EGGS','HAM']}
print(D)
#intializing dictionary from keys
B = dict.fromkeys(['a','b','c'],0)
print(B)
#same but from with a comprehension
B ={K:0 for K in ['a','b','c']}
print(B)
