# Check whether a character entered by the user is a vowel using in.

char = input("Enter a character : ")

logic = char.lower() in ["a","e","i","o","u"]

print(f"Is the character {char} a vowel : {logic}")

# lower() convert Uppercase into lowercase 