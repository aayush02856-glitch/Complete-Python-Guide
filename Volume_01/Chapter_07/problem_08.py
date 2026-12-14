# Read a single character and classify it as vowel, consonant, digit or other.

char = input("Enter a single character : ")

# Condition for Alphabets 
if 'a' <= char.lower() <= 'z' :

    # Nested condition for Vowels
    if char.lower() in ['a','e','i','o','u'] :
        print("It is a vowel !")
    else :
        print("It is a consonant !")

else :

    try :
        char = int(char)
    except ValueError :
        print("It is a Special character or other !")
    else :

        # Nested Condition for Digits
        if 0 <= char <= 9 :
            print("It is a digit !")

# Note :
'''try except else Concept will be covered in detail in upcoming chapters.
   They have been used here only to keep the solution concise, 
   as avoiding them would make the code unnecessarily lengthly.'''
