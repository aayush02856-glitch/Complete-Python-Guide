# Create a phone book and look up a name, showing a friendly message if it is absent.

# Suppose the data is :
phone_book = {
    1 : {"name": "Rahul"   , "m_no": 9876543210},
    2 : {"name": "Aman"    , "m_no": 9876543211},
    3 : {"name": "Priya"   , "m_no": 9876543212},
    4 : {"name": "Rohit"   , "m_no": 9876543213},
    5 : {"name": "Neha"    , "m_no": 9876543214},
    6 : {"name": "Arjun"   , "m_no": 9876543215},
    7 : {"name": "Sneha"   , "m_no": 9876543216},
    8 : {"name": "Vikash"  , "m_no": 9876543217},
    9 : {"name": "Anjali"  , "m_no": 9876543218},
    10: {"name": "Karan"   , "m_no": 9876543219},
    11: {"name": "Pooja"   , "m_no": 9876543220},
    12: {"name": "Aditya"  , "m_no": 9876543221},
    13: {"name": "Simran"  , "m_no": 9876543222},
    14: {"name": "Varun"   , "m_no": 9876543223},
    15: {"name": "Kavya"   , "m_no": 9876543224},
    16: {"name": "Nikhil"  , "m_no": 9876543225},
    17: {"name": "Riya"    , "m_no": 9876543226},
    18: {"name": "Sahil"   , "m_no": 9876543227},
    19: {"name": "Isha"    , "m_no": 9876543228},
    20: {"name": "Manish"  , "m_no": 9876543229},
    21: {"name": "Deepak"  , "m_no": 9876543230},
    22: {"name": "Meena"   , "m_no": 9876543231},
    23: {"name": "Harsh"   , "m_no": 9876543232},
    24: {"name": "Ayesha"  , "m_no": 9876543233},
    25: {"name": "Mohit"   , "m_no": 9876543234},
    26: {"name": "Divya"   , "m_no": 9876543235},
    27: {"name": "Yash"    , "m_no": 9876543236},
    28: {"name": "Komal"   , "m_no": 9876543237},
    29: {"name": "Abhishek", "m_no": 9876543238},
    30: {"name": "Nisha"   , "m_no": 9876543239},
    31: {"name": "Ravi"    , "m_no": 9876543240},
    32: {"name": "Muskan"  , "m_no": 9876543241},
    33: {"name": "Varsha"  , "m_no": 9876543242},
    34: {"name": "Akash"   , "m_no": 9876543243},
    35: {"name": "Tanya"   , "m_no": 9876543244},
    36: {"name": "Gaurav"  , "m_no": 9876543245},
    37: {"name": "Shreya"  , "m_no": 9876543246},
    38: {"name": "Rishabh" , "m_no": 9876543247},
    39: {"name": "Payal"   , "m_no": 9876543248},
    40: {"name": "Sumit"   , "m_no": 9876543249},
    41: {"name": "Tanvi"   , "m_no": 9876543250},
    42: {"name": "Pranav"  , "m_no": 9876543251},
    43: {"name": "Sakshi"  , "m_no": 9876543252},
    44: {"name": "Abhay"   , "m_no": 9876543253},
    45: {"name": "Ritika"  , "m_no": 9876543254},
    46: {"name": "Varsha"  , "m_no": 9876543255},
    47: {"name": "Ankit"   , "m_no": 9876543256},
    48: {"name": "Mansi"   , "m_no": 9876543257},
    49: {"name": "Shivam"  , "m_no": 9876543258},
    50: {"name": "Khushi"  , "m_no": 9876543259}
}

Status = "Not_Done"

Input = input("Enter Name : ")

for roll_no in phone_book :

    if Input == phone_book[roll_no]["name"]:
        print(f"{roll_no:<5}{phone_book[roll_no]["name"]:<12}{phone_book[roll_no]["m_no"]}")
        Status = "Done"

if Status != "Done":
    print(f"There is No Record of {Input} !")