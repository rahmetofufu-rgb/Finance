import csv
from datetime import datetime

def add_expense():
    date = datetime.now().strftime("%Y-%m-%d")
    category = input("Category: ")
    amount = float(input("Amount: "))
    description = input("Description: ")

    with open("data/expenses.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("✅ Expense saved!")