# Check that a username is 5 to 12 characters long and contains only letters and digits.

username = input("Enter a username : ")

if 5 <= len(username) <= 12 and username.isalnum() :

    print("The username is 5 to 12 character long")
    print("The username contains onky letters and digits")

else : 
    print("Invalid Username !")