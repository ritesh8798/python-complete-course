s = input("enter your string : ")
prefix = s[:5]
print(prefix)
print(s.startswith(prefix))
suffix = s[-1:-6:-1]
print(suffix)
print(s.endswith(suffix))
suffix = s[-5::1]
print(suffix)
print(s.endswith(suffix))