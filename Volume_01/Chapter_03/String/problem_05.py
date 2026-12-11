# Given "25" and "17", predict and then verify the result of adding them with +.

a = "25"            # String
b = "17"            # String

predict1 = "42"     # Predict : sum of integer
predict2 = "2517"   # Predict : sum of striing

print("Predict 1 : ",predict1 == a+b)   # -> False 
print("Predict 2 : ",predict2 == a+b)   # -> True
