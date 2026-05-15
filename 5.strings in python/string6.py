msg = "hello learners good to see you,how are you all."

"""#find will return the index of start occurance of given substring.
#if the given string is  not find in the given index it will return -1 on the output screen.
"""
print(msg.find("good"))
print(msg.find("hello",6))
print(msg.rfind("you"))
print(msg.rfind("your"))

"""rfind will return the index of last occurance of given substring.
if the given string is  not find in the given index it will return -1 on the output screen.
"""

msg1 = '''break, break, break,
On thy cold gray stones, O Sea!'''
print(msg1.replace("break","join"))
print(msg1)
print(msg1.rfind("break"))
print(msg1.rfind("sky"))