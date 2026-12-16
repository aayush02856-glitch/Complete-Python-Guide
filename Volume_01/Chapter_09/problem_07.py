# Count the number of words in a line that may have extra spaces at both ends.

# Suppose the data is : ( acc to condition in question )
sentence = " Hello everyone I am Ayush and I am here to solve this problem "

result = sentence.strip().split(" ")

words  = len(result)

print("Number of words : ",words)