#enumerate(iterable,[start=0]) by default start is 0.
games = ['football','cricket','hockey','judo','baseball','kabaddi','kho-kho']
g = enumerate(games,start=1)
print(g)
print(type(g))
print(list(g))
print(type(g))
print()
#iterate through for loop
for pos,ele in enumerate(games,start=1):
    print(f"{pos}:{ele}")
print()
#converting to the dictionary
g1 = print(dict(list(enumerate(games,start=1))))
