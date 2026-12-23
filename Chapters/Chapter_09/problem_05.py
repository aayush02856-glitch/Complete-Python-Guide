# Convert "hello world" to "Hello World" without using title().

word = "hello world"

component = word.split(" ")

first  = component[0].capitalize()
second = component[1].capitalize()

print(first,second,sep=" ")

# We can use title() but question tells without title()

# print(word.title())