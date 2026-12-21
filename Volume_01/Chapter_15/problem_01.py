 # Print a hollow square of * with side n.

# Function
def main():
    
    n = int(input("Enter the value of n : "))

    for sides in range(1,n+1):

        if sides == 1 or sides == n:
            for sides in range(1,n+1):
                print("*",end="  ")
        else:
            for sides in range(1,n+1):

                if sides == 1 or sides == n:
                    print("*",end="  ")
                else:
                    print(" ",end="  ")
        print()

main()   # Function Call