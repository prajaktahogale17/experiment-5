# Program to find union, intersection and difference of sets

# Creating two sets
setA = {1, 2, 3, 4, 5}
setB = {4, 5, 6, 7, 8}

print("Set A:", setA)
print("Set B:", setB)

# Union
union_set = setA.union(setB)
print("Union of A and B:", union_set)

# Intersection
intersection_set = setA.intersection(setB)
print("Intersection of A and B:", intersection_set)

# Difference
difference_set = setA.difference(setB)
print("Difference of A and B (A - B):", difference_set)
