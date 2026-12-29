# Python Console-Based Student Management System

SUBJECTS = ("Python", "Maths", "Physics", "English", "Electronics")  # Constant Tuple
MAX_MARKS = 100

# Function 
def read_text(prompt):
    """Ask until the user enters non-blank text."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")

# Function
def read_marks(subject):
        """Ask until the user enters a whole number from 0 to 100."""
        while True:
            value = input(f"  {subject}: ").strip()
            if value.isdecimal() and int(value) <= MAX_MARKS:
                return int(value)
            print("  Enter a whole number from 0 to 100.")

# Total Function
def calculate_total(marks):
    return sum(marks.values())

# Percentage Function
def calculate_percentage(total):
    return total / (len(SUBJECTS) * MAX_MARKS) * 100

# Grade Function
def assign_grade(percentage):
    if percentage >= 90:        
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    return "F"

# Add Function 
def add_student(students):
    roll = read_text("Roll number: ").upper()     
    if roll in students:
        print("A student with this roll number already exists.")
        return
    
    name = read_text("Name: ").title()           
    branch = read_text("Branch: ").upper()       

    print("Enter marks out of 100:")
    marks = {}                                  
    for subject in SUBJECTS:                       
        marks[subject] = read_marks(subject)

    total = calculate_total(marks)
    percentage = calculate_percentage(total)
    students[roll] = {
        "name": name,
        "branch": branch,
        "marks": marks,
        "total": total,
        "percentage": percentage,
        "grade": assign_grade(percentage),
    }
    print(f"Record added for {name}.")

# Display Function
def display_all(students):
    if not students:
        print("No records to display.")
        return
    print(f"{'Roll':<8}{'Name':<16}{'Branch':<8}"
          f"{'Total':>7}{'Percent':>9}{'Grade':>7}")
    print("-" * 55)
    for roll, record in students.items():
        print(f"{roll:<8}{record['name']:<16}{record['branch']:<8}"
              f"{record['total']:>7}{record['percentage']:>8.2f}%"
              f"{record['grade']:>7}")

# Search Function     
def search_student(students):
    roll = read_text("Roll number to search: ").upper()
    record = students.get(roll)
    if record is None:
        print("Student not found.")
        return
    
    print(f"\nReport: {record['name']} ({roll}), {record['branch']}")
    for subject, score in record["marks"].items():
        print(f"  {subject:<12}{score:>4}")
    maximum = len(SUBJECTS) * MAX_MARKS
    print(f"  Total: {record['total']}/{maximum}")
    print(f"  Percentage: {record['percentage']:.2f}%")
    print(f"  Grade: {record['grade']}")

# Menu Function
def show_menu():
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add student")
    print("2. Display all records")
    print("3. Search student")
    print("4. Exit")

# Main Function
def main():
    students = {}                                  
    while True:
        show_menu()                
        choice = input("Choose (1-4): ").strip() 
        if choice == "1":
            add_student(students)      
        elif choice == "2":
            display_all(students)          
        elif choice == "3":
            search_student(students)      
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

main() # Main Function call