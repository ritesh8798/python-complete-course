#if we want to add single item in set.  
days = {"monday","tuesday","wednesday"}
days.add("thursday")
print(days)

#if we want to add multiple items in a set.
days.update(["friday","saturday","sunday"])
print(days)
print(type(days))

#if we want to remove specified item in set.
days.remove("thursday")
print(days)

#if we want to remove an unspecified item in set.
days.pop()
print(days)

#if we want to remove an specified item in set.
days.discard("monday")
print(days)

#if we want to remove all item from the set.
days.clear()
print(days)

#if we want to delete the set.
del(days)
print(days)