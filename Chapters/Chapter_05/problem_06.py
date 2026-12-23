# Predict, then verify, bool() of: 0.0, "0", " ", -1, "".

# lets predict True for all and Try False after this 
predict1 = True
predict2 = True
predict3 = True
predict4 = True

result1 = bool(0.0)
result2 = bool("0")
result3 = bool(-1)
result4 = bool("")

print(predict1 == result1)
print(predict2 == result2)
print(predict3 == result3)
print(predict4 == result4)

# Try every predict that you can and see changes.