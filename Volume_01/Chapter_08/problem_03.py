# Keep reading numbers until the user enters 0, then print their sum.

Sum = 0

while True :
    num = int(input("Enter a number :"))
    if num == 0 :
        break 
    else :
        Sum = Sum + num

print("Sum : ",Sum)


# Important Note :

'''Try each question yourself for at least 10 minutes before checking the solution.
   These tricky questions are crucial for logic buildings and will help you 
   avoid difficulties in future lectures.'''