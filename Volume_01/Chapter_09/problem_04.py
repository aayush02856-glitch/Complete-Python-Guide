# Print a word's characters along with their positive and negative indexes.

word = input("Enter a word : ")

print("{:<10}{:<10}{:<10}".format("Character","+ve index","-ve index"))

for char in range(0, len(word)):
    print("{:<10}{:<10}{:<10}".format(word[char],char,-(len(word)-char)))

''' I know this question is very tricky and hard to make logic 
    but only that type of question is necessary to develop 
    logic building skills . So please your time and understand the 
    logic behind the code or even try to make your own logic.'''