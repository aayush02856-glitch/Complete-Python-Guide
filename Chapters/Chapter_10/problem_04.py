# Remove duplicates from a list while keeping the original order.

List = [1,3,2,5,4,1,2,8,3,2,7,9,7,9,6,5,3,2,4,3,1,7,5,10]
List.reverse()

for time in List :
    for num in List :
        if List.count(num) > 1:
            List.remove(num)
        else :
            pass

List.reverse()
print(List)

# It is very good question to develop Logic building skill
# So please Try to understand logic behind this code.