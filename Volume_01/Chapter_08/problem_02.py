# Find the factorial of a positive integer using a for loop.

num = int(input("Enter a positive integer : "))

for number in range(num-1,0,-1):
    num = num * number

print("Factorial : ",num)