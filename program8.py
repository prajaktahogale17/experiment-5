# Program to remove duplicate elements using set

# Sample list with duplicates
my_list = [10, 20, 30, 20, 40, 10, 50, 30]

print("Original List:", my_list)

# Convert list to set to remove duplicates
unique_set = set(my_list)

# Convert back to list if needed
unique_list = list(unique_set)

print("List after removing duplicates:", unique_list)
