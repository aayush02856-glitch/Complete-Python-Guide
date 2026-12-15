# Count how many digits an integer has using a while loop, without converting it to a string.

num = int(input("Enter a number : "))
digit = 0

while num != 0 :
    num  //= 10
    digit += 1

print("The number of digits : ",digit)