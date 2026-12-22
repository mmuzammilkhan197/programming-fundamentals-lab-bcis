def ticketPrice(age):
    price = 500

    if age < 12:
        return price * 0.5
    elif age >= 60:
        return price * 0.7
    else:
        return price
print(ticketPrice(8))
print(ticketPrice(65))
print(ticketPrice(30))