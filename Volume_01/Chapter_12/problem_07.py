# Read numbers until the user types done; report immediately when a number is repeated.

Set = set()

while True :
    Input = input("Enter a number : ").strip().lower()
    if Input == "done":
        break
    else :
        if Input in Set :
            print(f"{Input} is repeated ! ")
        else : 
            Set.add(Input)

print(Set)