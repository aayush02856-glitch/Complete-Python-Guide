# Start with a wallet balance and apply a deposit, a purchase and a 2% cashback using augmented assignment.

wallet_balance = int(input("Enter your Wallet Balance : "))

# Suppose the data is ;
deposit = 1000
purchase = 800
cashback = 0.02 * purchase 

wallet_balance += deposit
wallet_balance -= purchase
wallet_balance += cashback

print("Current Wallet Balance : {}".format(wallet_balance))

# Also we can use f-string and normal method to print this.