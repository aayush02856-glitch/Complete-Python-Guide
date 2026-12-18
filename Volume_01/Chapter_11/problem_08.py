# Use starred unpacking to separate the first, middle and last items of a tuple.

# Suppose the data is :
numbers = ("Harry","Hermioni","Ron")

first, *middle, last = numbers

print("First Term  : ",first)
print("Middle Term : ",middle)
print("Last Term   : ",last)