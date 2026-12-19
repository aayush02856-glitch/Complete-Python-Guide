# Safely remove an item that may or may not exist, without causing an error.

# Suppose the data is :
student = {"ayush","shray","harsh","mayank","deepak","vansh"}

Input = input("Item : ").strip().lower()

student.discard(Input)
print(student)