# Find the missing number in a shuffled list containing 1 to n with one value absent.

# Suppose the data is :
nums = [20,4,9,2,17,10,5,19,18,3,1,16,8,11,13,12,6,7,15] # 1 to 20

for n in range(1,21):
    if n in nums:
        continue
    else :
        print("Missing number : ",n)