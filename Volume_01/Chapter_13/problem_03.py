# Find the student with the highest marks in a name-to-marks dictionary.

# Suppose the data is :
students = {
    1 : {"name": "Rahul"   , "marks": 87},
    2 : {"name": "Aman"    , "marks": 84},
    3 : {"name": "Priya"   , "marks": 76},
    4 : {"name": "Rohit"   , "marks": 65},
    5 : {"name": "Neha"    , "marks": 98},
    6 : {"name": "Arjun"   , "marks": 87},
    7 : {"name": "Sneha"   , "marks": 76},
    8 : {"name": "Vikash"  , "marks": 97},
    9 : {"name": "Varsha"  , "marks": 91},
    10: {"name": "Akash"   , "marks": 92},
    11: {"name": "Tanya"   , "marks": 27},
    12: {"name": "Gaurav"  , "marks": 88},
    13: {"name": "Shreya"  , "marks": 98},
    14: {"name": "Rishabh" , "marks": 86},
    15: {"name": "Payal"   , "marks": 80},
    16: {"name": "Sumit"   , "marks": 94},
    17: {"name": "Tanvi"   , "marks": 92},
    18: {"name": "Pranav"  , "marks": 90},
    19: {"name": "Sakshi"  , "marks": 96},
    20: {"name": "Abhay"   , "marks": 67},
    21: {"name": "Ritika"  , "marks": 83},
    22: {"name": "Varsha"  , "marks": 80},
    23: {"name": "Ankit"   , "marks": 85},
    24: {"name": "Mansi"   , "marks": 98},
    25: {"name": "Shivam"  , "marks": 80},
}

max_marks = 0

for roll_no in students :
    if students[roll_no]["marks"] >= max_marks :
        max_marks = students[roll_no]["marks"]

for roll_no in students :
    if max_marks == students[roll_no]["marks"] :
        print(f"{roll_no:<5}{students[roll_no]["name"]:<12}{students[roll_no]["marks"]}")