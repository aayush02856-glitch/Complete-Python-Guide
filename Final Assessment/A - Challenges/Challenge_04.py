# ATM Simulator !

'''
With a starting balance, offer deposit, withdraw, balance and exit.
Reject non-numeric and negative amounts and overdrafts.
Keep a list of transactions and print it on exit.
'''
'''
NOTE : Your logic and my logic can be different.
       If the code works properly at required Conditions then it is correct.
'''

# Tip : First make logic then focus on presentation

# Suppose the data is :
balance = 3500000        # Starting Balance

print("========== ATM Simulator ==========")
print("-"*35)
print("1 : Deposit\n2 : Withdraw\n3 : Balance\n4 : Exit")

transactions = [["Initial Balnace",balance]]   # Transaction List 

while True :
    print("-"*35)
    cmd_no = input("Enter Command Number : ").strip()

    if cmd_no.isdigit():    # Handle Non-numeric and negative command numbers

        # Exit
        if int(cmd_no) == 4:

            # Just for presentation 
            print("-"*35)
            print("========== Transactions ===========")
            print("-"*35)
            print("Transaction Type             Amount")

            # Logic
            for transaction in transactions:
                print(f"{transaction[0]:<29}{transaction[1]}")

            # Output
            print("-"*35)
            print(f"{'Current Balance':<29}{balance}")
            print("-"*35)
            print("Thank You !")
            break

        # Balance
        elif int(cmd_no) == 3:
            print("-"*35)
            print("Balance : ",balance)

        # Withdraw
        elif int(cmd_no) == 2:
            while True:
                print("-"*35)

                withdraw = input("Enter Amount : ").strip()

                if withdraw.isdigit():   # Handle Non-numeric and negative amount
                
                    if int(withdraw) > balance :    # Handle Overdrafts
                        print("-"*35)
                        print("Insufficient Balance !")
                    else :

                        # Logic
                        balance -= int(withdraw)
                        print("-"*35)
                        print("Withdraw Successful !")
                        transactions.append(["Credit",int(withdraw)])
                        break

                else :
                    print("-"*35)
                    print("Invalid Amount !")

        # Deposit
        elif int(cmd_no) == 1:
            while True:
                print("-"*35)

                deposit = input("Enter Amount : ")

                if deposit.isdigit():    # Handle Non-numeric and negative amount

                    # Logic 
                    balance += int(deposit)
                    print("-"*35)
                    print("Deposit Successful !")
                    transactions.append(["Debit",int(deposit)])
                    break

                else :
                    print("-"*35)
                    print("Invalid Amount !")

        # Invalid 
        else :
            print("-"*35)
            print("Invalid Command Number !")
    
    else:
        print("-"*35)
        print("Invalid Command Number !")