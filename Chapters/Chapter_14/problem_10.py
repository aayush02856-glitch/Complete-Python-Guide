# Write a recursive function that checks whether a string is a palindrome.

# Function 
def palindrome(string):

    if string[0] == string[-1]:

        string = string.replace(string[0],"")
        string = string.replace(string[-1],"")

        if len(string) != 0 :
            palindrome(string)
        else :
            print("This is Palindrome !")

    else :
        print("This is not Palindrome !")

string = input("String : ").strip().lower()

palindrome(string) # Function Call

'''
Note : 
If you want to make this code Case-Sensetive,
then just remove .lower()
'''