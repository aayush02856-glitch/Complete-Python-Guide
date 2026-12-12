# Read a student's marks in three subjects and show the average with one decimal place.

sub1 = int(input("Enter the marks of subject 1 : "))
sub2 = int(input("Enter the marks of subject 2 : "))
sub3 = int(input("Enter the marks of subject 3 : "))

average = (sub1+sub2+sub3)/3

print("Average : ",round(average,1))
