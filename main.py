# ----------------------------------------------------------
# BUDGETLY - SIMPLE EXPENSE MANAGER FOR STUDENTS
# ----------------------------------------------------------
# This program helps students:
# 1. Set a monthly budget
# 2. Add and view expenses
# 3. Filter by category
# 4. Check money left
# 5. Compare this month with last month
# 6. Find most spent category
# 7. Find most savings category
#
# This version uses LOOPS instead of long elif chains,
# making the menu cleaner and easier to understand.
# ----------------------------------------------------------

this_month = []     
last_month = []     
monthly_budget = 0  


# ----------------------------------------------------------
# 1. Set monthly budget
# ----------------------------------------------------------
def set_budget():
    global monthly_budget
    monthly_budget = float(input("Enter your monthly budget (₹): "))
    print("✔ Monthly budget set successfully!")


# ----------------------------------------------------------
# 2. Add an expense
# ----------------------------------------------------------
def add_expense():
    print("\n-- Add Expense --")
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: ₹"))
    category = input("Enter category: ")

    expense = {"name": name, "amount": amount, "category": category}
    this_month.append(expense)

    print("✔ Expense added successfully!")


# ----------------------------------------------------------
# 3. View all expenses
# ----------------------------------------------------------
def view_expenses():
    if not this_month:
        print("❌ No expenses added yet.")
        return

    print("\n----- This Month's Expenses -----")
    total = 0

    for e in this_month:
        print(f"{e['name']} - ₹{e['amount']} ({e['category']})")
        total += e["amount"]

    print("---------------------------------")
    print(f"Total Spent: ₹{total}")


# ----------------------------------------------------------
# 4. Filter by category
# ----------------------------------------------------------
def filter_by_category():
    cat = input("Enter category to filter: ")
    print(f"\nExpenses under '{cat}':")
    found = False

    for e in this_month:
        if e["category"].lower() == cat.lower():
            print(f"{e['name']} - ₹{e['amount']}")
            found = True

    if not found:
        print("❌ No expenses found in this category.")


# ----------------------------------------------------------
# 5. Money left this month
# ----------------------------------------------------------
def money_left():
    if monthly_budget == 0:
        print("❌ Please set a monthly budget first.")
        return

    total_spent = sum(e["amount"] for e in this_month)
    left = monthly_budget - total_spent

    print("\n----- Budget Summary -----")
    print(f"Monthly Budget: ₹{monthly_budget}")
    print(f"Total Spent:   ₹{total_spent}")
    print(f"Money Left:    ₹{left}")


# ----------------------------------------------------------
# 6. Enter last month's expenses
# ----------------------------------------------------------
def load_last_month_data():
    print("\n-- Enter Last Month's Expenses --")
    print("Type 'done' to finish.\n")

    while True:
        name = input("Expense name: ")
        if name.lower() == "done":
            break

        amount = float(input("Amount: ₹"))
        category = input("Category: ")

        last_month.append({"name": name, "amount": amount, "category": category})

    print("✔ Last month's data added successfully!")


# ----------------------------------------------------------
# 7. Compare spending with last month
# ----------------------------------------------------------
def compare_with_last_month():
    if not last_month:
        print("❌ No last month data found. Add it first.")
        return

    this_total = sum(e["amount"] for e in this_month)
    last_total = sum(e["amount"] for e in last_month)

    print("\n----- Spending Comparison -----")
    print(f"This Month: ₹{this_total}")
    print(f"Last Month: ₹{last_total}")

    if this_total > last_total:
        print("⚠ You spent MORE than last month.")
    elif this_total < last_total:
        print("🎉 You spent LESS than last month.")
    else:
        print("👌 Spending is the SAME as last month.")


# ----------------------------------------------------------
# 8. Find category with highest spending
# ----------------------------------------------------------
def most_spent_category():
    if not this_month:
        print("❌ No expenses recorded yet.")
        return

    category_totals = {}

    for e in this_month:
        cat = e["category"]
        category_totals[cat] = category_totals.get(cat, 0) + e["amount"]

    most_category = max(category_totals, key=category_totals.get)

    print(f"\n🔥 Most spending is in '{most_category}' (₹{category_totals[most_category]})")


# ----------------------------------------------------------
# 9. Find category where you saved the most
# ----------------------------------------------------------
def most_savings_category():
    if not this_month or not last_month:
        print("❌ Need both this month and last month data.")
        return

    this_totals = {}
    last_totals = {}

    for e in this_month:
        this_totals[e["category"]] = this_totals.get(e["category"], 0) + e["amount"]

    for e in last_month:
        last_totals[e["category"]] = last_totals.get(e["category"], 0) + e["amount"]

    savings = {}

    for cat in last_totals:
        last_val = last_totals.get(cat, 0)
        this_val = this_totals.get(cat, 0)
        savings[cat] = last_val - this_val

    best_category = max(savings, key=savings.get)

    print(f"\n💸 Most savings are in '{best_category}' (₹{savings[best_category]})")


# ----------------------------------------------------------
# MAIN MENU LOOP USING DICTIONARY + LOOP (NO ELIF CHAIN)
# ----------------------------------------------------------
def main():
    options = {
        "1": set_budget,
        "2": add_expense,
        "3": view_expenses,
        "4": filter_by_category,
        "5": money_left,
        "6": load_last_month_data,
        "7": compare_with_last_month,
        "8": most_spent_category,
        "9": most_savings_category
    }

    while True:
        print("\n====================")
        print("     BUDGETLY")
        print("====================")
        print("1. Set Monthly Budget")
        print("2. Add Expense")
        print("3. View Expenses")
        print("4. Filter by Category")
        print("5. Money Left This Month")
        print("6. Add Last Month Data")
        print("7. Compare Months")
        print("8. Most Spending Category")
        print("9. Most Savings Category")
        print("10. Exit")

        choice = input("Enter your choice: ")

        if choice == "10":
            print("👋 Exiting Budgetly...")
            break

        action = options.get(choice)   # LOOP + DICT handling

        if action:
            action()
        else:
            print("❌ Invalid choice. Please try again.")


# Start the program
if __name__ == "__main__":
    main()
