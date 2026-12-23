# Read the price and quantity of an item, then print one bill line such as 3 x 19.5 = 58.50.

quantity = 3
price    = 19.5

bill = quantity * price

print(f"{quantity} x {price} = {bill:.2f}")