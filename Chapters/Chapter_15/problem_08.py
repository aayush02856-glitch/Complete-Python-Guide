# Move all zeros in a list to the end while keeping the order of the other values.

# Suppose the data is : 
nums = [1,0,2,0,3,0,4,0,5,0,6,0,7,0,8,0,9]

zero = nums.count(0)

for num in range(zero):
    nums.remove(0)
    nums.append(0)

print("Result : ",nums)