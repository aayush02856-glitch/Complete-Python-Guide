# Swap three variables in rotation using packing and unpacking.

# Suppose the data is :
a, b, c = 10, 20, 30

temporary_tuple = (a,b,c)    # Packing

b, c, a = temporary_tuple    # Unpacking

print(a, b, c)