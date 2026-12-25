# Ticket Counter !

'''
Read the number of visitors, then each visitor's age.
Charge Rs. 0 below 5 years, Rs. 50 below 18 and Rs. 100 otherwise.
Give 10% off the total for groups of five or more, and print an itemised receipt.
'''
'''
NOTE : Your logic and my logic can be different.
       If the code works properly at required Conditions then it is correct.
'''

# Tip : First make logic then focus on presentation 

def main():

    num_visitors = int(input("Number of Visitors : "))

    visitors = []   # Initial Empty Visitor's List 

    for num_visitor in range(num_visitors):

        print("="*30)
        print(f"Visitor : { num_visitor + 1 }")

        name = input("Visitor's name    : ")
        age  = int(input("Visitor's age     : "))

        if age < 5 :                     # Conditions for charges
            charges = 0
        elif age < 18 :
            charges = 50
        else :
            charges = 100
            
        visitor = [name,age,charges]     # Nested List 
        visitors.append(visitor)

    print("="*30)
    print("Visitors Added !")
    print()

    total_charges = 0                   # Initial Charges

    for visitor in visitors :
        total_charges = total_charges + visitor[2]

    if num_visitors >= 5 :
        total_bill = total_charges - ( total_charges * 0.1)

    # Just for presentation 
    print("="*30)
    print("====== Itemised Receipt ======")
    print("-"*30)
    print(f"{'S_no':<6}{'Name':<10}{'Age':<7}{'Charges'}")

    s_no = 1                            # Serial Number

    for visitor in visitors :
        print(f"{s_no:<6}{visitor[0]:<10}{visitor[1]:<7}{visitor[2]}")
        s_no += 1

    print("-"*30)
    print(f"{'Total Charges':<23}{total_charges}")
    print(f"{'Discount':<23}{total_charges * 0.1 }")
    print("-"*30)
    print(f"{'Total Bill':<23}{total_bill}")
    print()
    print("Thank you !")

main()