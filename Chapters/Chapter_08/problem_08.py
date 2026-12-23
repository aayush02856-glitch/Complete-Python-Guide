# Give the user three chances to guess a secret number; use break and loop else.

# Suppose the data is :
secret_number = 13

print("You have three chances to guess a secret number.")

for chance in range(3) :
    num = int(input("Enter a number : "))

    if num == secret_number :
        print("You won the game !")
        break
    else :
        print("Wrong number !")

else :
    print("You lossed the game !")