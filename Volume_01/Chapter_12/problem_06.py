# Check whether a sentence contains all five vowels using a subset test.

# Suppose the data is : 
sentence = "Hello Everyone !"

Set = set(sentence)
vowels = {'a','e','i','o','u'}

print(vowels.issubset(Set))