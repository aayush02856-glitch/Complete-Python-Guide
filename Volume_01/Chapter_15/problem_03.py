# Check whether a number is a perfect number (equal to the sum of its proper divisors).

# Function
def main():

    num = int(input("Enter a number : "))

    Sum = 0 

    for n in range(1,num):

        if num % n == 0 :
            Sum = Sum + n

    if num == Sum :
        print("It is a Prefect Number !")
    else :
        print("It is not a Perfect Number !")

main()   # Function Call