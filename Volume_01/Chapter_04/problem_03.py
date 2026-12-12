# Read the length and breadth of a room (decimals allowed) and print its area to two decimals.

length  = int(input("Length  : "))
breadth = int(input("Breadth : "))

area = length * breadth

print("Area : {:.2f}".format(area))

# Also we can use this :
# print(f"Area : {area:.2f}")