# Program to create and perform set operations

# Creating two sets
setA = {1, 2, 3, 4, 5}
setB = {4, 5, 6, 7, 8}

print("Set A:", setA)
print("Set B:", setB)

# Union
print("Union of A and B:", setA | setB)   # or setA.union(setB)

# Intersection
print("Intersection of A and B:", setA & setB)   # or setA.intersection(setB)

# Difference
print("Difference of A and B (A - B):", setA - setB)   # or setA.difference(setB)

# Symmetric Difference
print("Symmetric Difference of A and B:", setA ^ setB)   # or setA.symmetric_difference(setB)

# Subset and Superset check
print("Is A subset of B?", setA.issubset(setB))
print("Is A superset of B?", setA.issuperset(setB))
