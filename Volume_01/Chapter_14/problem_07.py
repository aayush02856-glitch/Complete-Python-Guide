# Write a function that takes a list and returns a new list without negative numbers,
# leaving the original unchanged.

# Function
def positive(List):

    for num in List:
        if num <  0 :
            List.remove(num)
    return List

# Suppose the data is :
original_list = [1,-1,2,-2,3,-3,4,-4,5,-5,6,-6,7,-7,8,-8,9,-9]

temp_tuple = tuple(original_list)
new_list  = positive(list(temp_tuple))

print("Original List : ",original_list)
print("New List      : ",new_list)