# Determine whether a year is a leap year using one boolean expression.

year = int(input("Enter a year : "))

logic = (year % 4 == 0) and (year % 100 != 0) or (year % 400 == 0)  

print(f"Is {year} a leap year : {logic}")

# Logic seems to be very difficult to understand.
# But it's very easy.
# Think about the situation and try to make own logic.