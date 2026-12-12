# Convert the string "45.9" into the integer 45

string = "45.9"

print("Integer : ",int(float(string))) # -> 45

# We can't use int(string) -> ValueError