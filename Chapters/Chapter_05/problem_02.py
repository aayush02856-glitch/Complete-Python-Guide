# Convert the float 98.76 to an integer and to the nearest whole number with round(). Compare the results.

num = 98.76

integer = int(num)          # -> 98
whole_num = round(num)      # -> 99

print(integer == whole_num) # -> False

# Because 98 does not equal to 99