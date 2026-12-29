# Caesar Cipher !

'''
Write encrypt(text, shift) and decrypt(text, shift).
Shift only letters, wrap from z to a, and keep
case. (ord() gives a character's code and chr() reverses it.)
'''
'''
NOTE : Your logic and my logic can be different.
       If the code works properly at required Conditions then it is correct.
'''

# Tip : First make logic then focus on presentation

# Suppose the data is :
text = "Hello Everyone"
shift = 3

# Encrypt Function 
def encrypt(text,shift):
    result = ""
    for char in text:
        if 'A' <= char <= 'Z' :
            result += chr((ord(char)-ord('A') + shift) % 26 + ord('A'))
        elif 'a' <= char <= 'z' :
            result += chr((ord(char)-ord('a') + shift) % 26 + ord('a'))
        else :
            result += char
    return result

# Decrypt Function
def decrypt(text,shift):
    return encrypt(text, -shift)

encrypted = encrypt(text, shift)
decrypted = decrypt(encrypted, shift)

print("Encrypted : ",encrypted)
print("Decrypted : ",decrypted)