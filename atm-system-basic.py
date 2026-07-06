#Simple ATM System
#Features :
# - Check Balance
# - Deposit Money
# - Withdraw Money
# - Input Validation

balance = 1000
while True:
    print("------------ ATM SYSTEM ------------")
    print("Choose an option from the following ")
    print("1. Check balance")
    print("2. Deposit money")
    print("3. Withdraw money")
    print("4. Exit \n")

    try:
        choice = int(input("Enter your choice(1-4): "))
    except ValueError:
        print("Please enter a valid number.\n")
        continue

    if choice == 1:
        print(f"YOUR CURRENT BALANCE IS: {balance} \n")

    elif choice == 2:

        try:
            deposit = int(input("Enter amount to deposit: "))
        except ValueError:
            print("Please enter a valid amount.\n")
            continue

        if deposit > 0:
            balance += deposit
            print(f"YOUR BALANCE AFTER DEPOSIT: {balance}  \n")
        else:
            print("Deposit amount must be positive.\n")

    elif choice == 3:
        try:
            withdraw = int(input("Enter amount to withdraw: "))
        except ValueError:
            print("Please enter a valid amount.\n")
            continue

        if withdraw > 0:
            if withdraw <= balance:
                balance -= withdraw
                print(f"YOUR BALANCE AFTER WITHDRAWAL IS: {balance} \n")
            else:
                print("NOT ENOUGH BALANCE \n")
        else:
            print("Withdraw amount must be positive.\n")

    elif choice == 4:
        print("--THANK YOU FOR USING THE ATM SYSTEM -- \n")
        break

    else:
        print("Please enter a valid option.\n")

