# Count how many names in a list start with a vowel.

# Suppose the list is :
List = ["Ayush","Shray","Harsh","Mayank","Vansh","Deepak","Lakshya",
        "Aparna","Himanshi","Vanshika","Riddhima","Sneh","Om","Divanshu",
        "Kunal","Khushi","Vanika","Vrinda","Deepansh","Aarvi","Arya"]

count = 0
for name in List :
    if name[0].lower() in ["a","e","i","o","u"] :
        count += 1

print(f"{count} names in the list start with a vowel.")