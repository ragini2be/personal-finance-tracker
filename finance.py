import json

FILE = "data.json"

def load_data():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return {"income": [], "expenses": []}

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_income():
    data = load_data()
    amount = float(input("Enter income amount: "))
    source = input("Enter income source: ")

    data["income"].append({
        "amount": amount,
        "source": source
    })

    save_data(data)
    print("✅ Income added")

def add_expense():
    data = load_data()
    amount = float(input("Enter expense amount: "))
    category = input("Enter category: ")

    data["expenses"].append({
        "amount": amount,
        "category": category
    })

    save_data(data)
    print("✅ Expense added")

def view_summary():
    data = load_data()

    total_income = sum(item["amount"] for item in data["income"])
    total_expense = sum(item["amount"] for item in data["expenses"])
    balance = total_income - total_expense

    print("\n📊 Financial Summary")
    print("----------------------")
    print(f"Total Income: ₹{total_income}")
    print(f"Total Expense: ₹{total_expense}")
    print(f"Remaining Balance: ₹{balance}")
