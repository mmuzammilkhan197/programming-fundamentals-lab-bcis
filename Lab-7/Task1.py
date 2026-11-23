balance = 200000
correct_pin = "1234"

print("\n====== WELCOME TO ATM ======\n")

name = input("Enter your name: ")
pin = input("Enter PIN: ")

if correct_pin == pin:
    print(f"Welcome {name}!")
    while True:
        print("\n1. Check Balance")
        print("2. Deposit Amount")
        print("3. Withdraw Amount")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        match choice:
            case "1":
                print(f"Your Current Balance: Rs. {balance}")
            case "2":
                amount = int(input("Enter amount to deposit: "))
                if amount > 0:
                    balance += amount
                    print(f"New Balance: Rs. {balance}")
                else:
                    print("Enter a valid amount!")
            case "3":
                amount = int(input("Enter amount to withdraw: "))
                if amount > 0 and amount <= balance:
                    balance -= amount
                    print(f"New Balance: Rs. {balance}")
                else:
                    print("Invalid amount!")
            case "4":
                print(f"Thank you {name} for visiting this ATM Program!")
                break
            case _:
                print("Invalid choice!")
else:
    print("Invalid PIN!")