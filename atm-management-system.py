import os
import json
from datetime import datetime

class ATM:

    # ====================================== #
    #     Constructor and Data Management
    # ====================================== #

    def __init__(self):
        self.users_file = "users.json"
        self.users = self.load_users()
        self.current_user = None
    
    # -------------------------------------- #

    def load_users(self):
        if os.path.exists(self.users_file):
            with open(self.users_file, "r") as file:
                try:
                    return json.load(file)
                except json.JSONDecodeError:
                    return {}
        return {}

    # -------------------------------------- #

    def save_users(self):
        with open(self.users_file, "w") as file:
            json.dump(self.users, file, indent=4, ensure_ascii=False)

    # -------------------------------------- #

    def add_history(self, message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        message = f"[{timestamp}] | {message}"
        self.users[self.current_user]["history"].append(message)
        self.save_users()


    # ====================================== #
    #           User Authentication
    # ====================================== #

    def create_account(self):
        name = input("Enter your full name: ").strip()
        if not name:
            print("\nName cannot be empty.\n")
            return
        
        username = input("Create username: ").strip().lower()
        if not username:
            print("\nUsername cannot be empty.\n")
            return
    
        if username in self.users:
            print("\nUsername already exists.\n")
            return

        pin = input("Create 4 digit PIN: ")
        if not (pin.isdigit() and len(pin) == 4):
            print("\nPIN must be exactly 4 digits.\n")
            return
        
        confirm_pin = input("Confirm PIN: ")
        
        if pin != confirm_pin:
            print("\nPIN does not match.\n")
            return

        self.users[username] = {"name": name,
                                "pin": pin,
                                "balance": 1000,
                                "history": [],
                                "attempts": 0,
                                "locked": False
                                }
        self.save_users()
        print("\nAccount created successfully!")
        print("INITIAL BALANCE: 1000\n")

    # -------------------------------------- #

    def login(self):
        username = input("Enter username: ").strip().lower()

        if username not in self.users:
            print("\nAccount does not exist.\n")
            return False
        
        user = self.users[username]

        if user["locked"]:
            print("\nAccount is locked. Contact admin.\n")
            return False

        for _ in range(3):
            pin = input("Enter PIN: ").strip()

            if pin == user["pin"]:
                user["attempts"] = 0
                self.current_user = username
                self.save_users()
                print(f"\nWelcome {user['name']}!\n")
                return True
            else:
                user["attempts"] += 1
                print(f"Wrong PIN. Attempts left: {3-user['attempts']}")

                if user["attempts"] >= 3:
                    user["locked"] = True
                    self.save_users()
                    print("\nAccount locked!\n")
                    return False
                
        self.save_users()
        return False
    
    # -------------------------------------- #
    
    def logout(self):
        self.current_user = None
        print("\nLogged out successfully.\n")

    # -------------------------------------- #

    def change_pin(self):
        user = self.users[self.current_user]
        current_pin = input("Enter current PIN: ").strip()

        if current_pin != user["pin"]:
            print("\nIncorrect current PIN.\n")
            return

        new_pin = input("Enter new 4-digit PIN: ").strip()

        if not (new_pin.isdigit() and len(new_pin) == 4):
            print("\nPIN must be exactly 4 digits.\n")
            return

        confirm_pin = input("Confirm new PIN: ").strip()

        if new_pin != confirm_pin:
            print("\nPINs do not match.\n")
            return
        
        if new_pin == current_pin:
            print("\nNew PIN cannot be the same as the old PIN.\n")
            return

        user["pin"] = new_pin
        self.save_users()
        print("\nPIN changed successfully.\n")


    # ====================================== #
    #           Banking Operations
    # ====================================== #

    def check_balance(self):
        balance = self.users[self.current_user]["balance"]
        print("\n--------- BALANCE ---------")
        print(f"Current Balance: {balance}")
        print("---------------------------\n")

   # -------------------------------------- #

    def deposit(self):
        try:
            amount = int(input("Enter deposit amount: "))
        except ValueError:
            print("\nInvalid input. Please enter a valid number.\n")
            return

        if amount <= 0:
            print("\nAmount must be positive.\n")
            return

        user = self.users[self.current_user]
        user["balance"] += amount
        self.add_history(f"DEPOSITED: {amount} | UPDATED BALANCE: {user['balance']}")
        print("\nDEPOSIT SUCCESSFUL")
        print(f"UPDATED BALANCE: {user['balance']}\n")

   # -------------------------------------- #

    def withdraw(self):
        try:
            amount = int(input("Enter withdraw amount: "))
        except ValueError:
            print("\nInvalid input. Please enter a valid number.\n")
            return

        user = self.users[self.current_user]

        if amount <= 0:
            print("\nAmount must be positive.\n")

        elif amount > user["balance"]:
            print("\nInsufficient balance.\n")

        else:
            user["balance"] -= amount
            self.add_history(f"WITHDRAWN: {amount} | UPDATED BALANCE: {user['balance']}")
            print("\nWITHDRAWAL SUCCESSFUL")
            print(f"UPDATED BALANCE: {user['balance']}\n")

    # -------------------------------------- # 
    
    def show_history(self):
        history = self.users[self.current_user]["history"]
        if history:
            print("\n-------- TRANSACTION HISTORY --------\n")
            for transaction in history:
                print(transaction)
            print("\n-------------------------------------")
        else:
            print("\nNo transactions found.\n")

                 
    # ====================================== #
    #      Administrator Authentication
    # ====================================== #

    def admin_login(self):
        username = input("Enter admin username: ").strip()
        password = input("Enter admin password: ").strip()

        if username == "admin" and password == "admin123":
            print("\nAdmin login successful.\n")
            return True

        else:
            print("\nInvalid admin credentials.\n")
            return False

    
    # ====================================== #
    #         Administrator Functions
    # ====================================== #
 
    def view_all_users(self):
        if not self.users:
            print("\nNo users registered.\n")
            return
        print("\n========== REGISTERED USERS ==========\n")
        for username in self.users:
            print(username)
        print("\n======================================\n")

    # -------------------------------------- # 

    def view_user_details(self):
        username = input("Enter username: ").strip()

        if username not in self.users:
            print("\nUser not found.\n")
            return

        user = self.users[username]

        print("\n========== USER DETAILS ==========")
        print(f"Name     : {user['name']}")
        print(f"Username : {username}")
        print(f"Balance  : {user['balance']}")
        print(f"Locked   : {user['locked']}")
        print(f"Attempts : {user['attempts']}")
        print(f"Transactions : {len(user['history'])}")
        print("==================================\n")

    # -------------------------------------- #         

    def unlock_account(self):
        username = input("Enter username to unlock: ").strip()

        if username not in self.users:
            print("\nUser not found.\n")
            return

        self.users[username]["locked"] = False
        self.users[username]["attempts"] = 0
        self.save_users()
        print("\nAccount unlocked successfully.\n")

    # -------------------------------------- # 

    def reset_user_account(self):
        username = input("Enter username: ").strip()

        if username not in self.users:
            print("\nUser not found.\n")
            return

        self.users[username]["balance"] = 1000
        self.users[username]["history"] = []
        self.save_users()
        print("\nAccount reset successfully.\n")

    # -------------------------------------- # 

    def delete_user(self):
        username = input("Enter username to delete: ").strip()

        if username not in self.users:
            print("\nUser not found.\n")
            return

        confirm = input(f"Delete account '{username}' ? (y/n): ").lower()

        if confirm == "y":
            del self.users[username]
            self.save_users()
            print("\nUser deleted successfully.\n")

        else:
            print("\nDeletion cancelled.\n")


    # ====================================== #
    #                 Menus
    # ====================================== #

    def admin_menu(self):
        while True:
            print("\n===========================")
            print("        ADMIN PANEL")
            print("===========================")
            print("1. View All Users")
            print("2. View User Details")
            print("3. Unlock Account")
            print("4. Reset User Account")
            print("5. Delete User")
            print("6. Logout")
            print("===========================")

            try:
                choice = int(input("Enter your choice (1-6): "))
            except ValueError:
                print("\nInvalid choice.\n")
                continue

            if choice == 1:
                self.view_all_users()

            elif choice == 2:
                self.view_user_details()

            elif choice == 3:
                self.unlock_account()

            elif choice == 4:
                self.reset_user_account()

            elif choice == 5:
                self.delete_user()

            elif choice == 6:
                print("\nAdmin logged out.\n")
                break

            else:
                print("\nInvalid option.\n")

    # -------------------------------------- # 

    def atm_menu(self):
        while True:
            print("\n=========================")
            print(f" Welcome {self.users[self.current_user]['name']}")
            print("=========================")
            print("1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Transaction History")
            print("5. Change PIN")
            print("6. Logout")
            print("=========================")

            try:
                choice = int(input("Enter your choice (1-6): "))
            except ValueError:
                print("\nInvalid choice.\n")
                continue

            if choice == 1:
                self.check_balance()

            elif choice == 2:
                self.deposit()

            elif choice == 3:
                self.withdraw()

            elif choice == 4:
                self.show_history()

            elif choice == 5:
                self.change_pin()

            elif choice == 6:
                self.logout()
                break

            else:
                print("\nInvalid option.\n")

    # -------------------------------------- # 

    def run(self):
        while True:
            print("\n=========================")
            print("       ATM SYSTEM")
            print("=========================")
            print("1. Login")
            print("2. Create Account")
            print("3. Admin Login")
            print("4. Exit")
            print("=========================")

            try:
                choice = int(input("Enter your choice (1-4): "))
            except ValueError:
                print("\nInvalid choice.\n")
                continue

            if choice == 1:
                if self.login():
                    self.atm_menu()

            elif choice == 2:
                self.create_account()

            elif choice == 3:
                if self.admin_login():
                    self.admin_menu()

            elif choice == 4:
                print("\nThank you for using the ATM System!\n")
                break

            else:
                print("\nInvalid option.\n")


# ====================================== #
#          Program Entry Point
# ====================================== #

if __name__ == "__main__":
    atm = ATM()
    atm.run()