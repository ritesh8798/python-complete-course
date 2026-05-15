main_str = input("enter your main string :")
sub_str = input("enter your sub string :")
if sub_str in main_str:
    print(f"the given sub string \'{sub_str}\' is in {main_str}.")
else:
    print(f"the given sub string \'{sub_str}\' is not in {main_str}.")