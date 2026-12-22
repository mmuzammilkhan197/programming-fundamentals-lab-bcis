def calculateBill(units):
    if units <= 100:
        return units * 5
    elif units <= 200:
        return 100 * 5 + (units - 100) * 7
    else:
        return 100 * 5 + 100 * 7 + (units - 200) * 10
print(calculateBill(80))    # 400
print(calculateBill(150))   # 850
print(calculateBill(250))   # 1700