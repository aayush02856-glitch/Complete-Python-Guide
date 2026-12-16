# Given a 10-digit phone number as text, show only the last four digits and mask the rest with *

# Suppose the data is :
P_no = "9812345678" 
# It is a dummy pr random number
# So please don't try to call 

first_six = P_no[0:6]
result = P_no.replace(first_six,"******")

print("Phone Number : ",result)