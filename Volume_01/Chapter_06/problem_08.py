# Create two equal lists and show the difference between == and is.

# Suppose the data is :
list1 = ["A","Y","U","S","H"]
list2 = ["A","Y","U","S","H"]

# Make another list for showing difference clearly
list3 = list1

print( list1 == list2 )
print( list1 is list2 )
print( list1 == list3 )
print( list1 is list3 )
print( list2 == list3 )
print( list2 is list3 )

# Run and see the difference 