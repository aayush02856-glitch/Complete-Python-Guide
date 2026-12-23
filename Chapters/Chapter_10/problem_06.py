#. Rotate a list one step to the right, so the last item becomes the first.

# Suppose the data is :
List = [1,2,3,4,5,6,7,8,9,0]

last  = List[-1]
other = List[0:-1]

new_list = [last]
for num in other:
    new_list.append(num)

print("New list : ",new_list)

# We can also use a list of Strings :
# List = ["Ayush","Shray","Harsh","Mayank","Vansh","Deepak","Lakshya"]