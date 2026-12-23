# Write a function using **kwargs that prints a bill from item=price arguments and returns the total.

# Function
def bill(**kwargs):

    print("========== BILL ==========")
    total = 0

    for item in kwargs :
        print(f"{item:<20} : {kwargs[item]}")
        total += kwargs[item]
        
    print("========= TOTAL ==========")
    print(f"Total                : {total}")

# Suppose the data is :
bill(Apple = 400, mango = 200,banana = 120) # Function Call