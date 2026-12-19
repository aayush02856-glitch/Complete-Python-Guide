# Verify for two sets that a ^ b equals (a | b) - (a & b).

# Suppose the data is :
a = {0,1,2,3,4,5,6,7,8,9}
b = {0,2,3,5,7}

print(a ^ b == ((a | b) - (a & b)))