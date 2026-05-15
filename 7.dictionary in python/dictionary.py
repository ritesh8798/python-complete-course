dict1 = {1:'rahul',2:'jatin',3:'kamal',4:'naveen'}
mycourse = {'msc': "data science","it":"mca","cse":"cpp",'ma':"hindi"}
mycontact = {'bhai':12332256459 , 'sister': 2563145636 , 'father':3658964123}
print(dict1[1])
print(mycourse['cse'])
print(mycourse['it'])
print(mycontact['sister'])
mycontact.clear() #removing all elements from dictionary
print(mycontact)
#del mycourse #deleting dictionary
print(mycourse)
d = {'eggs':1,'maggie':2,'rice':3,'salt':4,'sugar':5}
print(len(d))
print(d.keys())
print(d.values())
print(list(d.items()))
print('eggs' in d)
print(d.get('salt'))
print(d.get('water'))
d2 = {'oil':6,'soap':7}
d.update(d2)
print(d)
d.pop('eggs')
d.pop('salt')
print(d)
g ={}
g[33]='lion'
print(g)
d.update(g)
print(d)