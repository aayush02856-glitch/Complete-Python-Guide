# Write a function using *args that returns the product of only the even arguments.

# Function 
def even_product(*args):

    product = 1

    for num in args:
        if num == 0:
            product = 0
        elif num % 2 == 0 :
            product *= num

    if product == 1:
        product = 0

    print("Product of Even Arguments : ",product)

# Suppose the data is : 
even_product(1,2,3,4,5,6,7,8,9,0) # Condition 1
even_product(1,2,3,4,5,6,7,8,9)   # Condition 2
even_product(1,3,5,7,9)           # Condition 3