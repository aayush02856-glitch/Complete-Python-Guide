# Apply a 10% discount to bills above Rs. 2,000 and an extra 5% if the customer is a member.

# Suppose the data is :
MEMBERS = ["ayush","shray","harsh","mayank","deepak","arsh","vansh"]

name = input("Enter the name of Customer : ")
bill = int(input("Enter the bill amount :"))

if bill > 2000 :
    total_bill = bill - (bill * 0.1)

    print("Discount : 10% discount on bill above 2000.")

    if name in MEMBERS :
        total_bill = total_bill - (bill * 0.05)

        print("Discount : Extra 5% member discount.")
        print("Total bill : ",total_bill)

    else :
        print("Total bill :",total_bill)
else :
    print("There is no discount below 2000 !")