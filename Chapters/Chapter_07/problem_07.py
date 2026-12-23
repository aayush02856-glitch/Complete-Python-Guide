# A cinema charges Rs. 100 below age 12, Rs. 250 for ages 12 to 59 and Rs. 150 from 60. Print the fare.

age = int(input("Enter your age : "))

if age < 12 :
    fare = 100
elif 12 <= age <= 59 :
    fare = 250
else :
    fare = 150

print("Your fare : ",fare)