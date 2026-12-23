# Write a recursive function that finds the sum of the digits of a non-negative integer.

def digit_sum(number):
    digit  = number % 10
    number = number // 10
    if number == 0 :
        return digit
    else :
        return digit + digit_sum(number)

num = int(input("Enter a postive number : "))
print("Sum of digits : ",digit_sum(num))