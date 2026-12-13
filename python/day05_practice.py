"""
Day 5 Practice: Expense Tracker Classes
Difficulty: Easy

Build two classes. This is the start of Project 1.

Implement the Expense class:
- Expense(name, amount, category) Stores the three values.
- __str__() Returns a readable line, e.g. "Bus ticket - £4.50 (transport)"

Implement the ExpenseTracker class:
- ExpenseTracker() Starts with an empty list of expenses.
- add(expense) Adds an Expense object to the list.
- delete(name) Removes the first expense with that name.
  Returns True if something was removed, False if not found.
- total() Returns the sum of all amounts.
- total_by_category() Returns a dict of category -> total amount.

Example:
Input:
  t = ExpenseTracker()
  t.add(Expense("Bus ticket", 4.50, "transport"))
  t.add(Expense("Lunch", 6.20, "food"))
  t.add(Expense("Groceries", 23.10, "food"))
  print(t.expenses[0])
  t.total()
  t.total_by_category()
  t.delete("Lunch")
  t.delete("Cinema")
  t.total()
Output:
  Bus ticket - £4.50 (transport)
  33.8
  {"transport": 4.5, "food": 29.3}
  True
  False
  27.6

Hints:
- total_by_category() is the counting pattern from #242, but you ADD amounts instead of 1.
- Use :.2f inside the f-string in __str__ to always show 2 decimal places.

Follow-up:
Put the test code under if __name__ == "__main__": so later days can import these classes.
"""


class Expense:
    def __init__(self, name, amount, category):
        self.name = name
        self.amount = amount
        self.category = category

    def __str__(self):
        return f"{self.name} - £{self.amount:.2f} ({self.category})"


class ExpenseTracker:
    def __init__(self):
        self.expenses = []

    def add(self, expense):
        self.expenses.append(expense)

    def delete(self, name):
        for expense in self.expenses:
            if expense.name == name:
                self.expenses.remove(expense)
                return True
        return False

    def total(self):
        return sum(expense.amount for expense in self.expenses)

    def total_by_category(self):
        category_sum = {}
        for expense in self.expenses:
            category_sum[expense.category] = category_sum.get(expense.category, 0) + expense.amount
        return category_sum

            
if __name__ == "__main__":
    t = ExpenseTracker()
    t.add(Expense("Bus ticket", 4.50, "transport"))
    t.add(Expense("Lunch", 6.20, "food"))
    t.add(Expense("Groceries", 23.10, "food"))
    print(t.expenses[0])
    print(t.total())
    print(t.total_by_category())
    print(t.delete("Lunch"))
    print(t.delete("Cinema"))
    print(t.total())