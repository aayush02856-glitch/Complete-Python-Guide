# Read an integer and report whether it is positive, negative or zero.

num = int(input("Enter a number : "))

if num < 0 : 
    print(f"{num} is a negative number.")
elif num > 0 :
    print(f"{num} is a positive number.")
else :
    print("It is zero.")