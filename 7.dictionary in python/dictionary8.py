#nested dictionary
student = {'uday':{'age':25,'class':12,'fees':25000},
           'nidhi':{'age':23,'class':11,'fees':21000},
           'karishma':{'age':24,'class':12,'fees':25000}}
print(student)
#we can only add nested dictionary to the values because keys are not mutable.
#how to access
print(student['nidhi']['age'])
print(student['nidhi']['age'])
print(student['karishma']['class'])