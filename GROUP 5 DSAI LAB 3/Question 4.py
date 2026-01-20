def change_number(x):
    x = 100

def change_list(lst):
    lst[0] = 999

# Integer trial
num = 50
print(f"Before: {num}")
change_number(num)
print(f"After: {num}")

# List trial
my_list = [1, 2, 3]
print(f"Before: {my_list}")
change_list(my_list)
print(f"After: {my_list}")

# Observation: Integer unchanged because original object can't be changed such as int and str
# list modified because you can change the original such as in list or dictionary(dict)

