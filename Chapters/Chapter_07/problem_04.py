# Given three side lengths, decide whether they form a triangle;
# if so, name it equilateral, isosceles or scalene.

s1 = int(input("Length of side 1 : "))  # Side 1
s2 = int(input("Length of side 2 : "))  # Side 2
s3 = int(input("Length of side 3 : "))  # Side 3

# Conditio to check that they are the sides of a traingle
if (s1 + s2) > s3 or (s2 + s3) > s1 or (s1 + s3) > s2 :
    print("They are the sides of a traingle !")

    # Nested condition to check the type of traingle 
    if s1 == s2 == s3 :
        print("They form a equilateral triangle.")
    elif s1 == s2 or s2 == s3 or s3 == s1 :
        print("They form a isosceles triangle.")
    else :
        print("They form a scalene triangle.")

else :
    print("Ther are not the sides of a triangle !")