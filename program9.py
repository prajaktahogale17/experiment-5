# Program to check membership of an element in a tuple

# Creating a tuple
my_tuple = (10, 20, 30, 40, 50)

print("Tuple elements:", my_tuple)

# Element to check
element = 30

# Membership test using 'in' operator
if element in my_tuple:
    print(f"{element} is present in the tuple.")
else:
    print(f"{element} is NOT present in the tuple.")
