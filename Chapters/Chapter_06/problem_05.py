# Use & to test whether an integer is odd.

num = int(input("Enter a num : "))

logic = bool(num & 1) 

print(f"Is {num} a odd number : {logic}")

# logic : The & ( Bitwise operator ) is used for compare on a individual bit level.
# & means AND 

# for example : 
# num = 3 -> 011 in bit 
# In logic, we compare num with 1 -> 001 in bit
# operator : & -> AND 

# So, 011 AND 001 ---> 001 ( 1 in num )
# bool() convert 1 into True and 0 into False 

# So 1 -> True