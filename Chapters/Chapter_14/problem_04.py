# Write simple_interest(principal, rate=7.5, years=1) and
# call it with positional, default and keyword arguments.

def simple_interest(principal, rate = 7.5 , years = 1):
    return (principal * rate * years)/100

# Positional Arguments
Si1 = print("Si1 : ",simple_interest(3500000,5,1))  

# Default Arguments
Si2 = print("Si1 : ",simple_interest(3500000))

# KeyWord Arguments
Si3 = print("Si1 : ",simple_interest(principal=3500000, rate=5, years=1))