# Print all prime numbers between 10 and 60.

print("Here is tha all prime number between 10 and 60")

# Logic :
for num in range(10,60):
    count = 0
    for number in range(1,num+1):
        if num % number == 0 :
            count += 1
    if count == 2 :
        print(num)

'''The logic is a bit challenging,
   but try to understand it by studying the code yourself.'''