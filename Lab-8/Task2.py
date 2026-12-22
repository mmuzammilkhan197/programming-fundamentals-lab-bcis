def isEligibleForFreeShipping(totalAmount):
    if totalAmount >= 500:
        return True
    else:
        return False
print(isEligibleForFreeShipping(600))
print(isEligibleForFreeShipping(300))