# Write a function that returns the grade for given marks, then apply it to a list of marks.

# Function
def grade(m):
    if 100 >= m > 90 :
        return 'A' 
    elif 90 >= m > 75 :
        return 'B'
    elif 75 >= m > 60 :
        return 'C'
    elif 60 >= m > 45 :
        return 'D'
    elif 45 >= m > 30 :
        return 'E'
    else :
        return 'F'

# Suppose the data is : 
marks1 = 65                # Simple marks
marks2 = [23,45,22,78,55]  # List of marks

grade1 = grade(marks1)
print("Grade 1 : ",grade1)       # Function Call

avg = sum(marks2)/len(marks2)
grade2 = grade(avg)
print("Grade 2 : ",grade2)       # Function Call