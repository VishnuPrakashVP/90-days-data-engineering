"""

Day 7 Practice: Save and Load the Expense Tracker
Difficulty: Easy–Medium

Import SafeExpense and ask_amount from day06_practice,
and ExpenseTracker from day05_practice.

Part A – save_expenses(tracker, path)
Write every expense in the tracker to a CSV file at path,
with the header: name,amount,category

Part B – load_expenses(path)
Read the CSV at path and return an ExpenseTracker filled with SafeExpense objects.
- If the file doesn't exist yet → return an empty ExpenseTracker (no crash).
- If a row is bad (e.g. amount "abc" or -5) → print "Skipping bad row: ..." and carry on.

Example:
expenses.csv contains:
  name,amount,category
  Lunch,6.2,food
  Broken,abc,food
  Bus ticket,4.5,transport

  t = load_expenses("expenses.csv")
Output:
  Skipping bad row: {'name': 'Broken', 'amount': 'abc', 'category': 'food'}
  t.total()             → 10.7
  t.total_by_category() → {'food': 6.2, 'transport': 4.5}

  load_expenses("nope.csv").total() → 0

Part C – Update main()
- On start: load from expenses.csv
- After every successful add: save to expenses.csv
- Test: add 2 expenses, quit, run again, type total → the old expenses are still there.

Follow-up: add expenses.csv to .gitignore. Why shouldn't personal data go on GitHub?
"""

from day06_practice import SafeExpense, ask_amount
from day05_practice import ExpenseTracker
import csv


EXPENSES_FILE = "expenses.csv"
REJECTS_FILE = "rejects.csv"

def save_expenses(tracker, path):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "amount", "category"])
        writer.writeheader()
        for expense in tracker.expenses:
            writer.writerow({"name": expense.name, "amount": expense.amount, "category": expense.category})

def load_expenses(path, reject_path=REJECTS_FILE):
    tracker = ExpenseTracker()
    try:
        with open(path) as f:
            for row in csv.DictReader(f):
                try:     
                    expense = SafeExpense(row["name"], float(row["amount"]), row["category"])
                    tracker.add(expense)
                except ValueError:
                    with open(reject_path, "a", newline="") as reject_file:
                        writer = csv.DictWriter(reject_file, fieldnames=["name", "amount", "category"])
                        if reject_file.tell() == 0:
                            writer.writeheader()
                        writer.writerow(row)
                    print("Skipping bad row: ", row)
    except FileNotFoundError:
        pass
    return tracker

def main():
    
    tracker = load_expenses(EXPENSES_FILE, REJECTS_FILE)
    while True:
        user_input = input("Command (add / total / quit): ").strip().lower()

        if user_input == "add":
            name = input("Name: ")
            amount = ask_amount()
            category = input("category: ")

            try:
                tracker.add(SafeExpense(name, amount, category))
                save_expenses(tracker, EXPENSES_FILE)
            except ValueError as e:
                print("Error: ", e)

        elif user_input == "total":
            print(tracker.total())
            print(tracker.total_by_category())
        elif user_input == "quit":
            print("Bye!")
            break
        else:
            print("Unknown Command")



    




if __name__ == "__main__":
    main()
