import csv
import os

FILENAME = "expenses.csv"

def add_expense(date, category, amount):
    with open(FILENAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount])

def view_expenses():
    if not os.path.exists(FILENAME):
        print("No expenses recorded yet.")
        return
    with open(FILENAME, "r") as file:
        reader = csv.reader(file)
        total = 0
        print("\n--- Expense List ---")
        for row in reader:
            if row:
                print(f"Date: {row[0]}, Category: {row[1]}, Amount: {row[2]}")
                total += float(row[2])
        print(f"Total Spent: {total}")

def main():
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            date = input("Enter date (YYYY-MM-DD): ")
            category = input("Enter category: ")
            amount = input("Enter amount: ")
            add_expense(date, category, amount)
            print("Expense Added Successfully!")
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid Choice!")

if __name__ == "__main__":
    main()
