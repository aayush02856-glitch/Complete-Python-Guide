# Matrix Report !

'''
For marks of 4 students in 3 subjects, print a formatted table with row totals, column averages and the topper
in each subject.
'''
'''
NOTE : Your logic and my logic can be different.
       If the code works properly at required Conditions then it is correct.
'''

# Tip : First make logic then focus on presentation

students = {}

for student in range(4):
    student = input("Name of the student : ")
    print('-'*56)

    subject_marks = []

    for subject in ["Subject_1","Subject_2","Subject_3"]:
       marks = int(input(f"Marks of {subject} out of 100 : "))
       subject_marks.append(marks)

    subject_marks.append(sum(subject_marks))
    students[student] = subject_marks

    print('-'*56)

print(f"{'Student':<15}{'Subject 1':<12}{'Subject 2':<12}{'Subject 3':<12}{'Total'}")
print('-'*56)

s1 = []
s2 = []
s3 = []
total_s = []

for student in students:
    subject_1 = students[student][0]
    subject_2 = students[student][1]
    subject_3 = students[student][2]
    total     = students[student][3]
    
    print(f"{student:<15}{subject_1:<12}{subject_2:<12}{subject_3:<12}{total}")

    s1.append(subject_1)
    s2.append(subject_2)
    s3.append(subject_3)
    total_s.append(total)

print('-'*56)
print(f"{'Column':<15}{sum(s1)/4:<12.2f}{sum(s2)/4:<12.2f}{sum(s3)/4:<12.2f}{sum(total_s)/4:<12.2f}")
print(f"{'Average':<15}")

max_s1 = max(s1)
max_s2 = max(s2)
max_s3 = max(s3)
max_total = max(total_s)

for student in students:
    if max_s1 == students[student][0]:
       topper_s1 = student
    if max_s2 == students[student][1]:
       topper_s2 = student
    if max_s3 == students[student][2]:
       topper_s3 = student
    if max_total == students[student][3]:
       topper = student

print('-'*56)
print(f"{'Subject':<15}{topper_s1:<12}{topper_s2:<12}{topper_s3:<12}{topper:<12}")
print(f"{'Topper':<15}{max_s1:<12}{max_s2:<12}{max_s3:<12}{max_total:<12}")
print('-'*56)