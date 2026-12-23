# For a 3 x 3 nested list, print the sum of each column and of the main diagonal.

# Suppose the data is :
List = [[1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]]

Sum_c = []
Sum_d = 0


for column in range(3):
    Sum = 0
    for row in range(3):

        if column == row :
            Sum_d = Sum_d + List[row][column]

        Sum = Sum + List[row][column]
    Sum_c.append(Sum)

print("Sum of each column       : ",Sum_c)
print("Sum of the main diagonal : ",Sum_d)

# This question is very tricky and hard to make a logic,
# But that type of question is also important.

# If you face any problem in logic so read again the question properly.
# If question for sum of each row , so it is very easy.
# Just use sum() for every row.