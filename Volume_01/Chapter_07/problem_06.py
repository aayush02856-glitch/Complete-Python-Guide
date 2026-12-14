# Using the ternary operator, set parity to "even" or "odd".

num = int(input("Enter a number : "))

# Ternary Operator
result = "Even" if (num % 2 == 0) else "Odd"

print(f"It is a {result} number.")