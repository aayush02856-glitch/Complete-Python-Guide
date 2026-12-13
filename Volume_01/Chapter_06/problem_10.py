# A student passes with at least 33 marks in theory and practical, or an overall total of at least 80. 
# Write the expression.

theory_marks    = int(input("Marks in Theory    : "))
practical_marks = int(input("Marks in practical : "))

overall = (theory_marks + practical_marks)/2

logic = (theory_marks >= 33 and practical_marks >= 33) or (overall >= 80)

print("Did the student pass the exam : ",logic)