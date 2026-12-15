# Print the first 12 terms of the Fibonacci series.

a = 0
b = 1

print(a)
print(b)

for number in range(3,13):

    if b >= a :
        a = b + a 
        print(a)
    else :
        b = a + b
        print(b)

# It is a very good question for logic making.
# Try to understand the logic behind the code acc to series.
# Fibonacci Series : 0 1 1 2 3 5 8 13 21 34 55 89 ....