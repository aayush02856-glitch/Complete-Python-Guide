# Check a username and password; use nested if to print which one is wrong.

# Suppose the data is :
username_system = "Admin"
password_system = "@Admin"

username = input("Enter Username : ")

# Condition for username checking
if username == username_system :

    password = input("Enter Password : ")

    # Nested Condition for password checking
    if password == password_system :
        print("Access Granted !")
    else :
        print("Invalid Password !")

else :
    print("Invalid Username !")
