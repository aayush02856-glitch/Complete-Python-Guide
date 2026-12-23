# Compress "aaabccd" into "a3b1c2d1" by counting consecutive characters.

# Given Data :
word = "aaabccd"

a = word.count('a')
b = word.count('b')
c = word.count('c')
d = word.count('d')

print(f"Result : a{a}b{b}c{c}d{d}")