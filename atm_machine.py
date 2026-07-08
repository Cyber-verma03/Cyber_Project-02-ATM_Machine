import hashlib

# Store the hashed PIN (1234)
stored_pin = hashlib.sha256("1234".encode()).hexdigest()

balance = 10000

def atm_machine():
    global balance

    pin = input("Enter Your PIN: ")

    # Hash the entered PIN
    entered_pin = hashlib.sha256(pin.encode()).hexdigest()

    # Compare hashes
    if entered_pin == stored_pin:
        print("\n Login Successful!")
    else:
        print("\n Incorrect PIN")
        return

    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Withdraw")
        print("3. Deposit")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print(f"Current Balance: ₹{balance}")

        elif choice == "2":
            amount = int(input("Enter withdrawal amount: ₹"))

            if amount <= 0:
                print("Invalid amount.")

            elif amount > balance:
                print("Insufficient Balance.")

            else:
                balance -= amount
                print("Withdrawal Successful.")
                print(f"Remaining Balance: ₹{balance}")

        elif choice == "3":
            amount = int(input("Enter deposit amount: ₹"))

            if amount <= 0:
                print("Invalid amount.")

            else:
                balance += amount
                print("Deposit Successful.")
                print(f"Updated Balance: ₹{balance}")

        elif choice == "4":
            print("Thank you for using our ATM.")
            break

        else:
            print("Invalid Choice.")
