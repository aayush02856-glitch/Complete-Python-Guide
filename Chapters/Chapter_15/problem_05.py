# Convert a positive decimal number to binary without using bin().

# Function
def main():

    num = float(input("Enter a positive decimal number : "))

    num1 = int(num)
    num2 = round(num - num1,2)

    bin1 = ""
    bin2 = ""

    while True:
        if num1 == 1:
            bin1 = bin1 + "1"
            break
        else :
            remainder = num1 % 2
            num1 = num1 // 2
            bin1 = bin1 + str(remainder)

    for n in range(3):
        bin2 = bin2 + str(int(num2*2))
        num2 = (num2*2) - int(num2*2)
    
    binary_num = bin1[::-1] + "." + bin2
    print("Binary Number : ",binary_num)

main()   # Function Call