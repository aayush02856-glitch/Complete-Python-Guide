# Write stats(numbers) that returns the total, average and largest value; handle an empty list.

# Function
def stats(numbers):
    if numbers == []:
        print("It is an empty list,")
    else :
        total   = sum(numbers)
        average = total/len(numbers)
        largest = max(numbers)
        print(f"Total   : {total}\nAverage : {average}\nLargest = {largest}")

# Suppose the data is :
numbers1 = [23,12,45,23,56,78,12,78,23,12]   # Normal List 
numbers2 = []                                # Empty List

stats(numbers1)   # Function Call   
stats(numbers2)   # Function Call