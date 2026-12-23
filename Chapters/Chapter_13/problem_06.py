# Remove every entry whose value is below 33

# Suppose the data is :
students = {
    1 : {"name": "Rahul"   , "marks": 27},
    2 : {"name": "Aman"    , "marks": 74},
    3 : {"name": "Priya"   , "marks": 36},
    4 : {"name": "Rohit"   , "marks": 95},
    5 : {"name": "Neha"    , "marks": 18},
    6 : {"name": "Arjun"   , "marks": 27},
    7 : {"name": "Sneha"   , "marks": 26},
    8 : {"name": "Vikash"  , "marks": 47},
    9 : {"name": "Varsha"  , "marks": 41},
    10: {"name": "Akash"   , "marks": 92},
    11: {"name": "Tanya"   , "marks": 27},
    12: {"name": "Gaurav"  , "marks": 38},
    13: {"name": "Shreya"  , "marks": 78},
    14: {"name": "Rishabh" , "marks": 83},
    15: {"name": "Payal"   , "marks": 43},
    16: {"name": "Sumit"   , "marks": 54},
    17: {"name": "Tanvi"   , "marks": 82},
    18: {"name": "Pranav"  , "marks": 10},
    19: {"name": "Sakshi"  , "marks": 26},
    20: {"name": "Abhay"   , "marks": 77},
    21: {"name": "Ritika"  , "marks": 34},
    22: {"name": "Varsha"  , "marks": 12},
    23: {"name": "Ankit"   , "marks": 56},
    24: {"name": "Mansi"   , "marks": 33},
    25: {"name": "Shivam"  , "marks": 23},
}

Roll_no = []

for roll_no in students : 
    if students[roll_no]["marks"] < 33 :
        Roll_no.append(roll_no)

for element in Roll_no:
    del students[element]

# It is just for organizing the data :
print(f"{'Roll No':<10}{'Name':<12}{'Marks'}")
for roll_no in students : 
    print(f"{roll_no:<10}{students[roll_no]["name"]:<12}{students[roll_no]["marks"]}")