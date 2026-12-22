def calculateBonus(salary):
    if salary < 30000:
        return salary * 0.05
    elif salary <= 70000:
        return salary * 0.10
    else:
        return salary * 0.15
print(calculateBonus(20000))
print(calculateBonus(50000))
print(calculateBonus(90000))