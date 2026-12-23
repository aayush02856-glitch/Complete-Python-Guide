# Find the second-largest distinct value in a list.

# Suppose the data is :
list1 = [12,45,32,60,76,32,12,23,67,54]

Maximum = max(list1)
Max = 0

for num in list1:
    if num != Maximum :
        if num >= Max :
            Max = num

print("Second Largest Distinct Value : ",Max)