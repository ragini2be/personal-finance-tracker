from finance import *

while True:
    print("\n====== PERSONAL FINANCE TRACKER ======")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Summary")
    print("4. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        add_income()
    elif choice == "2":
        add_expense()
    elif choice == "3":
        view_summary()
    elif choice == "4":
        print("Exiting program...")
        break
    else:
        print("Invalid choice")
