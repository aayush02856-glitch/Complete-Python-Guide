# Convert a tuple to a list, change one item, and convert it back.

# Suppose the data is :
fruits = ("apple","mango","banana")

temp_list = list(fruits)

temp_list[1] = "strawberry"

fruits = tuple(temp_list)

print("Fruits :",fruits)