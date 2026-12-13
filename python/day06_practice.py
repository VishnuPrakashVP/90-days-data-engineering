"""
Day 6 Practice: Crash-proof Expense Tracker
Difficulty: Easy–Medium

Use your Expense and ExpenseTracker classes from Day 5 (import them).
Goal: the program must NEVER crash on bad input.

Part A – Protect the Expense class
Update Expense.__init__ so that:
- amount <= 0       → raise ValueError("Amount must be greater than 0")
- category is empty → raise ValueError("Category cannot be empty")

Example:
  Expense("Lunch", -5, "food")   → ValueError: Amount must be greater than 0
  Expense("Lunch", 6.2, "")      → ValueError: Category cannot be empty
  Expense("Lunch", 6.2, "food")  → works

Part B – ask_amount()
Write ask_amount() that keeps asking "Amount: " until the user types
a valid number greater than 0, then returns it as a float.

Example session:
  Amount: abc      → Not a number, try again.
  Amount: -4       → Amount must be greater than 0, try again.
  Amount: 4.50     → returns 4.5

Part C – Menu loop
Write main() with a loop that asks "Command (add / total / quit): "
- add   → ask name, amount (use ask_amount), category; add to tracker.
          If creating the Expense raises ValueError, print the message
          and go back to the menu (don't crash).
- total → print the total and total_by_category()
- quit  → print "Bye!" and stop
- anything else → print "Unknown command" and ask again

Constraints:
- No crash for ANY input, including empty input.
- Put main() under if __name__ == "__main__":
"""

from day05_practice import Expense, ExpenseTracker


class SafeExpense(Expense):
    def __init__(self, name, amount, category):
        if amount <= 0:
            raise ValueError(f"Amount must be greater than 0")
        if not category.strip():
            raise ValueError("Category cannot be empty")

        super().__init__(name, amount, category)


def ask_amount():
    while True:
        text = input("Amount: ")
        try:
            number = float(text)
        except ValueError as e:
            print("Not a number, try again.", e)
            continue
        if number <= 0:
            print("Amount must be greater than 0, try again.")
            continue
        return number


def main():
    tracker = ExpenseTracker()
    while True:
        user_input = input("Command (add / total / quit): ").strip().lower()

        if user_input == "add":
            name = input("Name: ")
            amount = ask_amount()
            category = input("category: ")

            try:
                tracker.add(SafeExpense(name, amount, category))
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
    for args in [("Lunch", -5, "food"), ("Lunch", 6.2, "")]:
        try:
            SafeExpense(*args)
        except ValueError as e:
            print("Refused:", e)
    main()
