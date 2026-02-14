accounts = {}

def create_account():
    acc_no = input("Enter Account Number: ")
    if acc_no in accounts:
        print("Account already exists!")
        return
    name = input("Enter Name: ")
    pin = input("Set 4-digit PIN: ")
    accounts[acc_no] = {
        "name": name,
        "pin": pin,
        "balance": 0,
        "transactions": []
    }
    print("Account created successfully!")

def login():
    acc_no = input("Enter Account Number: ")
    pin = input("Enter PIN: ")
    if acc_no in accounts and accounts[acc_no]["pin"] == pin:
        print(f"Welcome {accounts[acc_no]['name']}!")
        user_menu(acc_no)
    else:
        print("Invalid Account or PIN!")

def deposit(acc_no):
    amount = int(input("Enter deposit amount: "))
    accounts[acc_no]["balance"] += amount
    accounts[acc_no]["transactions"].append(f"Deposited ₹{amount}")
    print("Amount deposited successfully.")

def withdraw(acc_no):
    amount = int(input("Enter withdrawal amount: "))
    if amount <= accounts[acc_no]["balance"]:
        accounts[acc_no]["balance"] -= amount
        accounts[acc_no]["transactions"].append(f"Withdrawn ₹{amount}")
        print("Please collect your cash.")
    else:
        print("Insufficient balance!")

def check_balance(acc_no):
    print("Current Balance: ₹", accounts[acc_no]["balance"])

def transaction_history(acc_no):
    print("Transaction History:")
    for t in accounts[acc_no]["transactions"]:
        print("-", t)

def delete_account(acc_no):
    del accounts[acc_no]
    print("Account deleted successfully.")

def user_menu(acc_no):
    while True:
        print("""
1. Deposit
2. withdraw
3. Check Balance
4. Transaction History
5. Delete Account
6. Logout
        """)
        choice = input("Enter choice: ")
        if choice == "1":
            deposit(acc_no)
        elif choice == "2":
            withdraw(acc_no)
        elif choice == "3":
            check_balance(acc_no)
        elif choice == "4":
            transaction_history(acc_no)
        elif choice == "5":
            delete_account(acc_no)
            break
        elif choice == "6":
            break
        else:
            print("Invalid choice!")

def main():
    while True:
        print("""
--- MINI ATM ---
1. Create Account
2. Login
3. Exit
        """)
        choice = input("Enter choice: ")
        if choice == "1":
            create_account()
        elif choice == "2":
            login()
        elif choice == "3":
            print("Thank you for using ATM.")
            break
        else:
            print("Invalid option!")

main()
