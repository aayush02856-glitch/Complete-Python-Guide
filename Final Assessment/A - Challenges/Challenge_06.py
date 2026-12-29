# Club Membership Report !

'''
Given three clubs' member lists containing duplicates, report members of all three,
members of exactly one, and an alphabetical master list with the count of clubs per member.
'''
'''
NOTE : Your logic and my logic can be different.
       If the code works properly at required Conditions then it is correct.
'''

# Tip : First make logic then focus on presentation

# Suppose the date is 
club1 = ['Ayush','Shray','Mayank','Vansh','Lakshya','Ayush']
club2 = ['Priya','Aparna','Shray','Ayush','Priya','Himanshi']
club3 = ['Mayank','Deepak','Shray','Ayush','Aparna','Harsh']

# Member of All three
def all_three(club1,club2,club3):
    members = club1 & club2 & club3
    print("Members of all three   : ",end =" ")
    for member in members :
        print(member ,end=", ")
    print()
    print("="*80)

# Member of Exactly  one 
def exactly_one(club1,club2,club3):
    members = (club1|club2|club3) - (club1 & club2) - (club2 & club3) - (club3 & club1) - (club1 & club2 & club3)
    print("Members of Exactly one : ",end =" ")
    for member in members :
        print(member ,end=", ")
    print()
    print("="*80)

# Count of Clubs per member
def clubs_count(club1,club2,club3):
    members = (club1|club2|club3)
    print("Count of Clubs per member :")
    print("-"*80)
    print(f"{'Member':<20}{'Club Count'}")
    print("-"*80)
    for member in members :
        count = 0
        for club in [list(club1),list(club2),list(club3)]:
            count = count + club.count(member)
        print(f"{member:<20}{count}")
    

# Main Function
def main(club1,club2,club3):
    all_three(set(club1),set(club2),set(club3))
    exactly_one(set(club1),set(club2),set(club3))
    clubs_count(set(club1),set(club2),set(club3))

main(club1,club2,club3) # Main Function Call