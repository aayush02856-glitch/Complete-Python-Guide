# Print Floyd's triangle (consecutive numbers arranged in rows of 1, 2, 3, ...) with five rows.

# Function 
def main():

    rows = 5
    elements = int(rows*(rows+1)/2)

    num  = 1

    for row in range(1,rows+1):
        count = 1

        for number in range(num,elements+1):

            if count <= row:

                if number > 9 :
                    print(number,end="  ")
                else :
                    print(number,end="   ")
                
                num   += 1
                count += 1
        print()

main()   # Function Call