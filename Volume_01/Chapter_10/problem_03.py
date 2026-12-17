#  Create separate lists of the even and odd numbers in a given list.

# Suppose the data is :
numbers = [1,2,3,4,5,6,7,8,9]

even = []
odd  = []
for num in numbers :

    if num % 2 == 0:
        even.append(num)
    else :
        odd.append(num)

print("List of Even number : ",even)
print("List of odd number  : ",odd)
