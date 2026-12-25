# Text Analyser !

'''
Read a paragraph. Report the number of words, the three most frequent words
(ignoring case, full stops and commas) and the longest word.
'''
'''
NOTE : Your logic and my logic can be different.
       If the code works properly at required Conditions then it is correct.
'''

# Tip : First make logic then focus on presentation 

def main():

    paragraph = input('''Write a one line Paragraph :\n''').strip().replace(",","").replace(".","")
    paragraph = paragraph.lower().split(" ")

    words = list(paragraph)

    words_num = len(paragraph)              # Number of Words

    distinct_words = set(words)

    longest_word_len = 0

    for word in distinct_words:
        word_len = len(word)
        if word_len > longest_word_len :
            longest_word_len = word_len
            longest_word = word             # Largest Word 

    words_counts = []
    
    for word in distinct_words :
        word_count = words.count(word)
        words_counts.append([word,word_count])

    frequent_words = []
    for num in range(3):
        frequency(words_counts,frequent_words)

    print("Number of Words           : ",words_num)
    print("Three Most Frequent Words : ",frequent_words)
    print("Longest Word              : ",longest_word)

    
def frequency(list1,list2):
    max_count = 0
    for pair in list1 :
        if pair[1] > max_count :
            max_count = pair[1]
            Pair = pair

    list2.append(Pair[0])
    list1.remove(Pair)

main()