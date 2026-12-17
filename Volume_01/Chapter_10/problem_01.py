# Find the largest and smallest values of a list without max() or min().

# Suppose the data is :
list1 = [12,45,32,60,76,32,12,23,67,54]

Max = list1[0]
Min = list1[0]

for number in list1 :
    if Max < number :
        Max = number

    if Min > number:
        Min = number

print("Largest Number  : ",Max)
print("Smallest Number : ",Min)