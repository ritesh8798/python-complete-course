#creating a dictionary using zip function
name = ['rohan','shantanu','abhishek','karthik','aryan']
roll_no = [101,102,103,104,105]

zipped = zip(roll_no,name)
print(dict(zipped))