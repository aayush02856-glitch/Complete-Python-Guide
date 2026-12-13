# Convert a number of days into years, weeks and remaining days (take 365 days as a year).

total_days = int(input("Enter the number of days : "))

years = total_days // 365
weeks = (total_days % 365) // 7
days  = (total_days % 365) % 7

print(f"Years : {years}\nWeeks : {weeks}\nDays  : {days}")
