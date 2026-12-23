# Using a menu loop and one function per operation, build a basic calculator that rejects division by zero.

def main():
    while True : # Menu Loop
        Input = input("Enter two numbers with one operator b/w them : ").strip().replace(" ","")

        num1 = 0
        num2 = 0

        if '+' in Input:
            num1,num2 = Input.split('+') 
            result = Sum(int(num1),int(num2))

        if '-' in Input:
            num1,num2 = Input.split('-')
            result = Difference(int(num1),int(num2))

        if '*' in Input:
            num1,num2 = Input.split('*')
            result = Product(int(num1),int(num2))

        if '/' in Input:
            num1,num2 = Input.split('/')
            result = Division(int(num1),int(num2))

        if "done" in Input:
            print("Thank You !")
            break

        print("Result : ",result)

def Sum(a,b):
    return a+b

def Difference(a,b):
    return a-b

def Product(a,b):
    return a*b

def Division(a,b):
    if b == 0 :
        return "Not Defined"
    else :    
        return a/b

print("It is basic Console Calculator !  ( operator : + - * / )  ( For exit : done )")
print("="*77)

main()