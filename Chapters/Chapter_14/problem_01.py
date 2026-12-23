# Write is_prime(n) and use it in a loop to print all primes below 50.

# Function 
def is_prime(num):
    count = 0
    for number in range(1, num+1):
        if num % number == 0 :
            count += 1
    if count == 2 :
        print(num)

for n in range(50):
    is_prime(n) # Function Call