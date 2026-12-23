# Sort a list of dictionaries of products by price using a lambda.

# Suppose the data is :
fruits = [
    {"name" : "Mango" , "price" : 400},
    {"name" : "Apple" , "price" : 500},
    {"name" : "Banana", "price" : 200},
    {"name" : "Gavava", "price" : 300},
    {"name" : "Grapes", "price" : 100},
]

# Lambda Function
sorted_list = sorted(fruits,key = lambda item : item["price"])

for item in sorted_list :
    print(f"{item},")