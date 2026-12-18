# Check whether two tuples have at least one item in common.

tuple1 = (1,2,3)
tuple2 = (3,4,5)

common = False

for item in tuple1 :
    if item in tuple2 :
        common = True
        break

print("Do two tuples have at least one item in common : ",common)