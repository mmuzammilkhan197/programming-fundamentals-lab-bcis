def calculateCommission(salesAmount):
    if salesAmount < 1000:
        return salesAmount * 0.05
    elif salesAmount <= 5000:
        return salesAmount * 0.10
    else:
        return salesAmount * 0.15
print(calculateCommission(800))
print(calculateCommission(3000))
print(calculateCommission(6000))