# Find the longest word in a sentence; if there is a tie, report the first.

# Suppose the data is :
sentence = "I hope you have gone through all the questions and solutions in this chapter carefully and understood the concepts behind them 0123456789"

words =  list(sentence.split(" "))

longest = 0
temp_list = []     # Temporary List

for word in words :

    if len(word) > longest:
        longest = len(word)
        temp_list.append(word)
        
    elif len(word) == longest:
        continue

longest_word = temp_list[-1]

print("Longest Word in a sentence : ",longest_word)