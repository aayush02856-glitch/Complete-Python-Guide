# Calculate an electricity bill: first 100 units at Rs. 5, next 100 at Rs. 7, and the rest at Rs. 10.

units = int(input("Units : "))

if units <= 100 :
    bill = (units * 5)
elif units <= 200 :
    bill = (100 * 5) + ((units - 100) * 7) 
else :
    bill = (100 * 5) + (100 * 7) + ((units - 200) * 10)

print("Electric bill : ",bill)