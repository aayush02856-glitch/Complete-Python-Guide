# Add the numbers from 1 to 50, skipping multiples of 3 with continue.

Sum = 0
for number in range(1,51):

    if number % 3 == 0 :
        continue
    else :
        Sum = Sum + number

print("Sum : ",Sum)