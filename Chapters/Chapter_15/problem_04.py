# Find the greatest common divisor of two numbers using repeated remainders.

# Fubction
def divisor(num):

    List = []

    while True :

        if num == 1 :
            break

        else :
            for n in range(2,num+1):
                if num % n == 0 :
                    num = int(num / n)
                    List.append(n)
                    break
    return List

num1 = int(input("Enter a number : "))
num2 = int(input("Enter a number : "))

divisor1 = divisor(num1)   # Function Call
divisor2 = divisor(num2)   # Function Call

common_divisor = 1

for element in divisor1:
    if element in divisor2:
        common_divisor *= element
        divisor2.remove(element)

print("Greates Common Divisor : ",common_divisor)