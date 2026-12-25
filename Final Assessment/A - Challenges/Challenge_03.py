# Password Strength Meter !

'''
Score a password on length, uppercase, lowercase, digit and symbol.
Label it Weak, Fair or Strong and list the rules it fails.
'''
'''
NOTE : Your logic and my logic can be different.
       If the code works properly at required Conditions then it is correct.
'''

# Tip : First make logic then focus on presentation

''' Try these :
password 1 : @pX8!nR4
password 2 : 7#mQ9$vL2@pX8!nR4
password 3 : @pX8!nR47#mQ9$vL2@pX8!nR4
''' 

# Main Function
def main():
    print("===== Password Strength Meter =====")
    print("-"*35)

    while True :  # Continious Loop

        password = input("Password : ").strip()

        # Data List 
        characters = list('abcdefghijklmnopqrstuvwxyz')
        numbers    = list('0123456789')
        symbols    = list('!@#$%^&*-_~:;<>/?|')

        verify = 0            # Temporary Variable

        # Complete condition
        if password == "done":
            print("Thank You !")
            break

        else:

            # Verification 

            for char in characters:
                if char.upper() in password :
                    verify += 1
                    break

            for char in characters:
                if char in password :
                    verify += 1
                    break

            for num in numbers:
                if num in password :
                    verify += 1
                    break

            for symbol in symbols:
                if symbol in password :
                    verify += 1
                    break

            if verify != 4 or ' ' in password :
                rules()       # Rules Function Call

            else :

                # Main Logic 

                score  = 0    # Temporary Variable
                count1 = 0    # Temporary Variable
                count2 = 0    # Temporary Variable
                count3 = 0    # Temporary Variable
                count4 = 0    # Temporary Variable

                # Length Score
                if len(password) == 8 :
                    score += 0
                elif len(password) < 11 :
                    score += 1
                elif len(password) > 11 :
                    score += 2 

                # Uppercase Score
                for char in characters :
                    if char.upper() in password:
                        count = password.count(char.upper())
                        count1 += count

                if count1 == 0 :
                    score += 0
                elif count1 == 1 :
                    score += 1
                else :
                    score += 2

                # Lowercase Score
                for char in characters :
                    if char in password :
                        count = password.count(char)
                        count2 += count

                if count2 <= 5 :
                    score += 0
                elif count2 <= 10 :
                    score += 1
                else :
                    score += 2

                # Symbol Score
                for symbol in symbols :
                    if symbol in password :
                        count = password.count(symbol)
                        count3 += count

                if count3 <= 3 :
                    score += 0
                elif count3 <= 5 :
                    score += 1
                else :
                    score += 2
                
                # Number Score
                for num in numbers :
                    if num in password :
                        count = password.count(num)
                        count4 += count

                if count4 <= 5 :
                    score += 0
                elif count4 <= 7 :
                    score += 1
                else :
                    score += 2


                # Strength Calculator 
                if score <= 3:
                    strength = "Weak" 
                elif score <= 5:
                    strength = "Fair"
                elif score <= 10:
                    strength = "Strong"

                # Output
                print("-"*35)
                print("Strength : ",strength)
                print("-"*35)

# Rules Function  
def rules():
    print("-"*35)
    print("INVALID !")
    print("-"*35)
    print("Rules : ")
    print("* Contain at least one number ")
    print("* Contain at least one Uppercase Character")
    print("* Contain at least one Lowercase Character")
    print("* Contain at leats one Specail Symbol")
    print("* Does not contain any space")
    print("-"*35)

main() # Main Function Call