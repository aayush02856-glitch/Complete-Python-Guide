# Given a list of (name, marks) tuples, print the name with the highest marks.

# Suppose the data is :
students = [("Harry",78),("Hermione",89),("Ron",65)]

highest = 0
student = ""
for name , marks in students:
    if marks > highest :
        highest = marks 
        student = name 

print("Name    : ",student)
print("Marks   : ",highest)