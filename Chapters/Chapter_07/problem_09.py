# Given a month number, print the number of days (ignore leap years).
# Handle invalid numbers.

month_num = int(input("Enter a month number : "))

if 1 <= month_num <= 12 :

    if month_num == 2 :
        days = 28
    elif month_num in [1,3,5,7,8,10,12] :
        days = 31
    elif month_num in [4,6,9,11] :
        days = 30

    print("Number of Days : ",days)

else :
    print("Invalid Number !")
