# Count how often a given value occurs and report its first position, if present.

# Suppose the data is :
Tuple = (1,2,3,5,4,5,6,5,7,8,9,5)

target = int(input("Target : "))

occurance = Tuple.count(target)

if occurance >= 1 :
    first_position = Tuple.index(target)+1

print("Occurance      : ",occurance)
print("First position : ",first_position)

# +1 because question tells about position not index.