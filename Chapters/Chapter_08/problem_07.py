# Use nested loops to print every pair (a, b) with 1 <= a < b <= 5.

for a in range(1,6):

    # Nested loop
    for b in range(1,6):

        if (1 <= a < b <= 5):
            print(f"({a},{b})")