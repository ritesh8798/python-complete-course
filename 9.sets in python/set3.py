set1 = {1,2,3,4,5}
set2 = {4,5,6,7,8}
set3 = {1,2,4,8,9,11,25}

#union operator to join two sets.
print(set1.union(set2)) 
print(set1|set2)

#intersaction operator to find common between two sets.
print(set1.intersection(set3))
print(set1&set3)
print(set2.intersection(set3))
print(set2&set3)

#difference operator
print(set1.difference(set2))
print(set1 - set2)
print(set2.difference(set1))
print(set2 - set1)
print(set2.difference(set3))
print(set2 - set3)
print(set3.difference(set2))
print(set3 - set2)

#symmetric difference
print(set1.symmetric_difference(set3))
print(set1 ^ set3)
print(set1.symmetric_difference(set2))
print(set1 ^ set2)
print(set3.symmetric_difference(set2))
print(set3 ^ set2)


