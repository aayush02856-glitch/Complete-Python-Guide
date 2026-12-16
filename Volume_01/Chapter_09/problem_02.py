# Check whether a word is a palindrome, ignoring letter case.

word = input("Enter a word : ")

reverse = word.lower()[::-1]

if reverse == word.lower() :
    print("It is a Palindrome !")
else :
    print("It is not Palindrome !")