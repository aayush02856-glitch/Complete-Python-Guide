# Read an amount in rupees as text with a decimal point and split it into whole rupees and paise.

# Suppose the data is :
amount = "28.56" # In rupees

rupees = int(float(amount))
paise  = round((float(amount)-rupees)*100)

print("Rupees : ",rupees)
print("Paise  : ",paise)