# Count the vowels in a sentence.

sentence = str(input("Write a sentence : \n"))

char = sentence.lower()
count1 = char.count('a')
count2 = char.count('e')
count3 = char.count('i')
count4 = char.count('o')
count5 = char.count('u')
vowels_count = count1 + count2 + count3 + count4 +count5

print("Vowels Count : ",vowels_count)