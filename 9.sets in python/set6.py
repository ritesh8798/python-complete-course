#frozen set -- by this we can stop mutation of a set, we can't add elements in the set.
set1 = {"nit","iit","aiims","bit","vit"}
set1 = frozenset(set1)
set1.add(1)
print(set1)
