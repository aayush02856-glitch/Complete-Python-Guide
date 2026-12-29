# Number Explorer !

'''
For numbers from 1 to n, build tuples of (number, digit_sum) using a recursive digit-sum function. Sort
them by digit sum, then by number, with a lambda key.
'''
'''
NOTE : Your logic and my logic can be different.
       If the code works properly at required Conditions then it is correct.
'''

# Tip : First make logic then focus on presentation

# Digit sum Function
def digit_sum(num) -> int : 
    if num == 0 :
        return (num % 10)
    else :
        return (num % 10) + digit_sum(num // 10)


numbers = []
n = int(input("Enter the value of n : "))

for num in range(1,n+1):
    Tuple = (num,digit_sum(num))
    numbers.append(Tuple)
numbers_tuple = tuple(numbers)

# Lambda Function 
sorted_tuple = sorted(numbers_tuple,key= lambda item : (item[1],item[0]))

# Sorted by digit sum and by Number
print(f"{'Sorted by Digit Sum':<30}{'Sorted by Number'}")
for item1,item2 in zip(sorted_tuple,numbers) :
    print(f"{str(item1):<30}{str(item2)}")

# NOTE : zip() is used to pairs their elements together by position into an iterator of tuples.