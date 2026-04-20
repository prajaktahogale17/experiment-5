# Program to demonstrate tuple packing and unpacking

# Tuple Packing: grouping values together into a tuple
packed_tuple = ("Prajakta", 21, "Pune")

print("Packed Tuple:", packed_tuple)

# Tuple Unpacking: extracting values into separate variables
name, age, city = packed_tuple

print("Unpacked Values:")
print("Name:", name)
print("Age:", age)
print("City:", city)

# You can also unpack partially using *
numbers = (10, 20, 30, 40, 50)

first, *middle, last = numbers
print("\nPartial Unpacking:")
print("First:", first)
print("Middle:", middle)
print("Last:", last)
