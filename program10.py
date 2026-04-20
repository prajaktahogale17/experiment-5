# Program to count occurrences of an element in a tuple

# Creating a tuple
my_tuple = (10, 20, 30, 20, 40, 10, 50, 20)

print("Tuple elements:", my_tuple)

# Element to check
element = 20

# Count occurrences using count() method
occurrences = my_tuple.count(element)

# Display result
print(f"The element {element} occurs {occurrences} times in the tuple.")
