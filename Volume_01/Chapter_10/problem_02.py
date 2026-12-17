# Read five numbers into a list and print their average

List = []
for num in range(5) :
    number = int(input("Enter a number : "))
    List.insert(num,number)

average = sum(List)/5

print(f"Their average : {average:.2f}",)