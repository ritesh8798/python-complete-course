#removing duplicates using for loop and an empty list
lst = [5,10,10,12,17,10,5,5,6,3,9]
new_list = []
for element in lst:
    if element not in new_list:
        new_list.append(element)
print(new_list)

#using list comprehension
Data = [1,2,1,3,5,6,9,8,21,2,5,8,3,13,17]
new_lst = []
[new_lst.append(element) for element in Data if element not in new_lst]
print(new_lst)
print(f'the original list is {Data}')

#using dictionray
print(list(dict.fromkeys(Data)))

#using enumerator
visited_list = []
for index,value in enumerate(Data):
    if value not in Data[:index]:
        visited_list.append(value)
print(visited_list)